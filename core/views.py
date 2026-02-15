from django.shortcuts import render

def home(request):
    from announcements.models import Announcement
    announcements = Announcement.objects.all().order_by('-date')[:6]
    return render(request, 'core/home.html', {'announcements': announcements})

def about(request):
    return render(request, 'core/about.html')

def location(request):
    return render(request, 'core/location.html')

def reviews(request):
    return render(request, 'core/reviews.html')
