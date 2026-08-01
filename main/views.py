from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .models import Habit, HabitLog

@login_required
def habit_dashboard(request):
    habits = Habit.objects.filter(user=request.user)
    today = timezone.localdate()
    
    habit_data = []
    for habit in habits:
        log, created = HabitLog.objects.get_or_create(habit=habit, date=today)
        habit_data.append({
            'habit': habit,
            'completed': log.completed
        })
        
    context = {"habit_data": habit_data}
    return render(request, "main/dashboard.html", context)

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})


@login_required
def create_habit(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        if title:
            Habit.objects.create(
                user=request.user,
                title=title,
                description=description
            )
            return redirect("dashboard")
    return render(request, "main/create_habit.html")

@login_required
def delete_habit(request, habit_id):
    habit = get_object_or_404(Habit, id=habit_id, user=request.user)
    habit.delete()
    return redirect("dashboard")

@login_required
def toggle_habit(request, habit_id):
    habit = get_object_or_404(Habit, id=habit_id, user=request.user)
    today = timezone.localdate()
    
    log, created = HabitLog.objects.get_or_create(habit=habit, date=today)
    log.completed = not log.completed
    log.save()
    
    return redirect('dashboard')

def custom_logout(request):
    logout(request)
    return redirect('/accounts/login/')