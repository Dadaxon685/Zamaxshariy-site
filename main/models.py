from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
import datetime


# 📌 Foydalanuvchi profili
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    middle_name = models.CharField(max_length=30, blank=True, null=True, verbose_name="Otasining ismi")
    phone = models.CharField(max_length=13, verbose_name="Telefon raqami", blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} profili"

    class Meta:
        verbose_name = "Foydalanuvchi profili"
        verbose_name_plural = "Foydalanuvchi profillari"


# 📚 Janr modeli
class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Janr")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Janr"
        verbose_name_plural = "Janrlar"


# 📚 Kitoblar modeli
class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Kitob nomi")
    author = models.CharField(max_length=200, verbose_name="Muallif")
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, null=True, verbose_name="Janr")
    cover = models.ImageField(upload_to="books/", null=True, blank=True, verbose_name="Muqova")
    description = models.TextField(default="Ma'lumot mavjud emas", verbose_name="Tavsif")
    is_available = models.BooleanField(default=True, verbose_name="Mavjud")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Kitob"
        verbose_name_plural = "Kitoblar"


# 📌 Jamoa modeli
class Jamoa(models.Model):
    ism_fam = models.CharField(max_length=200, verbose_name="Ismi va familiyasi")
    Mansabi = models.CharField(max_length=200, verbose_name="Lavozimi")
    rasmi = models.ImageField(upload_to="jamoa/", null=True, blank=True, verbose_name="Rasmi")

    def __str__(self):
        return self.ism_fam

    class Meta:
        verbose_name = "Jamoa a’zosi"
        verbose_name_plural = "Jamoa"


# 📌 Bron qilish uchun funksiya
def default_reservation_expiry():
    return timezone.now() + timedelta(days=3)


# 📌 Bron qilish modeli
class Reservation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reservations", verbose_name="Foydalanuvchi")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="reservations", verbose_name="Kitob")
    reserved_at = models.DateTimeField(auto_now_add=True, verbose_name="Bron qilingan vaqt")
    expires_at = models.DateTimeField(default=default_reservation_expiry, verbose_name="Tugash vaqti")
    is_active = models.BooleanField(default=True, verbose_name="Faolmi")

    def is_expired(self):
        if self.is_active and timezone.now() > self.expires_at:
            self.is_active = False
            self.book.is_available = True
            self.book.save()
            self.save()
        return not self.is_active

    def cancel(self):
        if self.is_active:
            self.is_active = False
            self.book.is_available = True
            self.book.save()
            self.save()

    def __str__(self):
        return f"{self.user.username} - {self.book.title}"

    class Meta:
        verbose_name = "Bron"
        verbose_name_plural = "Bronlar"


# 📌 Olingan kitoblar
def default_due_date():
    return timezone.now().date() + datetime.timedelta(days=15)


class BorrowedBook(models.Model):
    reservation = models.ForeignKey("Reservation", on_delete=models.CASCADE, related_name="borrowed_books", verbose_name="Bron")
    borrowed_at = models.DateTimeField(auto_now_add=True, verbose_name="Olingan vaqt")
    due_date = models.DateField(default=default_due_date, verbose_name="Topshirish sanasi")
    returned = models.BooleanField(default=False, verbose_name="Qaytarilganmi")
    fine_amount = models.DecimalField(max_digits=8, decimal_places=2, default=0.00, verbose_name="Jarima miqdori")

    def calculate_fine(self):
        if not self.returned:
            overdue_days = (timezone.now().date() - self.due_date).days
            if overdue_days > 0:
                self.fine_amount = overdue_days * 1000  # Har kuniga 1000 so‘m
                self.save()
        return self.fine_amount

    def __str__(self):
        return f"{self.reservation.user.username} - {self.reservation.book.title}"

    class Meta:
        verbose_name = "Olingan kitob"
        verbose_name_plural = "Olingan kitoblar"


# 📰 Gazetalar modeli
class Newspaper(models.Model):
    name = models.CharField(max_length=255, verbose_name="Gazeta nomi")
    year = models.PositiveIntegerField(verbose_name="Yili")
    issue_number = models.CharField(max_length=50, verbose_name="Soni")
    cover = models.ImageField(upload_to='newspapers/', blank=True, null=True, verbose_name="Muqova")

    def __str__(self):
        return f"{self.name} - {self.year}, {self.issue_number}"

    class Meta:
        verbose_name = "Gazeta"
        verbose_name_plural = "Gazetalar"


# 📖 Jurnallar modeli
class Journal(models.Model):
    name = models.CharField(max_length=255, verbose_name="Jurnal nomi")
    year = models.PositiveIntegerField(verbose_name="Yili")
    issue_number = models.CharField(max_length=50, verbose_name="Soni")
    cover = models.ImageField(upload_to='journals/', blank=True, null=True, verbose_name="Muqova")

    def __str__(self):
        return f"{self.name} - {self.year}, {self.issue_number}"

    class Meta:
        verbose_name = "Jurnal"
        verbose_name_plural = "Jurnallar"


# 📌 Obuna rejasi
class SubscriptionPlan(models.Model):
    PLAN_CHOICES = (
        ("monthly", "Oylik obuna"),
        ("yearly", "Yillik obuna"),
    )
    name = models.CharField(max_length=20, choices=PLAN_CHOICES, unique=True, verbose_name="Obuna turi")
    price = models.PositiveIntegerField(verbose_name="Narxi")
    duration_days = models.PositiveIntegerField(verbose_name="Davomiyligi (kun)")

    def __str__(self):
        return f"{self.get_name_display()} - {self.price} so‘m"

    class Meta:
        verbose_name = "Obuna rejasi"
        verbose_name_plural = "Obuna rejalar"


# 📌 Obuna
class Subscription(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="subscription", verbose_name="Foydalanuvchi")
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Reja")
    start_date = models.DateTimeField(default=timezone.now, verbose_name="Boshlanish sanasi")
    end_date = models.DateTimeField(null=True, blank=True, verbose_name="Tugash sanasi")
    active = models.BooleanField(default=False, verbose_name="Faolmi")

    def activate(self, plan: SubscriptionPlan):
        """Obunani faollashtirish"""
        self.plan = plan
        self.start_date = timezone.now()
        self.end_date = timezone.now() + timedelta(days=plan.duration_days)
        self.active = True
        self.save()

    def check_status(self):
        """Obuna muddati tugaganmi yoki yo‘q"""
        if self.end_date and timezone.now() > self.end_date:
            self.active = False
            self.save()
        return self.active

    def __str__(self):
        return f"{self.user.username} → {self.plan} ({'Aktiv' if self.active else 'Tugagan'})"

    class Meta:
        verbose_name = "Obuna"
        verbose_name_plural = "Obunalar"


# 📌 Xorazm farzandi
class XorazmFarzandi(models.Model):
    full_name = models.CharField(max_length=200, verbose_name="Ijodkor ismi va familyasi")
    birth_year = models.PositiveIntegerField(verbose_name="Tug‘ilgan yili")
    death_year = models.PositiveIntegerField(null=True, blank=True, verbose_name="Vafot etgan yili")
    photo = models.ImageField(upload_to="xorazm_farzandlari/", verbose_name="Ijodkor rasmi")
    biography = models.TextField(verbose_name="Hayoti va ijodi haqida")

    def __str__(self):
        return self.full_name

    def get_life_years(self):
        if self.death_year:
            return f"{self.birth_year} - {self.death_year}"
        return f"{self.birth_year} - hozirgi vaqtgacha"

    class Meta:
        verbose_name = "Xorazm farzandi"
        verbose_name_plural = "Xorazm farzandlari"


# 📌 Xizmatlar
class Xizmat(models.Model):
    nomi = models.CharField(max_length=255, verbose_name="Xizmat nomi")
    tavsif = models.TextField(verbose_name="Xizmat tavsifi")
    rasm1 = models.ImageField(upload_to="xizmatlar/", blank=True, null=True, verbose_name="Rasm 1")
    rasm2 = models.ImageField(upload_to="xizmatlar/", blank=True, null=True, verbose_name="Rasm 2")
    rasm3 = models.ImageField(upload_to="xizmatlar/", blank=True, null=True, verbose_name="Rasm 3")

    def __str__(self):
        return self.nomi

    class Meta:
        verbose_name = "Xizmat"
        verbose_name_plural = "Xizmatlar"
