from django.contrib import admin
from .models import (
    Profile, Genre, Book, Reservation, BorrowedBook,
    Newspaper, Journal, SubscriptionPlan, Subscription,
    Jamoa, XorazmFarzandi, Xizmat
)


# 📌 Profillar
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "middle_name", "phone")
    search_fields = ("user__username", "middle_name", "phone")
    verbose_name = "Profil"
    verbose_name_plural = "Profillar"


# 📚 Janr
@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    verbose_name = "Janr"
    verbose_name_plural = "Janrlar"


# 📚 Kitoblar
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "genre", "is_available")
    list_filter = ("genre", "is_available")
    search_fields = ("title", "author")
    verbose_name = "Kitob"
    verbose_name_plural = "Kitoblar"


# 📌 Bron qilingan kitoblar
@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("user", "book", "reserved_at", "expires_at", "is_active")
    list_filter = ("is_active", "expires_at")
    search_fields = ("user__username", "book__title")
    verbose_name = "Bron"
    verbose_name_plural = "Bronlar"


# 📌 Olingan kitoblar
@admin.register(BorrowedBook)
class BorrowedBookAdmin(admin.ModelAdmin):
    list_display = ("reservation", "borrowed_at", "due_date", "returned", "fine_amount")
    list_filter = ("returned", "due_date")
    search_fields = ("reservation__user__username", "reservation__book__title")
    verbose_name = "Olingan kitob"
    verbose_name_plural = "Olingan kitoblar"


# 📰 Gazetalar
@admin.register(Newspaper)
class NewspaperAdmin(admin.ModelAdmin):
    list_display = ("name", "year", "issue_number")
    list_filter = ("year",)
    search_fields = ("name",)
    verbose_name = "Gazeta"
    verbose_name_plural = "Gazetalar"


# 📖 Jurnallar
@admin.register(Journal)
class JournalAdmin(admin.ModelAdmin):
    list_display = ("name", "year", "issue_number")
    list_filter = ("year",)
    search_fields = ("name",)
    verbose_name = "Jurnal"
    verbose_name_plural = "Jurnallar"


# 📌 Obuna rejasi
@admin.register(SubscriptionPlan)
class SubscriptionPlanAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "duration_days")
    search_fields = ("name",)
    verbose_name = "Obuna rejasi"
    verbose_name_plural = "Obuna rejalar"


# 📌 Obunalar
@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ("user", "plan", "start_date", "end_date", "active")
    list_filter = ("active", "plan")
    search_fields = ("user__username",)
    verbose_name = "Obuna"
    verbose_name_plural = "Obunalar"


# 👥 Jamoa
@admin.register(Jamoa)
class JamoaAdmin(admin.ModelAdmin):
    list_display = ("ism_fam", "Mansabi")
    search_fields = ("ism_fam", "Mansabi")
    verbose_name = "Jamoa a'zosi"
    verbose_name_plural = "Jamoa"


# 🌟 Xorazm farzandlari
@admin.register(XorazmFarzandi)
class XorazmFarzandiAdmin(admin.ModelAdmin):
    list_display = ("full_name", "birth_year", "death_year")
    search_fields = ("full_name",)
    verbose_name = "Xorazm farzandi"
    verbose_name_plural = "Xorazm farzandlari"


# ⚙️ Xizmatlar
@admin.register(Xizmat)
class XizmatAdmin(admin.ModelAdmin):
    list_display = ("nomi",)
    search_fields = ("nomi",)
    verbose_name = "Xizmat"
    verbose_name_plural = "Xizmatlar"
