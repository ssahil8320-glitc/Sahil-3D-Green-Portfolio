# Sahil Sharma – 3D Green Nature Portfolio (Django)

## 1. Setup
1. ZIP extract karein.
2. VS Code me `Sahil_3D_Green_Portfolio` folder open karein.
3. Terminal me commands chalayein:

```bash
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

4. Browser me `http://127.0.0.1:8000/` kholein.

## 2. Project me kya hai?
- Home page par complete one-page portfolio sections
- About, Skills, Projects, Contact pages
- Contact form ka data SQLite database me save hota hai
- Django admin panel
- Responsive Green Nature theme
- CSS-based floating leaves, glass cards aur 3D hover effects

## 3. Admin user
```bash
python manage.py createsuperuser
```
Admin: `http://127.0.0.1:8000/admin/`

## 4. Apni details kaise badlein?
`home/views.py` me skills aur projects ki list edit karein.
Hero/profile photo ke liye `home/static/home/images/profile.jpg` me apni photo rakhein.
Resume ke liye PDF ko `home/static/home/images/resume.pdf` naam se rakhein.
GitHub/LinkedIn links `home/templates/home/base.html` me update karein.

Note: Profile image aur resume aapko apni files se add karne honge. Placeholder avatar initials use hota hai.
