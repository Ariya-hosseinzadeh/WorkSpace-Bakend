from django.db import models
from django.utils import timezone

from User.models import UserCustom


class Plan(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    interval = models.CharField(max_length=20, choices=[("month", "Monthly"), ("year", "Yearly")])
    max_projects = models.PositiveIntegerField(default=5)
    max_members = models.PositiveIntegerField(default=5)

    def __str__(self):
        return f"{self.name} ({self.price}$/{self.interval})"


class Subscription(models.Model):
    workspace = models.ForeignKey(
        "WorkSpace.WorkSpace",
        on_delete=models.CASCADE,
        related_name="subscriptions"
    )
    plan = models.ForeignKey(Plan, on_delete=models.PROTECT, related_name="subscriptions")
    start_date = models.DateTimeField(default=timezone.now)
    end_date = models.DateTimeField()
    is_active = models.BooleanField(default=True)
    auto_renew = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.workspace.name} - {self.plan.name}"


class Invoice(models.Model):
    subscription = models.ForeignKey(
        Subscription,
        on_delete=models.CASCADE,
        related_name="invoices"
    )
    issue_date = models.DateTimeField(default=timezone.now)
    paid = models.BooleanField(default=False)
    payment_date = models.DateTimeField(null=True, blank=True)
    transaction_id = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "Pending"),
            ("paid", "Paid"),
            ("failed", "Failed"),
            ("cancelled", "Cancelled"),
        ],
        default="pending",
    )

    plan_name = models.CharField(max_length=50)  # snapshot از زمان صدور
    plan_price = models.DecimalField(max_digits=8, decimal_places=2)
    def __str__(self):
        return f"Invoice #{self.id} - {self.subscription.workspace.name} ({self.status})"



class Wallet(models.Model):
    user = models.OneToOneField(
        UserCustom,
        on_delete=models.CASCADE,
        related_name="wallet"
    )
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    currency = models.CharField(max_length=10, default="IRR")  # یا USD
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.balance} {self.currency}"





class Transaction(models.Model):
    TRANSACTION_TYPES = (
        ("DEPOSIT", "Deposit"),      # شارژ کیف پول
        ("WITHDRAW", "Withdraw"),    # برداشت (مثلاً پرداخت اشتراک)
    )

    wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE, related_name="transactions")
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(default=timezone.now)
    description = models.TextField(blank=True, null=True)
    related_invoice = models.ForeignKey('Invoice', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.wallet.user.username} - {self.transaction_type} {self.amount}"

