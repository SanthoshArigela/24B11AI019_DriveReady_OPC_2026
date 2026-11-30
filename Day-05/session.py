import re
class Sessions:
    """Demo-only profile selection; not authentication."""
    def __init__(self):
        self.profiles={"ravi":"Demo Ravi","kiran":"Demo Kiran","guest":"Demo Guest"}
        self.owners={}
        self.names={}
    def open(self,user,thread):
        if user not in self.profiles: raise PermissionError("Unknown demo profile")
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,80}",thread): raise ValueError("Invalid thread ID")
        if self.owners.setdefault(thread,user)!=user: raise PermissionError("Thread belongs to another profile")
    def reply(self,user,thread,text):
        self.open(user,thread)
        q=text.strip().rstrip("?.!")
        m=re.fullmatch(r"(?:hi[, ]+)?my name is ([\w -]{1,60})(?:\. Remember it)?",q,re.I)
        if m:
            self.names[thread]=m[1]
            return "Got it, "+m[1]+". This is your self-reported name."
        if re.fullmatch(r"what(?: is|'s) my name",q,re.I):
            return "Your self-reported name is "+self.names[thread]+"." if thread in self.names else "You haven't told me your name yet."
        if re.fullmatch(r"what(?: is|'s) my thread(?: id| name)?",q,re.I): return "Your thread ID is "+thread
        if re.fullmatch(r"what(?: is|'s) my (?:profile|registered name|user id)",q,re.I): return "Selected demo profile: "+self.profiles[user]+" ("+user+"). Not authenticated."
        return None
def self_test():
    s=Sessions()
    assert "Alex" in s.reply("ravi","a","My name is Alex.")
    assert "Alex" in s.reply("ravi","a","What is my name?")
    assert "haven't" in s.reply("ravi","b","What is my name?")
    assert "Demo Ravi" in s.reply("ravi","a","What is my profile?")
    assert s.reply("ravi","a","What is my thread ID?").endswith("a")
    try: s.open("kiran","a")
    except PermissionError: pass
    else: raise AssertionError("Ownership failure")
