[English](README.md) | **فارسی**
# نمونه‌کار مکس میلر — توسعه‌دهنده بک‌اند

> یک **نمونه‌کار تک‌صفحه‌ای توسعه‌دهنده، بدون استفاده از فریم‌ورک** که مهارت‌ها و تجربه کار با Django و Laravel را نمایش می‌دهد. این پروژه با HTML/CSS/JavaScript خالص ساخته شده و شامل تغییر پوسته روشن/تیره، پشتیبانی دوزبانه، چیدمان راست‌به‌چپ، ساعت زنده تهران، انیمیشن‌های هنگام اسکرول و فرم تماس مبتنی بر EmailJS است. **بدون مرحله Build، بدون وابستگی و بدون فریم‌ورک** — فقط استانداردهای وب.


---

https://github.com/user-attachments/assets/82321bba-ca72-4531-b9d3-8b8c21ad5f65

---

## 🌟 قابلیت‌های اصلی

- **⚡ بدون وابستگی** — فقط HTML5، CSS3 و JavaScript خالص؛ بارگذاری سریع و بدون نیاز به ابزارهای build.
- **🎨 پوسته روشن/تیره** — امکان جابه‌جایی بین دو پوسته با ذخیره‌سازی انتخاب کاربر در `localStorage`. تنظیم `prefers-reduced-motion` نیز رعایت می‌شود.
- **🌍 پشتیبانی دوزبانه (EN/FA)** — پشتیبانی کامل از ترجمه انگلیسی و فارسی، همراه با تغییر خودکار چیدمان به RTL.
- **⏱️ ساعت زنده تهران** — نمایش لحظه‌ای زمان منطقه زمانی تهران (UTC+3:30) در بخش Hero.
- **📜 نوار پیشرفت اسکرول** — نشانگر ثابتی در بالای صفحه که میزان اسکرول را به‌صورت روان نمایش می‌دهد.
- **✨ انیمیشن‌های هنگام اسکرول** — اجرای انیمیشن بخش‌ها با استفاده از `IntersectionObserver` هنگام ورود آن‌ها به محدوده دید.
- **✉️ فرم تماس** — یکپارچه‌سازی با EmailJS برای ارسال ایمیل در محیط واقعی (۲۰۰ ایمیل رایگان در ماه).
- **📱 کاملاً واکنش‌گرا** — تبدیل چیدمان به یک ستون در عرض‌های کمتر از ۸۶۰ پیکسل؛ طراحی موبایل‌محور با Flexbox و Grid.
- **🎯 آماده برای SEO** — HTML معنایی، متاتگ‌های Open Graph، فایل `sitemap.xml` و پشتیبانی از favicon.
- **⌨️ دسترس‌پذیر با صفحه‌کلید** — برچسب‌های مناسب ARIA، مدیریت فوکوس و اعتبارسنجی فرم.
- **🚀 استقرار سریع** — قابل اجرا روی GitHub Pages، Netlify، Vercel یا هر میزبان فایل‌های استاتیک؛ بدون نیاز به تنظیمات خاص.

---

## 📐 فناوری‌های استفاده‌شده

| لایه | فناوری |
|-------|-----------|
| **فرانت‌اند** | HTML5، CSS3، JavaScript خالص (ES6+) |
| **فونت‌ها** | Space Grotesk (نمایشی)، JetBrains Mono (تک‌فاصله‌ای)، IRANYekan (فارسی) |
| **ایمیل** | [EmailJS](https://www.emailjs.com) (۲۰۰ ایمیل رایگان در ماه) |
| **استقرار** | میزبانی استاتیک (GitHub Pages، Netlify، Vercel، Cloudflare Pages) |
| **ترکیب کد** | ۴۱٪ HTML، ۳۱٪ JavaScript، ۲۷٪ CSS |

---

## 📁 ساختار پروژه

```
.
├── index.html               # فایل اصلی HTML (ساختار معنایی و محل متن‌های چندزبانه)
├── style.css                # استایل‌ها (پوسته روشن/تیره، پشتیبانی RTL و واکنش‌گرایی)
├── main.js                  # منطق اصلی (پوسته، زبان، اسکرول، انیمیشن‌ها و EmailJS)
├── i18n.js                  # فرهنگ ترجمه‌ها (انگلیسی و فارسی)
├── config.js                # ⚠️ باید ساخته شود (اطلاعات ورود EmailJS)
├── sitemap.xml              # نقشه سایت برای SEO
├── CNAME                    # دامنه اختصاصی (در صورت استفاده از GitHub Pages)
├── assets/
│   ├── favicon-32.webp      # آیکون ۳۲×۳۲
│   ├── favicon-64.webp      # آیکون ۶۴×۶۴
│   ├── apple-touch-icon.webp
│   ├── hero.webp            # تصویر اصلی صفحه (حدود ۱۲۰۰×۱۵۰۰)
│   ├── resume.pdf           # رزومه قابل دانلود
│   ├── fonts/
│   │   ├── IRANYekanX-Regular.woff2
│   │   └── IRANYekanX-Bold.woff2
│   └── projects/
│       ├── mini-digi.webp   # تصویر پروژه اول
│       └── live-talk.webp   # تصویر پروژه دوم
└── README.md                # فایل راهنمای اصلی
```

---

## 🚀 شروع سریع

### ۱. کلون یا Fork کردن پروژه

```bash
git clone https://github.com/cmd-3324/Portfolio-.git
cd Portfolio-
```

### ۲. نیازی به نصب نیست

فایل `index.html` را مستقیماً در مرورگر باز کنید یا پروژه را به‌صورت محلی اجرا کنید:

```bash
python3 -m http.server 8000
# یا
npx http-server
# یا
php -S localhost:8000
```

سپس آدرس `http://localhost:8000` را باز کنید.

### ۳. راه‌اندازی EmailJS (اختیاری؛ برای فرم تماس)

اگر می‌خواهید فرم تماس ایمیل ارسال کند:

1. به [emailjs.com](https://www.emailjs.com) بروید و یک حساب رایگان بسازید (پلن رایگان: ۲۰۰ ایمیل در ماه).
2. یک Email Service ایجاد کنید (استفاده از Gmail پیشنهاد می‌شود).
3. یک Email Template با نام `Portfolio Contact` بسازید.
4. اطلاعات موردنیاز را کپی کنید.
5. فایل `config.js` را در ریشه پروژه ایجاد کنید:

```javascript
// config.js
const CONFIG = {
  EMAILJS_PUBLIC_KEY: 'your_public_key_here',
  EMAILJS_SERVICE_ID: 'service_xxxxx',
  EMAILJS_TEMPLATE_ID: 'template_xxxxx'
};
```

**اگر به قابلیت ارسال ایمیل نیاز ندارید، می‌توانید از این مرحله صرف‌نظر کنید.** در این حالت، فرم پیام «ارسال ناموفق بود» را نمایش می‌دهد.

### ۴. شخصی‌سازی محتوا

فایل‌های زیر را ویرایش کنید:

| فایل | چه چیزی را تغییر دهید؟ | توضیحات |
|---|---|---|
| `index.html` | نام، عنوان شغلی، ایمیل، لینک‌ها و مسیر رزومه | مقدار `<title>`، متاتگ‌ها و بخش Hero را به‌روزرسانی کنید. |
| `i18n.js` | تمام متن‌های انگلیسی و فارسی | ترجمه‌های EN و FA را هماهنگ نگه دارید. |
| `assets/hero.webp` | تصویر شخصی شما | اندازه پیشنهادی: ۱۲۰۰×۱۵۰۰ پیکسل |
| `assets/resume.pdf` | رزومه شما | از ویژگی `download` برای لینک دانلود استفاده کنید. |
| `style.css` | رنگ‌ها، فونت‌ها و فاصله‌ها | متغیرهای CSS در `:root` را تغییر دهید. |

### ۵. استقرار پروژه

**GitHub Pages:**
```
Settings → Pages → Deploy from branch → main / root
```

**Netlify/Vercel:**
- مخزن را متصل کنید → دستور Build لازم نیست → Deploy
- یا پوشه `/` را مستقیماً در Netlify بارگذاری کنید.

**Cloudflare Pages:**
```
Connect repository → No build command → Output directory: /
```

---

## ⚙️ پیکربندی و شخصی‌سازی

### رنگ‌های پوسته

متغیرهای CSS در `:root` در فایل `style.css` را ویرایش کنید:

```css
:root {
  --bg: #141414;            /* پس‌زمینه تیره */
  --accent: #c6f135;        /* رنگ تأکیدی سبز لیمویی */
  --text: #f2f2f2;
  /* ... */
}

[data-theme="light"] {
  --bg: #fafafa;            /* پس‌زمینه روشن */
  --text: #141414;
}
```

### افزودن بخش‌های جدید

1. کد HTML را در `index.html` اضافه کنید.
2. کلیدهای ترجمه را برای هر دو شیء `en` و `fa` در `i18n.js` اضافه کنید.
3. ویژگی `data-i18n="key_name"` را به عناصر موردنظر اضافه کنید.
4. با CSS و مطابق الگوهای موجود، ظاهر آن‌ها را تنظیم کنید.

### تغییر زبان پیش‌فرض

در فایل `main.js`، کد زیر را تغییر دهید:

```javascript
applyLang(localStorage.getItem("lang") || "en");  // برای فارسی، "en" را به "fa" تغییر دهید.
```

### غیرفعال کردن دکمه تغییر پوسته

در `index.html`، دکمه پوسته را حذف یا کامنت کنید:

```html
<!-- <button id="themeToggle" class="btn btn-outline-sm">☀</button> -->
```

### خاموش کردن ساعت تهران

در `main.js`، خطوط زیر را کامنت کنید:

```javascript
// updateTehranClock();
// setInterval(updateTehranClock, 1000);
```

یا در `index.html`، عنصر زیر را حذف کنید:

```html
<!-- <div class="tehran-clock" id="tehranClock"></div> -->
```

---

## 📧 راه‌اندازی EmailJS (فرم تماس)

### مراحل راه‌اندازی

**۱. ساخت حساب کاربری**
- به [emailjs.com](https://www.emailjs.com) بروید.
- یک حساب رایگان بسازید (۲۰۰ ایمیل در ماه در پلن رایگان ارائه می‌شود).

**۲. افزودن سرویس ایمیل**
- در داشبورد به Email Services → Add New Service بروید.
- Gmail یا ارائه‌دهنده ایمیل خود را انتخاب کنید.
- حساب ایمیل خود را متصل کنید.
- `Service ID` را کپی کنید (برای مثال `service_cqol1nq`).

**۳. ساخت قالب ایمیل**
- در داشبورد به Email Templates → Create New بروید.
- نام: `Portfolio Contact`
- `Template ID` را کپی کنید (برای مثال `template_9ju1caw`).

**موضوع ایمیل:**
```
New message from {{from_name}} — {{project_type}}
```

**محتوای ایمیل (HTML):**
```html
<h2>New Contact from Portfolio</h2>
<p><strong>Name:</strong> {{from_name}}</p>
<p><strong>Email:</strong> {{from_email}}</p>
<p><strong>Project Type:</strong> {{project_type}}</p>
<p><strong>Message:</strong></p>
<p>{{message}}</p>
<hr>
<p><small>Sent via maxcodez.ir</small></p>
```

**تنظیمات ایمیل:**
- To Email: `your-email@gmail.com`
- From Name: `{{from_name}}`
- Reply To: `{{from_email}}`

**۴. دریافت Public Key**
- در داشبورد به Account → API Keys بروید.
- `Public Key` را کپی کنید (نه Private Key).

**۵. ساخت فایل `config.js`**
```javascript
const CONFIG = {
  EMAILJS_PUBLIC_KEY: 'user_xxxxxxxxxx',
  EMAILJS_SERVICE_ID: 'service_xxxxxxxxx',
  EMAILJS_TEMPLATE_ID: 'template_xxxxxxxx'
};
```

**۶. بررسی ترتیب اسکریپت‌ها در `index.html`**
```html
<script src="config.js"></script>
<script src="i18n.js"></script>
<script src="main.js"></script>
```

**۷. آزمایش**
- وب‌سایت را باز کنید و به بخش Contact بروید.
- فرم را پر کنید و روی «Send Message» کلیک کنید.
- صندوق ورودی ایمیل خود را بررسی کنید.

---

## 🛠️ عیب‌یابی

| مشکل | راه‌حل |
|---------|----------|
| **EmailJS کار نمی‌کند** | کنسول مرورگر (F12) را بررسی کنید. مطمئن شوید Public Key، Service ID و Template ID با داشبورد EmailJS مطابقت دارند. همچنین بررسی کنید `config.js` ابتدا بارگذاری شود. |
| **خطای `emailjs is not defined`** | مطمئن شوید `<script src="config.js"></script>` در HTML پیش از CDN مربوط به EmailJS و فایل `main.js` قرار گرفته است. |
| **API Key نامعتبر است** | مقدار Public Key در `config.js` را دوباره بررسی کنید (Dashboard → Account → API Keys). از نبود اشتباه تایپی مطمئن شوید. |
| **قالب پیدا نشد** | مطمئن شوید Template ID دقیقاً صحیح است؛ حروف بزرگ و کوچک اهمیت دارند. |
| **فرم ارسال نمی‌شود** | کنسول مرورگر (F12) را باز و خطاها را بررسی کنید. مطمئن شوید فرم دارای `id="contactForm"` است. |
| **ایمیلی دریافت نمی‌شود** | پوشه Spam را بررسی کنید. مقدار To Email در قالب EmailJS را بررسی کنید. ممکن است به سقف پلن رایگان (۲۰۰ ایمیل در ماه) رسیده باشید. |
| **رنگ‌های پوسته روشن نادرست هستند** | متغیرهای CSS مربوط به `[data-theme="light"]` را در `style.css` ویرایش کنید. |
| **متن فارسی نمایش داده نمی‌شود** | مطمئن شوید فونت‌های `IRANYekan` بارگذاری شده‌اند و پوشه `assets/fonts/` وجود دارد. در تب Network ابزار DevTools بارگذاری فونت را بررسی کنید. |
| **انیمیشن‌های اسکرول کار نمی‌کنند** | بررسی کنید مرورگر از IntersectionObserver پشتیبانی می‌کند (تمام مرورگرهای مدرن پشتیبانی می‌کنند). کنسول را برای خطاهای JavaScript بررسی کنید. |

---

## 📊 عملکرد

| معیار | هدف | وضعیت |
|--------|--------|--------|
| بارگذاری صفحه | کمتر از ۱ ثانیه (با CDN) | ✅ حدود ۸۰۰ میلی‌ثانیه |
| ارسال فرم تماس | حدود ۲۰۰ میلی‌ثانیه | ✅ پاسخ EmailJS |
| LCP (بزرگ‌ترین محتوای قابل مشاهده) | کمتر از ۲٫۵ ثانیه | ✅ |
| CLS (تغییر چیدمان تجمعی) | کمتر از ۰٫۱ | ✅ |
| زمان تعاملی شدن | کمتر از ۳ ثانیه | ✅ |
| حجم CSS | کمتر از ۳۰ کیلوبایت | ✅ حدود ۸ کیلوبایت |
| حجم JavaScript | کمتر از ۵۰ کیلوبایت | ✅ حدود ۱۲ کیلوبایت (بدون CDN مربوط به EmailJS) |

**دلیل سرعت بالای پروژه:**
- بدون وابستگی؛ بدون React، Vue یا Angular.
- استفاده از متغیرهای CSS به‌جای کامپایل SASS.
- JavaScript خالص و بدون نیاز به Polyfill.
- تصاویر WebP با حجم کمتر از PNG/JPG.
- بارگذاری فونت‌ها با `font-display: swap`.
- یک درخواست HTTP برای هر فایل asset.

---

## 🌐 راهنمای استقرار

### GitHub Pages

1. تغییرات را به شاخه `main` ارسال کنید.
2. به Settings → Pages → Deploy from branch → main / root بروید.
3. ۲ تا ۳ دقیقه صبر کنید.
4. وب‌سایت در آدرس `https://username.github.io/Portfolio-` در دسترس خواهد بود.

**دامنه اختصاصی:**
- یک فایل `CNAME` حاوی دامنه خود اضافه کنید.
- تنظیمات DNS را طبق دستورالعمل GitHub به‌روزرسانی کنید.

### Netlify

1. مخزن را با ورود به حساب GitHub متصل کنید.
2. تنظیمات Build: بدون دستور Build و پوشه انتشار: `/`.
3. Deploy را اجرا کنید.
4. دامنه اختصاصی را از تنظیمات Netlify پیکربندی کنید.

### Vercel

1. پروژه را از GitHub وارد کنید.
2. تنظیمات را Override کنید: بدون دستور Build.
3. Deploy را اجرا کنید.
4. دامنه اختصاصی را تنظیم کنید.

### میزبانی روی سرور شخصی (Apache/Nginx)

```nginx
server {
    listen 80;
    server_name your-domain.com;
    root /var/www/portfolio;
    index index.html;
    
    # فشرده‌سازی Gzip
    gzip on;
    gzip_types text/html text/css application/javascript;
    
    # کش کردن فایل‌های استاتیک
    location ~* \.(webp|woff2|css|js)$ {
        expires 30d;
    }
    
    # هدایت درخواست‌های ناموجود به index.html برای SPA
    error_page 404 =200 /index.html;
}
```

---

## 🔒 نکات امنیتی

✅ **موارد امن:**
- Public Key مربوط به EmailJS برای عمومی بودن طراحی شده است.
- نیازی به احراز هویت در بک‌اند نیست.
- دیتابیسی در معرض دسترسی قرار نمی‌گیرد.
- نگهداری اطلاعات در فایل سمت کلاینت `config.js` برای یک نمونه‌کار قابل قبول است.

⚠️ **بهترین روش‌ها:**
- هرگز کلیدهای Private/Secret را در سیستم کنترل نسخه Commit نکنید.
- برای وب‌سایت‌های پرترافیک، استفاده از پردازشگر فرم تماس در سمت سرور را در نظر بگیرید.
- محدودیت نرخ ارسال EmailJS را در نظر داشته باشید (۲۰۰ ایمیل رایگان در ماه).
- ورودی فرم را در سمت کلاینت و در صورت امکان در سمت سرور اعتبارسنجی کنید.

🚨 **نکته برای محیط Production:**
اگر به بیش از ۲۰۰ ایمیل در ماه یا امنیت سمت سرور نیاز دارید:
1. یک Endpoint در بک‌اند ایجاد کنید (برای مثال `/api/contact`).
2. اطلاعات ورود EmailJS را به متغیرهای محیطی سرور منتقل کنید.
3. فرانت‌اند درخواست را به Endpoint شما ارسال کند (بدون فراخوانی مستقیم EmailJS).
4. بک‌اند ورودی را اعتبارسنجی کرده و ایمیل را ارسال کند.

---

## 🎨 نمونه‌هایی از شخصی‌سازی

### تغییر رنگ تأکیدی

در `style.css`:
```css
:root {
  --accent: #ff006e;  /* صورتی پررنگ به‌جای سبز لیمویی */
}
```

### افزودن پروژه جدید

در `index.html`، یک `.project-card` را کپی کنید و جزئیات آن را تغییر دهید.  
در `i18n.js`، کلیدهای ترجمه عنوان، توضیحات و برچسب‌ها را اضافه کنید.

### افزودن زبان‌های بیشتر

1. یک شیء زبان به `I18N` در `i18n.js` اضافه کنید (برای مثال `de: {...}`).
2. دکمه یا انتخاب‌گر تغییر زبان را به HTML اضافه کنید.
3. تابع `applyLang('de')` را در JavaScript فراخوانی کنید.

### حذف تصویر Hero

در `index.html`، عنصر `.hero-media` را حذف یا مخفی کنید.  
در CSS، Grid را به `grid-template-columns: 1fr` تغییر دهید.

### تغییر لینک رزومه

در `index.html`:
```html
<a href="https://example.com/my-resume.pdf" download="MyName_Resume.pdf">
```

---

## 📚 بخش‌هایی از کد

### تغییر پوسته (با ذخیره‌سازی انتخاب کاربر)

```javascript
// در main.js
function applyTheme(theme) {
  document.documentElement.setAttribute("data-theme", theme);
  themeToggle.textContent = theme === "dark" ? "☀" : "☾";
  localStorage.setItem("theme", theme);  // انتخاب پوسته در نشست‌های بعدی حفظ می‌شود.
}

applyTheme(localStorage.getItem("theme") || "dark");  // بارگذاری پوسته ذخیره‌شده
```

### تغییر زبان (دوزبانه + RTL)

```javascript
// در i18n.js
function applyLang(lang) {
  const dict = I18N[lang] || I18N.en;
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === "fa" ? "rtl" : "ltr";  // برای فارسی، راست‌به‌چپ
  
  // جایگزینی متن تمام عناصر دارای data-i18n با ترجمه مربوطه
  document.querySelectorAll("[data-i18n]").forEach(el => {
    el.textContent = dict[el.getAttribute("data-i18n")];
  });
}
```

### نمایش عناصر هنگام اسکرول (IntersectionObserver)

```javascript
// در main.js
const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add("visible");  // اجرای انیمیشن CSS
      revealObserver.unobserve(entry.target);  // فقط یک بار اجرا شود
    }
  });
}, { threshold: 0.15 });  // با قابل مشاهده شدن ۱۵ درصد عنصر، انیمیشن اجرا می‌شود.
```

### ساعت زنده (با پشتیبانی از منطقه زمانی)

```javascript
// در main.js
function updateTehranClock() {
  const p = Object.fromEntries(
    new Intl.DateTimeFormat(
      document.documentElement.lang === "fa" ? "fa-IR-u-ca-persian" : "en-GB",
      { 
        timeZone: "Asia/Tehran",  // همیشه زمان تهران نمایش داده می‌شود.
        hour12: false,
        year: "numeric", month: "2-digit", day: "2-digit",
        hour: "2-digit", minute: "2-digit", second: "2-digit"
      }
    ).formatToParts(new Date()).map(x => [x.type, x.value])
  );
  tehranClock.textContent = `${p.year}-${p.month}-${p.day} ${p.hour}:${p.minute}:${p.second}`;
}

setInterval(updateTehranClock, 1000);  // به‌روزرسانی هر ثانیه
```

---

## 🎯 بهترین روش‌های پیاده‌سازی‌شده

1. **HTML معنایی** — استفاده صحیح از `<header>`، `<main>`، `<footer>`، `<section>` و `<nav>`.
2. **متغیرهای CSS** — متمرکزسازی مقادیر طراحی برای شخصی‌سازی آسان پوسته.
3. **بدون وابستگی خارجی** — بارگذاری سریع‌تر و کاهش ریسک زنجیره تأمین نرم‌افزار.
4. **طراحی Mobile First** — طراحی واکنش‌گرا با Flexbox و Grid.
5. **دسترس‌پذیری** — برچسب‌های ARIA، پیمایش با صفحه‌کلید و پشتیبانی از کاهش حرکت.
6. **عملکرد** — تصاویر WebP، سازگاری با Gzip و آمادگی برای Lazy Loading.
7. **SEO** — Open Graph، نشانه‌گذاری معنایی و نقشه سایت.
8. **پیاده‌سازی اصولی i18n** — فرهنگ‌های ترجمه جداگانه، پشتیبانی RTL و ذخیره زبان انتخاب‌شده.
9. **مدیریت خطا** — مدیریت شکست فرم تماس و نمایش پیام‌های جایگزین.
10. **حریم خصوصی کاربر** — بدون ردیابی و بدون ابزار تحلیل (مگر اینکه خودتان آن‌ها را اضافه کنید).

---

## 💡 نکته‌ها و ترفندها

**غیرفعال کردن انیمیشن اسکرول در مرورگرهای قدیمی‌تر:**
```javascript
// در main.js، بخش مربوط به IntersectionObserver را کامنت کنید.
```

**افزودن Google Analytics:**
```html
<!-- در index.html، پیش از </head> -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_ID');
</script>
```

**افزودن Favicon به تب مرورگر:**
✅ از قبل با `<link rel="icon">` و Apple Touch Icon پیکربندی شده است.

**اجباری کردن تکمیل فرم تماس پیش از ارسال:**
این قابلیت از قبل پیاده‌سازی شده است؛ فرم پیش از ارسال، فیلدهای خالی را در سمت کلاینت اعتبارسنجی می‌کند.

**افزایش سرعت بارگذاری:**
- از تصاویر WebP استفاده کنید (در پروژه انجام شده است).
- Gzip را در میزبان خود فعال کنید.
- از CDN استفاده کنید (برای مثال Cloudflare).
- در صورت نیاز برای محیط Production، CSS/JS را Minify کنید.

---

## 📖 منابع

- [استاندارد HTML5](https://html.spec.whatwg.org/)
- [راهنمای متغیرهای CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/--*)
- [مستندات API مربوط به IntersectionObserver](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)
- [مستندات EmailJS](https://www.emailjs.com/docs/)
- [Intl.DateTimeFormat (بین‌المللی‌سازی)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat)
- [بهترین روش‌های استایل‌دهی RTL](https://www.w3.org/International/questions/qa-html-dir)

---

## 📝 مجوز استفاده

MIT — می‌توانید از این قالب برای پروژه‌های شخصی یا تجاری استفاده کنید. ذکر منبع الزامی نیست، اما از آن استقبال می‌شود! 😊

---

## ✨ عوامل و منابع الهام

- **جهت‌گیری طراحی** — با الهام از [mmxkarimi.ir](https://mmxkarimi.ir/en.html)
- **فونت‌ها** — Space Grotesk، JetBrains Mono، IRANYekan
- **سرویس ایمیل** — EmailJS
- **میزبانی** — GitHub Pages / Netlify / Vercel

---

## 🤝 مشارکت در پروژه

اگر باگی پیدا کردید یا پیشنهادی دارید:
- یک Issue باز کنید: [GitHub Issues](https://github.com/cmd-3324/Portfolio-/issues)
- پروژه را Fork کنید و تغییرات پیشنهادی را با Pull Request ارسال کنید.
- ایده‌های خود برای شخصی‌سازی پروژه را به اشتراک بگذارید.

---

## 📬 راه‌های ارتباطی

- **ایمیل** — programmers378@gmail.com
- **وب‌سایت** — [miniwicket.ir](https://miniwicket.ir)
- **گیت‌هاب** — [@cmd-3324](https://github.com/cmd-3324)

---

**آخرین به‌روزرسانی:** سپتامبر ۲۰۲۵  
**نسخه:** 1.0.0  
**وضعیت:** آماده استفاده در محیط Production ✅
