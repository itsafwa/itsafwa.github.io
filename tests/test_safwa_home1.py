#!/usr/bin/env python3
"""تعديل صفوة الأول: الرئيسة وحدها."""
import pathlib, re
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
T = (ROOT / "index.html").read_text()

def check(name, cond):
    print(("PASS" if cond else "FAIL"), name)
    assert cond, name

# لا أهداف مسارات ولا برامجها في الرئيسة
check("no track goals", "تحصيل ما يحتاجه الأديب" not in T and "قراءة كل المؤلفات الخاصة بالأدباء" not in T)
check("no track programs", "البرامج:</h6>" not in T and "برامج المسار:" not in T)
check("no general programs section", "البرامج العامة لمدارج الأدب" not in T)
# رسالة كل مسار وحساباته باقية
for msg in ["تقديم برامج منهجية تُكوِّن الملكة الأدبية",
            "تعميق الثقافة الأدبية بالاطلاع على الأعمال الكاملة",
            "مسار يهتم بالبناء السلوكي والتزكوي",
            "مسار يختص بصناعة ثقافة القارئ"]:
    check("track message: " + msg[:20], msg in T)
check("four track accounts", T.count("حسابات المسار:") == 4)
# البرامج في دليل البرامج ويحدث الآن
check("directory stays", 'id="directory"' in T and T.count('class="prog-card') >= 15)
check("happening now stays", "يحدث الآن في صفوة" in T and "بوابة الأدب" in T)
# الأزرار الثلاثة بروابطها وداخل حاوية الرئيسة
check("discover button", '<a href="#directory"' in T and "اكتشف البرامج" in T)
check("news button", '<a href="news.html"' in T and "جميع الأخبار" in T)
check("survey button", "شارك في الاستبانة" in T and "1FAIpQLSeQuctQPTvyI0zTJPSqvtW00u_oCWVvrraq2aZqoGgfhbczwQ" in T)
# مدرجة تحت مدارج القارئين: رسالة وأهداف ورابط موقعها فقط
check("madraga after qarieen", T.index("مدارج القارئين") < T.index("مَدْرَجَة"))
check("madraga message", "مبادرة تقنية من مبادرات صفوة، تصنع أدوات عربية لتدبير الأعمال والشؤون، وتعلّم إنشاءها واستعمالها." in T)
check("madraga goals three", all(g in T for g in [
    "صناعة أدوات عربية مبنية على هوية المستعمل ولغته.",
    "أتمتة الأعمال المتكررة في البرامج والمبادرات التعليمية والثقافية.",
    "تأهيل أصحاب البرامج ومن يعينهم لبناء أدواتهم وتخصيصها بأنفسهم."]))
check("madraga site link", 'href="https://madraga.pages.dev/"' in T)
check("no madraga products", "منتجاتها وخدماتها" not in T)
# آخر لقاء تحت يحدث الآن ويحدث من سجل اللقاءات
check("latest lecture card", 'id="latestLectureTitle"' in T and T.index("يحدث الآن في صفوة") < T.index('id="latestLectureTitle"') < T.index("اكتشف البرامج"))
check("latest lecture from registry", "fetch('lectures.html')" in T and "VideoObject" in T and "registrationUrl" in T)
# توازن الوسوم: لا إغلاق زائد ولا عنصر غير مغلق
VOID = {'meta','link','img','br','hr','input','source'}
class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.stack = []; self.bad = []
    def handle_starttag(self, tag, attrs):
        if tag not in VOID: self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in VOID: return
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                self.bad.append("implicit")
        else:
            self.bad.append("stray " + tag)
p = P(); p.feed(T)
check("balanced tags", not p.bad and not p.stack)

# روابط المبادرات إلى صفحاتها داخل الموقع، واسعًا وجوالًا، لا مراسي أقسام
for slug in ["madarij-adab", "madarij-qarieen", "madraga"]:
    check("initiative page link x2: " + slug, T.count(f'href="{slug}.html"') == 2)
    check("no initiative anchor: " + slug, f'href="#{slug}"' not in T)
check("meta mentions madraga", "مدارج الأدب ومدارج القارئين ومدرجة" in T)
# صفحات المبادرات الثلاث موجودة بعناوينها ورسائلها وروابط الشريط نفسها
for slug, name, msg in [
    ("madarij-adab", "مدارج الأدب", "إحياء روح الاعتزاز باللغة العربية"),
    ("madarij-qarieen", "مدارج القارئين", "بث ثقافة القراءة"),
    ("madraga", "مدرجة", "مبادرة تقنية من مبادرات صفوة")]:
    page = (ROOT / f"{slug}.html").read_text()
    check("page title: " + slug, f"<title>{name} | مبادرة صفوة</title>" in page)
    check("page message: " + slug, msg in page)
    check("page nav links: " + slug, all(page.count(f'href="{s}.html"') == 2 for s in ["madarij-adab", "madarij-qarieen", "madraga"]))
    pp = P(); pp.feed(page)
    check("page balanced: " + slug, not pp.bad and not pp.stack)
sm = (ROOT / "sitemap.xml").read_text()
check("sitemap initiative pages", all(f"https://itsafwa.github.io/{s}.html" in sm for s in ["madarij-adab", "madarij-qarieen", "madraga"]))

print("ALL PASS")
