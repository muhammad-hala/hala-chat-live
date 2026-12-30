#!/usr/bin/env python3
"""HALA_YOUTUBE_NO_LEVEL_GATE_V2 remove every level30 gate text/logic."""
import sys,pathlib,re
MARK="HALA_YOUTUBE_NO_LEVEL_GATE_V2"
p=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else "index.html");s=p.read_text(encoding="utf-8")
if MARK in s: print("already applied");raise SystemExit
if "HALA_GAMES_STAGE2" in s: sys.exit("refusing games stage2")
# remove any eligible/requiredLevel message lines (multi-line concat)
s=re.sub(r"[^\n]*else if\(ytPerm&&!ytPerm\.eligible\)msg=[^\n]*\n(?:[^\n]*ownerSupportLevel[^\n]*\n)?","",s)
s=re.sub(r"[^\n]*requiredLevel[^\n]*\n","",s)
s=re.sub(r"[^\n]*بيفتح لما لفل[^\n]*\n","",s)
# force control for everyone unless disabled
s,n=re.subn(r"function canControl\(\)\{[^}]*\}(?:/\* HALA_YOUTUBE_[^*]*\*/)?",
 "function canControl(){return !(ytPerm&&ytPerm.enabled===false);}/* "+MARK+" */",s,count=1)
assert n==1,"canControl not found"
assert "requiredLevel" not in s
p.write_text(s,encoding="utf-8");print("patched",p)
