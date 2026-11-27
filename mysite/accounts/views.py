from django.contrib.auth import login
from django.shortcuts import redirect, render

from .forms import SignUpForm


def landing_page(request):
    return render(request, 'accounts/landing.html')


def signup_page(request):
    if request.user.is_authenticated:
        return redirect('task_list')

    form = SignUpForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)  # log the new user straight in
        return redirect('task_list')
    return render(request, 'accounts/signup.html', {'form': form})
