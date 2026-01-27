from django.shortcuts import render,redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import NewDonateForm, EditDonateForm
from .models import Donate

@login_required
def newDonate(request):
    if request.method == 'POST':
        form = NewDonateForm(request.POST,  request.FILES)
        if form.is_valid():
            media = form.save(commit=False)
            media.created_by = request.user
            media.save()
            messages.success(request, "Bank created successfully!")
            return redirect('/admin_core/bank')
    else:
        form = NewDonateForm()
    return render(request, 'contact/donate_form.html', {
        'form': form,
        'title': 'New Bank',
    })

@login_required
def editDonate(request, pk):
    bank = get_object_or_404(Donate, pk=pk)
    if request.method == 'POST':
        form = EditDonateForm(request.POST,  request.FILES, instance=bank)
        if form.is_valid():
            bank.save()
            messages.success(request, "Bank updated successfully!")
            return redirect('/admin_core/bank')
    else:
        form = EditDonateForm(instance=bank)
    return render(request, 'contact/donate_form.html', {
        'form': form,
        'title': 'Edit Bank',
    })

@login_required
def deleteDonate(request, pk):
    bank = get_object_or_404(Donate, pk=pk)
    bank.delete()
    messages.success(request, "Bank deleted successfully!")
    return redirect('/admin_core/bank')

