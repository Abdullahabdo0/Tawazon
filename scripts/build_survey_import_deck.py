"""Build the evidence-led presentation for the survey-to-model integration."""
from pathlib import Path
import sqlite3
import sys
import matplotlib.pyplot as plt
import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN

ROOT = Path(__file__).resolve().parents[1]
SURVEY = Path(r"C:\Users\abduu\Downloads\Actual_Survey_Data_EN (2).xlsx")
NOTE_IMAGE = Path(r"C:\Users\abduu\Pictures\Screenshots\Screenshot 2026-12-02 003605.png")
ASSETS = ROOT / "docs" / "survey_deck_assets"
OUT = ROOT / "Tawazon_Survey_to_Model_Defense.pptx"

BG = RGBColor(11, 17, 32); CARD = RGBColor(24, 38, 62); BORDER = RGBColor(38, 56, 85)
WHITE = RGBColor(255, 255, 255); MUTED = RGBColor(148, 163, 184)
BLUE = RGBColor(56, 189, 248); GREEN = RGBColor(52, 211, 153); AMBER = RGBColor(251, 191, 36); RED = RGBColor(248, 113, 113)
W, H = 13.333, 7.5

FEATURES = [
    ("Average daily working hours", "avg_daily_hours", "7–8 hours → 7.5"),
    ("Weekly overtime hours", "overtime_hours_week", "1–5 hours → 3"),
    ("Number of concurrent tasks", "tasks_assigned", "6–10 tasks → 8"),
    ("Days absent (last month)", "absence_days_month", "1–2 days → 2"),
    ("Times late (last month)", "late_arrivals_month", "3–5 times → 4"),
    ("Annual leave days", "vacation_days_last_year", "1–5 days → 3"),
]

def rect(s, x, y, w, h, fill, line=None, rounded=False):
    shp = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line: shp.line.color.rgb = line
    else: shp.line.fill.background()
    return shp

def text(s, value, x, y, w, h, size=14, color=WHITE, bold=False, align=PP_ALIGN.LEFT):
    box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = value; r.font.name = "Segoe UI"; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color
    return box

def card(s, x, y, w, h, accent=BLUE):
    rect(s, x, y, w, h, CARD, BORDER); rect(s, x, y, w, .06, accent)

def pill(s, value, x, y, w, color=BLUE):
    rect(s, x, y, w, .32, RGBColor(28,45,71), rounded=True); text(s, value, x+.08, y+.05, w-.16, .2, 9, color, True, PP_ALIGN.CENTER)

def base(prs, tag, title, subtitle=""):
    s = prs.slides.add_slide(prs.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
    rect(s,0,0,W,.10,BLUE); rect(s,0,H-.07,W,.07,GREEN)
    pill(s, tag, .65,.36,2.4); text(s,title,.65,.78,12,.5,23,WHITE,True)
    if subtitle: text(s,subtitle,.65,1.37,12,.28,11,MUTED)
    return s

def add_notes(s, note):
    s.notes_slide.notes_text_frame.text = note

def line(s, x1,y1,x2,y2, color=BLUE):
    c=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1),Inches(y1),Inches(x2),Inches(y2)); c.line.color.rgb=color; c.line.width=Pt(2)

def evidence(s, label, x, y, w=2.3):
    pill(s, "EVIDENCE  •  " + label, x,y,w,GREEN)

def build_assets():
    ASSETS.mkdir(parents=True, exist_ok=True)
    survey = pd.read_excel(SURVEY, sheet_name="Survey Data")
    cols = ["Participant ID", "Average daily working hours", "Weekly overtime hours", "Number of concurrent tasks", "Days absent (last month)", "Annual leave days (last 12 months)"]
    preview = survey[cols].head(4).copy()
    preview.columns = ["ID", "Daily hours", "Overtime", "Tasks", "Absence", "Leave"]
    fig, ax = plt.subplots(figsize=(12,2.2)); ax.axis("off")
    tbl=ax.table(cellText=preview.values, colLabels=preview.columns, cellLoc="center", loc="center")
    tbl.auto_set_font_size(False); tbl.set_fontsize(8); tbl.scale(1,1.7)
    for (r,c), cell in tbl.get_celld().items():
        cell.set_edgecolor("#d7e3f4"); cell.set_facecolor("#e9f4ff" if r==0 else "#ffffff")
        if r==0: cell.set_text_props(weight="bold")
    fig.tight_layout(); fig.savefig(ASSETS/"survey_preview.png", dpi=180, transparent=True); plt.close(fig)

    db=sqlite3.connect(ROOT/"workpulse.db")
    rows=db.execute("select a.level,count(*) from assessments a join users u on u.id=a.user_id where u.username like 'survey_%' group by a.level").fetchall(); db.close()
    levels=dict(rows); labels=["Low","Medium","High"]; values=[levels.get(v,0) for v in labels]
    fig,ax=plt.subplots(figsize=(6,3.2)); fig.patch.set_facecolor("#18263e"); ax.set_facecolor("#18263e")
    bars=ax.bar(labels,values,color=["#34d399","#fbbf24","#f87171"],width=.55)
    ax.set_ylim(0,max(values)+7); ax.set_ylabel("Imported employees", color="white"); ax.tick_params(colors="white")
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.grid(axis="y",alpha=.15,color="white")
    for b,v in zip(bars,values): ax.text(b.get_x()+b.get_width()/2,v+.5,str(v),ha="center",color="white",fontsize=14,fontweight="bold")
    fig.tight_layout(); fig.savefig(ASSETS/"risk_distribution.png",dpi=180,facecolor=fig.get_facecolor()); plt.close(fig)
    return survey

def build():
    survey=build_assets(); prs=Presentation(); prs.slide_width=Inches(W); prs.slide_height=Inches(H)
    # 1 cover
    s=base(prs,"TAWAZON • PROJECT UPDATE","From real survey responses to actionable HR risk assessment","Evidence-led integration of 42 anonymised responses into the live workforce dashboard")
    text(s,"Survey → Numeric features → ML inference → HR action",.8,2.2,11.7,.6,28,BLUE,True,PP_ALIGN.CENTER)
    for i,(n,l,c) in enumerate([(42,"real anonymised survey responses",BLUE),(164,"existing employees",AMBER),(206,"employees after integration",GREEN)]):
        x=1.2+i*3.95; card(s,x,3.35,3.45,1.65,c); text(s,str(n),x+.2,3.63,3.05,.5,31,c,True,PP_ALIGN.CENTER); text(s,l,x+.2,4.25,3.05,.35,11,MUTED,False,PP_ALIGN.CENTER)
    text(s,"Tawazon • AI-powered workplace burnout risk platform",.8,6.5,11.7,.3,11,MUTED,False,PP_ALIGN.CENTER)
    add_notes(s,"افتتحوا بالنتيجة: لم نضف بيانات وهمية للمؤشرات، بل ربطنا 42 إجابة حقيقية مجهلة بنظام الموقع.")
    # 2 supervisor evidence
    s=base(prs,"WHY THIS WORK?","Supervisor direction: survey display, model interaction, and data analysis","The implementation directly answers the requested workflow.")
    if NOTE_IMAGE.exists(): s.shapes.add_picture(str(NOTE_IMAGE), Inches(.7), Inches(1.9), width=Inches(4.6), height=Inches(4.9))
    card(s,5.65,1.9,6.85,4.9,GREEN); evidence(s,"SUPERVISOR NOTE",5.9,2.15,2.6)
    text(s,"What the supervisor asked us to make clear",5.9,2.65,6.2,.35,17,WHITE,True)
    for i,t in enumerate(["How the employee survey is shown in the website","How its answers interact with the ML model","The HR / employee workflow after a result","Data analysis based on real collected responses"]):
        text(s,"•  "+t,6.05,3.28+i*.62,5.95,.34,14,MUTED)
    text(s,"Our answer: import the completed survey as real employee assessments, then show results in HR.",5.9,5.95,6.05,.45,13,GREEN,True)
    add_notes(s,"هذه صورة الملاحظة الأصلية. اشرحوا أن التنفيذ يركز على الاستبيان، علاقته بالموديل، والعرض للـHR.")
    # 3 source evidence
    s=base(prs,"STEP 1 • REAL DATA","The starting point: 42 completed and anonymised survey responses","Names were deliberately removed to protect participants; operational answers were retained.")
    s.shapes.add_picture(str(ASSETS/"survey_preview.png"),Inches(.75),Inches(2.0),width=Inches(11.8),height=Inches(2.25)); evidence(s,"EXCEL SURVEY SAMPLE",.85,4.45,2.9)
    for i,(head,body,c) in enumerate([("42 participants","P01–P42, one completed response per participant",BLUE),("19 columns","employment and wellbeing questions, including six operational metrics",AMBER),("Anonymous by design","no real name, age, gender, or contact data in the original survey",GREEN)]):
        x=.8+i*4.15; card(s,x,5.05,3.8,1.25,c); text(s,head,x+.15,5.3,3.5,.28,14,c,True); text(s,body,x+.15,5.67,3.45,.38,10,MUTED)
    add_notes(s,"هذا دليل مصدر البيانات: لقطة مصغرة من ملف Excel نفسه، وليست بيانات تم اختلاقها للموقع.")
    # 4 mapping
    s=base(prs,"STEP 2 • FEATURE MAPPING","Six survey questions match the six inputs expected by the trained model","Only workload-related fields are used as model inputs.")
    evidence(s,"FEATURE MAP",.8,1.85,2.0)
    for i,(question,feature,example) in enumerate(FEATURES):
        col=i%2; row=i//2; x=.75+col*6.25; y=2.3+row*1.35; card(s,x,y,5.85,1.05,BLUE if col==0 else GREEN)
        text(s,question,x+.18,y+.18,3.1,.25,11,WHITE,True); text(s,"→  "+feature,x+3.32,y+.18,2.35,.25,10,BLUE if col==0 else GREEN,True); text(s,example,x+.18,y+.57,5.35,.2,10,MUTED)
    text(s,"Gender and age are intentionally excluded from the model to avoid demographic bias.",.85,6.55,11.6,.28,12,AMBER,True,PP_ALIGN.CENTER)
    add_notes(s,"قولوا: لم نختر الأسئلة عشوائياً؛ اخترنا الستة المطابقة تماماً للـfeatures التي تدرب عليها النموذج.")
    # 5 transformation
    s=base(prs,"STEP 3 • PREPROCESSING","Text answers become numeric values before they enter the model","We use category midpoints so one categorical answer becomes one reproducible numerical value.")
    examples=[("7–8 hours","7.5","average daily hours"),("1–5 hours","3","weekly overtime"),("6–10 tasks","8","concurrent tasks"),("No leave taken","0","annual leave")]
    for i,(raw,num,label) in enumerate(examples):
        x=.65+i*3.15; card(s,x,2.25,2.75,2.55,AMBER)
        text(s,"SURVEY ANSWER",x+.15,2.53,2.4,.2,9,MUTED,True,PP_ALIGN.CENTER); text(s,raw,x+.15,2.94,2.4,.35,15,WHITE,True,PP_ALIGN.CENTER)
        line(s,x+1.37,3.45,x+1.37,3.8,AMBER); text(s,"↓",x+1.18,3.5,.38,.3,20,AMBER,True,PP_ALIGN.CENTER)
        text(s,num,x+.15,3.93,2.4,.4,25,AMBER,True,PP_ALIGN.CENTER); text(s,label,x+.15,4.35,2.4,.2,10,MUTED,False,PP_ALIGN.CENTER)
    evidence(s,"CONVERSION RULES IN IMPORT SCRIPT",.8,5.25,3.9)
    text(s,"Unavailable answers such as “Don’t remember” are handled consistently using the observed survey median—not arbitrary values.",1.05,5.78,11.2,.5,14,WHITE,False,PP_ALIGN.CENTER)
    add_notes(s,"هذه أهم نقطة تقنية: الموديل لا يفهم نصاً مثل 7–8 ساعات؛ لذلك حولناه إلى رقم بطريقة ثابتة وقابلة للتكرار.")
    # 6 workflow
    s=base(prs,"STEP 4 • END-TO-END WORKFLOW","One bulk import performs the same journey as an employee completing the survey","The 42 completed responses are treated as already-submitted employee surveys.")
    nodes=[("42 survey rows","Excel evidence",BLUE),("Synthetic profile","name • gender • age",AMBER),("6 numeric features","preprocessing",GREEN),("Random Forest","risk inference",BLUE),("Database + dashboard","HR action",GREEN)]
    for i,(a,b,c) in enumerate(nodes):
        x=.5+i*2.58; card(s,x,2.8,2.25,1.5,c); text(s,a,x+.1,3.1,2.05,.32,14,WHITE,True,PP_ALIGN.CENTER); text(s,b,x+.1,3.58,2.05,.23,10,MUTED,False,PP_ALIGN.CENTER)
        if i<4: line(s,x+2.28,3.55,x+2.56,3.55,BLUE)
    evidence(s,"IMPLEMENTED BULK IMPORT",.75,5.05,3.0)
    text(s,"Each row produces one employee account, one assessment, one score, one risk level, and an explanation.",.8,5.62,11.7,.38,15,WHITE,True,PP_ALIGN.CENTER)
    add_notes(s,"اربطوا هذا بالسيناريو الحقيقي: HR ينشئ الحساب، الموظف يجيب، الموديل يحلل. هنا Excel يمثل الاستبيانات التي تم إرسالها بالفعل.")
    # 7 demo user explanation
    s=base(prs,"STEP 5 • FAIR DEMO ACCOUNTS","Anonymous responses require synthetic display profiles—not synthetic survey data","Names, gender, and age support the website experience; they never affect risk prediction.")
    card(s,.85,2.0,5.45,3.95,AMBER); evidence(s,"DISPLAY-ONLY DATA",1.1,2.25,2.6)
    text(s,"Created for each respondent",1.1,2.8,4.8,.35,18,WHITE,True)
    for i,t in enumerate(["Generated name for the HR employee list","Generated gender and age for profile display","Demo username: survey_p01 … survey_p42","Demo password: Survey2026!"]): text(s,"•  "+t,1.22,3.4+i*.48,4.65,.3,13,MUTED)
    card(s,6.7,2.0,5.75,3.95,GREEN); evidence(s,"MODEL SAFETY",6.95,2.25,2.2)
    text(s,"Used by the model",6.95,2.8,4.8,.35,18,WHITE,True)
    for i,t in enumerate(["Six workload features only","No names","No gender","No age"]): text(s,"✓  "+t,7.1,3.4+i*.48,4.3,.3,14,GREEN if i==0 else MUTED, i==0)
    add_notes(s,"أكدوا أن بيانات الحساب تمثيلية لأن الاستبيان مجهّل، لكن بيانات العمل الستة حقيقية. وعدم استخدام gender/age قرار عدالة.")
    # 8 result / db evidence
    s=base(prs,"STEP 6 • LIVE RESULTS","The 42 survey respondents were added without replacing the original workforce","The HR directory grows from 164 to 206 employees.")
    s.shapes.add_picture(str(ASSETS/"risk_distribution.png"),Inches(.75),Inches(2.0),width=Inches(6.0),height=Inches(3.7)); evidence(s,"DATABASE QUERY RESULT",.95,5.85,2.9)
    card(s,7.15,2.0,5.35,3.7,GREEN); text(s,"Integration check",7.45,2.35,4.7,.35,18,WHITE,True)
    for i,(n,l,c) in enumerate([(164,"existing employees",AMBER),("+ 42","survey imports",BLUE),(206,"HR directory total",GREEN)]):
        text(s,str(n),7.55,2.98+i*.75,1.5,.36,24,c,True); text(s,l,9.15,3.08+i*.75,2.65,.25,13,MUTED)
    text(s,"Risk output for imported responses",7.45,5.27,4.3,.22,11,MUTED); text(s,"31 Low  •  11 Medium  •  0 High",7.45,5.55,4.5,.3,15,GREEN,True)
    add_notes(s,"هذا دليل النتيجة الفعلية من قاعدة البيانات: العدد 206 والتوزيع 31 منخفض و11 متوسط.")
    # 9 HR action
    s=base(prs,"STEP 7 • HR DECISION SUPPORT","The model informs an HR decision; it does not automatically force leave","Risk level, score, and reasons guide a human intervention.")
    actions=[("Low","Monitor & wellbeing tips",GREEN),("Medium","Review workload and schedule",AMBER),("High","Urgent HR follow-up",RED)]
    for i,(lvl,act,c) in enumerate(actions):
        x=.85+i*4.15; card(s,x,2.25,3.7,2.05,c); text(s,lvl,x+.15,2.65,3.4,.38,25,c,True,PP_ALIGN.CENTER); text(s,act,x+.25,3.35,3.2,.3,12,MUTED,False,PP_ALIGN.CENTER)
    line(s,2.7,4.8,10.6,4.8,BLUE); text(s,"Model result + SHAP reasons  →  HR reviews  →  Send supportive intervention  →  Employee acknowledges",.9,5.1,11.5,.4,15,WHITE,True,PP_ALIGN.CENTER)
    evidence(s,"HUMAN-IN-THE-LOOP",4.95,6.05,2.7)
    add_notes(s,"لا تقولوا أن النظام يعطي الموظف إجازة تلقائياً. النظام يوصي ويعطي الأولوية؛ HR يتخذ قرار التدخل.")
    # 10 model evidence
    s=base(prs,"MODEL EVIDENCE","Why these six features are meaningful to the prediction model","The imported values follow the same feature schema used in the model evaluation.")
    importance = ROOT / "models" / "feature_importance_balanced.png"
    matrix = ROOT / "models" / "confusion_matrix_comparison.png"
    if importance.exists():
        s.shapes.add_picture(str(importance), Inches(.75), Inches(1.95), width=Inches(5.75), height=Inches(3.95))
        evidence(s,"FEATURE IMPORTANCE",.95,6.05,2.6)
    if matrix.exists():
        s.shapes.add_picture(str(matrix), Inches(6.85), Inches(1.95), width=Inches(5.65), height=Inches(3.95))
        evidence(s,"MODEL EVALUATION",7.05,6.05,2.35)
    text(s,"Evidence connection: the survey is mapped to the exact inputs used by the trained Random Forest—not to unrelated questions.",.85,6.55,11.7,.28,12,WHITE,True,PP_ALIGN.CENTER)
    add_notes(s,"هذه الشريحة دليل الموديل: الصور موجودة من تقييم النموذج في المشروع. اربطوا أهم Features بالستة أسئلة التي استخرجناها من الاستبيان.")
    # 11 scientific scope
    s=base(prs,"SCIENTIFIC POSITION","What this proves—and what it does not claim","Clear scope makes the implementation credible in the defense.")
    card(s,.85,2.05,5.65,3.75,GREEN); text(s,"What we can claim",1.12,2.45,5,.35,19,GREEN,True)
    for i,t in enumerate(["Real anonymised survey answers are used in the live system","Each response is transformed and assessed by the existing model","The HR dashboard can prioritise follow-up based on stored results"]): text(s,"✓  "+t,1.15,3.12+i*.65,4.95,.45,13,WHITE)
    card(s,6.85,2.05,5.65,3.75,RED); text(s,"What we do not claim",7.12,2.45,5,.35,19,RED,True)
    for i,t in enumerate(["The model was not retrained on 42 responses","The survey has no verified Burnout / Not Burnout label","42 responses alone are not sufficient for a new validated training model"]): text(s,"•  "+t,7.15,3.12+i*.65,4.95,.45,13,WHITE)
    add_notes(s,"هذه شريحة دفاع علمي. قولوا: استخدمنا الاستبيان للتقييم inference وليس للتدريب training، لأن لا توجد labels مؤكدة.")
    # 12 close
    s=base(prs,"TAKEAWAY","A complete, evidence-based bridge from employee survey to HR intervention","Real answers are now visible, assessed, explainable, and actionable inside Tawazon.")
    text(s,"42 real responses",.95,2.35,3.2,.4,23,BLUE,True,PP_ALIGN.CENTER); text(s,"→",4.15,2.37,.7,.35,23,MUTED,True,PP_ALIGN.CENTER); text(s,"6 ML features",4.8,2.35,3.1,.4,23,AMBER,True,PP_ALIGN.CENTER); text(s,"→",7.9,2.37,.7,.35,23,MUTED,True,PP_ALIGN.CENTER); text(s,"206 HR employees",8.55,2.35,3.8,.4,23,GREEN,True,PP_ALIGN.CENTER)
    card(s,1.2,3.6,10.9,1.65,GREEN); text(s,"“We did not just collect a survey. We operationalised it inside the system.”",1.55,4.03,10.2,.42,20,WHITE,True,PP_ALIGN.CENTER); text(s,"Survey evidence • transparent preprocessing • model inference • HR decision support",1.55,4.58,10.2,.25,12,MUTED,False,PP_ALIGN.CENTER)
    text(s,"Thank you",.9,6.35,11.6,.35,18,BLUE,True,PP_ALIGN.CENTER)
    add_notes(s,"اختموا بهذه الفكرة: الاستبيان لم يبق ملف Excel؛ أصبح جزءاً حقيقياً من دورة القرار في الموقع.")
    prs.save(OUT); print(f"Created {OUT}")

if __name__ == "__main__":
    if not SURVEY.exists(): sys.exit(f"Survey missing: {SURVEY}")
    build()
