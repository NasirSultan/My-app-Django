from django.urls import path
from .views import ContactFormView, SuccessView

app_name = 'contact'

urlpatterns = [
    path('', ContactFormView.as_view(), name='form'),
    path('success/', SuccessView.as_view(), name='success'),
]
