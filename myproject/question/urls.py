from django.urls import path
from . import views

urlpatterns = [
  path('questions/', views.question_list, name='question-list'),
  path('questions/<int:pk>/', views.question_detail, name='question-detail'),
  path('questions/<int:pk>/choices/', views.question_choices, name='question-choices'),
]