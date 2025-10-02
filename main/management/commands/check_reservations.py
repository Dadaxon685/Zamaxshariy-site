from django.core.management.base import BaseCommand
from main.models import Reservation, BorrowedBook
from django.utils import timezone


class Command(BaseCommand):
    help = "Bron va qarzdorlikni tekshirish"

    def handle(self, *args, **options):
        now = timezone.now()

        # Bron muddati tugaganini tekshirish
        for res in Reservation.objects.filter(is_active=True, expires_at__lt=now):
            res.book.is_available = True
            res.book.save()
            res.is_active = False
            res.save()
            self.stdout.write(self.style.WARNING(f"Bron muddati tugadi: {res.book.title}"))

        # Jarima hisoblash
        for borrowed in BorrowedBook.objects.filter(returned=False):
            borrowed.calculate_fine()
            if borrowed.fine_amount > 0:
                self.stdout.write(self.style.ERROR(f"Jarima mavjud: {borrowed.reservation.book.title} → {borrowed.fine_amount} so‘m"))
