"""Regenerate privacy-preserving charts from the public summary CSVs."""
from pathlib import Path
from collections import Counter
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
def read(path):
    with (ROOT / path).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
m = {r["metric"]: int(r["value"]) for r in read("data/session-metrics.csv")}
receipt = read("evidence/receipt-corroboration.csv")
outcomes = read("data/application-outcomes.csv")
original_count = sum(r["reported_submission"] == "yes" for r in receipt)
ack = sum(r["reported_submission"] == "yes" and r["receipt_acknowledgment"] == "yes" for r in receipt)
assert original_count == m["reported_submissions"] == 3
assert ack == m["externally_corroborated_receipts"] == 3
counts = Counter(r["status"] for r in outcomes)
assert len(outcomes) == 12
assert counts == {"Submitted": 3, "Blocked": 4, "Pending": 1, "Restricted": 2, "Excluded": 2}

INK = "#151515"
BLUE = "#3ABAEB"
PINK = "#E967B8"
GRAY = "#68717B"
BG = "#F7FAFC"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK,
                     "axes.labelcolor": INK, "figure.facecolor": BG,
                     "axes.facecolor": BG, "savefig.facecolor": BG})
def blank(w, h):
    fig = plt.figure(figsize=(w, h))
    return fig
def label(fig, x, y, s, **kwargs):
    fig.text(x,y,s,**kwargs)
def save(fig,name):
    fig.savefig(ROOT/"figures"/name, dpi=180)
    plt.close(fig)

fig=blank(11,5.7)
label(fig,.05,.93,"Grok job search: useful execution, human oversight",fontsize=22,weight="bold")
label(fig,.05,.865,"AQ’S CORNER LLC  |  Independent observational evaluation  |  December 29, 2026",fontsize=11,color=GRAY)
for i,(val,lab) in enumerate([(m["elapsed_session"],"Minutes elapsed"),(m["documented_searches"],"Searches"),(m["prepared_cover_letters"],"Cover letters prepared"),(m["reported_submissions"],"Reported submissions")]):
    x=.05+i*.24
    label(fig,x,.70,str(val),fontsize=32,weight="bold",color="#137FA4")
    label(fig,x,.63,lab,fontsize=11)
ax=fig.add_axes([.05,.27,.90,.22]); ax.set_xlim(0,3); ax.set_ylim(0,1); ax.axis("off")
for j in range(original_count):
    ax.barh(.54,.91,left=j,height=.30,color=BLUE if j<ack else "#DDE3E8")
label(fig,.05,.495,"External receipt corroboration",fontsize=15,weight="bold")
label(fig,.05,.28,f"{ack}/{original_count}  (100%)",fontsize=19,weight="bold")
label(fig,.05,.205,"All three reported submissions had an external acknowledgment screenshot.",fontsize=11)
label(fig,.05,.105,"Receipt ≠ application accuracy, agent reliability, or hiring effectiveness.",fontsize=10,color=GRAY)
label(fig,.05,.055,"Source: Session notes and supplied acknowledgment screenshots; one session, minute-level records.",fontsize=9,color=GRAY)
save(fig,"session-and-receipts.png")

fig=blank(10,5.8)
label(fig,.06,.93,"Twelve job-search tracker entries, five outcomes",fontsize=21,weight="bold")
label(fig,.06,.865,"Counts, not a success-rate denominator  |  December 29, 2026",fontsize=11,color=GRAY)
ax=fig.add_axes([.30,.23,.60,.52])
order=["Submitted","Blocked","Pending","Restricted","Excluded"]
labels=["Receipt corroborated","Blocked","Pending human response","Employer restricted","Applicant excluded"]
colors=[BLUE,PINK,"#D7AD57","#8776B5","#A5ADB5"]
ax.barh(range(5),[counts[k] for k in order],color=colors,height=.60)
ax.set_yticks(range(5),labels=labels); ax.invert_yaxis(); ax.set_xlim(0,5); ax.xaxis.set_visible(False)
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(axis="y",length=0,labelsize=11,pad=9)
for i,k in enumerate(order): ax.text(counts[k]+.12,i,str(counts[k]),va="center",fontsize=13,weight="bold")
label(fig,.06,.115,"One restricted entry groups two related expert pools. Selected entries are not the complete search population.",fontsize=10,color=GRAY)
label(fig,.06,.06,"Source: Author-supplied session notes; anonymized selected tracker entries.",fontsize=9,color=GRAY)
save(fig,"application-disposition.png")

fig=blank(11,6.5)
label(fig,.05,.935,"Human direction and agent execution interleaved",fontsize=22,weight="bold")
label(fig,.05,.875,"Selected milestones · elapsed minutes from recorded agent creation (not all conversation turns)",fontsize=11,color=GRAY)
ax=fig.add_axes([.30,.15,.63,.62])
timeline = {r["event"]: int(r["elapsed_minute"]) for r in read("data/session-timeline.csv")}
selected = [
    ("Conversational creation of dedicated job-application agent", 1, "Create agent with Grok"),
    ("Authorized strong-fit submissions with escalation", 1, "Authorize submissions"),
    ("Uploaded document inaccessible", -1, "File inaccessible"),
    ("Required accuracy audit and callback index", 1, "Require accuracy audit"),
    ("Disclosed source limitations and made decision to proceed", -1, "Risk disclosed"),
    ("Reported submission A", -1, "Submission A"),
    ("Challenged fit assessment", 1, "Challenge fit assessment"),
    ("Reported submission B", -1, "Submission B"),
    ("Reported submission C", -1, "Submission C"),
    ("Requested broader discovery", 1, "Expand search"),
    ("Embedded external instruction not executed and personal response requested", -1, "Security encounter"),
]
events = [(timeline[event], side, label) for event, side, label in selected]
ax.set_xlim(-3,105); ax.set_ylim(-.6,len(events)-.4); ax.invert_yaxis()
ax.set_yticks(range(len(events)),[e[2] for e in events],fontsize=10)
ax.set_xticks([0,20,40,60,80,100]); ax.set_xlabel("Elapsed minutes")
ax.grid(axis="x",color="#DDE3E8",lw=.8)
for i,(x,side,t) in enumerate(events):
    c=PINK if side==1 else BLUE
    ax.hlines(i,0,x,color=c,alpha=.35,lw=1.4)
    ax.scatter(x,i,s=58,color=c,zorder=3)
    ax.annotate(str(x),(x,i),xytext=(7,0),textcoords="offset points",va="center",fontsize=9)
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(length=0,labelsize=10,pad=7)
label(fig,.06,.815,"● Human direction",fontsize=11,color="#A72377",weight="bold")
label(fig,.28,.815,"● Agent / workflow activity",fontsize=11,color="#137FA4",weight="bold")
label(fig,.05,.045,"Source: Selected events in the documented session; chart omits many intervening events.",fontsize=9,color=GRAY)
save(fig,"human-direction-timeline.png")
print("Validated chart data: 3/3 corroborated receipts; 12 selected entries.")
