from django.core.management import call_command
from django.core.management.base import BaseCommand

from apps.payments.services import expire_stale_orders


class Command(BaseCommand):
    help = "Reconcile M-Pesa payments, then cancel expired unpaid orders and release stock."

    def handle(self, *args, **options):
        call_command("reconcile_payments")
        count = expire_stale_orders()
        self.stdout.write(f"Cancelled {count} expired unpaid order(s).")
