import json
NEXT={"launch":"foreground","background":"background","foreground":"foreground","close":"closed"}
LEGAL={"closed":{"launch"},"foreground":{"background","close"},"background":{"foreground","close"}}
def check(events):
    state="closed";previous=-1;errors=[]
    for i,e in enumerate(events,1):
        t=e.get("time_ms");kind=e.get("event")
        if isinstance(t,bool) or not isinstance(t,int) or t<0 or t<previous:
            errors.append([i,"invalid time"]);continue
        previous=t
        if kind not in LEGAL[state]:errors.append([i,"invalid state transition"]);continue
        state=NEXT[kind]
    return {"status":"issues" if errors else "ok","final_state":state,"errors":errors}
if __name__=="__main__":
    print(json.dumps(check([{"event":"launch","time_ms":0},{"event":"background","time_ms":10},{"event":"foreground","time_ms":20},{"event":"close","time_ms":30}]),indent=2))
