from django.core.mail import send_mail
from django.utils import timezone
from datetime import timedelta
from .models import BorrowedBook


def send_due_notifications():
    tomorrow = timezone.now() + timedelta(days=1)
    borrowed_books = BorrowedBook.objects.filter(due_date__date=tomorrow.date(), returned=False)

    for b in borrowed_books:
        send_mail(
            "Kitob muddat ogohlantirishi",
            f"Assalomu alaykum, «{b.reservation.book.title}» kitobini qaytarish muddati ertaga tugaydi.",
            "admin@library.uz",
            [b.reservation.user.email],
            fail_silently=True,
        )
