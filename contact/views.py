from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you. We will get back to you soon.')
            return redirect('contact:contact')
    else:
        form = ContactForm()
    is_apply = request.GET.get('apply') == '1'
    return render(request, 'contact/contact.html', {'form': form, 'is_apply': is_apply})
