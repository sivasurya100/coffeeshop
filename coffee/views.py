#from django.shortcuts import render
#from django.http import HttpResponse
#from .models import Coffee


#def home(request):
    # coffee = Coffee.objects.all
    # return render(request, 'home.html', {'coffee': coffee})

#def menu(request):
     #return render(request, 'menu.html')

#def contact(request):
    # return render(request, 'contact.html')

#def menu(request):
    #coffee_list = Coffee.objects.all()
 #   return render(request, 'menu.html', {'coffee_list': coffee_list})

from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from .models import Coffee
from django import forms


# ---- Contact Form ----
class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label="Your Name")
    email = forms.EmailField(label="Email Address")
    message = forms.CharField(widget=forms.Textarea, label="Message")


def home(request):
    coffee = Coffee.objects.all()
    return render(request, 'home.html', {'coffee': coffee})


def menu(request):
    coffee_list = Coffee.objects.all()
    return render(request, 'menu.html', {'coffee_list': coffee_list})


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            subject = f"New Contact from {name}"
            body = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"

            send_mail(
                subject,
                body,
                settings.EMAIL_HOST_USER,   # from
                [settings.EMAIL_HOST_USER], # to
                fail_silently=False,
            )

            return render(request, 'contact.html', {
                'form': ContactForm(),
                'success': True
            })
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})





