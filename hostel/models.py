from django.db import models
from django.core.validators import FileExtensionValidator


class Room(models.Model):
    room_no = models.CharField(max_length=10, unique=True)
    capacity = models.IntegerField(default=2)
    rent_per_bed = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"Room {self.room_no} (₹{self.rent_per_bed})"


class Resident(models.Model):
    # Basic & Hostel Details
    name = models.CharField(max_length=100)
    dob = models.DateField(null=True, blank=True, verbose_name="Date of Birth")
    residential_address = models.TextField(blank=True)
    father_name = models.CharField(max_length=100, blank=True)
    father_mobile = models.CharField(max_length=15, blank=True)
    mother_name = models.CharField(max_length=100, blank=True)
    mother_mobile = models.CharField(max_length=15, blank=True)
    phone = models.CharField(max_length=15, verbose_name="Personal Mobile No")
    email = models.EmailField(blank=True)
    identity_proof = models.FileField(
        upload_to='id_proofs/',
        blank=True,
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'pdf'])],
        help_text="Upload ID proof as JPG, PNG, or PDF"
    )
    nationality = models.CharField(max_length=50, default="Indian")
    agreed_to_terms = models.BooleanField(default=False)

    # Room & Fee Details
    room = models.ForeignKey(Room, on_delete=models.SET_NULL, null=True, blank=True, related_name='residents')
    rent_due = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    amount_paid = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    join_date = models.DateField(auto_now_add=True)

    @property
    def balance(self):
        return self.rent_due - self.amount_paid

    @property
    def status(self):
        if self.balance <= 0:
            return "Paid"
        elif self.amount_paid > 0:
            return "Pending"
        return "Overdue"

    def __str__(self):
        return f"{self.name} - Room {self.room.room_no if self.room else 'N/A'}"


class MoneyReceipt(models.Model):
    receipt_no = models.AutoField(primary_key=True)
    resident = models.ForeignKey(Resident, on_delete=models.CASCADE, related_name='receipts')
    guardian_name = models.CharField(max_length=100)
    for_month = models.CharField(max_length=50, help_text="e.g., January 2027")
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    amount_in_words = models.CharField(max_length=255)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Receipt #{self.receipt_no} - {self.resident.name} (₹{self.amount})"


class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('Mess/Groceries', 'Mess/Groceries'),
        ('Electricity', 'Electricity'),
        ('Wi-Fi', 'Wi-Fi'),
        ('Staff Salary', 'Staff Salary'),
        ('Maintenance', 'Maintenance'),
        ('Other', 'Other'),
    ]
    date = models.DateField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.category}: ₹{self.amount} ({self.date})"


