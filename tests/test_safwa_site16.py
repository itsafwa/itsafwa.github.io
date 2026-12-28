"""SAFWA-SITE-16: قرارات M على بنود نواقص موقع صفوة الستة عشر.
تشغيل: python3 -m pytest tests/test_safwa_site16.py  (أو python3 tests/test_safwa_site16.py)
"""
import pathlib, re, urllib.parse, xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
def read(f): return (ROOT / f).read_text(encoding="utf-8")
INDEX, FAQ, CONTACT, SHARE, STORY = (read(f) for f in
    ["index.html", "faq.html", "contact.html", "share.html", "story.html"])

def test_1_2_madraja_third_initiative():
    for t in ["مَدْرَجَة", "المِعوان", "مصروفاتي", "مِحور", "خدمات مدرجة", "دورات مدرجة",
              "https://madraga.pages.dev/products/almaawan/",
              "https://madraga.pages.dev/products/masrofati/",
              "https://madraga.pages.dev/products/mihwar/",
              "https://madraga.pages.dev/services/", "https://madraga.pages.dev/courses/",
              "https://t.me/Madraga", "في التجربة", "الدخول بدعوة",
              "لا دورة مفتوحة للتسجيل الآن"]:
        assert t in INDEX, t
    # الفئة المستهدفة فئتان بالصيغة النهائية وحدها
    assert "أصحاب البرامج والمبادرات والمؤسسات التعليمية والثقافية، لتدبير أعمالهم وأتمتة المتكرر منها" in INDEX
    assert "الأسر والأفراد، لتدبير شؤونهم اليومية بأدوات تناسب احتياجهم" in INDEX
    assert "أدوات عربية مخصصة تحفظ الخصوصية" not in INDEX
    # الأهداف ثلاثة فقط، بلا هدف استدامة
    for g in ["صناعة أدوات عربية تعين على تدبير الأعمال والشؤون اليومية بلا تعقيد تقني",
              "أتمتة الأعمال المتكررة في البرامج والمبادرات والمؤسسات التعليمية والثقافية",
              "تأهيل أصحاب البرامج ومن يعينهم لاستعمال الأدوات وإنشائها وتخصيصها بأنفسهم"]:
        assert g in INDEX, g
    assert "خدمة استدامة صفوة" not in INDEX
    # وصف مدرجة المختصر (بوتاتي 7363) في الرئيسة وحدها؛ جواب «ما مدرجة» يبقى أطول كما في الملف الأول (7367)
    assert "مبادرة تقنية من مبادرات صفوة، تصنع أدوات عربية لتدبير الأعمال والشؤون، وتعلّم إنشاءها واستعمالها" in INDEX
    assert FAQ.count("مدرجة مبادرة تقنية من مبادرات صفوة، تصنع أدوات عربية للبرامج والمبادرات التعليمية والأسر والأفراد، وتقدم خدمات أتمتة ودورات في استعمال الأدوات وإنشائها") == 2
    assert "تصنع أدوات عربية لتدبير الأعمال والشؤون" not in FAQ

def test_3_free_wording_no_sustainability_no_prices():
    assert "برامج صفوة الثقافية في مدارج الأدب ومدارج القارئين مجانية حتى الآن" in FAQ
    assert "استدامة" not in FAQ
    assert "جميع برامج صفوة مجانية" not in FAQ

def test_4_contact_madraja():
    assert "https://t.me/Madraga" in CONTACT and "https://madraga.pages.dev/" in CONTACT
    assert "@Madraga" in CONTACT

def test_5_counts_and_story():
    assert "18</span>" in INDEX and "برنامجًا ضمن ثلاث مبادرات وأربعة مسارات" in INDEX
    assert "تضم صفوة اليوم ثلاث مبادرات وأربعة مسارات و18 برنامجًا" in STORY
    assert "انطلاق برنامج الأعمال الكاملة للشيخ علي الطنطاوي في مسار جمهرة (ديسمبر)" in STORY
    # محطة مدرجة بشهرها المؤكد من M وحده (بوتاتي 8019): «(ديسمبر)» بلا يوم
    assert "مدرجة مبادرة تقنية من مبادرات صفوة، تصنع أدوات عربية للبرامج والأسر والأفراد (ديسمبر)." in STORY
    # الملف التعريفي يبقى ملف كانفا الحالي كما هو؛ رفض M المولّد صفحة واحدة (بوتاتي 8018)
    import hashlib
    pdf = (ROOT / "safwa-profile.pdf").read_bytes()
    assert len(pdf) == 5723010
    assert hashlib.sha256(pdf).hexdigest() == "f9ecd2fc3da36abeafd353a5cd8c91373b6d0879421be8a62b3fb9add447b35b"
    assert "سبعة عشر برنامجًا" not in STORY
    # وصف رئيسة البحث يشمل المبادرات الثلاث (بوتاتي 7353)
    assert ('<meta name="description" content="مبادرة صفوة — مدارج الأدب ومدارج القارئين ومدرجة: '
            'برامج في الأدب العربي وقراءة أصوله، وأدوات عربية للبرامج والأسر والأفراد">') in INDEX

def test_6_7_tantawi_faq_and_open():
    assert FAQ.count("الأعمال الكاملة للشيخ علي الطنطاوي") >= 2
    assert "التسجيل مفتوح حاليًا في بوابة الأدب — النسخة العاشرة، وفي الأعمال الكاملة للشيخ علي الطنطاوي" in FAQ

def test_8_share_texts_and_embedded_links():
    about = re.search(r'id="shareAbout"[^>]*>(.*?)</p>', SHARE, re.S).group(1)
    post = re.search(r'id="sharePost"[^>]*>(.*?)</p>', SHARE, re.S).group(1)
    # اختصار M الأخير (بوتاتي 7368): «مدرجة التقنية» بلا «وهي مبادرتها التقنية لصناعة الأدوات»
    assert about == ("مبادرة صفوة — مبادرة ثقافية تطوعية غير ربحية، تضم مدارج الأدب ومدارج القارئين "
                     "ومدرجة التقنية، بمشاركين من أكثر من خمسين دولة. "
                     "تعرّف عليها: https://itsafwa.github.io/")
    assert post == ("صفوة مبادرة ثقافية تطوعية غير ربحية، تضم مدارج الأدب ومدارج القارئين "
                    "ومدرجة التقنية. "
                    "تعرّف عليها وشارك: https://itsafwa.github.io/")
    for t in [about, post]:
        for temp in ["بوابة الأدب", "الطنطاوي", "التسجيل مفتوح", "البناء السلوكي", "مأدبة",
                     "وهي مبادرتها التقنية لصناعة الأدوات", "مبادرتي مدارج", "برامجهما في الأدب العربي"]:
            assert temp not in t, temp
    assert "وهي مبادرتها التقنية" not in SHARE
    for pat in [r'wa\.me/\?text=([^"]+)', r't\.me/share/url\?url=[^&"]+&text=([^"]+)',
                r'twitter\.com/intent/tweet\?text=([^"]+)']:
        m = re.search(pat, SHARE)
        assert m and urllib.parse.unquote(m.group(1)) == post, pat

def test_9_10_bawaba_open_maadaba_unchanged():
    assert "بوابة الأدب" in INDEX and "سجّل الآن — النسخة العاشرة" in INDEX
    assert "الحماسة الصغرى" in STORY  # كتاب مأدبة الحالي كما هو

def test_11_zubdat_ended_everywhere():
    card = re.search(r'2\. زبدة الأدب:.*?</div>', INDEX, re.S).group(0)
    assert "برنامج منتهٍ" in card and "التسجيل مغلق" not in card
    assert re.search(r'href="programs/zubdat-al-adab\.html" data-track="mirqah" data-status="ended"', INDEX)
    # صفحة البرنامج نفسها: منتهية في صدرها وفي جملة أرقامها، بلا تناقض
    page = read("programs/zubdat-al-adab.html")
    assert "برنامج منتهٍ" in page and "انتهت النسخة الثانية" in page
    assert "ما تزال مقامة" not in page
    numbers = re.search(r'البرنامج بالأرقام.*?</p>', page, re.S).group(0)
    assert "وقد انتهت النسخة الثانية" in numbers

def test_13_email_unified():
    for f in ROOT.glob("*.html"):
        assert "itsSafwa@gmail.com" not in f.read_text(encoding="utf-8"), f.name
    for s in [INDEX, FAQ, CONTACT]:
        assert "itssafwa@gmail.com" in s

def test_14_volunteer_out():
    # البند 14 مؤجل بقرار M (بوتاتي 7371 و7380): القسم وروابطه كلها خارج التنفيذ والمعاينة
    for f in ROOT.rglob("*.html"):
        s = f.read_text(encoding="utf-8")
        assert "#volunteer" not in s, f
        assert 'id="volunteer"' not in s, f
    for s in [INDEX, FAQ, CONTACT, SHARE]:
        assert "تطوّع معنا" not in s
    assert "كيف أتطوّع مع صفوة؟" not in FAQ
    assert "التطوع مع صفوة" not in CONTACT
    assert "استبانة تطوع صفوة" not in SHARE

def test_15_origins_last_news_and_lecture():
    # بطاقتان صغيرتان فقط بعد «يحدث الآن»: آخر خبر وآخر لقاء، بلا إبراز مكتبة (بوتاتي 7380)
    assert INDEX.index("يحدث الآن") < INDEX.index('id="origins"')
    sec = re.search(r'id="origins".*?</section>', INDEX, re.S).group(0)
    assert "آخر خبر" in sec and "آخر لقاء" in sec
    assert "مكتبة صفوة" not in sec and "library.html" not in sec
    assert sec.count("hover-card") == 2
    assert 'href="news.html"' in sec and "جميع الأخبار" in sec
    assert 'href="lectures.html"' in sec and "سجل اللقاءات" in sec
    assert "fromSource('news.html'," in sec and "fromSource('lectures.html'," in sec
    news = read("news.html"); lec = read("lectures.html")
    assert re.search(r"<main.*?<h2[^>]*>(.*?)</h2>", news, re.S).group(1).strip() in sec
    assert re.search(r'class="lec-row.*?<span class="font-bold text-navy">([^<|]+)', lec, re.S).group(1).strip() in sec
    # og:description بصيغة وصف رئيسة البحث نفسها
    desc = re.search(r'<meta name="description" content="([^"]+)"', INDEX).group(1)
    assert re.search(r'<meta property="og:description" content="([^"]+)"', INDEX).group(1) == desc

def test_16_sitemap_search_cache_links():
    tree = ET.parse(ROOT / "sitemap.xml")
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    for loc in tree.getroot().findall(".//sm:loc", ns):
        path = loc.text.replace("https://itsafwa.github.io/", "") or "index.html"
        assert (ROOT / path).exists(), path
    idx = read("search-index.js")
    assert "مدرجة" in idx
    assert "safwa-v13" in read("sw.js")
    # روابط داخلية في الصفحات المعدلة موجودة
    for name, s in [("index", INDEX), ("faq", FAQ), ("contact", CONTACT),
                    ("share", SHARE), ("story", STORY)]:
        for href in re.findall(r'href="([^"#]+?\.html)(?:#[^"]*)?"', s):
            if href.startswith("http"):
                continue
            assert (ROOT / href).exists(), (name, href)

if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn(); print("PASS", fn.__name__)
    print(f"{len(fns)}/{len(fns)} passed")
