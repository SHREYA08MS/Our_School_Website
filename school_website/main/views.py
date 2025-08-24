from django.shortcuts import render
from .models import Faculty, Achievement, SSLCResult, Facility

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def admissions(request):
    return render(request, 'admissions.html')

def academics(request):
    results = SSLCResult.objects.all()
    return render(request, 'academics.html', {'results': results})

def sslc_result(request):
    top_results = SSLCResult.objects.order_by("rank")[:10]  # top 10 students
    return render(request, "sslc_result.html", {"results": top_results})


def achievements(request):
    achievements = Achievement.objects.all()
    return render(request, 'achievements.html', {'achievements': achievements})

def faculties(request):
    faculties = Faculty.objects.all()
    return render(request, 'faculties.html', {'faculties': faculties})

def facilities(request):
    facilities = Facility.objects.all()
    return render(request, 'facilities.html', {'facilities': facilities})

def contact(request):
    return render(request, 'contact.html')

