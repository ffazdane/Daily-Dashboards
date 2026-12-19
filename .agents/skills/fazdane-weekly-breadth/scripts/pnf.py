# Close-based point-and-figure signals (FazDane). Input: data_raw.txt with lines "SPX yy-mm-dd,close;..." and "NDX ...".
# Boxes: SPX 50, NDX 500, 3-box reversal. Output: pnf.json (columns, last signal, trigger, reversal level).
import math,json
def load(tag):
    for line in open("data_raw.txt"):
        if line.startswith(tag+" "):
            return [(d,float(v)) for d,v in (x.split(",") for x in line.split(" ",1)[1].strip().split(";"))]
def pnf(series,box,rev=3):
    cols=[]  # each: dict(dir, lo, hi, start, end)
    d0,p0=series[0]
    lvl=math.floor(p0/box)*box
    cur=None
    for d,p in series:
        if cur is None:
            up=math.floor(p/box)*box; dn=math.ceil(p/box)*box
            if up>=lvl+box: cur=dict(dir="X",lo=lvl,hi=up,start=d,end=d,first_hi=up)
            elif dn<=lvl-box: cur=dict(dir="O",hi=lvl,lo=dn,start=d,end=d)
            continue
        if cur["dir"]=="X":
            top=math.floor(p/box)*box
            if top>cur["hi"]: cur["hi"]=top; cur["end"]=d
            elif math.ceil(p/box)*box<=cur["hi"]-rev*box:
                cols.append(cur); cur=dict(dir="O",hi=cur["hi"]-box,lo=math.ceil(p/box)*box,start=d,end=d)
        else:
            bot=math.ceil(p/box)*box
            if bot<cur["lo"]: cur["lo"]=bot; cur["end"]=d
            elif math.floor(p/box)*box>=cur["lo"]+rev*box:
                cols.append(cur); cur=dict(dir="X",lo=cur["lo"]+box,hi=math.floor(p/box)*box,start=d,end=d)
    cols.append(cur); return cols
def signals(cols):
    sig=None; sigdate=None; out=[]
    for i,c in enumerate(cols):
        prev=[x for x in cols[:i] if x["dir"]==c["dir"]]
        if not prev: continue
        p=prev[-1]
        if c["dir"]=="X" and c["hi"]>p["hi"]:
            sig="Buy (double-top breakout)"; out.append((i,"buy",c))
        if c["dir"]=="O" and c["lo"]<p["lo"]:
            sig="Sell (double-bottom breakdown)"; out.append((i,"sell",c))
    return out
res={}
for tag,box in (("SPX",50),("NDX",500)):
    s=load(tag); cols=pnf(s,box)
    sg=signals(cols)
    last=sg[-1]; i,kind,c=last
    # vertical count: buy -> low of breakout X column + (boxes in column)*3*box ; sell -> high - boxes*3*box
    nbox=int(round((c["hi"]-c["lo"])/box))+1
    obj = c["lo"]+nbox*3*box if kind=="buy" else c["hi"]-nbox*3*box
    # signal date: first date the column exceeded prior same-dir extreme -> approximate with scan
    prev=[x for x in cols[:i] if x["dir"]==c["dir"]][-1]
    thr=prev["hi"]+box if kind=="buy" else prev["lo"]-box
    sd=None
    for d,p in s:
        if d>=c["start"] and ((kind=="buy" and p>=thr) or (kind=="sell" and p<=thr)): sd=d;break
    cur=cols[-1]
    res[tag]=dict(box=box,last_close=s[-1][1],cur_dir=cur["dir"],cur_lo=cur["lo"],cur_hi=cur["hi"],cur_start=cur["start"],
      signal=kind,signal_date=sd,trigger=thr,objective=obj,nbox=nbox,
      reversal_level=(cur["hi"]-3*box if cur["dir"]=="X" else cur["lo"]+3*box),
      cols=[(x["dir"],x["lo"],x["hi"],x["start"],x["end"]) for x in cols[-10:]])
    print(tag,json.dumps(res[tag],indent=0))
json.dump(res,open("pnf.json","w"))
