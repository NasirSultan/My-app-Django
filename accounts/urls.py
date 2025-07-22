# accounts/urls.py

from django.urls import path
from .views import RegisterView, LoginView, LogoutView, ProtectedView

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view()),
    path('protected/', ProtectedView.as_view()),
]
