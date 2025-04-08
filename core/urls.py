from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Home view (requires login)
    path('dashboard/', views.dashboard, name='dashboard'),

    path('login/', views.login, name='login'),

    # Module management
    path('modules/register/', views.register_module, name='register_module'),

    # Assignment management
    path('assignments/create/', views.create_assignment, name='create_assignment'),
    path('assignments/my/', views.my_assignments, name='my_assignments'),
    path('assignments/complete/<int:assignment_id>/', views.mark_assignment_complete, name='mark_assignment_complete'),

    path('assessments/submit-mark/', views.submit_assessment_mark, name='submit_assessment_mark'),

    path('wellness-check/', views.wellness_check, name='wellness_check'),
]
