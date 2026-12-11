# -*- coding: utf-8 -*-
"""مولّد صفحة معمار — brand + باقات + أعمالي + نموذج واتساب."""
import works

WA = "966509384995"
WA_DISPLAY = "+966 50 938 4995"
SITE = "https://elsayed1334.github.io/meamar/"
works_html, n = works.section()

HTML = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>معمار MEAMAR — مواقع وتطبيقات للمحلات والمشاريع</title>
<meta name="description" content="معمار MEAMAR: تصميم وتنفيذ مواقع وتطبيقات أندرويد للمحلات والمشاريع — موقع تعريفي، تطبيق أندرويد، متجر أو نظام حجز. تواصل واتساب.">
<meta property="og:title" content="معمار MEAMAR — مواقع وتطبيقات للمحلات والمشاريع">
<meta property="og:description" content="موقع تعريفي، تطبيق أندرويد، أو متجر/حجز — بأسعار تُحدد بعد معرفة التفاصيل.">
<meta property="og:image" content="{SITE}og-1200.png">
<meta property="og:type" content="website">
<link rel="icon" href="favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;700;800&family=Noto+Kufi+Arabic:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=1">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-1QWMDDZC1F"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-1QWMDDZC1F');</script>
</head>
<body>

<header class="brand">
  <div class="brand-in">
    <img class="logo" src="logo-512.png?v=2" alt="معمار MEAMAR">
    <h1>معمار</h1>
    <div class="lat">MEAMAR</div>
    <p>مواقع وتطبيقات أندرويد للمحلات والمشاريع — تصميم عربي، سريع، وبيشتغل على الموبايل.</p>
    <div class="badges">
      <span class="badge">تصميم عربي RTL</span>
      <span class="badge">تطبيق أندرويد</span>
      <span class="badge">متجر وحجز</span>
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

  <div class="card">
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
