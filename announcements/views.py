from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q
from .models import Announcement
from .forms import AnnouncementForm

def announcement_list(request):
    q = request.GET.get('search', '').strip()
    qs = Announcement.objects.all().order_by('-date')
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(body__icontains=q))
    return render(request, 'announcements/list.html', {'announcements': qs, 'search_query': q})

@login_required
@user_passes_test(lambda u: u.is_staff)
def announcement_create(request):
    if request.method == 'POST':
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.created_by = request.user
            obj.save()
            return redirect('announcements:list')
    else:
        form = AnnouncementForm()
    return render(request, 'announcements/form.html', {'form': form, 'title': 'Add announcement'})

@login_required
@user_passes_test(lambda u: u.is_staff)
def announcement_edit(request, pk):
    obj = get_object_or_404(Announcement, pk=pk)
    if request.method == 'POST':
        form = AnnouncementForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('announcements:list')
    else:
        form = AnnouncementForm(instance=obj)
    return render(request, 'announcements/form.html', {'form': form, 'title': 'Edit announcement', 'announcement': obj})

@login_required
@user_passes_test(lambda u: u.is_staff)
def announcement_delete(request, pk):
    obj = get_object_or_404(Announcement, pk=pk)
    if request.method == 'POST':
        obj.delete()
        return redirect('announcements:list')
    return render(request, 'announcements/confirm_delete.html', {'announcement': obj})
