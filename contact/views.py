from django.views.generic import FormView, TemplateView
from django.urls import reverse_lazy
from .forms import ContactForm

class ContactFormView(FormView):
    template_name = 'contact/contact_form.html'
    form_class = ContactForm
    success_url = reverse_lazy('contact:success')

    def form_valid(self, form):
        # You can send an email or save to DB here
        return super().form_valid(form)

class SuccessView(TemplateView):
    template_name = 'contact/success.html'
