from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import ContactForm

SKILLS = [
    {"name": "Python", "level": "Core programming", "icon": "🐍"},
    {"name": "Django", "level": "Web framework", "icon": "🌿"},
    {"name": "HTML5", "level": "Web structure", "icon": "🌐"},
    {"name": "CSS3", "level": "Responsive design", "icon": "🎨"},
    {"name": "JavaScript", "level": "Interactions", "icon": "⚡"},
    {"name": "Flask", "level": "Python framework", "icon": "🧪"},
    {"name": "MySQL", "level": "Database", "icon": "🗄️"},
    {"name": "MS Excel", "level": "Spreadsheets", "icon": "📊"},
]
PROJECTS = [
    {"title": "DashSkill Edutrain", "category": "Education Website", "description": "A computer training institute website with course information and enquiry features.", "tag": "Flask · Python", "symbol": "🎓"},
    {"title": "Rajasthan Tourism", "category": "Tourism Website", "description": "A travel discovery website showcasing Rajasthan destinations and local experiences.", "tag": "Django · HTML · CSS", "symbol": "🏰"},
    {"title": "Notes With Sahil", "category": "Learning Platform", "description": "A notes website concept for programming tutorials, quizzes and learning resources.", "tag": "Flask · SQLite", "symbol": "📚"},
]

def home(request):
    form = ContactForm()
    return render(request, "home/index.html", {"skills": SKILLS, "projects": PROJECTS, "form": form})

def about(request):
    return render(request, "home/about.html")

def skills(request):
    return render(request, "home/skills.html", {"skills": SKILLS})

def projects(request):
    return render(request, "home/projects.html", {"projects": PROJECTS})

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! Your message has been saved.")
            return redirect("contact")
    else:
        form = ContactForm()
    return render(request, "home/contact.html", {"form": form})
