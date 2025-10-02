from django.urls import path
from . import views
from .views import login_view, logout_view, password_reset_request,newspapers_view
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name="home"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("password_reset/", password_reset_request, name="password_reset"),
    path("register/", views.register_view, name="register"),

    # 🔥 faqat bitta books/ path bo‘lsin
    path("books/", views.books_view, name="books"),
    path("books/<int:pk>/", views.book_detail, name="book_detail"),

    path("books/<int:book_id>/reserve/", views.reserve_book, name="reserve_book"),
    path("borrowed/", views.borrowed_books, name="borrowed_books"),
    path('newspapers/', views.newspapers_view, name='newspapers'),
    path("newspapers/<int:pk>/", views.newspaper_detail, name="newspaper_detail"),
    path('journals/', views.journals_view, name='journals'),
    path("journals/<int:pk>/", views.journal_detail, name="journal_detail"),
    path('about/', views.about_view, name='about'),

    path("subscriptions/", views.subscription_plans, name="subscription_plans"),
    path("subscribe/<int:plan_id>/", views.subscribe, name="subscribe"),
    path("subscription/status/", views.subscription_status, name="subscription_status"),

    path('reservations/', views.my_reservations, name='my_reservations'),
    path('reserve/<int:book_id>/', views.reserve_book, name='reserve_book'),
    path('cancel/<int:reservation_id>/', views.cancel_reservation, name='cancel_reservation'),
    path("profile/", views.profile_view, name="profile"),

    # password reset urls
    path("password_reset/", auth_views.PasswordResetView.as_view(), name="password_reset"),
    path("password_reset/done/", auth_views.PasswordResetDoneView.as_view(), name="password_reset_done"),
    path("reset/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(), name="password_reset_confirm"),
    path("reset/done/", auth_views.PasswordResetCompleteView.as_view(), name="password_reset_complete"),
    path("xorazm-farzandlari/", views.xorazm_farzandlari_view, name="xorazm_farzandlari"),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)