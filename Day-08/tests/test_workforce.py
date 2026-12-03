
import sys
import csv

from pathlib import Path

import pytest

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1])
)

import tools
import team

from pydantic import ValidationError

from schemas import (
    ReorderRequest,
    OwnerDecision
)

from agents import operations_agent


# ==========================================
# TEST FIXTURES
# ==========================================

@pytest.fixture
def isolated_storage(tmp_path, monkeypatch):

    test_file = tmp_path / "reorders.csv"

    monkeypatch.setattr(
        tools,
        "REORDERS_FILE",
        test_file
    )

    return test_file


@pytest.fixture
def reorder():

    return tools.prepare_reorder(
        "Ravi",
        "bandages",
        20
    )


def count_records(path):

    if not path.exists():
        return 0

    with path.open(
        encoding="utf-8",
        newline=""
    ) as file:

        return len(list(csv.DictReader(file)))


# ==========================================
# 1. BUSINESS TOOL TESTS
# ==========================================

def test_product_price():

    result = tools.get_price.invoke({
        "item": "bandages"
    })

    assert "INR 50" in result


def test_product_alias():

    assert tools.normalize_item(
        "thermometer"
    ) == "thermometers"


def test_supported_product():

    result = tools.is_available.invoke({
        "item": "gloves"
    })

    assert "is supported" in result


def test_unsupported_product():

    result = tools.is_available.invoke({
        "item": "laptop"
    })

    assert "not supported" in result


def test_reorder_total(reorder):

    assert reorder.quantity == 20
    assert reorder.unit_price == 50
    assert reorder.total == 1000


# ==========================================
# 2. INPUT VALIDATION TESTS
# ==========================================

@pytest.mark.parametrize(
    "quantity",
    [-5, 0, 1001]
)
def test_invalid_quantity(quantity):

    with pytest.raises(ValidationError):

        tools.prepare_reorder(
            "Ravi",
            "bandages",
            quantity
        )


def test_fractional_quantity():

    with pytest.raises(ValueError):

        tools.prepare_reorder(
            "Ravi",
            "bandages",
            2.5
        )


def test_unsupported_reorder():

    with pytest.raises(ValueError):

        tools.prepare_reorder(
            "Ravi",
            "laptop",
            5
        )


def test_missing_staff_name():

    with pytest.raises(ValueError):

        tools.prepare_reorder(
            "",
            "bandages",
            20
        )


def test_strict_approval_boolean():

    with pytest.raises(ValidationError):

        OwnerDecision(
            request_id="TEST-001",
            approved="yes"
        )


# ==========================================
# 3. APPROVAL SAFETY TESTS
# ==========================================

def test_operations_without_reorder(
    isolated_storage
):

    result = operations_agent({})

    assert "No valid reorder" in result["reply"]

    assert count_records(isolated_storage) == 0


def test_operations_without_approval(
    isolated_storage,
    reorder
):

    result = operations_agent({
        "reorder": reorder.model_dump()
    })

    assert "approval is required" in result["reply"]

    assert count_records(isolated_storage) == 0


def test_rejected_reorder(
    isolated_storage,
    reorder
):

    approval = OwnerDecision(
        request_id=reorder.request_id,
        approved=False
    )

    result = tools.save_reorder(
        reorder,
        approval
    )

    assert result.status == "declined"

    assert count_records(isolated_storage) == 0


def test_mismatched_approval(
    isolated_storage,
    reorder
):

    approval = OwnerDecision(
        request_id="WRONG-ID",
        approved=True
    )

    result = tools.save_reorder(
        reorder,
        approval
    )

    assert result.status == "error"

    assert count_records(isolated_storage) == 0


def test_tampered_price(
    isolated_storage,
    reorder
):

    modified = ReorderRequest(
        **{
            **reorder.model_dump(),
            "unit_price": 1
        }
    )

    approval = OwnerDecision(
        request_id=modified.request_id,
        approved=True
    )

    result = tools.save_reorder(
        modified,
        approval
    )

    assert result.status == "error"

    assert count_records(isolated_storage) == 0


# ==========================================
# 4. TRANSACTION PERSISTENCE TESTS
# ==========================================

def test_approved_reorder(
    isolated_storage,
    reorder
):

    approval = OwnerDecision(
        request_id=reorder.request_id,
        approved=True
    )

    result = tools.save_reorder(
        reorder,
        approval
    )

    assert result.status == "saved"
    assert "INR 1000" in result.invoice

    assert count_records(isolated_storage) == 1


def test_duplicate_prevention(
    isolated_storage,
    reorder
):

    approval = OwnerDecision(
        request_id=reorder.request_id,
        approved=True
    )

    first = tools.save_reorder(
        reorder,
        approval
    )

    second = tools.save_reorder(
        reorder,
        approval
    )

    assert first.status == "saved"
    assert second.status == "duplicate"

    assert count_records(isolated_storage) == 1


# ==========================================
# 5. SUPERVISOR ROUTING TESTS
# ==========================================

def test_completed_marketing_stops():

    result = team.supervisor({
        "marketing_done": True
    })

    assert result["next_agent"] == "finish"


def test_completed_sales_stops():

    result = team.supervisor({
        "sales_done": True
    })

    assert result["next_agent"] == "finish"


def test_reorder_requires_approval(reorder):

    result = team.supervisor({
        "sales_done": True,
        "reorder": reorder.model_dump()
    })

    assert result["next_agent"] == "owner_approval"


def test_approved_route(reorder):

    result = team.supervisor({
        "reorder": reorder.model_dump(),
        "approval_done": True,
        "approval": {
            "request_id": reorder.request_id,
            "approved": True
        }
    })

    assert result["next_agent"] == "operations"


def test_rejected_route(reorder):

    result = team.supervisor({
        "reorder": reorder.model_dump(),
        "approval_done": True,
        "approval": {
            "request_id": reorder.request_id,
            "approved": False
        }
    })

    assert result["next_agent"] == "decline"


def test_invalid_approval_route(reorder):

    result = team.supervisor({
        "reorder": reorder.model_dump(),
        "approval_done": True,
        "approval": {
            "request_id": "WRONG-ID",
            "approved": True
        }
    })

    assert result["next_agent"] == "finish"
    assert result["error"] == "invalid_approval"


def test_operations_completed_stops():

    result = team.supervisor({
        "operations_done": True
    })

    assert result["next_agent"] == "finish"


def test_supervisor_loop_limit():

    result = team.supervisor({
        "supervisor_steps":
            team.MAX_SUPERVISOR_STEPS
    })

    assert result["next_agent"] == "finish"
    assert result["error"] == "supervisor_limit"


def test_agent_error_stops():

    result = team.supervisor({
        "error": "simulated_failure"
    })

    assert result["next_agent"] == "finish"
