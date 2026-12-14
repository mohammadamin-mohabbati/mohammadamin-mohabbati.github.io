# وب‌سایت شخصی محمدامین محبتی — Portfolio v3

سایت رزومه و پورتفولیو استاتیک (HTML/CSS/JS خالص) — فارسی RTL + انگلیسی LTR، تم دارک/لایت، طراحی پرمیوم مینیمال با جلوه‌های سه‌بعدی.

- نسخه فارسی: https://mmohabbati.ir/
- نسخه انگلیسی: https://mmohabbati.ir/en/

## ساختار پروژه

```
├── index.html            ← صفحه فارسی (متن bake شده در HTML — بدون وابستگی به JS)
├── en/index.html         ← صفحه انگلیسی
├── assets/               ← تصاویر بهینه (WebP) + فونت Vazirmatn
│   └── fonts/
├── robots.txt            ← مجاز برای همه ربات‌ها + لینک Sitemap
├── sitemap.xml           ← دو URL با hreflang (fa / en / x-default)
├── llms.txt              ← خلاصه ساختاریافته برای موتورهای جست‌وجوی AI (GEO)
└── src/                  ← سورس قابل ویرایش
    ├── data/content.json ← همه متن‌ها، مهارت‌ها، پروژه‌ها و اطلاعات تماس (فقط این فایل را ویرایش کنید)
    ├── template/style.css← استایل سایت
    ├── template/app.js   ← تعاملات (تم، منو، اسکرول‌اسپای، پارالاکس سه‌بعدی، تیلت کارت‌ها)
    ├── icons/            ← آیکون‌های SVG برندها
    ├── assets_src/       ← تصاویر خام بهینه‌شده + فونت
    └── build_site.py     ← بیلدکننده (محتوای JSON را در HTML نهایی می‌کند)
```

## ویرایش محتوا و بیلد مجدد

1. `src/data/content.json` را ویرایش کنید (متن‌ها، مهارت‌ها، پروژه‌ها، لینک‌ها).
2. بیلد:

```bash
python3 src/build_site.py .
```

(خروجی در همین پوشه جایگزین می‌شود؛ پوشه `dist` ساخته نمی‌شود.)

3. کامیت و پوش → GitHub Pages به‌صورت خودکار به‌روز می‌شود (۱ تا ۲ دقیقه).

پیش‌نیاز: فقط Python 3 (بدون هیچ پکیج خارجی).

## دیپلوی

دیپلوی از طریق **GitHub Actions** انجام می‌شود (`.github/workflows/deploy.yml`):
هر push به `main` → بیلد و انتشار خودکار در حدود ۳۰ ثانیه تا ۱ دقیقه.

نکته: بیلد legacy («Deploy from a branch») برای این مخزن به‌طور پایدار خطا و توقف می‌داد؛ به همین دلیل Pages به حالت `workflow` مهاجرت کرده است. اگر خواستید برگردید: Settings → Pages → Build and deployment → Source → «GitHub Actions» (وضعیت فعلی) یا «Deploy from a branch».

## اتصال دامنه اختصاصی (مثلاً mmohabbati.ir)

1. در `src/data/content.json` مقدار `site.url` را به `https://mmohabbati.ir` تغییر دهید و بیلد بگیرید — canonical، hreflang، sitemap، llms.txt و OG همه به‌طور خودکار به دامنه جدید می‌روند.
2. در تنظیمات DNS دامنه، برای دامنهٔ اصلی (`mmohabbati.ir`) چهار رکورد `A` با IPهای GitHub Pages بسازید:
   `185.199.108.153` · `185.199.109.153` · `185.199.110.153` · `185.199.111.153`
   و برای `www` یک رکورد `CNAME` به `mohammadamin-mohabbati.github.io` (فایل CNAME در ریشهٔ ریپو هم با همین دامنه هست).
3. در GitHub: Settings → Pages → Custom domain را وارد و Enforce HTTPS را فعال کنید.
4. بعد از انتشار، دامنه جدید را در Google Search Console هم ثبت کنید.

## ثبت در Google Search Console

1. وارد https://search.google.com/search-console شوید و با اکانت گوگل لاگین کنید.
2. «Add property» → نوع `URL prefix` → آدرس https://mmohabbati.ir/
3. مالکیت را تأیید کنید (ساده‌ترین راه: فایل HTML گوگل را دانلود و ریشهٔ همین ریپو بگذارید و پوش کنید، یا از DNS اگر دامنه دارید).
4. در بخش Sitemaps آدرس `sitemap.xml` را ثبت کنید.
5. برای نسخه انگلیسی نیازی به پراپرتی جدا نیست؛ همان sitemap هر دو URL را دارد.

## نکات فنی

- SEO/GEO: متن‌ها داخل HTML نهایی است (بدون رندر سمت کلاینت)، Structured Data (Person/ProfilePage/WebSite/MobileApplication)، Open Graph + Twitter Card، hreflang دوزبانه، sitemap و robots.txt و llms.txt.
- عملکرد: بدون هیچ کتابخانه خارجی؛ فونت variable با preload؛ تصاویر WebP با srcset و lazy-load (هیرو و آواتار با اولویت بالا)؛ کل صفحه HTML ≈ 70KB.
- دسترس‌پذیری: skip-link، aria-labelها، تمرکز واضح، پشتیبانی prefers-reduced-motion.
- تم: پیش‌فرض تاریک؛ احترام به prefers-color-scheme و ذخیره انتخاب کاربر در localStorage.
