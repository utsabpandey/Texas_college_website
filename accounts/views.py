from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import RegisterForm, ProfileForm

def register_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    if request.method == 'POST':
        data = request.POST.copy()
        data['username'] = data.get('email', '')
        form = RegisterForm(data)
        if form.is_valid():
            user = form.save()
            user.username = user.email
            user.save()
            login(request, user)
            messages.success(request, 'Account created successfully.')
            return redirect('accounts:dashboard')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, 'Welcome back.')
            return redirect('accounts:dashboard')
        else:
            messages.error(request, 'Invalid email/username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('core:home')

@login_required
def dashboard_view(request):
    from announcements.models import Announcement
    from django.db.models import Q
    qs = Announcement.objects.all().order_by('-date')
    q = request.GET.get('search', '').strip()
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(body__icontains=q))
    announcements = qs[:50]
    return render(request, 'accounts/dashboard.html', {
        'announcements': announcements,
        'is_staff': request.user.is_staff,
    })

@login_required
def profile_edit_view(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated.')
            return redirect('accounts:dashboard')
    else:
        form = ProfileForm(instance=request.user)
    return render(request, 'accounts/profile_edit.html', {'form': form})
