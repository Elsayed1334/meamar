# -*- coding: utf-8 -*-
"""مولّد صفحة معمار — brand + باقات + أعمالي + نموذج واتساب."""
import works

WA = "966509384995"
WA_DISPLAY = "+966 50 938 4995"
SITE = "https://elsayed1334.github.io/meamar/"
works_html, n = works.section()


def iso_cluster():
    """مدينة معمارية أيزومترية 3D كـ SVG (بدون مكتبات)."""
    def cube(cx, cy, a, h, cls):
        top = f"{cx},{cy-h} {cx+a},{cy-h+a*0.5} {cx},{cy-h+a} {cx-a},{cy-h+a*0.5}"
        left = f"{cx-a},{cy-h+a*0.5} {cx},{cy-h+a} {cx},{cy+a} {cx-a},{cy+a*0.5}"
        right = f"{cx},{cy-h+a} {cx+a},{cy-h+a*0.5} {cx+a},{cy+a*0.5} {cx},{cy+a}"
        return (f'<polygon points="{top}" fill="url(#t{cls})" stroke="rgba(255,255,255,.14)" stroke-width="1"/>'
                f'<polygon points="{left}" fill="url(#l{cls})" stroke="rgba(255,255,255,.10)" stroke-width="1"/>'
                f'<polygon points="{right}" fill="url(#r{cls})" stroke="rgba(255,255,255,.10)" stroke-width="1"/>')

    towers = [
        (196, 402, 42, 150, "Q"),
        (284, 418, 50, 232, "Q"),
        (368, 400, 40, 112, "Q"),
        (238, 432, 33, 68, "Q"),
        (330, 442, 31, 52, "Q"),
        (432, 420, 29, 78, "L"),
        (154, 424, 28, 62, "Q"),
    ]
    body = "".join(cube(*t) for t in towers)
    defs = """<defs>
  <linearGradient id="tQ" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5CF6DC"/><stop offset="1" stop-color="#23C6AE"/></linearGradient>
  <linearGradient id="lQ" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14A891"/><stop offset="1" stop-color="#0C6E62"/></linearGradient>
  <linearGradient id="rQ" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B7A6C"/><stop offset="1" stop-color="#073F38"/></linearGradient>
  <linearGradient id="tL" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E4FF9B"/><stop offset="1" stop-color="#B7E545"/></linearGradient>
  <linearGradient id="lL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9CC93A"/><stop offset="1" stop-color="#6E9226"/></linearGradient>
  <linearGradient id="rL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7BA52B"/><stop offset="1" stop-color="#4E6B18"/></linearGradient>
  <radialGradient id="floorG" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="rgba(46,230,200,.22)"/><stop offset="1" stop-color="rgba(46,230,200,0)"/></radialGradient>
</defs>"""
    floor = ('<ellipse class="iso-floor" cx="284" cy="430" rx="230" ry="70" fill="url(#floorG)"/>'
             '<ellipse cx="284" cy="430" rx="196" ry="56" fill="none" stroke="rgba(46,230,200,.22)" stroke-width="1.2"/>'
             '<ellipse cx="284" cy="430" rx="140" ry="40" fill="none" stroke="rgba(200,245,96,.14)" stroke-width="1"/>')
    ring = ('<g class="iso-ring"><circle cx="284" cy="300" r="168" fill="none" '
            'stroke="rgba(46,230,200,.20)" stroke-width="1.4" stroke-dasharray="6 14"/>'
            '<circle cx="284" cy="300" r="196" fill="none" stroke="rgba(200,245,96,.13)" '
            'stroke-width="1" stroke-dasharray="2 22"/></g>')
    return (f'<svg viewBox="0 0 560 480" role="img" aria-label="مجسمات معمارية ثلاثية الأبعاد">'
            f'{defs}{floor}{ring}<g class="iso-towers">{body}</g></svg>')

ISO = iso_cluster()
HTML = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>معمار MEAMAR — مواقع وتطبيقات للمحلات والمشاريع</title>
<meta name="description" content="معمار MEAMAR: تصميم وتنفيذ مواقع وتطبيقات أندرويد للمحلات والمشاريع — موقع تعريفي، تطبيق أندرويد، متجر أو نظام حجز. تواصل واتساب.">
<meta property="og:title" content="معمار MEAMAR — مواقع وتطبيقات للمحلات والمشاريع">
<meta property="og:description" content="موقع تعريفي، تطبيق أندرويد، أو متجر/حجز — بأسعار تُحدد بعد معرفة التفاصيل.">
<meta property="og:image" content="{SITE}og-1200.png?v=3">
<meta property="og:type" content="website">
<link rel="icon" href="favicon-32.png?v=3" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png?v=3">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;700;800&family=Noto+Kufi+Arabic:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=2">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-1QWMDDZC1F"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-1QWMDDZC1F');</script>
</head>
<body>

<header class="brand">
  <div class="brand-in">
    <img class="logo" src="logo-512.png?v=3" alt="معمار MEAMAR">
    <div>
      <h1>معمار</h1>
      <div class="lat">MEAMAR</div>
    </div>
    <div class="spacer"></div>
    <a class="btn sm ghost" href="#contact">تواصل واتساب</a>
  </div>
  <div class="wrap">
    <div class="hero">
      <div class="hero-txt">
        <div class="eyebrow"><i></i> تصميم وتنفيذ عربي بالكامل</div>
        <h2>موقع أو تطبيق <span class="g">يليق بمشروعك</span></h2>
        <p>مواقع وتطبيقات أندرويد للمحلات والمشاريع: تصميم عربي، سريع، وبيشتغل على الموبايل من أول ثانية.</p>
        <div class="cta">
          <a class="btn solid" href="#contact">اطلب مشروعك</a>
          <a class="btn ghost" href="#works">شوف أعمالي</a>
        </div>
        <div class="tags" style="margin-top:14px">
          <span class="tag">تصميم عربي RTL</span>
          <span class="tag">تطبيق أندرويد</span>
          <span class="tag">متجر وحجز</span>
        </div>
      </div>
      <div class="stage">
        <div class="halo"></div>
        {ISO}
      </div>
    </div>
  </div>
</header>

<div class="wrap">

  <div class="card">
    <div class="card-title">إيه اللي بنعمله</div>
    <p class="lead">بنبني للمحل أو المشروع حاجة بسيطة وسريعة يقدر العميل يستخدمها من الموبايل: موقع يعرّف بالمحل، تطبيق يفضل على جهاز العميل، أو نظام بيع/حجز بيدير الطلبات.</p>
    <ul class="list-plain">
      <li>واجهة عربية من اليمين للشمال، وتشتغل على الموبايل والكمبيوتر.</li>
      <li>ربط بواتساب المحل للطلبات والاستفسارات.</li>
      <li>تسليم الملفات والكود، والحق في التعديل بعد التسليم.</li>
    </ul>
  </div>

  <div class="card">
    <div class="card-title">الباقات</div>

    <div class="pkg">
      <div class="num">١</div>
      <div class="pkg-body">
        <h3>موقع بسيط</h3>
        <div class="sub">مناسب للمحل اللي محتاج صفحة تعريفية</div>
        <p>صفحة أو أكتر: مين المحل، الخدمات، صور، العنوان والموقع على الخريطة، وأرقام التواصل — مع زر واتساب مباشر.</p>
        <div class="tags"><span class="tag">صفحة تعريفية</span><span class="tag">موبايل</span><span class="tag">زر واتساب</span></div>
      </div>
      <div class="pkg-play"><a class="btn sm" href="#contact">تواصل للسعر</a></div>
    </div>

    <div class="pkg">
      <div class="num">٢</div>
      <div class="pkg-body">
        <h3>تطبيق أندرويد</h3>
        <div class="sub">التطبيق باسم المحل وأيقونته على جهاز العميل</div>
        <p>ملف APK جاهز للتركيب: شاشة تعريفية، محتوى المحل، روابط التواصل، وبيشتغل بدون إنترنت للمحتوى الثابت.</p>
        <div class="tags"><span class="tag">APK</span><span class="tag">أيقونة واسم</span><span class="tag">بدون إنترنت</span></div>
      </div>
      <div class="pkg-play"><a class="btn sm" href="#contact">تواصل للسعر</a></div>
    </div>

    <div class="pkg">
      <div class="num">٣</div>
      <div class="pkg-body">
        <h3>متجر أو حجز</h3>
        <div class="sub">للمشاريع اللي بتبيع منتجات أو بتاخد مواعيد</div>
        <p>عرض المنتجات أو الخدمات، سلة وطلب يتبعت واتساب، أو مواعيد حجز متاحة، مع لوحة إدارة بسيطة.</p>
        <div class="tags"><span class="tag">منتجات</span><span class="tag">طلب واتساب</span><span class="tag">مواعيد</span></div>
      </div>
      <div class="pkg-play"><a class="btn sm" href="#contact">تواصل للسعر</a></div>
    </div>

    <div class="note">السعر بيتحدد بعد ما نعرف التفاصيل: عدد الصفحات أو الشاشات، واللوجو والصور، والوظايف المطلوبة. مفيش أسعار ثابتة على الموقع.</div>
  </div>

  <div class="card">
    <div class="card-title">خطوات الشغل</div>
    <ul class="list-plain">
      <li><b>١. تبعت التفاصيل:</b> نوع النشاط، واللي محتاجه بالظبط، وأي صور أو لوجو عندك.</li>
      <li><b>٢. نتفق:</b> الشكل، والمدة، والسعر — قبل أي شغل.</li>
      <li><b>٣. التنفيذ:</b> نسخة تجريبية تشوفها وتعدّل عليها.</li>
      <li><b>٤. التسليم:</b> الموقع لايف أو ملف التطبيق، مع شرح استخدامه.</li>
    </ul>
  </div>

  <div class="card" id="contact">
    <div class="card-title">نموذج التواصل (واتساب)</div>
    <p class="lead">اكتب التفاصيل هنا، والزرار بيفتح واتساب برسالة جاهزة فيها كل اللي كتبته.</p>
    <div class="wa-line">واتساب مباشر: <a href="https://wa.me/{WA}" dir="ltr">{WA_DISPLAY}</a></div>
    <div class="form">
      <label class="fld"><span>اسمك</span><input id="fName" type="text" placeholder="الاسم"></label>
      <label class="fld"><span>نوع المشروع</span>
        <select id="fType">
          <option>موقع بسيط</option>
          <option>تطبيق أندرويد</option>
          <option>متجر أو حجز</option>
          <option>مشروع تاني</option>
        </select>
      </label>
      <label class="fld"><span>اسم النشاط / المحل</span><input id="fShop" type="text" placeholder="اسم المحل"></label>
      <label class="fld"><span>التفاصيل</span><textarea id="fMsg" rows="4" placeholder="عايز إيه بالظبط؟ عدد الصفحات أو الشاشات، الوظايف، وأي حاجة مهمة."></textarea></label>
      <button class="btn solid" id="waBtn" style="width:100%">فتح واتساب بالرسالة</button>
      <div class="note" id="waNote">لو الزرار مفتحش واتساب، ابعت على نفس الرقم من تطبيق واتساب عندك: <a href="https://wa.me/{WA}" dir="ltr">{WA_DISPLAY}</a></div>
    </div>
  </div>

  <div class="card" id="works">
    <div class="card-title">أعمالي — {n} موقع وتطبيق منشور</div>
    <p class="lead">كل اللينكات دي شغالة ومتأكد منها. دوس على أي اسم يفتح الموقع.</p>
    {works_html}
  </div>

  <footer class="site">
    <div>معمار MEAMAR — مواقع وتطبيقات للمحلات والمشاريع</div>
    <div style="margin-top:6px"><a href="https://elsayed1334.github.io/accounting-podcast/">محاسبة على القهوة (بودكاست)</a></div>
  </footer>
</div>

<script>
var WA='{WA}';
document.getElementById('waBtn').onclick=function(){{
  var n=document.getElementById('fName').value.trim();
  var t=document.getElementById('fType').value;
  var s=document.getElementById('fShop').value.trim();
  var m=document.getElementById('fMsg').value.trim();
  var txt='السلام عليكم، عايز أعمل '+t;
  if(s)txt+=' لمحل اسمه: '+s;
  if(n)txt+='\\nالاسم: '+n;
  if(m)txt+='\\nالتفاصيل: '+m;
  window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(txt),'_blank');
}};
</script>
</body>
</html>
"""

open('index.html', 'w', encoding='utf-8').write(HTML)
print('built index.html with', n, 'works')
