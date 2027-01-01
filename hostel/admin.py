from django.contrib import admin
from .models import Room, Resident, MoneyReceipt, Expense

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_no', 'capacity', 'rent_per_bed')
    search_fields = ('room_no',)

@admin.register(Resident)
class ResidentAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'room', 'rent_due', 'amount_paid', 'balance', 'status', 'join_date')
    list_filter = ('room', 'agreed_to_terms')
    search_fields = ('name', 'phone', 'father_name')

@admin.register(MoneyReceipt)
class MoneyReceiptAdmin(admin.ModelAdmin):
    list_display = ('receipt_no', 'resident', 'for_month', 'amount', 'date')
    search_fields = ('resident__name', 'for_month')

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('date', 'category', 'description', 'amount')
    list_filter = ('category', 'date')
    search_fields = ('description',)