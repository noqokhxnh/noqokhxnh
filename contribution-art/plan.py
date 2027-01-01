import datetime, json
FONT={
'n':["##.","#.#","#.#","#.#","#.#"],
'o':["###","#.#","#.#","#.#","###"],
'q':["###","#.#","#.#","###","..#"],
'k':["#.#","#.#","##.","#.#","#.#"],
'h':["#.#","#.#","###","#.#","#.#"],
'x':["#.#","#.#",".#.","#.#","#.#"],
}
text="noqokhxnh"
rows=[]
for r in range(5):
    rows.append(" ".join(FONT[c][r] for c in text))
print("\n".join(rows))
# 2027-01-01 is Friday. GitHub graph columns = weeks starting Sunday.
# Place art starting column 8 (0-based), rows Mon..Fri (1..5)
start_col=8
art=set()
for r,row in enumerate(rows):
    for c,ch in enumerate(row):
        if ch=='#': art.add((start_col+c, r+1))
# first Sunday of graph: Sunday on/before Jan 1 2027
jan1=datetime.date(2027,1,1)
first_sunday=jan1-datetime.timedelta(days=(jan1.weekday()+1)%7)
schedule={}
d=jan1
while d.year==2027:
    col=(d-first_sunday).days//7
    row=(d.weekday()+1)%7  # Sun=0
    schedule[d.isoformat()]=10 if (col,row) in art else 1
    d+=datetime.timedelta(days=1)
json.dump(schedule,open("/home/hatch/workspace/contribution-art/schedule-2027.json","w"),indent=1)
print("first_sunday",first_sunday,"art_days",sum(1 for v in schedule.values() if v==10),"total_commits",sum(schedule.values()))
# preview full graph
for row in range(7):
    line=""
    for col in range(53):
        d=first_sunday+datetime.timedelta(days=col*7+row)
        if d.year!=2027: line+=" "
        elif (col,row) in art: line+="#"
        else: line+="."
    print(line)
