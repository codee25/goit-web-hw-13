from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import redirect, render


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            return redirect('users:login') # Додай users: перед login
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})

def loginuser(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect(to='quotes:root')
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {'form': form})

def logoutuser(request):
    logout(request)
    return redirect(to='quotes:root')