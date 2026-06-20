from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required

from .models import Task
from .forms import UserForm, AuthForm, TaskForm


# -------------------------
# REGISTER
# -------------------------
def registerPage(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserForm()

    return render(request, 'auth/register.html', {
        'form': form,
        'title': 'Register Your Account',
        'btn': 'Register'
    })


# -------------------------
# LOGIN
# -------------------------
def loginPage(request):
    if request.method == 'POST':
        form = AuthForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthForm()

    return render(request, 'auth/login.html', {
        'form': form,
        'title': 'Login Your Account',
        'btn': 'Login'
    })


# -------------------------
# LOGOUT
# -------------------------
def logoutPage(request):
    logout(request)
    return redirect('login')


# -------------------------
# DASHBOARD
# -------------------------
@login_required(login_url='/login/')
def dashboard(request):
    tasks = Task.objects.filter(user=request.user)

    return render(request, "tasks/dashboard.html", {
        "tasks": tasks
    })


# -------------------------
# CREATE TASK
# -------------------------
@login_required
def create_task(request):
    form = TaskForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        task = form.save(commit=False)
        task.user = request.user
        task.save()
        return redirect("dashboard")

    return render(request, "tasks/create_task.html", {
        "form": form
    })


# -------------------------
# TASK DETAIL
# -------------------------
@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)

    return render(request, "tasks/task_detail.html", {
        "task": task
    })


# -------------------------
# UPDATE TASK
# -------------------------
@login_required
def update_task(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)
    form = TaskForm(request.POST or None, instance=task)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("task-detail", pk=task.id)

    return render(request, "tasks/update_task.html", {
        "form": form,
        "task": task
    })


# -------------------------
# DELETE TASK
# -------------------------
@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)

    if request.method == "POST":
        task.delete()
        return redirect("dashboard")

    return render(request, "tasks/delete_task.html", {
        "task": task
    })


# -------------------------
# TOGGLE TASK STATUS
# -------------------------
@login_required
def toggle_status(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)

    task.completed = not task.completed
    task.save()

    return redirect('dashboard')


# -------------------------
# PROFILE
# -------------------------
@login_required
def profile(request):
    return render(request, "tasks/profile.html")