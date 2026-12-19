---
name: "fazdane-weekly-breadth"
description: "Build the FazDane weekly market-breadth HTML report and companion dashboard from Fazal's ThinkorSwim watchlist, official breadth data (McClellan, Cboe, new highs/lows, thetrading.tools) and FazDane P&F charts, then publish both. Use for \"weekly breadth\" or \"analyze this week's market breadth\"."
---

# FazDane Weekly Breadth Report

Produces the weekly FazDane Analytics market-breadth report (one self-contained HTML page) every weekend from the ThinkorSwim watchlist, the breadth data set in section 2 and reachable web data, then publishes it to the chat, the Market Breadth Analyzer project and GitHub Pages. It also builds a companion interactive dashboard (section 8) from the same data. A versioned copy of this skill lives in ffazdane/Daily-Dashboards at `.agents/skills/fazdane-weekly-breadth/SKILL.md`; keep the two in step.

Branding, CSS tokens, header/ticker row, levels grid, tables, summary cards and disclaimer follow the `fazdane-html-brand` skill. Load it before writing HTML.

## 1. Inputs

1. **ThinkorSwim watchlist screenshot** ("01-A-In Play"): $CPC, $CPCE, $CPCI, $DJT, $DXY, /VX front month, VIX, VIX1D, VVIX, VIXY, SKEW, /NQ, /ES, /RTY (current quarterly contracts), /BTC, /ETH. Read values from the image. If a column is truncated (e.g. `/NQZ26 267...`, `$DJT 204...`), use an approximate value marked with ≈ (e.g. ≈26.7k) and say so in the trend table note; never invent the hidden digits. `/YMU26` is an expired contract frozen at 51,612 / -195: ignore it and remind Fazal to switch to the current /YM contract.
2. **The breadth data set (section 2)**, gathered every week (section 3). Never estimate a reading; if a source cannot be reached, mark it "not provided this week" and leave its scorecard line unscored.
   - **StockCharts is off limits.** Since Dec 13, 2026 stockcharts.com refuses AI assistants under its Terms of Service. Do not open it in any browser or through computer use. If Fazal attaches StockCharts screenshots himself, read them and use them as extra cards.
3. **Reachable web data** (WebFetch, in parallel):
   - https://www.thetrading.tools/market-breadth : % of all US stocks above 50-/200-day, composite breadth percentile (All US / S&P 500 / Nasdaq-100 / Nasdaq-listed), McClellan Oscillator, NH-NL 10-day, equal-weight vs cap-weight.
   - https://www.thetrading.tools/vix-term-structure : VIX/VIX3M ratio, contango/backwardation and day count, current/last inversion episode, post-inversion forward-return table. The newest close there is provisional; prefer the official VIX close.
   - https://www.thetrading.tools/vix-fear-index : VIX percentile, realized volatility, implied minus realized.
   - Weekly recaps: search "stock market week <dates> recap". Good sources: theclosingprint.net post-market & weekly summary (closes, weekly % for indexes, sectors best/worst, yields, gold, oil, BTC), acthreesixty.substack.com weekend roundup (day-by-day tape, Fed odds), alainguillot.com weekly recap, currentlogic.substack.com (sector table, participation), myweeklystock.substack.com.
   - Confirm any sensational single-source claim with a second source or leave it out and say so.
4. **Last week's report** from the project (`reports/FazDane_Weekly_Breadth_<last Friday>.html`, Projects project_read) to carry the 6-week trend table forward.

## 2. The breadth data set and how to read each piece

| # | Gauge | Source (how to reach it) | Record | Reading rules |
|---|---|---|---|---|
| 1 | NYSE McClellan Oscillator + Summation (official, replaces $NYSI) | https://mcoscillator.com/market_breadth_data/ (WebFetch; ask for every number in the NYSE table) | Advances, declines, McC OSC, PRIOR OSC, SUMM Index, PRIOR SUMM | Oscillator above 0 = positive momentum; above +50 = thrust. Summation rising = improving; below 0 = bearish regime; a turn up from below -500 = classic intermediate low. thetrading.tools' Summation can be wrong (Dec 18: -1,907 vs official -536); always use this one. |
| 2 | Breadth gauges, all US stocks | https://www.thetrading.tools/market-breadth (WebFetch) | A-D, 21-session A-D, McClellan (all-US), % above 50/200-day, NH-NL 10-day, Bullish Percent, A-D line vs high, equal weight vs cap weight, composite by universe, regime label | Percentiles are 5-year. Bullish Percent stands in for $BPNYA. |
| 3 | New highs / new lows (replaces $NYHL) | https://www.insiderfinance.io/market-breadth (WebFetch) | NYSE / Nasdaq advancers, decliners, new highs, new lows, % above 50/200-day, A-D line | NYSE highs minus lows positive and improving = bullish; negative and worsening = bearish. |
| 4 | Put/call ratios (replaces $CPCE) | Cboe daily market statistics, https://www.cboe.com/markets/us/options/market-statistics/daily/ (WebFetch; dated pages ?dt=YYYY-MM-DD only if a search result shows them) | Equity, index, total P/C | Equity above ~0.90 fear, below ~0.60 complacency (contrarian). This is the official series; note any gap to the ThinkorSwim value. |
| 5 | VIX term structure | https://www.thetrading.tools/vix-term-structure | VIX, VIX3M, ratio, state + day count, futures curve, last inversion, forward-return table | Contango below 0.95 = calm; above 1.0 = backwardation (often a contrarian buy). |
| 6 | VIX vs realized | https://www.thetrading.tools/vix-fear-index | VIX, 16-yr percentile, 1-month realized, implied minus realized | VIX above 20 elevated; realized far above implied = options cheap. |
| 7 | CNN Fear & Greed | https://en.macromicro.me/charts/50108/cnn-fear-and-greed (built-in browser screenshot, Latest Stats) | Value and prior | Under 25 extreme fear (contrarian bullish); over 75 extreme greed. |
| 8 | S&P 500 and Nasdaq-100 P&F (FazDane, replaces StockCharts P&F) | Daily closes from FRED: https://fred.stlouisfed.org/data/SP500 and /data/NASDAQ100 in the built-in browser (request_access each load), then compute with `scripts/pnf.py` | Current column, last signal and date, buy trigger, reversal level | 50-pt box (SPX), 500-pt box (NDX), 3-box reversal, closes only. Double-top breakout = buy, double-bottom breakdown = sell. Always label it "FazDane P&F (close-based)"; it can differ from StockCharts' high/low charts. Vertical-count objectives on long columns are unrealistic; leave them out. |
| 9 | Index and sector moves | Weekly recaps (section 1, item 3) | Closes, weekly %, sector best/worst | Count sectors up; name leaders and laggards. |

## 2a. Old StockCharts chart set (retired Dec 2026)

| # | Chart | Link | Record | Reading rules |
|---|---|---|---|---|
| 1 | $NYSI daily | https://stockcharts.com/sc3/ui/?s=%24NYSI&p=d&b=5&g=0&id=p93366504188 | Value (ratio-adjusted), day change, MA(50), MA(200), RSI | Rising and above its MA = improving; below 0 = bearish regime; a turn up from below -500 is a classic intermediate low. |
| 2 | $NYSI weekly | https://stockcharts.com/sc3/ui/?s=%24NYSI&p=w&b=5&g=0&id=p99428479443 | Value, week change, MA(50), MA(200) | Weekly cross up through its MA = higher-conviction buy. |
| 3 | $VIX daily | https://stockcharts.com/sc3/ui/?s=%24VIX&p=d&b=5&g=0&id=p91860290185 | Close, high, Bollinger bands, RSI | Above 20 elevated; spike outside the upper band then a close back inside = fear climax. |
| 4 | $NYHL daily | https://stockcharts.com/sc3/ui/?s=%24NYHL&p=d&b=5&g=0&id=p77335934174 | Value, Bollinger bands | Negative and below the lower band = capitulation-level new lows. |
| 5 | $BPSPX P&F | https://stockcharts.com/freecharts/pnf/?c=$BPSPX,P&listNum= | Value, change, Status line (Bull/Bear Alert/Confirmed + date), column | Below 30 reversing up = bull alert; above 70 reversing down = bear alert. |
| 6 | $CPCE daily | https://stockcharts.com/sc3/ui/?s=%24CPCE&p=d&b=5&g=0&id=p50581674041 | Close, Bollinger bands | Contrarian: above ~0.90 fear, below ~0.60 complacency. This end-of-day value is official; the ThinkorSwim $CPCE can differ (Nov 20: 0.77 vs 1.02), so score the StockCharts value and note the gap. |
| 7 | $SPX P&F | https://stockcharts.com/freecharts/pnf/?chart=$SPX,PGTADANRBO[PA!B20][D][F1!3!!!2!20]&pref=G | "P&F Pattern" line + date, price objective, support/resistance line | Breakouts = buy, breakdowns = sell; note objective and whether price is above the bullish support line. |
| 8 | $NDX P&F | https://stockcharts.com/freecharts/pnf/?c=%24ndx,PGTADANRBO[PA!B20][D][F1!3!!!2!20] | Same as #7 | Compare with $SPX. |
| 9 | $BPNDX P&F | https://stockcharts.com/freecharts/pnf/?c=$BPNDX,P&listNum= | Same as #5 | Tech participation. |
| 10 | $BPNYA P&F | https://stockcharts.com/freecharts/pnf/?c=$BPNYA,P&listNum= | Same as #5 | Broad participation. |
| 11 | $NYA since 2000 | https://stockcharts.com/sc3/ui/?s=%24NYA&p=d&st=2000-01-03&en=%28today%29&id=p92492720539 | Close, change, Bollinger, RSI, secular trend | Long-term context. |
| 12 | Sector CandleGlance | https://stockcharts.com/freecharts/candleglance.html?[SECT] | Each sector's close, change, position vs 20/50-day SMA | Count sectors above their 50-day; name leaders/laggards. Scroll down past the controls before the screenshot; avoid ad overlays when cropping. |
| 13 | $NDX/$SPX/IWM/$VIX CandleGlance | https://stockcharts.com/freecharts/candleglance.html?$NDX,$SPX,IWM,$VIX\|B\|0 | Close/change and vs 20/50-day | Index trend and VIX direction. |
| 14 | CNN Fear & Greed | https://en.macromicro.me/charts/50108/cnn-fear-and-greed | "Latest Stats" value and prior value (scroll the right panel) | Under 25 extreme fear (contrarian bullish); over 75 extreme greed. |

## 3. Gathering the data every week

1. WebFetch in parallel: McClellan data page, thetrading.tools (3 pages), InsiderFinance breadth, Cboe daily statistics, and a recap search. A URL WebFetch refuses as "not on the allowlist" must first appear in a WebSearch result; search for it, then fetch the result link.
2. Built-in browser on Fazal's PC: MacroMicro Fear & Greed screenshot (crop the chart for the card), then FRED `/data/SP500` and `/data/NASDAQ100`. Call `request_access` before each FRED load, then read the table with `javascript_tool`: rows of `table tr` with two cells and a date from the last ~9 months. Add Friday's close from the recaps if FRED stops at Thursday. Do not republish the raw S&P series; use it only to compute signals.
3. Save the closes in `data_raw.txt` and run `scripts/pnf.py`, then `scripts/pnfsvg.py` for the inline P&F charts (buy trigger and reversal lines drawn in).
4. The build script, body template and an example card list are in the repo at `.agents/skills/fazdane-weekly-breadth/scripts/` (`build_weekly.py`, `body_template.html`, `cards_example.py`). The session's working files can be wiped between weeks, so start from those copies.

## 3a. Old capture procedure (StockCharts, retired)

Kept for reference only. Do not run it.

StockCharts and MacroMicro cannot be read from the cloud workspace (robots-disallowed, JavaScript-rendered, client rejected). Capture them in the built-in browser on Fazal's linked PC (read the built-in-browser skill first; load all `Claude_Browser__` tools in one ToolSearch call):

1. For each link: `navigate`, then `computer` screenshot. For P&F charts, `zoom` the header region (about x 0-600, y 150-240) to read the Status/P&F Pattern line exactly; read values from the chart legends, not by eye from bars.
2. stockcharts.com and en.macromicro.me were allowed permanently on Nov 21, 2026. If a site is refused, call `request_access` with scope "site" and retry.
3. Screenshots land on disk at `/tmp/claude-tool-results/<session>/mcp-remote-devices-blob-*.jpg|png` (path printed with each image). Crop each to the chart area with PIL (exclude ad overlays and grey page overlays at the bottom of SharpCharts pages) and save as JPEG quality ~82 in a working `img/` folder (about 50-100 KB each). If an overlay hides most of a chart, scroll so the full chart is visible and capture again. The sector CandleGlance (12 panels) does not fit one screen: take one screenshot scrolled to rows 1-3 and a second scrolled further for rows 2-4, then stitch row 1 from the first with rows 2-4 from the second. MacroMicro's chart loads late: wait ~4 s and scroll the right panel before reading Latest Stats.
5. On the $SPX/$NDX P&F charts, check where the last O column bottomed relative to the blue bullish support line (it may have dipped under it even if price is now back above) before writing that support "held".
4. If the browser tools are absent or the desktop app is offline, ask Fazal to open the session in the Claude desktop app on his PC (or attach the 14 screenshots), and say which charts are missing rather than estimating.

## 4. Breadth Scorecard

Score +1 bullish, 0 neutral, -1 bearish from data actually captured:

1. NYSE Summation (official): rising and above its 50-day average (+1) / falling and below (-1). The average isn't published, so score 0 unless Fazal's screenshot or a computed series shows it.
2. Summation weekly trend: unscored unless a weekly series is available.
3. NYSE new highs - new lows: positive and improving (+1) / negative and worsening (-1); use the 10-day NH-NL for the trend.
4. $BPSPX: unscored (no free source) unless Fazal attaches it.
5. Bullish Percent, all US (proxy for $BPNYA): rising / X column (+1) / falling / O column (-1).
6. $BPNDX: unscored unless attached.
7. S&P 500 FazDane P&F: last signal buy (+1) / sell (-1).
8. % above 50-day (thetrading.tools): above 50% (+1) / below 30% (-1)
9. VIX/VIX3M: contango and VIX < 20 (+1) / backwardation (-1; note it is often a contrarian setup)
10. Cboe equity P/C + Fear & Greed: extreme fear (+1 contrarian) / extreme greed (-1); complacent P/C with neutral F&G = 0.

Total: +5 or more Healthy, +1 to +4 Improving, 0 to -3 Weak, -4 or less Washout. Show the table with how many of 10 were scored.

## 5. Report structure

File: `FazDane_Weekly_Breadth_YYYY-MM-DD.html` (Friday's date). Order:

1. Top bar, FazDane logo on a white badge, H1 with the week's thesis, sub-line, pulsing dateline "<Date> | Weekly Close", ticker row (SPX, Nasdaq, Dow, RUT weekly %, VIX, Fear & Greed, regime badge with scorecard), bottom bar pills.
2. Internals-at-a-glance grid (5 cells).
3. Weekly Summary (2 paragraphs, highlighted numbers).
4. **Chart-by-Chart Breadth Insights** (the core of the report; do not show charts as a bare gallery):
   - Intro line naming the data sources and the tally of bearish / neutral / bullish cards, then the signal strip (`.sig-strip` / `.sig-tile.bear|neu|bull`, each tile linking to its card).
   - Five themed groups (16 cards as of Dec 18, 2026): **Breadth Momentum** (McClellan Oscillator, Summation, 21-session A-D, new highs vs lows), **Participation** (% above 50-day, % above 200-day, Bullish Percent, NYSE A-D line), **Price Structure** (S&P 500 and Nasdaq-100 FazDane P&F as `.wide` cards with the inline SVG chart), **Leadership** (composite by universe, equal weight vs cap weight), **Fear & Sentiment** (VIX term structure, VIX vs realized, Cboe put/call, Fear & Greed with its chart image). Cards without an image use `.ci-card.noimg`.
   - One `.ci-card` per chart: the cropped chart image on the left (P&F charts and the sector panel as `.wide` cards with the image on top), and on the right a numbered title with a Bullish/Neutral/Bearish pill, stat chips with the exact readings taken from the chart, a 2-4 sentence insight explaining what the chart says and why it matters, and a "Watch next" line naming the specific level or event that would change the read.
   - Note any data discrepancy inside the relevant card (e.g. ThinkorSwim vs StockCharts put/call).
   - Keep the card data in a small Python list (key, number, title, signal, wide, stats, insight, watch) and render it, so next week only the readings and text change. Stack cards to one column under 700px.
5. Breadth Scorecard table + total.
6. Inline SVG charts in brand colors (labels with dark text stroke): 6-week % above 50/200-day lines with /NQ under each date; one chart for the week's story (volatility term structure, implied vs realized, or index/sector bars).
7. 6-week internals trend table (drop the oldest week, add the new one).
8. Breadth Read bullets, Volatility table, Macro & Drivers table, Scenarios table, 6 summary cards, sources line, disclaimer, footer.

Render with Playwright at 900px and 390px: no overlapping labels, no horizontal scroll on mobile, every image loads.

Images: in the standalone file embed them as base64 JPEG; in the GitHub copy reference `img/YYYY-MM-DD/<name>.jpg`.

## 6. Logo

Source: `C:\Users\ffazd\OneDrive\Desktop\Antigravity Projects\Logo\FazDane Logo.png`. Use the white rounded `.logo-badge` already embedded (base64) in earlier reports in /mnt/user-data/outputs; in the GitHub copy use `../assets/fazdane-logo.svg`.

## 7. Publishing

1. Save to `/mnt/user-data/outputs/` and send with SendUserFile (display: render).
2. Project: Projects project_write `reports/FazDane_Weekly_Breadth_YYYY-MM-DD.html` (copy under the working directory first; pass local_path).
3. GitHub Pages, repo `ffazdane/Daily-Dashboards`, branch `main`:
   - `git fetch origin main` and reset to it first; other jobs push to this repo daily.
   - Put the report in `weekly-breadth/` (logo swapped to `../assets/fazdane-logo.svg`, `<a class="back" href="../index.html">← FazDane archive</a>` after `<div class="wrap">`) and the images in `weekly-breadth/img/YYYY-MM-DD/`.
   - In `index.html` insert a row right after `<h2 id="weekly-breadth-heading">Weekly Breadth</h2>` (newest first): `<div class="row"><div><span class="pill">BREADTH</span><div class="date">HEADLINE</div><small>Week ending Month D, YYYY</small></div><div><a class="link" href="weekly-breadth/FILE">HTML ↗</a></div></div>`. Check for an existing row by the weekly file path, not by date (the daily archive also contains each date).
   - Serve the repo locally and confirm every image loads, then commit with the session's attribution lines, rebase, push to main.
   - Wait for the "Daily market dashboard" workflow run for that commit. If `deploy-pages` fails with "Fetching artifact metadata failed" / "No artifacts named pages-…", that is a GitHub-side error: re-run once (`gh run rerun <id> --failed`); if that fails the same way, start a fresh run with `gh workflow run "Daily market dashboard" -R ffazdane/Daily-Dashboards --ref main` (this fixed it on Nov 29, 2026). If that also fails, tell Fazal the commit is in but the site has not redeployed, schedule a retry later, and note that the next push or the daily job will publish it. The cloud shell cannot reach ffazdane.github.io, so judge the deploy by the workflow conclusion.

## 8. Weekly breadth dashboard

After the report is published, build an interactive dashboard of the same week's data (first built Nov 29, 2026 for the Nov 27 week: https://claude.ai/artifact/Y1XQgTDV1t1kBFiijpGhne).

1. `list_types`, then `create_from_type` with the **Data** type, title `FazDane Weekly Breadth Dashboard — <Mon D, YYYY>`. Make a new dashboard each week so earlier weeks stay as they were. Follow the type's instructions (read its `design-defaults.md` and `one-writer.md` before writing the page).
2. Write these CSVs (from the report's Python lists, so nothing is retyped) and `upload_asset` them:
   - `charts.csv` — n, chart, group, signal, readings (stat chips joined with " · "), watch (the 14 insight cards).
   - `scorecard.csv` — signal, reading, score (the 10 scorecard lines).
   - `trend.csv` — week (ISO date), pct_above_50d, pct_above_200d, composite_pctile, vix, vix1d, vvix, skew, cpce_tos, cpci, nq, es, rty, djt (six weeks; approximate values as plain numbers, noted in the dataset description).
   - `term_structure.csv` — tenor, horizon, prior week, this week (VIX1D, VIX, VIX3M, /VX front).
   - `weekly_returns.csv` — index, close, prior-week %, this-week %.
   - `breadth_indicators.csv` — indicator, reading, pctile_5y (thetrading.tools all-US table).
   - `headline.csv` — metric, value, prior, unit (S&P and Nasdaq weekly %, VIX, VIX/VIX3M, Fear & Greed, composite percentile, scorecard).
   - `composites.csv` — universe, composite_pctile.
3. One `db_write`: `dash/meta` plus a `datasets/<id>` for each file (`kind: "file"`, `format: "csv"`, `updated`, `fixed: true`). A second `db_write` sets `files/index.html`.
4. Page layout (reuse last week's `files/index.html`, read with `db_get`, changing only dates, column names for the new weeks, and fixed text): a lead sentence drawn from the data (scorecard total, regime, S&P weekly %, composite, bull/bear counts); 6 KPI cards with "was X the week before"; the 14 chart tiles colored by signal with a group filter and a "Watch next" disclosure; scorecard table with total and regime; 5-year percentile bars; six-week % above 50/200-day lines; term-structure paired bars; prior vs this week index return bars; composite-by-universe bars; VIX/VIX1D lines; six-week internals table. Calcs: `tally` (count by signal), `score_total`, `regime`. Use only the type's color tokens and `dash.colors`; every chart has a tooltip and an aria-label.
5. Check: `db_whoami` for the user id, wait ~15 s, then read `data/users/<id>/check` and `runs`. Fix any fault with `db_str_replace` (pass `ifVersion`) and re-check until `passed`. Line-chart end labels are spread apart when within 14 px (VIX and VIX1D collided on Nov 27).
6. In the reply, say in a line what it shows, that the data is a fixed weekly snapshot readable by anyone who can open the dashboard, which numbers are approximate, and the type's hand-over lines (ask for any chart or control, download CSV from Sources, edit or replace files there).

## 9. Reply to Fazal

Short: the thesis, 4-5 bullets (breadth, chart-set signals and scorecard, volatility, macro), the bias with confirmation/failure levels, any missing charts, data discrepancies or unverified claims, publishing status (report and dashboard), and a Sources list of the web pages used.