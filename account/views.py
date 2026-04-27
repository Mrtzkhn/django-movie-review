from django.contrib.auth import login, authenticate, logout
from django.http import Http404
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import User
from .form import RegisterForm, UpdateInfoForm, UpdatePasswordForm


def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            # Check if the user exists
            user = User.objects.get(username=username)

            # Try to authenticate the user
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                # If the username exists, but authentication fails, it's likely a wrong password
                messages.error(request, 'Incorrect password. Please try again.')
                return redirect('login')

        except User.DoesNotExist:
            # Username does not exist
            messages.error(request, 'Username does not exist. Please register.')

    return render(request, 'login.html')


def logout_user(request):
    logout(request)
    return redirect('home')


def register_user(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "You're successfully registered.")
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {"form": form})


@login_required
def change_password(request, username):
    try:
        user = User.objects.get(username=username)

    except User.DoesNotExist:
        raise Http404("Resource not found")

    if request.user != user:
        messages.error(request, 'You can not user another username')
        return redirect('user_detail', username=request.user.username)

    if request.method == 'POST':
        form = UpdatePasswordForm(user=user, data=request.POST)
        if form.is_valid():
            user = form.save()  # Save the new password
            messages.success(request, 'Your password was successfully updated!')
            return redirect('login')
    else:
        form = UpdatePasswordForm(user=user)

    return render(request, 'updatePassword.html', {'form': form})


@login_required
def update_user(request, username):
    try:
        user = User.objects.get(username=username)

    except User.DoesNotExist:
        raise Http404("Resource not found")

    if request.user != user:
        messages.error(request, 'You can not user another username')
        return redirect('user_detail', username=request.user.username)

    if request.method == 'POST':
        form = UpdateInfoForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, "Your info is successfully updated.")
            return redirect('user_detail', username)
    else:
        form = UpdateInfoForm(instance=user)

    return render(request, 'updateInfo.html', {"form": form})


@login_required
def user_detail(request, username):
    try:
        user = User.objects.get(username=username)

    except User.DoesNotExist:
        raise Http404("Resource not found")

    if request.user != user:
        messages.error(request, 'You can not user another username')
        return redirect('user_detail', username=request.user.username)

    return render(request, 'user_detail.html', {'user': user})


@login_required
def delete_account(request):
    user = request.user

    if request.method == 'POST':
        user.delete()
        return redirect('home')
