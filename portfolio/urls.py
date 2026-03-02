from django.urls import path
from . import views

urlpatterns = [
    path('', views.tip_calculator, name='tip_calculator'),  # Root URL shows tip calculator
    path('projects/', views.project_list, name='project_list'),  # Optional: move project list to /projects/
]