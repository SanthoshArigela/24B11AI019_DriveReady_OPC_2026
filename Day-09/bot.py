
import asyncio
import logging
from uuid import uuid4

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)

from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters
)

from langgraph.types import Command

from config import (
    TELEGRAM_BOT_TOKEN,
    OWNER_CHAT_ID,
    OWNER_USER_ID,
    DEMO_MODE
)

from team import graph


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)

logger = logging.getLogger("medivora")

PENDING_REQUESTS = {}


# ==========================================
# 1. OWNER IDENTITY VERIFICATION
# ==========================================

def is_verified_owner(update: Update) -> bool:

    return (
        update.effective_user is not None
        and update.effective_chat is not None
        and update.effective_chat.type == "private"
        and update.effective_user.id == int(OWNER_USER_ID)
        and update.effective_chat.id == int(OWNER_CHAT_ID)
    )


# ==========================================
# 2. START COMMAND
# ==========================================

async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    role = (
        "Owner"
        if is_verified_owner(update)
        else "Demo Staff"
    )

    await update.message.reply_text(
        "Welcome to Medivora AI!\n\n"
        f"Role: {role}\n\n"
        "I can assist you with:\n"
        "- Product prices\n"
        "- Catalogue availability\n"
        "- Pharmacy FAQs\n"
        "- Marketing drafts\n"
        "- Reorder preparation\n\n"
        "All reorders require verified owner approval.\n\n"
        "Synthetic demonstration only.\n"
        "Use /help for example requests."
    )


# ==========================================
# 3. HELP COMMAND
# ==========================================

async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    await update.message.reply_text(
        "MEDIVORA AI - HELP\n\n"
        "Example requests:\n\n"
        "1. What is the price of bandages?\n"
        "2. Is a thermometer available?\n"
        "3. What are the pharmacy opening hours?\n"
        "4. Draft a pharmacy announcement.\n"
        "5. I am Ravi. Reorder 20 bandages.\n\n"
        "Reorders are paused until the owner "
        "approves or rejects them.\n\n"
        "No real purchases or medical advice."
    )


# ==========================================
# 4. STAFF MESSAGE HANDLER
# ==========================================

async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    message = update.message

    if message is None or not message.text:
        return

    if update.effective_chat.type != "private":
        return

    question = message.text.strip()

    if not question:
        return

    if len(question) > 2000:
        await message.reply_text(
            "Please enter a shorter request."
        )
        return

    # Unique workflow for every request.
    thread_id = str(uuid4())

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    await message.reply_text(
        "Processing your request..."
    )

    try:

        result = await asyncio.to_thread(
            graph.invoke,
            {"user_message": question},
            config
        )

        interrupts = result.get("__interrupt__", [])

        if interrupts:

            approval_data = interrupts[0].value

            request_id = approval_data["request_id"]

            PENDING_REQUESTS[request_id] = {
                "config": config,
                "staff_chat_id": message.chat_id,
                "staff_user_id": update.effective_user.id,
                "approval_data": approval_data
            }

            keyboard = InlineKeyboardMarkup([
                [
                    InlineKeyboardButton(
                        "Approve",
                        callback_data=f"approve:{request_id}"
                    ),
                    InlineKeyboardButton(
                        "Reject",
                        callback_data=f"reject:{request_id}"
                    )
                ]
            ])

            try:

                await context.bot.send_message(
                    chat_id=int(OWNER_CHAT_ID),
                    text=(
                        "MEDIVORA AI - OWNER APPROVAL\n\n"
                        f"Request ID: {request_id}\n"
                        f"Staff: {approval_data['staff_name']}\n"
                        f"Item: {approval_data['item']}\n"
                        f"Quantity: {approval_data['quantity']}\n"
                        f"Unit price: INR {approval_data['unit_price']}\n"
                        f"Total: INR {approval_data['total']}\n\n"
                        "Approve this synthetic demo reorder?"
                    ),
                    reply_markup=keyboard
                )

            except Exception:

                PENDING_REQUESTS.pop(request_id, None)

                await message.reply_text(
                    "Unable to contact the owner. "
                    "No reorder was executed."
                )

                return

            await message.reply_text(
                f"{result.get('reply', 'Reorder prepared.')}\n\n"
                "Approval request sent to the owner.\n"
                f"Request ID: {request_id}"
            )

        else:

            await message.reply_text(
                str(
                    result.get(
                        "reply",
                        "Unable to process the request."
                    )
                )[:4000]
            )

    except Exception as exc:

        logger.error(
            "Workflow failed | type=%s",
            type(exc).__name__
        )

        await message.reply_text(
            "Unable to process the request safely."
        )


# ==========================================
# 5. OWNER APPROVAL CALLBACK
# ==========================================

async def handle_approval(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    query = update.callback_query

    if query is None:
        return

    # Verify identity before accessing pending requests.
    if not is_verified_owner(update):

        await query.answer(
            "Unauthorized. Owner access required.",
            show_alert=True
        )

        return

    data = query.data or ""

    action, separator, request_id = data.partition(":")

    if not separator or action not in {
        "approve", "reject"
    }:

        await query.answer(
            "Invalid approval action.",
            show_alert=True
        )

        return

    # Consume the pending request once.
    pending = PENDING_REQUESTS.pop(request_id, None)

    if pending is None:

        await query.answer(
            "Request already processed or expired.",
            show_alert=True
        )

        return

    await query.answer()

    approved = action == "approve"

    try:

        # Only trusted application code sets this flag.
        result = await asyncio.to_thread(
            graph.invoke,
            Command(
                resume={
                    "request_id": request_id,
                    "approved": approved,
                    "owner_verified": True
                }
            ),
            pending["config"]
        )

    except Exception as exc:

        logger.error(
            "Approval failed | type=%s",
            type(exc).__name__
        )

        result = {
            "reply": (
                "Approval processing failed. "
                "Verify Google Sheets and Gmail before retrying."
            )
        }

    reply = str(
        result.get(
            "reply",
            "Unable to confirm the operation."
        )
    )[:3500]

    try:

        await query.edit_message_text(
            f"Request ID: {request_id}\n\n{reply}"
        )

    except Exception as exc:

        logger.warning(
            "Owner notification failed | type=%s",
            type(exc).__name__
        )

    try:

        await context.bot.send_message(
            chat_id=pending["staff_chat_id"],
            text=(
                "MEDIVORA AI - REORDER UPDATE\n\n"
                f"{reply}"
            )
        )

    except Exception as exc:

        logger.warning(
            "Staff notification failed | type=%s",
            type(exc).__name__
        )


# ==========================================
# 6. APPLICATION STARTUP
# ==========================================

def main():

    if DEMO_MODE is not True:
        raise RuntimeError(
            "This application requires DEMO_MODE=True."
        )

    application = (
        Application.builder()
        .token(TELEGRAM_BOT_TOKEN)
        .concurrent_updates(False)
        .build()
    )

    application.add_handler(
        CommandHandler("start", start)
    )

    application.add_handler(
        CommandHandler("help", help_command)
    )

    application.add_handler(
        CallbackQueryHandler(
            handle_approval,
            pattern=r"^(approve|reject):"
        )
    )

    application.add_handler(
        MessageHandler(
            filters.ChatType.PRIVATE
            & filters.TEXT
            & ~filters.COMMAND,
            handle_message
        )
    )

    print("=" * 60)
    print("MEDIVORA AI - DAY 09")
    print("Telegram application started")
    print("Demo mode: ENABLED")
    print("Owner verification: ENABLED")
    print("Waiting for Telegram messages...")
    print("=" * 60)

    application.run_polling()


if __name__ == "__main__":
    main()
