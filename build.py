import re, json, html, random, hashlib
from hindi import H
from hindi_study import HI_BODIES, HI_TITLES
from balanced import BAL
from simple_study import SIMPLE_EN, SIMPLE_HI
from cards import CARDS_EN, CARDS_HI
from papers_data import PAPERS
try:
    from papers_hindi import PH
except ImportError:
    PH={}
# Merge Hindi + explanations into papers. CDP/SST Hindi is OCR-transcribed
# from the original booklet Hindi; Assamese/English Hindi is meaning help
# (booklet has no Hindi version for those sections). Sample repeats reuse
# the original question's Hindi/explanation by exact question text.
_by_q={}
for _p in [p for p in PAPERS if p['id'] in ('feb2026','dec2024','july2024')]:
    for _q in _p['questions']:
        _d=PH.get(f"{_p['id']}-{_q['n']}")
        if _d:
            _q.update({k:_d[k] for k in ('hq','hopts','expl','hexpl') if _d.get(k)})
            _by_q[_q['q']]={k:_q[k] for k in ('hq','hopts','expl','hexpl') if _q.get(k)}
for _p in [p for p in PAPERS if p['id']=='sample']:
    for _q in _p['questions']:
        _d=PH.get(f"sample-{_q['n']}") or _by_q.get(_q['q'])
        if _d:
            _q.update({k:_d[k] for k in ('hq','hopts','expl','hexpl') if _d.get(k)})
# 12 Dec 2026 Paper-II (Shift 1, booklet E7) — UNOFFICIAL memory/photo-based
# paper added 12 Dec 2026 for next-day revision. Official CBSE paper/key not
# released yet. CDP 30 + SST 60 + English L2 30 = 120 questions; Assamese L1
# Q91-120 not available from any verified source yet, so it is NOT included
# (the E6 PDF Amit supplied is the Hindi Language-I variant, not Assamese).
# English passages for Q136-143 and Q144-150 transcribed 12 Dec 2026 from
# that E6 booklet PDF (booklet pp.70-72). Sources:
# rajasthanexam.org E7 transcription (SST/English/CDP Q21-30), Basic Shiksha
# Khabar + booklet photos (CDP), Testbook unofficial key cross-check (SST/Eng).
_dec12_qs=[]
for _f in ('dec12_cdp1_30.json','dec12_sst31_60.json','dec12_sst61_90.json','dec12_eng121_150.json'):
    _dec12_qs+=json.load(open(_f))
_dec12_qs.sort(key=lambda q:q['n'])
for _q in _dec12_qs:
    if isinstance(_q['ans'],int): _q['ans']=[_q['ans']]
assert len(_dec12_qs)==120, len(_dec12_qs)
assert all(isinstance(q['ans'],list) and q['ans'] for q in _dec12_qs)
assert all(len(q['opts'])==4 and len(q['hopts'])==4 for q in _dec12_qs)
PAPERS.insert(0,{'id':'dec12-2026','label':'🆕 12 Dec 2026 Paper-II — Unofficial (120 Q)',
 'set':'E7 (DET-26-II)','date':'12 Dec 2026',
 'note':'⚠️ UNOFFICIAL memory/photo-based paper (12 Dec 2026, Shift 1, booklet E7) — official CBSE paper/key not released yet, answers may change. Included: CDP Q1–30 + Social Science Q31–90 + English L2 Q121–150 = 120 questions. Assamese L1 Q91–120 not available yet. English passages for Q136–150 are included from the booklet photos. CDP Q30 answer is disputed between sources.',
 'questions':_dec12_qs})
for _k in CARDS_EN: SIMPLE_EN[_k]+=CARDS_EN[_k]; SIMPLE_HI[_k]+=CARDS_HI[_k]
HI_BODIES.update(SIMPLE_HI)
HI_TITLES['pyq']='📜 पिछले वर्षों के मूल प्रश्नपत्र (CBSE)'

# Deterministic answer-position randomization (seed fixed for stability).
# Correct answers are spread exactly 25 each across A/B/C/D; English and
# Hindi options are permuted together so pairing is preserved. Distractor
# order is hash-based (input-order independent), so re-running on an
# already-shuffled source produces the identical layout.
SEED = 20261213
_targets = [0, 1, 2, 3] * 25
random.Random(SEED).shuffle(_targets)
TARGETS = {i + 1: t for i, t in enumerate(_targets)}

def permute(qid, opts, hopts, ans, target=None):
    """Return (opts, hopts, new_ans) with correct option at target."""
    if target is None: target=TARGETS[qid]
    correct = (opts[ans], hopts[ans])
    distractors = [(opts[i], hopts[i]) for i in range(4) if i != ans]
    distractors.sort(key=lambda p: hashlib.sha256(
        f"{SEED}:{qid}:{p[0]}".encode()).hexdigest())
    pairs = []
    di = iter(distractors)
    for pos in range(4):
        pairs.append(correct if pos == target else next(di))
    return [p[0] for p in pairs], [p[1] for p in pairs], target
md=open('/home/hatch/workspace/your_files/Prity-CTET-Fast-Track-13Dec2026.md').read()
# parse MCQs
qs=[]
sec='CDP'
for line in md.splitlines():
    if line.strip()=='### CDP': sec='CDP'
    elif line.strip()=='### Social Science Content': sec='SST Content'
    elif line.strip()=='### SST Pedagogy': sec='SST Pedagogy'
    elif line.strip().startswith('### Assamese'): sec='Assamese'
    elif line.strip().startswith('### English'): sec='English'
    m=re.match(r'\*\*(\d+)\.\s(.+)\*\*',line.strip())
    if m: qs.append({'id':int(m.group(1)),'cat':sec,'q':m.group(2),'opts':[]})
    m2=re.match(r'- ([A-D])\.\s(.+)',line.strip())
    if m2 and qs and len(qs[-1]['opts'])<4: qs[-1]['opts'].append(m2.group(2))
# answers
ans={}
for m in re.finditer(r'^(\d+)\.\s\*\*([A-D])\*\*\s—\s(.+)$',md,re.M):
    ans[int(m.group(1))]=(m.group(2),m.group(3))
assert len(qs)==100 and len(ans)==100, (len(qs),len(ans))
for q in qs:
    a,e=ans[q['id']]; q['ans']='ABCD'.index(a); q['expl']=e
    hq,ho,he=H[q['id']]; q['hq']=hq; q['hexpl']=he
    if q['id'] in BAL:
        _o,_a,_ho=BAL[q['id']]; q['opts']=list(_o); q['ans']=_a; ho=list(_ho)
    assert len(q['opts'])==4 and len(ho)==4, q
    q['opts'], q['hopts'], q['ans'] = permute(q['id'], q['opts'], list(ho), q['ans'])


def table(rows):
    return '<div class="tw"><table>'+''.join('<tr>'+''.join(f'<td>{html.escape(c)}</td>' for c in r)+'</tr>' for r in rows)+'</table></div>'

# extract revision tables from md
def md_table(title):
    part=md.split(title)[1].split('\n## ')[0]
    rows=[]
    for line in part.splitlines():
        if line.startswith('|') and '---' not in line:
            rows.append([c.strip() for c in line.strip('|').split('|')])
    return table(rows)

# Original previous year papers: official CBSE CTET site ctet.nic.in only.
# Session pages + final answer keys are on ctet.nic.in; paper zips are the
# download links published on those official pages.
PYQ_HTML="""<h2>Previous Year Papers + 🆕 12 Dec 2026 Paper, Interactive</h2>
<p><b>🆕 12 Dec 2026 Paper-II (Shift 1, booklet E7) — UNOFFICIAL memory/photo-based, 120 questions:</b> CDP Q1–30 + Social Science Q31–90 + English L2 Q121–150, with unofficial answers + explanations (English/Hindi). Official CBSE paper/key not released yet. <b>Assamese L1 Q91–120 is not available yet</b> and English passages for Q136–150 are included. It opens first below for tonight's revision.</p>
<p><b>Original questions extracted from the official CBSE booklets</b> (ctet.nic.in): CDP Q1–30 + Social Science Q31–90 + <b>Assamese Language-I Q91–120</b> + <b>English Language-II Q121–150</b> = 150 questions, option order exactly as printed. Tap an option for instant right/wrong from the <b>official final answer key</b>. Use the 150-minute timer like the real exam. <b>⭐ Sample Test</b> is a pattern paper: 75 repeated-pattern original questions + 75 new questions in the same style, with explanations. <b>हिंदी:</b> CDP/SST Hindi is the original booklet Hindi (OCR from PDF); Assamese/English Hindi is meaning help. Tap answer for explanation + remember note in English/Hindi. Use ☰ Questions: English+Hindi toggle.</p>
<div id='pyqList'></div>
<details><summary>⬇ Original PDF booklets &amp; answer keys (official ctet.nic.in)</summary>
<p><a class="dl" href="https://ctet.nic.in/question-paper-feb-2026/" target="_blank" rel="noopener">Feb 2026 papers page</a>
<a class="dl" href="https://ctet.nic.in/question-paper-dec-2024/" target="_blank" rel="noopener">Dec 2024 papers page</a>
<a class="dl" href="https://ctet.nic.in/question-paper-july-2024/" target="_blank" rel="noopener">July 2024 papers page</a>
<a class="dl" href="https://ctet.nic.in/previous-year-final-answer-key/" target="_blank" rel="noopener">Final answer keys</a>
<a class="dl" href="https://ctet.nic.in/archive/" target="_blank" rel="noopener">All previous year papers archive</a></p>
<p><small>Sets used: Feb 2026 Set W (7 Feb), Dec 2024 Set D (14 Dec), July 2024 Set I (7 July). Answer-key codes A–F mean CBSE accepted two options; Z means all options accepted.</small></p></details>"""

chapters=[
 ("plan","📅 2-Day Plan & Pattern", f"""
 <h2>Exam Pattern — 150 Q, 150 min, no negative marking</h2>
 {table([['Section','Q','Split'],['Child Development & Pedagogy','30','Development 15 + Inclusive 5 + Learning 10'],['Language I Assamese','30','Comprehension 15 + Pedagogy 15'],['Language II English','30','Comprehension 15 + Pedagogy 15'],['Social Science','60','Content 40 + Pedagogy 20'],['Total','150','Qualifying generally 60% = 90']])}
 <p><b>Hall time plan:</b> CDP 25 min → Assamese 25 → English 25 → SST 60 → last 15 min fill/guess. Never leave blank.</p>
 <h3>Fri 11 Dec (full study)</h3><ul><li>Morning 3h: History timeline + Constitution tables, say dates aloud</li><li>Midday 2h: Geography + maps</li><li>Afternoon 2h: CDP theories + inclusive/assessment</li><li>Evening 2h: Assamese + English tricks</li><li>Night 1h: MCQs 1–50 timed, note weak topics</li><li>Pack admit prints, photo ID, pens, transparent bottle. Sleep early.</li></ul>
 <h3>Sat 12 Dec (travel, light)</h3><ul><li>Train: only tables, no new topics</li><li>Evening: MCQs 51–100 + checklist</li><li>Sort luggage/checkout, clothes ready, sleep by 10 pm</li></ul>"""),
 ("constitution","🏛️ Constitution",SIMPLE_EN["constitution"]),
 ("history","📜 History Timeline",SIMPLE_EN["history"]),
 ("geography","🌍 Geography",SIMPLE_EN["geography"]),
 ("cdp","🧒 CDP Theories",SIMPLE_EN["cdp"]),
 ("pedagogy","🎓 Pedagogy & Languages","""<h2>Pedagogy Golden Rules</h2><p>Known→unknown, simple→complex, concrete→abstract, local→global, child-centred, activity/inquiry, multiple perspectives, primary sources, fieldwork, debate, map skills, open-ended questions, formative feedback, no rote/punishment/labelling, diversity as resource, mother tongue support, remedial for gaps.</p>
 <h3>Assamese quick tricks</h3><p>Comprehension answer from passage only; সন্ধি, সমাস, উপসৰ্গ-প্ৰত্যয়, কাৰক, বিপৰীত/সমাৰ্থক, নিৰ্দেশক খন/টো/জন; অৰুণোদই ১৮৪৬, জোনাকী ১৮৮৯, সাহিত্য সভা ১৯১৭, শংকৰদেৱ কীৰ্তন, বেজবৰুৱা পদুম কুঁৱৰী, হেমকোষ হেমচন্দ্ৰ বৰুৱা।</p>
 <h3>English quick tricks</h3><p>Subject-verb, tense backshift in indirect, passive was/were+past participle, an+vowel sound, skimming=gist, scanning=specific info, acquisition natural vs learning formal.</p>"""),
 ("practice","✍️ Practice 100 MCQs","<h2>Practice — tap an option</h2><div id='practiceList'></div>"),
 ("pyq","📜 Previous Year Papers — Original CBSE",PYQ_HTML),
 ("checklist","✅ Checklist & Hall Tips","""<h2>Last-Night Checklist (12 Dec)</h2><ul class='check'>
 <li>Admit card printed (2 copies), original photo ID</li><li>Blue/black pens (2), transparent 500 ml bottle</li>
 <li>No phone/bag/jewellery/electronics inside hall</li><li>Leave 6:40 am Sun, reporting 7:30, gate closes 9:30, Gurukul Grammar School Noonmati</li>
 <li>Luggage/checkout sorted</li><li>Light dinner, sleep early, alarm set</li></ul>
 <h3>Exam hall tips</h3><p>Attempt all — no negative marking. Easy first, mark hard and return. Comprehension: questions first, answer from passage. Pedagogy: choose child-centred, inclusive, activity, feedback; reject punishment/rote/labelling. Fill OMR carefully, check roll bubbling twice.</p>"""),
]
nav=''.join(f'<a href="#{i}" data-ch="{i}"><span class="i18n-en">{t}</span><span class="i18n-hi" hidden>{HI_TITLES.get(i,t)}</span></a>' for i,t,_ in chapters)
def _sec(i,t,body):
    head=(f'<label class="done"><input type="checkbox" class="readbox" data-ch="{i}"> '
          f'<span class="i18n-en">Mark chapter read</span><span class="i18n-hi" hidden>अध्याय पढ़ा हुआ चिह्नित करें</span></label>'
          f'<button class="listen listen-ch" onclick="speakChapter(\'{i}\',this)">🔊 Listen chapter</button>')
    if i in ('practice','pyq'):
        return f'<section id="{i}" class="chapter">{head}{body}</section>'
    hi=HI_BODIES[i]
    return (f'<section id="{i}" class="chapter">{head}'
            f'<div class="study-en">{body}</div><div class="study-hi" hidden>{hi}</div></section>')
secs=''.join(_sec(i,t,body) for i,t,body in chapters)

page=f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Prity CTET Fast-Track Book — Paper-II Social Science</title>
<style>
:root{{--bg:#f7f5ef;--card:#fff;--tx:#1d2433;--mut:#5b6474;--acc:#6d28d9;--ok:#15803d;--bad:#dc2626;--bd:#e3ded2}}
body.dark{{--bg:#12141c;--card:#1c1f2b;--tx:#eef0f6;--mut:#a7adbd;--bd:#333849}}
*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--tx);line-height:1.6;font-size:17px}}
header{{position:sticky;top:0;z-index:20;background:var(--card);border-bottom:1px solid var(--bd);padding:6px 10px 0}}
header h1{{font-size:16px;margin:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}header p{{margin:0;color:var(--mut);font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.bar{{display:flex;gap:8px;flex-wrap:wrap}}input[type=search]{{flex:1;min-width:150px;padding:9px;border:1px solid var(--bd);border-radius:10px;background:var(--bg);color:var(--tx)}}
button,select{{padding:9px 12px;border:1px solid var(--bd);border-radius:10px;background:var(--card);color:var(--tx);cursor:pointer}}
#tools{{display:none;padding:8px 0}}#tools.open{{display:block}}
#toolsbtn{{flex:none;min-height:36px;padding:6px 10px;font-size:15px}}
#progwrap{{height:4px;background:var(--bd);margin:6px -10px 0}}#prog{{height:4px;width:0;background:var(--acc);transition:.3s}}
.layout{{display:flex;max-width:1180px;margin:auto}}nav{{width:230px;flex:none;padding:16px;position:sticky;top:52px;height:calc(100vh - 52px);overflow:auto}}
nav a{{display:block;padding:9px 10px;color:var(--tx);text-decoration:none;border-radius:9px}}nav a:hover,nav a.on{{background:var(--card)}}
main{{flex:1;padding:16px;min-width:0}}.chapter{{background:var(--card);border:1px solid var(--bd);border-radius:16px;padding:18px;margin-bottom:18px}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:14px}}td{{border:1px solid var(--bd);padding:8px;vertical-align:top}}tr:first-child td{{font-weight:700}}
.done{{float:right;font-size:13px;color:var(--mut)}}
[hidden]{{display:none!important}}
.hrow{{display:flex;justify-content:space-between;align-items:center;gap:8px}}
.htitle{{min-width:0;flex:1}}
#studylang{{display:flex;flex:none;border:1px solid var(--bd);border-radius:99px;overflow:hidden}}
#studylang button{{border:0;border-radius:0;padding:6px 12px;font-weight:700;font-size:14px;min-height:36px}}
#studylang button.on{{background:var(--acc);color:#fff}}
.chips{{display:flex;gap:7px;flex-wrap:wrap;margin:10px 0}}.chip.on{{background:var(--acc);color:#fff}}
.q{{border:1px solid var(--bd);border-radius:14px;padding:14px;margin:12px 0}}.q h4{{margin:0 0 4px}}.cat{{color:var(--acc);font-size:12px;font-weight:700;text-transform:uppercase}}
.hindi{{color:var(--mut)}}.opt{{display:block;width:100%;text-align:left;margin:7px 0;padding:11px}}
.opt.correct{{border-color:var(--ok);background:#dcfce7;color:#14532d}}.opt.wrong{{border-color:var(--bad);background:#fee2e2;color:#7f1d1d}}
body.dark .opt.correct{{background:#14532d;color:#dcfce7}}body.dark .opt.wrong{{background:#7f1d1d;color:#fee2e2}}
.expl{{display:none;background:var(--bg);border-radius:10px;padding:10px;margin-top:9px}}.expl.show{{display:block}}
.score{{font-weight:700;font-size:17px}}
.timer{{font-size:26px;font-weight:800;font-variant-numeric:tabular-nums}}
.passage{{background:var(--bg);border:1px solid var(--bd);border-radius:12px;padding:12px;margin:10px 0}}
.passage summary{{cursor:pointer;font-weight:700}}
.card{{border:1px solid var(--bd);border-radius:12px;padding:10px 12px;margin:9px 0;background:var(--bg)}}.card summary{{cursor:pointer;font-weight:700;font-size:16px;padding:6px 0}}
.dl{{display:inline-block;margin:5px 6px 5px 0;padding:12px 14px;border:1px solid var(--acc);border-radius:12px;color:var(--acc);font-weight:700;text-decoration:none;background:var(--bg)}}
.listen{{min-height:44px;padding:10px 14px;font-size:15px;font-weight:600;margin:8px 0;border-radius:12px}}
.listen:active{{background:var(--acc);color:#fff}}
.speaking{{outline:3px solid var(--acc);outline-offset:2px}}
#ttsbar{{position:fixed;left:50%;transform:translate(-50%,calc(100% + 90px));bottom:16px;z-index:30;display:flex;gap:5px;align-items:center;max-width:calc(100vw - 16px);padding:4px 6px;background:var(--card);border:1px solid var(--bd);border-radius:99px;box-shadow:0 6px 24px rgba(0,0,0,.25);opacity:0;visibility:hidden;pointer-events:none;transition:transform .25s,opacity .2s,visibility 0s .25s}}
body.tts-on #ttsbar{{transform:translate(-50%,0);opacity:1;visibility:visible;pointer-events:auto;transition:transform .25s,opacity .2s}}
#ttsbar button{{min-height:36px;min-width:40px;padding:6px 10px;font-size:15px;font-weight:700;border-radius:99px}}
#ttsbar select{{min-height:36px;padding:4px;font-size:13px;border-radius:99px}}
#ttsstatus{{color:var(--mut);font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:24vw}}
@media(max-width:760px){{body{{font-size:17.5px}}header p{{display:none}}nav{{position:fixed;left:0;right:0;top:auto;bottom:0;width:auto;height:calc(48px + env(safe-area-inset-bottom));display:flex;align-items:flex-start;overflow-x:auto;overflow-y:hidden;background:var(--card);border-top:1px solid var(--bd);padding:4px 4px calc(4px + env(safe-area-inset-bottom));z-index:20;scrollbar-width:none}}nav a{{flex:none;white-space:nowrap;font-size:12.5px;line-height:1.25;padding:7px 8px}}#ttsbar{{bottom:calc(56px + env(safe-area-inset-bottom))}}main{{padding:8px 8px calc(72px + env(safe-area-inset-bottom))}}body.tts-on main{{padding-bottom:calc(124px + env(safe-area-inset-bottom))}}.chapter{{padding:14px 12px;margin-bottom:12px;border-radius:12px}}table{{font-size:15px}}.q{{padding:12px}}.opt{{padding:12px;font-size:16px}}}}
</style></head><body>
<header><div class="hrow"><div class="htitle"><h1>📚 Prity CTET Book</h1><p><span class="i18n-en">Paper-II Social Science • Exam Sun 13 Dec 2026 • 100 MCQs + 🆕 12 Dec 2026 Unofficial Paper (120 Q) + 3 Original CBSE Papers (150 each)</span><span class="i18n-hi" hidden>पेपर-II सामाजिक विज्ञान • परीक्षा रविवार 13 दिसंबर 2026</span></p></div>
<div id="studylang" role="group" aria-label="Study material language"><button id="sl-en" onclick="setStudyLang('en')">English</button><button id="sl-hi" onclick="setStudyLang('hi')">हिंदी</button></div>
<button id="toolsbtn" aria-label="Search and settings" onclick="document.getElementById('tools').classList.toggle('open')">☰</button></div>
<div id="tools"><div class="bar"><input type="search" id="search" placeholder="Search chapters & questions…">
<select id="lang" aria-label="Question language"><option value="both">Questions: English + Hindi</option><option value="en">Questions: English only</option><option value="hi">Questions: Hindi only</option></select>
<button id="theme">🌙 Dark</button></div><small id="progtxt"></small></div>
<div id="progwrap"><div id="prog"></div></div></header>
<div id="ttsbar"><button id="ttstoggle" aria-label="Play or pause" onclick="toggleTTS()">⏸</button><button aria-label="Stop" onclick="stopTTS()">⏹</button>
<select id="ttsspeed" aria-label="Speech speed"><option value="0.8">0.8×</option><option value="0.95" selected>0.95×</option><option value="1.15">1.15×</option></select>
<span id="ttsstatus">🔊 Speaking…</span></div>
<div class="layout"><nav>{nav}</nav><main>{secs}
<footer><p><small>Practice MCQs are original. The 12 Dec 2026 paper is unofficial/memory-photo-based (120 Q: CDP+SST+English L2; Assamese L1 not available yet) with unofficial answers. Other Previous Year Papers are the original CBSE questions (Feb 2026 Set W, Dec 2024 Set D, July 2024 Set I) extracted from official ctet.nic.in booklets, with official final answer keys.</small></p></footer></main></div>
<script>
const Q={json.dumps(qs,ensure_ascii=False)};
let filter='All',answered={{}},correct=0;
const PAPERS={json.dumps(PAPERS,ensure_ascii=False)};
let pyqPaper=(PAPERS[0]||{{}}).id,pyqSec='All',pyqAnswered={{}};
let pyqTimer={{left:150*60,running:false,int:null,paper:null}};
const cats=['All','CDP','SST Content','SST Pedagogy','Assamese','English'];
function lang(){{return document.getElementById('lang').value}}
let studyLang=localStorage.getItem('ctet-study-lang')||'hi';
function setStudyLang(l,init){{studyLang=(l=='hi')?'hi':'en';
 localStorage.setItem('ctet-study-lang',studyLang);
 document.documentElement.lang=studyLang=='hi'?'hi':'en';
 document.querySelectorAll('.study-en,.i18n-en').forEach(e=>e.hidden=studyLang!='en');
 document.querySelectorAll('.study-hi,.i18n-hi').forEach(e=>e.hidden=studyLang!='hi');
 document.getElementById('sl-en').classList.toggle('on',studyLang=='en');
 document.getElementById('sl-hi').classList.toggle('on',studyLang=='hi');
 document.querySelectorAll('.listen-ch').forEach(b=>b.textContent=studyLang=='hi'?'🔊 अध्याय सुनें':'🔊 Listen chapter');
 if(!init&&typeof stopTTS=='function')stopTTS()}}
function render(){{
 const p=document.getElementById('practiceList');if(!p)return;
 p.innerHTML=`<div class="chips">${{cats.map(c=>`<button class="chip ${{c==filter?'on':''}}" onclick="filter='${{c}}';render()">${{c}}</button>`).join('')}}</div>
 <p class="score">Score: ${{correct}} / ${{Object.keys(answered).length}} answered (of 100)</p>
 <button onclick="answered={{}};correct=0;render();progress()">↺ Retry all</button>`;
 Q.filter(q=>filter=='All'||q.cat==filter).forEach(q=>{{
  const d=document.createElement('div');d.className='q';d.dataset.search=(q.q+' '+q.hq+' '+q.cat).toLowerCase();
  const L=lang();
  d.innerHTML=`<div class="cat">${{q.cat}} • Q${{q.id}}</div>`+
   (L!='hi'?`<h4>${{q.id}}. ${{q.q}}</h4>`:'')+(L!='en'?`<h4 class="hindi">हिंदी: ${{q.hq}}</h4>`:'')+
   `<button class="listen" onclick="speakMCQ(${{q.id}},this)">🔊 Listen question</button>`+
   q.opts.map((o,i)=>{{let cls='';if(q.id in answered){{if(i==q.ans)cls='correct';else if(i==answered[q.id])cls='wrong'}}
     const hi=L!='en'?`<br><span class="hindi">${{q.hopts[i]}}</span>`:'';
     return `<button class="opt ${{cls}}" onclick="answer(${{q.id}},${{i}})">${{'ABCD'[i]}}. ${{L=='hi'?'':o}}${{hi}}</button>`}}).join('')+
   `<div class="expl ${{q.id in answered?'show':''}}"><b>${{q.id in answered?(answered[q.id]==q.ans?'✅ Correct!':'❌ Correct answer: '+'ABCD'[q.ans]):''}}</b><br>${{q.expl}}<br><span class="hindi">हिंदी: ${{q.hexpl}}</span><br><button class="listen" onclick="speakExpl(${{q.id}},this)">🔊 Listen explanation</button></div>`;
  p.appendChild(d);
 }});
}}
function answer(id,i){{if(id in answered)return;answered[id]=i;const q=Q.find(x=>x.id==id);if(i==q.ans)correct++;render();progress()}}
function esc(t){{return String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}}
function pyqCur(){{return PAPERS.find(p=>p.id==pyqPaper)||PAPERS[0]}}
function pyqScore(p){{const a=pyqAnswered[p.id]||{{}};let c=0;
 p.questions.forEach(q=>{{if(q.n in a&&q.ans.includes(a[q.n]))c++}});
 return {{correct:c,answered:Object.keys(a).length}}}}
function fmtT(sec){{const m=Math.floor(sec/60),ss=sec%60;return String(m).padStart(2,'0')+':'+String(ss).padStart(2,'0')}}
function renderPYQ(){{
 const el=document.getElementById('pyqList');if(!el||!PAPERS.length)return;
 const p=pyqCur();pyqPaper=p.id;
 const secs=['All','CDP','Social Science','Assamese L1','English L2'];
 const sc=pyqScore(p);const a=pyqAnswered[p.id]||{{}};
 let h=`<div class="chips">${{PAPERS.map(x=>`<button class="chip ${{x.id==pyqPaper?'on':''}}" onclick="pyqPaper='${{x.id}}';pyqSec='All';resetTimer();renderPYQ()">${{x.label}}</button>`).join('')}}</div>
 <p class="score">${{p.label}} — Set ${{p.set}} • Score: ${{sc.correct}} / ${{sc.answered}} answered (of ${{p.questions.length}})</p>${{p.note?`<p><b>${{esc(p.note)}}</b></p>`:''}}
 <p><span class="timer" id="pyqtimer">${{fmtT(pyqTimer.left)}}</span>
 <button onclick="toggleTimer()" id="timerbtn">${{pyqTimer.running?'⏸ Pause timer':'▶ Start 150-min timer'}}</button>
 <button onclick="resetTimer();renderPYQ()">↺ Reset timer</button>
 <button onclick="pyqAnswered[pyqPaper]={{}};renderPYQ();progress()">↺ Retry this paper</button></p>
 <div class="chips">${{secs.map(x=>`<button class="chip ${{x==pyqSec?'on':''}}" onclick="pyqSec='${{x}}';renderPYQ()">${{x}}</button>`).join('')}}</div>`;
 el.innerHTML=h;
 p.questions.filter(q=>pyqSec=='All'||q.sec==pyqSec).forEach(q=>{{
  const d=document.createElement('div');d.className='q';d.dataset.search=(q.q+' '+(q.hq||'')+' '+q.sec+' q'+q.n).toLowerCase();
  const done=q.n in a;const ok=done&&q.ans.includes(a[q.n]);const L=lang();const isAs=q.sec=='Assamese L1';
  const keyTxt=q.key=='Z'?'Official key: Z — all options accepted':(q.ans.length>1?'Official key accepts: '+q.ans.map(i=>'('+(i+1)+')').join(' and '):'Correct answer: ('+(q.ans[0]+1)+') '+(L=='hi'&&q.hopts?esc(q.hopts[q.ans[0]]):esc(q.opts[q.ans[0]])));
  const qHtml=(isAs||L!='hi'?`<h4>${{q.n}}. ${{esc(q.q)}}</h4>`:'')+(L!='en'&&q.hq?`<h4 class="hindi">हिंदी: ${{esc(q.hq)}}</h4>`:'');
  d.innerHTML=(q.passage?`<details class="passage" open><summary>📖 Passage (Q${{q.passageFrom}}–${{q.passageTo}})</summary><p>${{esc(q.passage)}}</p></details>`:'')+
   `<div class="cat">${{q.sec}} • Q${{q.n}}${{q.src?' • '+esc(q.src):''}}</div>`+qHtml+
   `<button class="listen" onclick="speakPYQ(${{q.n}},this)">🔊 Listen question</button>`+
   q.opts.map((o,i)=>{{let cls='';if(done){{if(q.ans.includes(i))cls='correct';else if(i==a[q.n])cls='wrong'}}
     const en=(isAs||L!='hi')?esc(o):'';const hi=(L!='en'&&q.hopts)?`<span class="hindi">${{esc(q.hopts[i])}}</span>`:'';
     return `<button class="opt ${{cls}}" onclick="answerPYQ(${{q.n}},${{i}})">(${{i+1}}) ${{en}}${{en&&hi?'<br>':''}}${{hi}}</button>`}}).join('')+
   `<div class="expl ${{done?'show':''}}"><b>${{done?(ok?'✅ Correct!':'❌ Wrong')+' — '+keyTxt:''}}</b>${{done&&q.expl?'<br>📌 '+esc(q.expl):''}}${{done&&q.hexpl?'<br><span class="hindi">हिंदी: '+esc(q.hexpl)+'</span>':''}}${{done?'<br><button class="listen" onclick="speakPYQExpl('+q.n+',this)">🔊 Listen explanation</button>':''}}</div>`;
  el.appendChild(d);
 }});
}}
function answerPYQ(n,i){{const p=pyqCur();pyqAnswered[p.id]=pyqAnswered[p.id]||{{}};
 if(n in pyqAnswered[p.id])return;pyqAnswered[p.id][n]=i;renderPYQ();progress()}}
function toggleTimer(){{if(pyqTimer.running){{clearInterval(pyqTimer.int);pyqTimer.running=false}}
 else{{pyqTimer.running=true;pyqTimer.int=setInterval(()=>{{if(pyqTimer.left>0)pyqTimer.left--;
   const t=document.getElementById('pyqtimer');if(t)t.textContent=fmtT(pyqTimer.left);
   if(pyqTimer.left<=0){{clearInterval(pyqTimer.int);pyqTimer.running=false;
     const b=document.getElementById('timerbtn');if(b)b.textContent='⏰ Time up!';}}}},1000)}}
 const b=document.getElementById('timerbtn');if(b)b.textContent=pyqTimer.running?'⏸ Pause timer':'▶ Start 150-min timer'}}
function resetTimer(){{clearInterval(pyqTimer.int);pyqTimer={{left:150*60,running:false,int:null,paper:pyqPaper}}}}
function speakPYQ(n,btn){{const p=pyqCur();const q=p.questions.find(x=>x.n==n);if(!q)return;
 const L=lang(),parts=[],isAs=q.sec=='Assamese L1';
 if(isAs||L!='hi')parts.push({{text:'Question '+q.n+'. '+q.q+' Options: '+q.opts.map((o,i)=>'('+(i+1)+') '+o).join('. '),lang:isAs?'as-IN':'en-IN'}});
 if(L!='en'&&q.hq)parts.push({{text:'प्रश्न '+q.n+'। '+q.hq+' विकल्प: '+(q.hopts||[]).map((o,i)=>'('+(i+1)+') '+o).join('। '),lang:'hi-IN'}});
 speakParts(parts,btn?btn.closest('.q'):null)}}
function speakPYQExpl(n,btn){{const p=pyqCur();const q=p.questions.find(x=>x.n==n);if(!q)return;
 const L=lang(),parts=[];
 if(L!='hi'&&q.expl)parts.push({{text:'Correct answer: ('+(q.ans[0]+1)+') '+q.opts[q.ans[0]]+'. '+q.expl,lang:'en-IN'}});
 if(L!='en'&&q.hexpl)parts.push({{text:'सही उत्तर: ('+(q.ans[0]+1)+') '+((q.hopts||q.opts)[q.ans[0]])+'। '+q.hexpl,lang:'hi-IN'}});
 speakParts(parts,btn?btn.closest('.q'):null)}}

function progress(){{const read=document.querySelectorAll('.readbox:checked').length;const total=9+100;const done=read+Object.keys(answered).length;
 document.getElementById('prog').style.width=(done/total*100)+'%';
 document.getElementById('progtxt').textContent=`Progress: ${{read}}/8 chapters read • ${{Object.keys(answered).length}}/100 MCQs • Score ${{correct}}`;
 localStorage.setItem('ctet-progress-v4',JSON.stringify({{answered,correct,pyqAnswered,read:[...document.querySelectorAll('.readbox:checked')].map(x=>x.dataset.ch)}}))}}
document.getElementById('lang').onchange=()=>{{stopTTS();render();renderPYQ()}};
document.getElementById('theme').onclick=e=>{{document.body.classList.toggle('dark');e.target.textContent=document.body.classList.contains('dark')?'☀️ Light':'🌙 Dark';localStorage.setItem('ctet-theme',document.body.classList.contains('dark')?'dark':'light')}};
if(localStorage.getItem('ctet-theme')=='dark'){{document.body.classList.add('dark');document.getElementById('theme').textContent='☀️ Light'}}
try{{const s=JSON.parse(localStorage.getItem('ctet-progress-v4')||localStorage.getItem('ctet-progress-v3')||'{{}}');answered=s.answered||{{}};correct=s.correct||0;pyqAnswered=s.pyqAnswered||{{}};(s.read||[]).forEach(c=>{{const b=document.querySelector(`.readbox[data-ch="${{c}}"]`);if(b)b.checked=true}})}}catch(e){{}}
document.querySelectorAll('.readbox').forEach(b=>b.onchange=progress);
document.getElementById('search').oninput=e=>{{const v=e.target.value.toLowerCase();
 document.querySelectorAll('.chapter').forEach(s=>{{if(s.id=='practice'||s.id=='pyq')return;const vis=s.querySelector(studyLang=='hi'?'.study-hi':'.study-en');s.style.display=(vis?vis.textContent:s.textContent).toLowerCase().includes(v)?'':'none'}});
 document.querySelectorAll('.q').forEach(d=>d.style.display=d.dataset.search.includes(v)?'':'none')}};
// ---- Text-to-speech (browser speechSynthesis, no API key) ----
let ttsQueue=[],ttsToken=0,ttsEl=null,ttsKeepAlive=null;
function ttsStatus(s){{const e=document.getElementById('ttsstatus');if(e)e.textContent=s}}
function showTTSBar(on){{document.body.classList.toggle('tts-on',!!on);
 const b=document.getElementById('ttstoggle');
 if(b)b.textContent=('speechSynthesis' in window&&speechSynthesis.paused)?'▶':'⏸'}}
const voiceCache={{}};
function voiceScore(v,code){{const n=(v.name||'').toLowerCase(),l=(v.lang||'').toLowerCase().replace('_','-');
 let sc=0;
 if(l==code.toLowerCase())sc+=100;else if(l.startsWith(code.slice(0,2)+'-'))sc+=40;else return -1;
 if(code=='en-IN'&&l=='en-in')sc+=30;
 if(/google/.test(n))sc+=25;
 if(/natural|neural|online|premium|enhanced/.test(n))sc+=20;
 if(/microsoft/.test(n))sc+=10;
 if(/india|indian|hindi/.test(n))sc+=15;
 if(v.localService)sc+=5;
 if(/espeak|compact|robot|festival|pico/.test(n))sc-=60;
 return sc}}
function pickVoice(code){{if(!('speechSynthesis' in window))return null;
 if(voiceCache[code])return voiceCache[code];
 const vs=(speechSynthesis.getVoices()||[]).map(v=>[voiceScore(v,code),v]).filter(x=>x[0]>=0)
   .sort((a,b)=>b[0]-a[0]);
 const best=vs.length?vs[0][1]:null;
 if(best)voiceCache[code]=best;
 return best}}
function chunkText(t,code){{const MAX=code=='hi-IN'?150:110,parts=[];let cur='';
 const clean=t.replace(/\\s+/g,' ').replace(/\\b(Dr|Mr|Mrs|Ms|Prof|Art|No|vs)\\./g,'$1');
 (clean.match(/[^.!?।;:]+[.!?।;:]?/g)||[clean]).forEach(s=>{{s=s.trim();if(!s)return;
  while(s.length>MAX){{let cut=Math.max(s.lastIndexOf(', ',MAX),s.lastIndexOf(' ',MAX));if(cut<40)cut=MAX;parts.push(s.slice(0,cut));s=s.slice(cut).trim()}}
  if((cur+' '+s).length>MAX){{if(cur)parts.push(cur);cur=s}}else cur=cur?cur+' '+s:s}});
 if(cur)parts.push(cur);return parts}}
function clearHighlight(){{document.querySelectorAll('.speaking').forEach(e=>e.classList.remove('speaking'));ttsEl=null}}
function speakParts(parts,el){{
 if(!('speechSynthesis' in window)){{ttsStatus('🔇 Text-to-speech not supported on this browser');return}}
 stopTTS(true);const token=++ttsToken;
 ttsQueue=[];let missingHi=false;
 parts.forEach(p=>chunkText(p.text,p.lang).forEach(c=>ttsQueue.push({{text:c,lang:p.lang}})));
 if(parts.some(p=>p.lang=='hi-IN')&&!pickVoice('hi-IN'))missingHi=true;
 clearHighlight();ttsEl=el;if(el)el.classList.add('speaking');
 ttsStatus(missingHi?'🔊 Speaking… (Hindi voice not found, default voice)':'🔊 Speaking…');
 showTTSBar(true);startKeepAlive();speakNext(token)}}
function startKeepAlive(){{stopKeepAlive();
 ttsKeepAlive=setInterval(()=>{{if('speechSynthesis' in window&&speechSynthesis.speaking&&!speechSynthesis.paused)speechSynthesis.resume()}},5000)}}
function stopKeepAlive(){{if(ttsKeepAlive){{clearInterval(ttsKeepAlive);ttsKeepAlive=null}}}}
function speakNext(token){{if(token!=ttsToken)return;
 if(!ttsQueue.length){{stopKeepAlive();clearHighlight();ttsStatus(studyLang=='hi'?'✅ सुनना पूरा हुआ':'✅ Finished listening');showTTSBar(false);return}}
 const item=ttsQueue.shift(),u=new SpeechSynthesisUtterance(item.text);
 u.lang=item.lang;u.pitch=1;u.volume=1;
 u.rate=parseFloat(document.getElementById('ttsspeed').value)||0.95;
 const v=pickVoice(item.lang);if(v)u.voice=v;
 let advanced=false;const next=()=>{{if(advanced)return;advanced=true;setTimeout(()=>speakNext(token),60)}};
 u.onend=next;u.onerror=next;
 speechSynthesis.speak(u)}}
function stopTTS(silent){{ttsToken++;ttsQueue=[];stopKeepAlive();
 if('speechSynthesis' in window)speechSynthesis.cancel();
 clearHighlight();showTTSBar(false);if(!silent)ttsStatus('⏹ Stopped')}}
function toggleTTS(){{if(!('speechSynthesis' in window)){{ttsStatus('🔇 Text-to-speech not supported on this browser');return}}
 if(speechSynthesis.speaking&&!speechSynthesis.paused){{speechSynthesis.pause();ttsStatus('⏸ Paused');showTTSBar(true)}}
 else if(speechSynthesis.paused){{speechSynthesis.resume();ttsStatus('🔊 Speaking…');showTTSBar(true)}}
 else showTTSBar(false)}}
function speakChapter(id,btn){{const sec=document.getElementById(id);if(!sec)return;
 if(id=='pyq'){{speakParts([studyLang=='hi'?{{text:'पिछले वर्षों के मूल CBSE प्रश्नपत्र। आधिकारिक वेबसाइट से प्रश्नपत्र और उत्तर कुंजी डाउनलोड करें।',lang:'hi-IN'}}:{{text:'Original CBSE previous year papers. Choose a paper, start the timer, tap an option for instant right or wrong.',lang:'en-IN'}}],sec);return}}
 if(id=='practice'){{speakParts([studyLang=='hi'
   ?{{text:'अभ्यास अध्याय। किसी भी प्रश्न पर प्रश्न सुनें बटन दबाएँ, फिर उत्तर चुनें और व्याख्या सुनें।',lang:'hi-IN'}}
   :{{text:'Practice chapter. Tap Listen question on any question, choose an answer, then listen to the explanation.',lang:'en-IN'}}],sec);return}}
 const src=sec.querySelector(studyLang=='hi'?'.study-hi':'.study-en')||sec;
 const clone=src.cloneNode(true);
 clone.querySelectorAll('button,.done,.chips,script').forEach(e=>e.remove());
 const text=(clone.innerText||clone.textContent||'').replace(/\\t/g,', ');
 speakParts([{{text:text,lang:studyLang=='hi'?'hi-IN':'en-IN'}}],sec)}}
function speakMCQ(id,btn){{const q=Q.find(x=>x.id==id);if(!q)return;const L=lang(),parts=[];
 if(L!='hi')parts.push({{text:'Question '+q.id+'. '+q.q+' Options: '+q.opts.map((o,i)=>'ABCD'[i]+'. '+o).join('. '),lang:'en-IN'}});
 if(L!='en')parts.push({{text:'प्रश्न '+q.id+'। '+q.hq+' विकल्प: '+q.hopts.map((o,i)=>'ABCD'[i]+'. '+o).join('। '),lang:'hi-IN'}});
 speakParts(parts,btn?btn.closest('.q'):null)}}
function speakExpl(id,btn){{const q=Q.find(x=>x.id==id);if(!q)return;const L=lang(),parts=[];
 if(L!='hi')parts.push({{text:'Correct answer: '+'ABCD'[q.ans]+'. '+q.opts[q.ans]+'. '+q.expl,lang:'en-IN'}});
 if(L!='en')parts.push({{text:'सही उत्तर: '+'ABCD'[q.ans]+'। '+q.hopts[q.ans]+'। '+q.hexpl,lang:'hi-IN'}});
 speakParts(parts,btn?btn.closest('.q'):null)}}
if('speechSynthesis' in window){{speechSynthesis.getVoices();
 if(speechSynthesis.onvoiceschanged!==undefined)speechSynthesis.onvoiceschanged=()=>{{Object.keys(voiceCache).forEach(k=>delete voiceCache[k]);speechSynthesis.getVoices()}}}}
else{{document.querySelectorAll('.listen,#ttstoggle').forEach(b=>b.disabled=true);
 ttsStatus('🔇 Text-to-speech not supported on this browser')}}
document.querySelectorAll('nav a').forEach(a=>a.addEventListener('click',()=>stopTTS()));
window.addEventListener('hashchange',()=>stopTTS());
setStudyLang(studyLang,true);
render();renderPYQ();progress();
</script></body></html>"""
open('index.html','w').write(page)
open('README.md','w').write("# Prity CTET Fast-Track Book\n\nInteractive CTET Paper-II Social Science book: Hindi/English revision, 100 balanced practice MCQs, Previous Year Papers tab: 🆕 12 Dec 2026 Paper-II Shift-1 booklet E7 UNOFFICIAL memory/photo-based paper (120 Q: CDP 30 + SST 60 + English L2 30; Assamese L1 Q91-120 not available yet; English Q136-150 passages included from booklet photos) with unofficial answers/explanations, plus original CBSE Paper-II questions extracted/OCR'd from official ctet.nic.in booklets (Feb 2026 Set W, Dec 2024 Set D, July 2024 Set I; CDP+SST+Assamese L1+English L2 = 150 each) with official final answer keys, 150-minute timer, text-to-speech.\n\nLive: https://amtic50.github.io/prity-ctet-book/\n")
