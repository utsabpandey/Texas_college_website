# Texas International College – Django Website

Website for **Texas International College** (Mitrapark, Chabahil, Kathmandu, Nepal), styled after the official site [texasintl.edu.np](https://texasintl.edu.np/).

## What’s included

- **Django-only** – No Node.js or other backend; only Django and this repo.
- **Content** – Welcome message, University Programs (BSc.CSIT, BCA, BBM, BSW, BBS, MBS), Why Texas, Notices, Student Testimonials, Apply Online, Contact.
- **Contact details** – Mitrapark, Chabahil, Kathmandu; 01-4590670; 9801644462 (Viber/WhatsApp); enquiry@texasintl.edu.np; Opening 6:15 AM–5:30 PM.
- **Images** – Placeholders used if files are missing. Add your own photos in `static/images/` (see below).

## Setup

1. **Install Django**
   ```bash
   pip install -r requirements.txt
   ```

2. **Migrations and superuser**
   ```bash
   cd "c:\Users\Acer\OneDrive\Desktop\web tech"
   python manage.py migrate
   python manage.py createsuperuser
   ```

3. **Run the server**
   ```bash
   python manage.py runserver
   ```
   Or double-click **RUN_DJANGO.bat**.

4. **Open in browser:** http://127.0.0.1:8000/

## Adding Texas College photos

Put images in **`static/images/`** so the site uses real photos of the college:

| File        | Use                    |
|------------|------------------------|
| `hero.jpg` | Home page hero/banner  |
| `campus1.jpg` | About – campus view |
| `campus2.jpg` | About – labs/facilities |
| `campus3.jpg` | About – faculty/students |

If a file is missing, the home hero uses the default dark background and the About gallery uses placeholder images. You can use photos from [texasintl.edu.np](https://texasintl.edu.np/) (with appropriate rights) or your own.

## Main URLs

| URL | Page |
|-----|------|
| / | Home – Welcome, Programs, Why Texas, Notices, Testimonials |
| /about/ | About Us, Campus gallery, University Programs, Apply Online |
| /contact/ | Contact form, Apply Online |
| /location/ | Map and Quick Contact |
| /reviews/ | Student testimonials |
| /announcements/ | News & Media (notices) |
| /register/ | User registration |
| /login/ | Login |
| /dashboard/ | Dashboard (after login) |
| /admin/ | Django admin (superuser) |

## Reference

- Official college site: [https://texasintl.edu.np/](https://texasintl.edu.np/)
