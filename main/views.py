from datetime import timedelta
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordResetForm
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.core.paginator import Paginator
from django.utils import timezone

from .forms import LoginForm, RegisterForm
from .models import (
    User, Profile, Book, Genre, Reservation, BorrowedBook,
    SubscriptionPlan, Subscription, Newspaper, Journal,Jamoa,XorazmFarzandi
)

#-Bosh sahifa
def home(request):
    books = Book.objects.all().order_by("-id")[:12]
    newspapers = Newspaper.objects.all().order_by("-id")[:12]
    journals = Journal.objects.all().order_by("-id")[:12]
    jamoa = Jamoa.objects.all()
    context = {
        "books": books,
        "newspapers": newspapers,
        "journals": journals,
        "jamoa": jamoa,
    }
    return render(request, "home.html", context)
from django.shortcuts import render
from .models import Jamoa

# def Jamo(request):
#     jamoa = Jamoa.objects.all()
#     return render(request, "home.html", {"jamoa": jamoa})

# def xorazm_far(request):

# main/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # tekshiruvlar
        if password != confirm_password:
            messages.error(request, "Parollar bir xil emas!")
            return render(request, "auth/register.html")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Bu username allaqachon ishlatilgan!")
            return render(request, "auth/register.html")

        # foydalanuvchini yaratish
        user = User.objects.create_user(
            username=username,
            first_name=first_name,
            last_name=last_name,
            password=password,
        )
        messages.success(request, "Ro‘yxatdan o‘tish muvaffaqiyatli! Endi tizimga kiring.")
        return redirect("login")

    return render(request, "auth/register.html")



#Login
def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user = authenticate(request, username=username, password=password)

            if user:
                login(request, user)
                messages.success(request, "Muvaffaqiyatli kirdingiz!")
                return redirect("books")
            else:
                messages.error(request, "Username yoki parol noto‘g‘ri!")
    else:
        form = LoginForm()
    return render(request, "auth/login.html", {"form": form})


# Logout
def logout_view(request):
    logout(request)
    messages.success(request, "Tizimdan chiqdingiz.")
    return redirect("home")


#Parol tiklash
def password_reset_request(request):
    if request.method == "POST":
        password_reset_form = PasswordResetForm(request.POST)
        if password_reset_form.is_valid():
            email = password_reset_form.cleaned_data["email"]
            users = User.objects.filter(email=email)
            if users.exists():
                for user in users:
                    send_mail(
                        subject="Parolni tiklash",
                        message=f"Salom {user.username}, parolingizni tiklash uchun admin bilan bog‘laning.",
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[user.email],
                    )
                messages.success(request, "Email manzilingizga xabar yuborildi.")
                return redirect("login")
            else:
                messages.error(request, "Bunday email manzil mavjud emas.")
    else:
        password_reset_form = PasswordResetForm()
    return render(request, "auth/password_reset.html", {"form": password_reset_form})

# kitoblar royhati
# 📚 Kitoblar ro‘yxati
def books_view(request):
    print("books view ishladi")
    genre_filter = request.GET.get("genre")
    query = request.GET.get("q")
    # query = request.GET.get("q")
    if query:
        books = Book.objects.filter(title__icontains=query)
    else:
        books = Book.objects.all()

    books = Book.objects.filter(is_available=True)

    # 🔍 Qidiruv
    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(genre__name__icontains=query)
        )

    if genre_filter:
        books = books.filter(genre__name=genre_filter)

    # 📑 Paginator — filtrlardan keyin ishlashi kerak
    paginator = Paginator(books, 4)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    genres = Genre.objects.all()

    return render(request, "books.html", {
        "page_obj": page_obj,
        "genres": genres,
        "query": query,
        "genre_filter": genre_filter,  # template uchun jo‘natamiz
    })

    



# Kitob detali
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, "book_detail.html", {"book": book})

from django.db.models import Q

# def books_view(request):
#     query = request.GET.get("q")  # uusr yozgn matn
#     books = Book.objects.all()

#     if query:
#         books = books.filter(
#             Q(title__icontains=query) | Q(author__icontains=query)
#         )

#     return render(request, "books.html", {"books": books, "query": query})

def newspapers_view(request):
    newspapers = Newspaper.objects.all().order_by("-year", "-issue_number")
    paginator = Paginator(newspapers, 4)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request, "newspapers.html", {"page_obj": page_obj})

def newspaper_detail(request, pk):
    newspaper = get_object_or_404(Newspaper, pk=pk)
    return render(request, "newspaper_detail.html", {"newspaper": newspaper})


#  Jurnallar
def journals_view(request):
    journals = Journal.objects.all().order_by("-year", "-issue_number")
    paginator = Paginator(journals, 2)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request, "journals.html", {"page_obj": page_obj})

def journal_detail(request, pk):
    journal = get_object_or_404(Journal, pk=pk)
    return render(request, "journal_detail.html", {"journal": journal})

from .models import Xizmat

# About
def about_view(request):
    xizmatlar = Xizmat.objects.all()
    return render(request, "about.html", {"xizmatlar": xizmatlar})




# from django.shortcuts import render

# def biz_haqimizda(request):

@login_required
def subscription_plans(request):
    plans = SubscriptionPlan.objects.all()
    return render(request, "subscription_plans.html", {"plans": plans})

@login_required
def subscribe(request, plan_id):
    plan = get_object_or_404(SubscriptionPlan, id=plan_id)
    subscription, _ = Subscription.objects.get_or_create(user=request.user)

    # Hozircha faollashtirmaymiz — "pending" holatda qoldiramiz
    subscription.plan = plan
    subscription.active = False
    subscription.start_date = timezone.now()
    subscription.end_date = None
    subscription.save()

    messages.info(
        request,
        "Iltimos, to‘lovni Zamaxshariy admin orqali amalga oshiring. "
        "Admin tasdiqlaganidan so‘ng obunangiz faollashadi."
    )
    return redirect("subscription_status")

@login_required
def subscription_status(request):
    subscription, _ = Subscription.objects.get_or_create(user=request.user)
    subscription.check_status()
    return render(request, "subscription_status.html", {"subscription": subscription})

# Bron qilish limiti
# def get_user_limit(user):
#     try:
#         subscription = user.subscription
#         if subscription.check_status():
#             return 2 # Obunachi
#     except Subscription.DoesNotExist:
#         pass
#     return 2  # Oddiy foydalanuvchi

def get_user_limit(user):
    """Foydalanuvchi uchun kitob bron qilish limitini qaytaradi"""
    if hasattr(user, "subscription") and user.subscription.active:
        return 5  # Premium foydalanuvchi
    return 2  # Oddiy foydalanuvchi

# Kitobni bron qilish
@login_required
def reserve_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)  # is_available sharti yo‘q

    # Foydalanuvchining allaqachon bron qilgan kitoblari
    active_reservations = Reservation.objects.filter(user=request.user, is_active=True)

    # Limitni aniqlash
    limit = get_user_limit(request.user)
    if active_reservations.count() >= limit:
        messages.error(
            request,
            f"Sizning bron qilish limitigiz tugagan! ({limit} kitob)"
        )
        return redirect("subscription_plans")

    # Yangi bron yaratish
    Reservation.objects.create(user=request.user, book=book)
    book.is_available = False  # agar kitob boshqa foydalanuvchiga berilmasligi kerak bo‘lsa
    book.save()

    messages.success(request, f"✅ {book.title} kitobiga bron qo‘yildi.")
    return redirect("my_reservations")


#  Mening bronlarim
@login_required
def my_reservations(request):
    reservations = Reservation.objects.filter(user=request.user, is_active=True)
    return render(request, "my_reservations.html", {"reservations": reservations})


# Bronni bekor qilish
@login_required
def cancel_reservation(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id, user=request.user, is_active=True)
    reservation.is_active = False
    reservation.book.is_available = True
    reservation.book.save()
    reservation.save()
    messages.success(request, f"❌ {reservation.book.title} broningiz bekor qilindi.")
    return redirect("my_reservations")


#  Olingan kitoblar
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import BorrowedBook

@login_required
def borrowed_books(request):
    borrowed = BorrowedBook.objects.filter(reservation__user=request.user)

    # Jarimalarni yangilab chiqish
    for b in borrowed:
        b.calculate_fine()

    return render(request, "borrowed_books.html", {"borrowed": borrowed})

#  Profil
@login_required
def profile_view(request):
    user = request.user
    now = timezone.now()

    subscription = Subscription.objects.filter(user=user).order_by("-end_date").first()
    if subscription:
        subscription.check_status()

    is_subscriber = bool(subscription and subscription.active)

    reservations = Reservation.objects.filter(user=user, is_active=True).select_related("book").order_by("-reserved_at")
    history = Reservation.objects.filter(user=user, is_active=False).select_related("book").order_by("-reserved_at")

    warning = None
    if subscription and subscription.end_date:
        delta = subscription.end_date - now
        if timedelta(days=0) < delta <= timedelta(days=3):
            warning = f"⚠️ Diqqat! Obunangiz {subscription.end_date.strftime('%d.%m.%Y %H:%M')} da tugaydi."

    context = {
        "user": user,
        "subscription": subscription,
        "is_subscriber": is_subscriber,
        "reservations": reservations,
        "history": history,
        "warning": warning,
    }
    return render(request, "profile.html", context)



def xorazm_farzandlari_view(request):
    ijodkorlar = XorazmFarzandi.objects.all().order_by("birth_year")
    return render(request, "xorazm_farzandlari.html", {"ijodkorlar": ijodkorlar})



