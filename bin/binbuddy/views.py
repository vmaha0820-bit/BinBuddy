from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .models import CustomUser
from .forms import ContactForm,RegisterForm
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import AnonymousUser
from django.contrib.sessions.backends.db import SessionStore
from django.contrib.auth.decorators import login_required


def front_view(request):
    return render(request, 'front.html')

def awareness(request):
    return render(request, 'awareness.html')

def home_view(request):
    return render(request, 'project.html')



def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            # Save the user
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])  # Hash the password before saving
            user.save()
            
            # Log the user in after registration
            login(request, user)
            
            # Redirect to a page after registration (e.g., home page)
            return redirect('home')  # Or another page based on your needs
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user = CustomUser.objects.get(email=email)
            if user.check_password(password):  # Check hashed password
                login(request, user)
                return redirect('home')
            else:
                # Handle incorrect password
                pass
        except CustomUser.DoesNotExist:
            # Handle user not found
            pass

    return render(request, 'login.html')


def profile_view(request):
    user_id = request.session.get('user_id')
    if user_id:
        user = CustomUser.objects.get(id=user_id)
        return render(request, 'project.html', {'user': user})
    return redirect('login')


def logout_view(request):
    return render(request, 'front.html')

def biodegradable_view(request):
    return render(request, 'Biodegradable.html')

def biocalc_view(request):
    return render(request, 'biocalc.html')

def nonbiodegradable_view(request):
    return render(request, 'Non-Biodegradable.html')

def nonbiocalc_view(request):
    return render(request, 'nonbiocalc.html')


def hazardous_pickup_view(request):
    return render(request, 'Hazardous.html')



def hazbiocalc_view(request):
    return render(request, 'hazcalc.html')



from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings
from .models import ContactMessage  # Import the model

def contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Save the message to the database
        contact_message = ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )

        # Compose email content
        subject = "Thank you for contacting BinBuddy!"
        user_message = f"Hi {name},\n\nThanks for reaching out to BinBuddy. We’ve received your message:\n\n\"{message}\"\n\nWe’ll get back to you shortly.\n\nBest,\n Clean India Green India,\nBinBuddy Team"

        # Send email to user
        send_mail(
            subject,
            user_message,
            settings.EMAIL_HOST_USER,  # From
            [email],                   # To user
            fail_silently=False,
        )

        # Optional: send email to admin as well
        admin_subject = f"New Contact Message from {name}"
        admin_message = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"
        send_mail(
            admin_subject,
            admin_message,
            settings.EMAIL_HOST_USER,
            [settings.EMAIL_HOST_USER],  # To admin
            fail_silently=False,
        )

        messages.success(request, "Your message has been sent successfully!")
        return redirect('front')

    return render(request, 'front.html')


def paymentbio(request):
    return render(request,'paymentbio.html')

def paymentnonbio(request):
    return render(request,'paymentnonbio.html')

def paymenthaz(request):
    return render(request,'paymenthaz.html')