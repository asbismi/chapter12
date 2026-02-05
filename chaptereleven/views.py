from django.shortcuts import render, redirect
from .models import Customer
from .forms import ChapterElevenForm

# Form page
def add_customer(request):
    if request.method == 'POST':
        form = ChapterElevenForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('all_customers')
    else:
        form = ChapterElevenForm()

    return render(request, 'add_custumers.html', {'form': form})


# All customers (sorted by name)
def all_customers(request):
    customers = Customer.objects.all().order_by('name')
    return render(request, 'all_custumers.html', {'customers': customers})


# Filtered customers (@example.com)
def filtered_customers(request):
    customers = Customer.objects.filter(email__endswith='@example.com')
    return render(request, 'filtered_customers.html', {'customers': customers})
