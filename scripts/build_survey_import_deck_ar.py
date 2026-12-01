"""Arabic companion deck for the survey-to-model integration defense."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs" / "survey_deck_assets"
NOTE = Path(r"C:\Users\abduu\Pictures\Screenshots\Screenshot 2026-12-02 003605.png")
OUT = ROOT / "Tawazon_Survey_to_Model_Defense_AR.pptx"
BG=RGBColor(11,17,32); CARD=RGBColor(24,38,62); BORDER=RGBColor(38,56,85); WHITE=RGBColor(255,255,255); MUTED=RGBColor(148,163,184); BLUE=RGBColor(56,189,248); GREEN=RGBColor(52,211,153); AMBER=RGBColor(251,191,36); RED=RGBColor(248,113,113)
W,H=13.333,7.5

def rect(s,x,y,w,h,fill,line=None,rounded=False):
    z=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h)); z.fill.solid(); z.fill.fore_color.rgb=fill
    if line: z.line.color.rgb=line
    else: z.line.fill.background()
    return z
def txt(s,v,x,y,w,h,sz=14,col=WHITE,bold=False,align=PP_ALIGN.RIGHT):
    z=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); p=z.text_frame.paragraphs[0]; p.alignment=align; p._p.get_or_add_pPr().set('rtl','1'); r=p.add_run(); r.text=v; r.font.name='Cairo'; r.font.size=Pt(sz); r.font.bold=bold; r.font.color.rgb=col; z.text_frame.word_wrap=True; return z
def card(s,x,y,w,h,c=BLUE): rect(s,x,y,w,h,CARD,BORDER); rect(s,x,y,w,.06,c)
def pill(s,v,x,y,w,c=BLUE): rect(s,x,y,w,.32,RGBColor(28,45,71),rounded=True); txt(s,v,x+.08,y+.05,w-.16,.2,9,c,True,PP_ALIGN.CENTER)
def base(prs,tag,title,sub=''):
    s=prs.slides.add_slide(prs.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb=BG; rect(s,0,0,W,.1,BLUE); rect(s,0,H-.07,W,.07,GREEN); pill(s,tag,10.25,.36,2.4); txt(s,title,.65,.78,12,.5,23,WHITE,True); 
    if sub: txt(s,sub,.65,1.37,12,.28,11,MUTED)
    return s
def ev(s,v,x,y,w=2.6): pill(s,'دليل  •  '+v,x,y,w,GREEN)
def note(s,v): s.notes_slide.notes_text_frame.text=v
def line(s,x1,y1,x2,y2,c=BLUE):
    z=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Inches(x1),Inches(y1),Inches(x2),Inches(y2)); z.line.color.rgb=c; z.line.width=Pt(2)

def build():
    prs=Presentation(); prs.slide_width=Inches(W); prs.slide_height=Inches(H)
    # 1
    s=base(prs,'توازن • عرض المشروع','من الاستبيان الحقيقي إلى قرار يدعم الموظف','دمج 42 استجابة مجهّلة في نظام توازن لتقييم خطر الاحتراق الوظيفي')
    txt(s,'الاستبيان ← تحويل البيانات ← نموذج الذكاء الاصطناعي ← قرار الموارد البشرية',.8,2.2,11.7,.6,26,BLUE,True,PP_ALIGN.CENTER)
    for i,(n,l,c) in enumerate([('42','استجابة حقيقية مجهّلة',BLUE),('164','موظفًا موجودًا مسبقًا',AMBER),('206','إجمالي الموظفين الآن',GREEN)]):
        x=1.2+i*3.95; card(s,x,3.35,3.45,1.65,c); txt(s,n,x+.2,3.63,3.05,.5,31,c,True,PP_ALIGN.CENTER); txt(s,l,x+.2,4.25,3.05,.35,11,MUTED,False,PP_ALIGN.CENTER)
    note(s,'الفكرة الأساسية: لم نترك الاستبيان كملف Excel، بل ربطناه بالتقييم داخل الموقع.')
    # 2
    s=base(prs,'لماذا نفذنا ذلك؟','هذا التنفيذ يحقق المطلوب من ملاحظة الدكتورة','طريقة عرض الاستبيان، تفاعله مع الموديل، وتحليل البيانات داخل الموقع')
    if NOTE.exists(): s.shapes.add_picture(str(NOTE),Inches(.7),Inches(1.9),width=Inches(4.6),height=Inches(4.9))
    card(s,5.65,1.9,6.85,4.9,GREEN); ev(s,'ملاحظة الدكتورة',9.35,2.15,2.6); txt(s,'ما الذي طلبته الدكتورة؟',5.9,2.65,6.2,.35,18,WHITE,True)
    for i,t in enumerate(['طريقة عرض الاستبيان للموظف','توضيح كيف تدخل الإجابات إلى الـModel','توضيح رحلة الموظف ومسؤول الـHR','إظهار تحليل بيانات حقيقي وليس بيانات شكلية']): txt(s,'•  '+t,6.05,3.28+i*.62,5.95,.34,14,MUTED)
    txt(s,'الحل: استيراد الاستبيان المكتمل كموظفين مُقيّمين داخل الموقع.',5.9,5.95,6.05,.45,13,GREEN,True)
    note(s,'الصورة دليل على توجيه الدكتورة. هذا العرض يشرح كيف تم تنفيذ المطلوب عمليًا.')
    # 3
    s=base(prs,'الخطوة 1 • مصدر البيانات','بدأنا بـ 42 استجابة حقيقية ومجهّلة الهوية','تمت إزالة الأسماء لحماية المشاركين، بينما احتفظنا بإجابات العمل الفعلية.')
    s.shapes.add_picture(str(ASSETS/'survey_preview.png'),Inches(.75),Inches(2),width=Inches(11.8),height=Inches(2.25)); ev(s,'عينة من ملف Excel الأصلي',8.85,4.45,3.1)
    for i,(h,b,c) in enumerate([('42 مشاركًا','P01 إلى P42: استجابة مكتملة لكل مشارك',BLUE),('19 عمودًا','أسئلة عن العمل والإرهاق وتجربة الموظف',AMBER),('مجهّل الهوية','لا توجد أسماء أو أعمار أو بيانات اتصال',GREEN)]):
        x=.8+i*4.15; card(s,x,5.05,3.8,1.25,c); txt(s,h,x+.15,5.3,3.5,.28,14,c,True); txt(s,b,x+.15,5.67,3.45,.38,10,MUTED)
    note(s,'هذه لقطة مصغرة من الاستبيان الحقيقي؛ وهي دليل أن مؤشرات العمل جاءت من إجابات فعلية.')
    # 4
    s=base(prs,'الخطوة 2 • ربط الأسئلة بالموديل','اخترنا ستة أسئلة تطابق تمامًا مدخلات النموذج المدرب','لا تدخل كل الأسئلة إلى النموذج؛ نستخدم فقط مؤشرات عبء العمل الستة.')
    features=[('متوسط ساعات العمل اليومية','avg_daily_hours','7–8 ساعات ← 7.5'),('ساعات العمل الإضافي أسبوعيًا','overtime_hours_week','1–5 ساعات ← 3'),('عدد المهام المتزامنة','tasks_assigned','6–10 مهام ← 8'),('أيام الغياب في الشهر','absence_days_month','1–2 يوم ← 2'),('مرات التأخير في الشهر','late_arrivals_month','3–5 مرات ← 4'),('أيام الإجازات السنوية','vacation_days_last_year','1–5 يوم ← 3')]
    ev(s,'خريطة الـFeatures',9.9,1.85,2.0)
    for i,(q,f,e) in enumerate(features):
        col=i%2; row=i//2; x=.75+col*6.25; y=2.3+row*1.35; card(s,x,y,5.85,1.05,BLUE if col==0 else GREEN); txt(s,q,x+.18,y+.18,3.1,.25,11,WHITE,True); txt(s,'←  '+f,x+3.32,y+.18,2.35,.25,10,BLUE if col==0 else GREEN,True,PP_ALIGN.LEFT); txt(s,e,x+.18,y+.57,5.35,.2,10,MUTED)
    txt(s,'الاسم والعمر والنوع لا تدخل إلى الـModel؛ لضمان عدم وجود تحيز ديموغرافي.',.85,6.55,11.6,.28,12,AMBER,True,PP_ALIGN.CENTER)
    note(s,'كل سؤال من الستة له Feature مناظر في الموديل. هذا هو سبب أن الدمج علمي وليس شكليًا.')
    # 5
    s=base(prs,'الخطوة 3 • تجهيز البيانات','حوّلنا إجابات النطاقات النصية إلى أرقام يفهمها الـModel','التحويل ثابت ويمكن تكراره، باستخدام قيمة وسطية لكل نطاق.')
    ex=[('7–8 ساعات','7.5','متوسط الساعات'),('1–5 ساعات','3','وقت إضافي أسبوعي'),('6–10 مهام','8','مهام متزامنة'),('لا توجد إجازة','0','إجازات سنوية')]
    for i,(a,n,l) in enumerate(ex):
        x=.65+i*3.15; card(s,x,2.25,2.75,2.55,AMBER); txt(s,'إجابة الاستبيان',x+.15,2.53,2.4,.2,9,MUTED,True,PP_ALIGN.CENTER); txt(s,a,x+.15,2.94,2.4,.35,15,WHITE,True,PP_ALIGN.CENTER); txt(s,'↓',x+1.18,3.5,.38,.3,20,AMBER,True,PP_ALIGN.CENTER); txt(s,n,x+.15,3.93,2.4,.4,25,AMBER,True,PP_ALIGN.CENTER); txt(s,l,x+.15,4.35,2.4,.2,10,MUTED,False,PP_ALIGN.CENTER)
    ev(s,'قواعد التحويل داخل سكربت الاستيراد',8.1,5.25,3.9); txt(s,'الإجابات مثل «لا أتذكر» تُعالج بطريقة ثابتة باستخدام الوسيط من إجابات الاستبيان، وليس برقم عشوائي.',1.05,5.78,11.2,.5,14,WHITE,False,PP_ALIGN.CENTER)
    note(s,'الموديل لا يتعامل مع نص مثل 7–8 ساعات؛ لذلك تحول الإجابة إلى رقم قبل التحليل.')
    # 6
    s=base(prs,'الخطوة 4 • رحلة البيانات كاملة','الاستيراد الدفعي ينفذ نفس رحلة الموظف، ولكن للـ42 استجابة دفعة واحدة','الاستجابات في Excel تُعامل كاستبيانات تم إرسالها بالفعل من الموظفين.')
    nodes=[('42 صفًا في Excel','دليل الاستبيان',BLUE),('ملف موظف تمثيلي','اسم • نوع • عمر',AMBER),('6 أرقام','تجهيز البيانات',GREEN),('Random Forest','تقييم الخطر',BLUE),('قاعدة البيانات والـHR','قرار وتدخل',GREEN)]
    for i,(a,b,c) in enumerate(nodes):
        x=.5+i*2.58; card(s,x,2.8,2.25,1.5,c); txt(s,a,x+.1,3.1,2.05,.32,14,WHITE,True,PP_ALIGN.CENTER); txt(s,b,x+.1,3.58,2.05,.23,10,MUTED,False,PP_ALIGN.CENTER)
        if i<4: line(s,x+2.28,3.55,x+2.56,3.55)
    ev(s,'تم تنفيذ الاستيراد الدفعي',8.0,5.05,3); txt(s,'كل صف ينتج حساب موظف وتقييمًا ودرجة خطر ومستوى وأسبابًا للنتيجة.',.8,5.62,11.7,.38,15,WHITE,True,PP_ALIGN.CENTER)
    note(s,'في السيناريو الحقيقي: HR ينشئ الموظف ثم الموظف يملأ. هنا لدينا الاستبيان مكتملًا بالفعل، لذلك استوردناه دفعة واحدة.')
    # 7
    s=base(prs,'الخطوة 5 • بيانات العرض فقط','لأن الاستبيان مجهّل، أنشأنا حسابات تجريبية للعرض داخل الموقع','المهم: بيانات العرض لا تغيّر قرار الـModel.')
    card(s,.85,2,5.45,3.95,AMBER); ev(s,'بيانات تمثيلية للعرض',1.1,2.25,2.6); txt(s,'ما أنشأناه لكل مشارك',1.1,2.8,4.8,.35,18,WHITE,True)
    for i,t in enumerate(['اسم ظاهر في قائمة الموظفين','نوع وعمر للعرض في الحساب','اسم مستخدم: survey_p01 إلى survey_p42','كلمة مرور تجريبية موحدة']): txt(s,'•  '+t,1.22,3.4+i*.48,4.65,.3,13,MUTED)
    card(s,6.7,2,5.75,3.95,GREEN); ev(s,'حماية قرار الموديل',9.85,2.25,2.2); txt(s,'ما يستخدمه الـModel فقط',6.95,2.8,4.8,.35,18,WHITE,True)
    for i,t in enumerate(['الـFeatures الستة الخاصة بعبء العمل','لا يستخدم الاسم','لا يستخدم النوع','لا يستخدم العمر']): txt(s,'✓  '+t,7.1,3.4+i*.48,4.3,.3,14,GREEN if i==0 else MUTED,i==0)
    note(s,'بيانات العمل أصلها حقيقي من الاستبيان، لكن الاسم والنوع والعمر تمثيلية لأن الاستبيان مجهّل.')
    # 8
    s=base(prs,'الخطوة 6 • النتيجة داخل الموقع','تمت إضافة الـ42 موظفًا دون استبدال الموظفين الموجودين','العدد في قائمة HR أصبح 206 موظفين.')
    s.shapes.add_picture(str(ASSETS/'risk_distribution.png'),Inches(.75),Inches(2),width=Inches(6),height=Inches(3.7)); ev(s,'نتيجة محفوظة في قاعدة البيانات',.95,5.85,3.1)
    card(s,7.15,2,5.35,3.7,GREEN); txt(s,'فحص الدمج',7.45,2.35,4.7,.35,18,WHITE,True)
    for i,(n,l,c) in enumerate([('164','موظفًا موجودًا',AMBER),('+ 42','استجابة مستوردة',BLUE),('206','إجمالي قائمة HR',GREEN)]): txt(s,n,7.55,2.98+i*.75,1.5,.36,24,c,True); txt(s,l,9.15,3.08+i*.75,2.65,.25,13,MUTED)
    txt(s,'نتائج الموظفين المستوردين',7.45,5.27,4.3,.22,11,MUTED); txt(s,'31 منخفض  •  11 متوسط  •  0 مرتفع',7.45,5.55,4.5,.3,15,GREEN,True)
    note(s,'هذا دليل نتيجة التنفيذ داخل قاعدة البيانات: الإجمالي 206 وتوزيع المخاطر للـ42 ظاهر بالرسم.')
    # 9
    s=base(prs,'الخطوة 7 • ما الذي يفعله HR؟','النموذج يساعد في القرار، ولا يفرض إجازة تلقائيًا على الموظف','الـHR يراجع النتيجة والأسباب ثم يختار التدخل المناسب.')
    for i,(l,a,c) in enumerate([('خطر منخفض','متابعة ونصائح توازن',GREEN),('خطر متوسط','مراجعة الحمل والجدول',AMBER),('خطر مرتفع','متابعة عاجلة من HR',RED)]):
        x=.85+i*4.15; card(s,x,2.25,3.7,2.05,c); txt(s,l,x+.15,2.65,3.4,.38,25,c,True,PP_ALIGN.CENTER); txt(s,a,x+.25,3.35,3.2,.3,12,MUTED,False,PP_ALIGN.CENTER)
    txt(s,'نتيجة الـModel وأسبابها  ←  يراجع HR  ←  يرسل تدخل دعم  ←  الموظف يؤكد الاستلام',.9,5.1,11.5,.4,15,WHITE,True,PP_ALIGN.CENTER); ev(s,'الإنسان داخل دائرة القرار',5.2,6.05,2.9)
    note(s,'النظام يقدم توصية؛ القرار النهائي ليس آليًا بل يعود لمسؤول الموارد البشرية.')
    # 10
    s=base(prs,'دليل الـModel','هذه الرسوم من تقييم نموذج المشروع نفسه','الاستبيان تم ربطه بالـFeatures نفسها التي يعتمد عليها النموذج.')
    s.shapes.add_picture(str(ROOT/'models'/'feature_importance_balanced.png'),Inches(.75),Inches(1.95),width=Inches(5.75),height=Inches(3.95)); ev(s,'أهمية الـFeatures',.95,6.05,2.6)
    s.shapes.add_picture(str(ROOT/'models'/'confusion_matrix_comparison.png'),Inches(6.85),Inches(1.95),width=Inches(5.65),height=Inches(3.95)); ev(s,'تقييم النموذج',7.05,6.05,2.35)
    txt(s,'الدليل: لا ندخل أسئلة بعيدة عن النموذج؛ بل نحول الاستبيان إلى نفس المدخلات التي تدرب وتُقيّم عليها النموذج.',.85,6.55,11.7,.28,12,WHITE,True,PP_ALIGN.CENTER)
    note(s,'اربطوا الرسم بأهمية الخصائص: الاستبيان تم تحويله إلى features للموديل وليس تحليلاً منفصلاً.')
    # 11
    s=base(prs,'الدقة العلمية','ماذا نستطيع أن نقول؟ وماذا لا ندّعي؟','تحديد النطاق بوضوح يجعل المشروع أقوى في المناقشة.')
    card(s,.85,2.05,5.65,3.75,GREEN); txt(s,'ما نستطيع قوله',1.12,2.45,5,.35,19,GREEN,True)
    for i,t in enumerate(['إجابات حقيقية مجهّلة تدخل النظام','كل استجابة تحولت وأُقيّمت بالنموذج الحالي','لوحة HR ترتب أولوية المتابعة حسب النتيجة']): txt(s,'✓  '+t,1.15,3.12+i*.65,4.95,.45,13,WHITE)
    card(s,6.85,2.05,5.65,3.75,RED); txt(s,'ما لا ندّعيه',7.12,2.45,5,.35,19,RED,True)
    for i,t in enumerate(['لم نعيد تدريب النموذج على 42 استجابة','لا توجد Label مؤكدة: Burnout / Not Burnout','42 استجابة لا تكفي لنموذج تدريب جديد مُثبت علميًا']): txt(s,'•  '+t,7.15,3.12+i*.65,4.95,.45,13,WHITE)
    note(s,'هذه النقطة مهمة: استخدمنا البيانات للتقييم inference وليس للتدريب training.')
    # 12
    s=base(prs,'الخلاصة','حوّلنا الاستبيان من ملف منفصل إلى جزء حقيقي من دورة القرار','بيانات حقيقية → تقييم واضح → تدخل إنساني مدعوم بالذكاء الاصطناعي')
    txt(s,'42 استجابة حقيقية',.95,2.35,3.2,.4,23,BLUE,True,PP_ALIGN.CENTER); txt(s,'←',4.15,2.37,.7,.35,23,MUTED,True,PP_ALIGN.CENTER); txt(s,'6 مدخلات للموديل',4.8,2.35,3.1,.4,23,AMBER,True,PP_ALIGN.CENTER); txt(s,'←',7.9,2.37,.7,.35,23,MUTED,True,PP_ALIGN.CENTER); txt(s,'206 موظفين لدى HR',8.55,2.35,3.8,.4,23,GREEN,True,PP_ALIGN.CENTER)
    card(s,1.2,3.6,10.9,1.65,GREEN); txt(s,'«لم نجمع الاستبيان فقط؛ بل جعلناه جزءًا فعليًا من النظام.»',1.55,4.03,10.2,.42,20,WHITE,True,PP_ALIGN.CENTER); txt(s,'دليل الاستبيان • تجهيز شفاف للبيانات • تقييم بالـModel • دعم قرار HR',1.55,4.58,10.2,.25,12,MUTED,False,PP_ALIGN.CENTER)
    prs.save(OUT); print(f'Created {OUT}')

if __name__=='__main__': build()
