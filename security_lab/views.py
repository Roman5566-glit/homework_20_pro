from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpRequest, HttpResponse


def register_view(request: HttpRequest) -> HttpResponse:
    """Handles secure user registration with CSRF protection and validation"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'security_lab/register.html', {'form': form})

def logout_view(request: HttpRequest) -> HttpResponse:
    """Handles secure user logout"""
    logout(request)
    return redirect('login')

def xss_demo_view(request: HttpRequest) -> HttpResponse:
    """Demonstrates XSS protection. Django templates escape content by default"""
    user_input = request.GET.get('name', 'Guest')
    return render(request, 'security_lab/xss_demo.html', {'user_input': user_input})
