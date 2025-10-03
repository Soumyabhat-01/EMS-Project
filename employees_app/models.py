from django.db import models
from django.conf import settings  # To get AUTH_USER_MODEL if extended

# ----------------------------
# 1. Department Model
# ----------------------------
class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Departments"
        ordering = ['name']

    def __str__(self):
        return self.name

# ----------------------------
# 2. Company Model
# ----------------------------
class Company(models.Model):
    name = models.CharField(max_length=255, unique=True)
    address = models.TextField(blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(max_length=255, unique=True, blank=True, null=True)
    website = models.URLField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Companies"
        ordering = ['name']

    def __str__(self):
        return self.name

# ----------------------------
# 3. MasterData Model
# ----------------------------
class MasterData(models.Model):
    CATEGORY_CHOICES = [
        ('Designation', 'Designation'),
        ('Location', 'Location'),
        ('EmployeeType', 'Employee Type'),
        ('Gender', 'Gender'),
        ('MaritalStatus', 'Marital Status'),
        # Add more categories if needed
    ]
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    value = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('category', 'value')
        verbose_name_plural = "Master Data"
        ordering = ['category', 'value']

    def __str__(self):
        return f"{self.category}: {self.value}"

# ----------------------------
# 4. Employee Model
# ----------------------------
class Employee(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        help_text="User account associated with this employee (optional)"
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=255, unique=True, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)

    gender = models.ForeignKey(
        MasterData, on_delete=models.SET_NULL, null=True,
        limit_choices_to={'category': 'Gender'},
        related_name='employees_gender'
    )
    designation = models.ForeignKey(
        MasterData, on_delete=models.SET_NULL, null=True,
        limit_choices_to={'category': 'Designation'},
        related_name='employees_designation'
    )
    employee_type = models.ForeignKey(
        MasterData, on_delete=models.SET_NULL, null=True,
        limit_choices_to={'category': 'EmployeeType'},
        related_name='employees_employee_type'
    )
    marital_status = models.ForeignKey(
        MasterData, on_delete=models.SET_NULL, null=True, blank=True,
        limit_choices_to={'category': 'MaritalStatus'},
        related_name='employees_marital_status'
    )
    location = models.ForeignKey(
        MasterData, on_delete=models.SET_NULL, null=True,
        limit_choices_to={'category': 'Location'},
        related_name='employees_location'
    )

    department = models.ForeignKey(
        Department, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='employees'
    )
    company = models.ForeignKey(
        Company, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='employees'
    )

    date_of_joining = models.DateField()
    salary = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Employees"
        ordering = ['first_name', 'last_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.designation})"
