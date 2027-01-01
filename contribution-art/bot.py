#!/usr/bin/env python3
"""Commit N times today (Asia/Ho_Chi_Minh) per schedule-2027.json.
Run inside the target git repo. Idempotent-ish: counts today's bot commits
in log and only adds the missing number."""
import datetime, json, os, subprocess, sys
try:
    from zoneinfo import ZoneInfo
    today = datetime.datetime.now(ZoneInfo("Asia/Ho_Chi_Minh")).date()
except Exception:
    today = datetime.date.today()
sched = json.load(open(os.path.join(os.path.dirname(__file__), "schedule-2027.json")))
target = sched.get(today.isoformat(), 0)
if target == 0:
    print(f"{today}: no commits scheduled"); sys.exit(0)
log = subprocess.run(["git","log","--since",f"{today}T00:00:00+07:00","--until",f"{today}T23:59:59+07:00","--grep=contribution-art","--oneline"],capture_output=True,text=True).stdout.strip()
done = len(log.splitlines()) if log else 0
print(f"{today}: target={target} done={done}")
for i in range(done, target):
    with open("contributions.log","a") as f:
        f.write(f"{today} #{i+1}\n")
    subprocess.run(["git","add","contributions.log"],check=True)
    env={**os.environ,"GIT_AUTHOR_DATE":f"{today}T12:{i:02d}:00+07:00","GIT_COMMITTER_DATE":f"{today}T12:{i:02d}:00+07:00"}
    subprocess.run(["git","commit","-m",f"contribution-art {today} {i+1}/{target}"],check=True,env=env)
