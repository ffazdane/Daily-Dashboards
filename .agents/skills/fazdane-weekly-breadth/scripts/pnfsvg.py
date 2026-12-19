import json
R=json.load(open("pnf.json"))
def svg(tag,title,ncols=10):
    r=R[tag]; box=r["box"]; cols=r["cols"][-ncols:]
    lo=min(c[1] for c in cols)-box; hi=max(c[2] for c in cols)+box
    rows=int(round((hi-lo)/box))+1
    cw,rh,ml,mt=34,16,74,30
    W=ml+cw*len(cols)+120; H=mt+rh*rows+46
    y=lambda v: mt+(hi-v)/box*rh
    g=[]
    for k in range(rows):
        v=hi-k*box
        g.append(f'<line x1="{ml}" y1="{y(v):.0f}" x2="{ml+cw*len(cols)}" y2="{y(v):.0f}" stroke="#1e2a40"/>')
        if k%2==0: g.append(f'<text x="{ml-8}" y="{y(v)+4:.0f}" class="t" text-anchor="end">{v:,.0f}</text>')
    for i,(d,a,b,s,e) in enumerate(cols):
        cx=ml+cw*i+cw/2
        n=int(round((b-a)/box))+1
        for j in range(n):
            v=a+j*box
            if d=="X":
                g.append(f'<text x="{cx:.0f}" y="{y(v)+5:.0f}" text-anchor="middle" class="x">X</text>')
            else:
                g.append(f'<circle cx="{cx:.0f}" cy="{y(v):.0f}" r="5.2" fill="none" stroke="#ff4f5e" stroke-width="2"/>')
        g.append(f'<text x="{cx:.0f}" y="{mt+rh*rows+14:.0f}" class="t" text-anchor="middle" style="font-size:10px">{s[3:].replace("-","/")}</text>')
    trig=r["trigger"] if r["signal"]=="buy" else None
    prevX=max(c[2] for c in r["cols"][-3:-1] if c[0]=="X") if any(c[0]=="X" for c in r["cols"][-3:-1]) else None
    buy=prevX+box if prevX else None
    rev=r["reversal_level"]
    xe=ml+cw*len(cols)
    if buy:
        g.append(f'<line x1="{ml}" y1="{y(buy):.0f}" x2="{xe+6}" y2="{y(buy):.0f}" stroke="#00d4a0" stroke-dasharray="5 4"/><text x="{xe+10}" y="{y(buy)+4:.0f}" class="lg" style="fill:#00d4a0">Buy above {buy:,.0f}</text>')
    g.append(f'<line x1="{ml}" y1="{y(rev):.0f}" x2="{xe+6}" y2="{y(rev):.0f}" stroke="#ff4f5e" stroke-dasharray="5 4"/><text x="{xe+10}" y="{y(rev)+4:.0f}" class="lg" style="fill:#ff4f5e">Reverses at {rev:,.0f}</text>')
    g.append(f'<text x="{ml}" y="18" class="lg" style="fill:#dce8f5">{title} · {box}-pt box, 3-box reversal, daily closes</text>')
    return f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="FazDane point and figure chart of the {title}, last {len(cols)} columns" style="width:100%;height:auto;background:#0b0f17">
<style>.t{{font-family:'DM Sans',sans-serif;fill:#6b7fa3;font-size:11px}}.lg{{font-family:'DM Sans',sans-serif;font-size:11.5px;font-weight:600}}.x{{font-family:'Syne',sans-serif;font-weight:800;font-size:14px;fill:#00d4a0}}</style>
{"".join(g)}</svg>''', buy
out={}
for tag,t in (("SPX","S&P 500"),("NDX","Nasdaq-100")):
    s,b=svg(tag,t); out[tag]={"svg":s,"buy":b}
    print(tag,"buy trigger",b,"reversal",R[tag]["reversal_level"])
json.dump(out,open("pnfsvg.json","w"))
