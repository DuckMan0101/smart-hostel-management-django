from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum
from .models import Room, Resident, MoneyReceipt, Expense
from .forms import ResidentAdmissionForm

def dashboard_view(request):
    residents = Resident.objects.select_related('room').all().order_by('-id')
    total_beds = Room.objects.aggregate(total=Sum('capacity'))['total'] or 0
    occupied_beds = residents.count()
    total_collected = residents.aggregate(total=Sum('amount_paid'))['total'] or 0
    total_due = residents.aggregate(total=Sum('rent_due'))['total'] or 0
    total_pending = total_due - total_collected
    total_expenses = Expense.objects.aggregate(total=Sum('amount'))['total'] or 0
    net_profit = total_collected - total_expenses

    context = {
        'residents': residents,
        'total_beds': total_beds,
        'occupied_beds': occupied_beds,
        'total_collected': total_collected,
        'total_pending': total_pending,
        'total_expenses': total_expenses,
        'net_profit': net_profit,
    }
    return render(request, 'hostel/dashboard.html', context)

def admission_view(request):
    if request.method == 'POST':
        form = ResidentAdmissionForm(request.POST, request.FILES)
        if form.is_valid():
            resident = form.save()
            messages.success(request, f"Admission completed for {resident.name}!")
            return redirect('dashboard')
    else:
        form = ResidentAdmissionForm()
    return render(request, 'hostel/admission.html', {'form': form})

def receipt_view(request, receipt_id):
    receipt = get_object_or_404(MoneyReceipt, pk=receipt_id)
    return render(request, 'hostel/receipt.html', {'receipt': receipt})
