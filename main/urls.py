from django.urls import path
from . import views

urlpatterns = [
    path("", views.habit_dashboard, name="dashboard"),
    path("register/", views.register, name="register"),
    path("habit/add/", views.create_habit, name="create_habit"),
    path("habit/delete/<int:habit_id>/", views.delete_habit, name="delete_habit"),
    path("habit/toggle/<int:habit_id>/", views.toggle_habit, name="toggle_habit"),
    path('habit/<int:habit_id>/toggle/', views.toggle_habit, name='toggle_habit'),
]