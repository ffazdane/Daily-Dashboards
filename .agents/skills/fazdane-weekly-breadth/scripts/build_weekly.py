import re, base64, sys
SRC=open("/mnt/user-data/outputs/FazDane_Weekly_Breadth_2026-12-11.html").read()
css=SRC[SRC.index("<style>"):SRC.index("</style>")+8]
logo=re.search(r'<div class="logo-badge">.*?</div>',SRC,re.S).group()
disc=SRC[SRC.index('  <div class="disclaimer">'):]
MODE=sys.argv[1] if len(sys.argv)>1 else "standalone"
def img(n):
    if MODE=="repo": return f"img/2026-12-18/{n}.jpg"
    return "data:image/jpeg;base64,"+base64.b64encode(open(f"img1218/{n}.jpg","rb").read()).decode()

GROUPS=[
 ("Breadth Momentum","Is the average stock gaining or losing ground?",[
  ("mcclellan",1,"McClellan Oscillator (NYSE)","Bullish",["+61.02 (McClellan Financial)","Thu −3.82","All-US version +21 (73rd pctile)"],
   "Short-term breadth momentum turned decisively positive on Friday: NYSE advancers beat decliners 1,908 to 782, lifting the official NYSE oscillator from −3.8 to +61.0. thetrading.tools' all-US version (a broader universe) shows the same turn, from −21 a week ago to +21. Readings above +50 are a solid thrust, though one day does not make a trend.",
   "Several more days above zero would keep the Summation climbing. A drop back below zero would mean Friday's thrust was a one-off."),
  ("summation",2,"NYSE McClellan Summation Index","Neutral",["−536.38 (official)","Thu −597.40","Rising"],
   "The official NYSE Summation from McClellan Financial Publications is −536, up 61 points on Friday as the oscillator turned positive. It remains deeply negative: the intermediate trend in breadth is still down, but it has started to turn. (thetrading.tools published −1,907 this week, which does not match the official series; treat that figure as an error.)",
   "A sustained rise toward −300 would confirm an intermediate low; a turn back down below −600 would undo it."),
  ("ad21",3,"Stocks advancing over 21 sessions","Neutral",["48.2%","38th pctile","was 43.7% (8th)"],
   "The one-month advance-decline share recovered from the bottom tenth of the five-year range to the 38th percentile. Decliners still slightly outnumber advancers over the month, but the gap is closing.",
   "Back above 50% would show the rebound broadening on a one-month basis."),
  ("nhnl",4,"New highs vs new lows","Bearish",["NYSE 14 highs / 21 lows","Nasdaq 42 / 79","10-day NH-NL −5.9% (8th pctile)"],
   "Even on Friday's broad rally, new 52-week lows outnumbered new highs on both exchanges (NYSE net −7, Nasdaq net −37). The 10-day reading worsened from −2.6% to −5.9% because Monday and Tuesday, when the S&amp;P closed in correction, added a fresh batch of lows. This is the gauge that most needs to improve for a confirmed bottom.",
   "A day with new highs ahead of new lows on the NYSE would be the first confirmation; the early-week lows roll out of the 10-day window over the coming sessions."),
 ]),
 ("Participation","How many stocks are in uptrends?",[
  ("pct50",5,"Stocks above 50-day average","Neutral",["33.2%","23rd pctile","was 27.9%"],
   "Participation recovered 5 points and stayed well above the Nov 20 low of 22.9%, a higher low. A third of US stocks are back above their 50-day averages, still well short of the ~38% seen before the December selloff.",
   "Above 40% would match the late-November high. Holding above 27.9% on any pullback keeps the higher-low pattern."),
  ("pct200",6,"Stocks above 200-day average","Bearish",["31.3%","14th pctile","was 28.7%"],
   "Long-term participation improved slightly but remains near the bottom of its five-year range: fewer than a third of US stocks are in long-term uptrends. (Among S&amp;P 500 members the figure is about 50%, so the damage is heaviest in smaller stocks.)",
   "Back above 35% would erase December's damage; a new low below 27.8% would mark a deeper correction."),
  ("bpi",7,"Bullish Percent Index (all US)","Neutral",["39.1%","24th pctile","was 36.4%"],
   "P&amp;F buy signals ticked up from 36% to 39% of stocks. The gauge has turned up from the mid-30s without reaching oversold territory below 30%, so it is a modest improvement rather than a classic reversal from an extreme. It stands in for the StockCharts NYSE bullish percent on the scorecard.",
   "Above 45% would confirm the turn; a drop back below 35% would put the rebound in doubt."),
  ("adline",8,"NYSE A-D line vs 52-week high","Bearish",["−9,119 net issues","7th pctile","was −9,263"],
   "The cumulative NYSE advance-decline line barely improved: it closed 144 net issues closer to its high. The broad NYSE has recovered far less than the cap-weighted indexes, which were led by tech.",
   "A sustained narrowing of the gap is needed before the broad market is healed."),
 ]),
 ("Price Structure","What do FazDane's point-and-figure charts say?",[
  ("spx-pnf",9,"S&amp;P 500 — FazDane P&amp;F (close-based)","Bearish",["Close 7,301.33","Last signal: Sell, Dec 15 (double-bottom breakdown at 6,900)","Now in an X column from 6,950","Buy signal above 7,450"],
   "On a 50-point box with a 3-box reversal, Tuesday's close at 6,893 broke below the Nov 20 low column (6,950): a double-bottom sell signal. The three-day rally reversed the chart into a rising X column that has reached 7,300. The sell signal stays in force until the column clears the prior X-column high of 7,400, which would take a close at 7,450 or higher. A close at 7,150 or lower would turn the column back down.",
   "A close above 7,450 flips the chart to a buy; a close below 7,150 resumes the sell signal."),
  ("ndx-pnf",10,"Nasdaq-100 — FazDane P&amp;F (close-based)","Neutral",["Close 27,826.76","Last signal: Sell, Nov 5","Now in an X column from 26,500","Buy signal above 28,000"],
   "On a 500-point box, the Nasdaq-100 has been on a sell signal since the Nov 5 breakdown, but its December lows (26,000) held above the Nov 20 low column (25,500), a higher low. Thursday's and Friday's surge put it in a rising X column at 27,500, right at the prior column high. One more box (a close at 28,000 or higher) would complete a double-top buy signal.",
   "A close at 28,000+ gives a buy signal; a close at 26,000 or lower turns the chart back down."),
 ]),
 ("Leadership","Which parts of the market are holding up?",[
  ("composites",11,"Breadth composite by universe","Bullish",["All US 50 (was 38)","S&amp;P 500 45 (was 38)","Nasdaq-100 50 (was 35)","Small caps 29 (was 21)","Nasdaq-listed 42 (was 28)"],
   "Every universe improved, led by the Nasdaq-100 (35 to 50) as chips rebounded sharply. The all-US composite at 50 moves the regime back from WEAK to MIDDLING. Small caps remain the laggards at the 29th percentile.",
   "All US above 60 would be the first healthy reading since October; a drop back under 40 would return the regime to weak."),
  ("eqweight",12,"Equal weight vs cap weight (3 months)","Neutral",["+7.5%","100th pctile","EW drawdown advantage +2.9 pts (was +4.4)"],
   "Over three months the equal-weight S&amp;P's lead is at a five-year extreme, but this week cap weight won: the Nasdaq rose 5.5% while the Russell 2000 gained 1.5%. The equal-weight drawdown advantage narrowed from 4.4 to 2.9 points as mega-cap tech recovered.",
   "If tech keeps leading, the three-month equal-weight lead should start to shrink from its extreme."),
 ]),
 ("Fear &amp; Sentiment","How scared is the crowd?",[
  ("vixts",13,"VIX term structure (VIX/VIX3M)","Bullish",["0.8571 (contango, day 6)","VX Jan 19.60 &lt; VX Feb 20.41","Last inversion Dec 10 (1 day)"],
   "The curve is now in healthy contango: VIX/VIX3M fell from 0.9633 to 0.8571, and the futures curve slopes upward again. The one-day Dec 10 inversion has been followed by a rally, in line with the historical pattern after inversions (median +0.75% over one week, +2.48% over one month).",
   "A move back above 0.95 would signal stress returning."),
  ("vixrv",14,"VIX vs realized volatility","Neutral",["VIX 17.39","58th pctile","Realized 29.9%","Gap −12.6 pts"],
   "VIX fell 26% to 17.39, its lowest close since Nov 4, while one-month realized volatility is still near 30%. Options are now pricing a much calmer market than the past month delivered, the widest gap in this cycle. That makes protection cheap, but it also means volatility sellers have little cushion if swings return.",
   "Realized volatility should fall as the selloff days roll off; if it doesn't, expect VIX to rebound."),
  ("putcall",15,"Cboe put/call ratios","Bearish",["Equity 0.52","Index 0.86","Total 0.74","Equity was 0.67 on Dec 14"],
   "Cboe's official equity put/call ratio (the series StockCharts charts as $CPCE) dropped to 0.52 by Friday, below the 0.60 complacency line, as traders swung hard into calls during the rally. As a contrarian gauge, this argues against chasing: the crowd went from hedging to call buying within a week.",
   "A rebound toward 0.65–0.75 on a pullback would be healthy; readings near 0.45 would flag froth."),
  ("fear-greed",16,"CNN Fear &amp; Greed Index","Neutral",["40.43","Fear (25–44)","was 24.46"],
   "Sentiment climbed out of extreme fear for the second time in a month, matching the early-December reading (39.8). It is no longer a contrarian tailwind, but it is far from greed. AAII bulls are at 39.2% with a bull-bear spread of −1.0.",
   "A move above 55 with breadth confirming would mean the recovery is mature; a drop back under 25 would signal another retest."),
 ]),
]
import json as _j
PNF=_j.load(open('/home/claude/pnf/pnfsvg.json'))
SVGS={'spx-pnf':PNF['SPX']['svg'],'ndx-pnf':PNF['NDX']['svg']}
sig_cls={"Bullish":"bull","Bearish":"bear","Neutral":"neu"}
allc=[c for _,_,cs in GROUPS for c in cs]
nb=sum(c[3]=="Bearish" for c in allc); nn=sum(c[3]=="Neutral" for c in allc); nu=sum(c[3]=="Bullish" for c in allc)
o=['<h2>Breadth Gauges: Card by Card</h2>',
 f'<p><strong>New data sources:</strong> StockCharts blocks AI assistants, so its charts are replaced with the original or equivalent data: the official NYSE McClellan Oscillator and Summation from McClellan Financial Publications, Cboe put/call ratios, NYSE and Nasdaq new highs and lows from InsiderFinance\'s daily breadth page, breadth gauges from thetrading.tools, CNN Fear &amp; Greed from MacroMicro, and FazDane\'s own point-and-figure charts of the S&amp;P 500 and Nasdaq-100 computed from FRED daily closes. Tally: <span class="hl-red">{nb} bearish</span>, <span class="hl-gold">{nn} neutral</span>, <span class="hl-green">{nu} bullish</span>.</p>','<div class="sig-strip">']
for c in allc:
    o.append(f'<a class="sig-tile {sig_cls[c[3]]}" href="#ci-{c[0]}"><span class="st-n">{c[1]:02d}</span><span class="st-t">{c[2]}</span><span class="st-s">{c[3]}</span></a>')
o.append('</div>')
for g,q,cs in GROUPS:
    o.append(f'<div class="ci-group"><div class="ci-group-h"><span>{g}</span><em>{q}</em></div>')
    for key,n,t,sg,stats,ins,watch in cs:
        chips="".join(f'<span class="chip">{s}</span>' for s in stats)
        imgdiv=f'<div class="ci-img"><img src="{img(key)}" alt="{t} chart"></div>' if key=="fear-greed" else (f'<div class="ci-img" style="background:#0b0f17">{SVGS[key]}</div>' if key in SVGS else '')
        wide=' wide' if key in SVGS else ''
        o.append(f'''<article class="ci-card{wide}{'' if imgdiv else ' noimg'}" id="ci-{key}">
  {imgdiv}
  <div class="ci-body">
    <div class="ci-head"><span class="ci-num">{n:02d}</span><h3>{t}</h3><span class="ci-sig {sig_cls[sg]}">{sg}</span></div>
    <div class="ci-stats">{chips}</div>
    <p class="ci-insight">{ins}</p>
    <div class="ci-watch"><b>Watch next</b>{watch}</div>
  </div>
</article>''')
    o.append('</div>')
CARDS="\n".join(o)

NP="Not available (StockCharts-only signal)"
score=[("$NYSI daily (official Summation)","−536.38, rising (+61 Fri); 50-day average not available",0),
("$NYSI weekly",NP,None),
("$NYHL (NYSE new highs − new lows)","NYSE 14 − 21 = −7; 10-day NH-NL worsening (−5.9%)",-1),
("$BPSPX",NP,None),
("$BPNYA (all-US Bullish Percent as proxy)","39.1%, turning up from 36.4%",1),
("$BPNDX",NP,None),
("$SPX P&amp;F signal (FazDane, close-based)","Sell since Dec 15; X column now rising (buy above 7,450)",-1),
("% above 50-day","33.2% (between 30% and 50%)",0),
("VIX / VIX3M","Contango 0.8571 and VIX 17.39 &lt; 20",1),
("Cboe equity P/C + Fear &amp; Greed","0.52 (complacent) and F&amp;G 40.43 (fear, not extreme)",0)]
srows="";tot=0;ns=0
for n,r,v in score:
    if v is None: srows+=f'<tr><td>{n}</td><td class="sig-na">{r}</td><td class="sig-na">—</td></tr>\n';continue
    tot+=v;ns+=1;c="sig-bull" if v>0 else "sig-bear" if v<0 else "sig-neu"
    srows+=f'<tr><td>{n}</td><td>{r}</td><td class="{c}">{"0" if v==0 else f"{v:+d}"}</td></tr>\n'
srows+=f'<tr><td><strong>Total ({ns} of 10 scored)</strong></td><td><strong>Regime: Weak (first week on the new sources)</strong></td><td class="{"sig-bull" if tot>0 else "sig-bear" if tot<0 else "sig-neu"}"><strong>{"0" if tot==0 else f"{tot:+d}"}</strong></td></tr>\n'
trend=[("% &gt; 50-day",["41.4%","22.9%","38.1%","38.4%","27.9%"],"33.2%","g"),
("% &gt; 200-day",["39.2%","27.8%","35.1%","34.7%","28.7%"],"31.3%","g"),
("Composite (pctile)",["41","19","49","41","38"],"50","g"),
("McClellan Oscillator",["—","−87","+34","+27","−21"],"+21","g"),
("S&amp;P 500 close",["—","≈6,910","7,297.49","7,297.07","7,066.17"],"7,301.33","g"),
("VIX",["19.30","35.89","23.81","21.67","23.60"],"17.39","g"),
("Fear &amp; Greed",["—","9.67","24.89","39.83","24.46"],"40.43","g")]
col={"g":' style="color:var(--accent)"',"r":' style="color:var(--red)"',"":""}
trows="".join(f'      <tr><td>{n}</td>'+"".join(f'<td class="price-cell">{v}</td>' for v in vals)+f'<td class="price-cell"{col[c]}>{last}</td></tr>\n' for n,vals,last,c in trend)

# SVG 1
def y(v): return round(220-(v-20)*6.8,1)
xs=[90,218,346,474,602,730]
p200=[39.2,27.8,35.1,34.7,28.7,31.3]; p50=[41.4,22.9,38.1,38.4,27.9,33.2]
dates=["Nov 13","Nov 20","Nov 27","Dec 4","Dec 11","Dec 18"]
spx=[("",""),("≈6,910","r"),("7,297.49","g"),("7,297.07","r"),("7,066.17","r"),("7,301.33","g")]
pl=lambda a:" ".join(f"{x},{y(v)}" for x,v in zip(xs,a))
circ=lambda a:"".join(f'<circle cx="{x}" cy="{y(v)}" r="4.5"/>' for x,v in zip(xs,a))
l200=[];l50=[]
for x,a,b in zip(xs,p200,p50):
    if a>=b: l200.append(f'<text x="{x}" y="{y(a)-12}">{a}%</text>'); l50.append(f'<text x="{x}" y="{y(b)+23}">{b}%</text>')
    else: l200.append(f'<text x="{x}" y="{y(a)+23}">{a}%</text>'); l50.append(f'<text x="{x}" y="{y(b)-12}">{b}%</text>')
dl="".join(f'<text x="{x}" y="244" class="d">{d}</text>' for x,d in zip(xs,dates))
sl="".join(f'<text x="{x}" y="262" class="t" style="fill:{"#00d4a0" if c=="g" else "#ff4f5e"}">{"SPX "+v if v else ""}</text>' for x,(v,c) in zip(xs,spx))
grid=(50,84,118,152,186,220)
ST="""<style>
        .t{font-family:'DM Sans',sans-serif;fill:#6b7fa3;font-size:12px}
        .d{font-family:'DM Sans',sans-serif;fill:#dce8f5;font-size:13px;font-weight:500}
        .s{font-family:'DM Sans',sans-serif;fill:#dce8f5;font-size:13px}
        .v{font-family:'Syne',sans-serif;font-weight:700;font-size:12.5px;paint-order:stroke;stroke:#111622;stroke-width:5px;stroke-linejoin:round}
      </style>"""
C1=f'''<svg viewBox="0 0 800 290" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Percent of US stocks above 50 and 200 day averages, Nov 13 to Dec 18, recovering to 33.2 and 31.3 percent">
      {ST}
      <g stroke="#1e2a40" stroke-width="1">{"".join(f'<line x1="55" y1="{g}" x2="765" y2="{g}"/>' for g in grid)}</g>
      <g class="t" text-anchor="end">{"".join(f'<text x="48" y="{g+4}">{v}%</text>' for g,v in zip(grid,(45,40,35,30,25,20)))}</g>
      <polyline points="{pl(p200)}" fill="none" stroke="#2979ff" stroke-width="2.5"/>
      <polyline points="{pl(p50)}" fill="none" stroke="#00d4a0" stroke-width="2.5"/>
      <g fill="#2979ff">{circ(p200)}</g><g fill="#00d4a0">{circ(p50)}</g>
      <g class="v" style="fill:#2979ff" text-anchor="middle">{"".join(l200)}</g>
      <g class="v" style="fill:#00d4a0" text-anchor="middle">{"".join(l50)}</g>
      <g text-anchor="middle">{dl}{sl}</g>
      <rect x="380" y="18" width="12" height="12" rx="2" fill="#2979ff"/><text x="398" y="29" class="t">% above 200-day</text>
      <rect x="530" y="18" width="12" height="12" rx="2" fill="#00d4a0"/><text x="548" y="29" class="t">% above 50-day</text>
    </svg>'''
ts=[("VIX","30 days",23.60,17.39),("VIX3M","3 months",24.50,20.29),("Front VX future","Dec → Jan contract",23.26,19.60)]
k=5.5;g="";base=240
for i,(n,s_,a,b) in enumerate(ts):
    cx=180+i*220;ha=a*k;hb=b*k
    g+=f'<rect x="{cx-62}" y="{base-ha:.1f}" width="58" height="{ha:.1f}" rx="4" fill="#ff4f5e" opacity=".7"/>'
    g+=f'<rect x="{cx+4}" y="{base-hb:.1f}" width="58" height="{hb:.1f}" rx="4" fill="#00d4a0"/>'
    g+=f'<text x="{cx-33}" y="{base-ha-8:.1f}" class="v" text-anchor="middle" style="fill:#ff4f5e">{a:.2f}</text>'
    g+=f'<text x="{cx+33}" y="{base-hb-8:.1f}" class="v" text-anchor="middle" style="fill:#00d4a0">{b:.2f}</text>'
    g+=f'<text x="{cx}" y="260" class="d" text-anchor="middle">{n}</text><text x="{cx}" y="278" class="t" text-anchor="middle">{s_}</text>'
y20=base-20*k
C2=f'''<svg viewBox="0 0 800 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Volatility term structure Dec 11 vs Dec 18: VIX 23.60 to 17.39, VIX3M 24.50 to 20.29, front VIX future 23.26 to 19.60">
      {ST}
      <line x1="60" y1="{base}" x2="770" y2="{base}" stroke="#6b7fa3" stroke-width="1"/>
      <line x1="60" y1="{y20}" x2="770" y2="{y20}" stroke="#f0b429" stroke-width="1" stroke-dasharray="5 4" opacity=".7"/>
      <text x="768" text-anchor="end" y="{y20-5}" class="t" style="fill:#f0b429;font-size:11px">VIX 20</text>
      {g}
      <rect x="560" y="14" width="12" height="12" rx="2" fill="#ff4f5e" opacity=".7"/><text x="578" y="25" class="t">Dec 11</text>
      <rect x="650" y="14" width="12" height="12" rx="2" fill="#00d4a0"/><text x="668" y="25" class="t">Dec 18</text>
    </svg>'''
ix=[("S&amp;P 500",-3.16,3.33),("Nasdaq Comp.",-2.48,5.51),("Dow",-3.48,1.19),("Russell 2000",-4.57,1.55)]
z=420;s=45;g3="";yy=50
for n,a,b in ix:
    g3+=f'<text x="20" y="{yy+26}" class="s">{n}</text>'
    for j,(v,colr) in enumerate([(a,"#ff4f5e"),(b,"#00d4a0")]):
        w=abs(v)*s;yb=yy+j*20;x0=z if v>=0 else z-w
        g3+=f'<rect x="{x0:.1f}" y="{yb}" width="{w:.1f}" height="16" rx="3" fill="{colr}" opacity=".85"/>'
        lx=z+w+6 if v>=0 else z-w-6
        g3+=f'<text x="{lx:.1f}" y="{yb+13}" class="v" text-anchor="{"start" if v>=0 else "end"}" style="fill:{colr};stroke-width:0">{"+" if v>0 else "−"}{abs(v):.2f}%</text>'
    yy+=54
C3=f'''<svg viewBox="0 0 800 290" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Index weekly returns, week of Dec 11 losses versus week of Dec 18 gains led by the Nasdaq at 5.5 percent">
      {ST}
      <line x1="{z}" y1="40" x2="{z}" y2="268" stroke="#6b7fa3" stroke-width="1"/>
      {g3}
      <rect x="20" y="8" width="12" height="12" rx="2" fill="#ff4f5e" opacity=".85"/><text x="38" y="19" class="t">Week of Dec 11</text>
      <rect x="160" y="8" width="12" height="12" rx="2" fill="#00d4a0" opacity=".85"/><text x="178" y="19" class="t">Week of Dec 18</text>
      <text x="400" y="284" class="t" text-anchor="middle">Weekly % change · the Nasdaq more than recovered; small caps and the Dow lagged</text>
    </svg>'''

body=open("body_1218_tpl.html").read()
for k_,v_ in {"LOGO":logo,"CHARTINSIGHTS":CARDS,"SCOREROWS":srows,"TRENDROWS":trows,"CHART1":C1,"CHART2":C2,"CHART3":C3,"DISCLAIMER":disc}.items():
    body=body.replace(k_,v_,1)
head='''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>FazDane Analytics — Weekly Breadth Analysis | December 18, 2026</title>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap" rel="stylesheet">
'''
OUT="/mnt/user-data/outputs/FazDane_Weekly_Breadth_2026-12-18.html" if MODE=="standalone" else "repo_1218.html"
open(OUT,"w").write(head+css+"\n</head>\n"+body)
print("score",tot,OUT)
