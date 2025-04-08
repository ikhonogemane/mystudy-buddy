from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Module, Assignment, AssessmentMark, MoodCheck
from .forms import AssessmentMarkForm, ModuleForm, AssignmentForm, MoodCheckForm
from collections import defaultdict
from django.db.models import Sum
from django.utils.timezone import now
from datetime import datetime, date


def signup(request):
    return render(request, 'core/signup.html')

def login(request):
    if request.method == 'POST':
        username = request.POST['username']

        password = request.POST['password']
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('signup')
@login_required
def home(request):
    return render(request, 'core/home.html')

@login_required
def register_module(request):
    if request.method == 'POST':
        form = ModuleForm(request.POST)
        if form.is_valid():
            module = form.save()
            module.students.add(request.user)
            return redirect('dashboard')
    else:
        form = ModuleForm()
    return render(request, 'core/register_module.html', {'form': form})

@login_required
def create_assignment(request):
    modules = request.user.modules.all()  # fetch only modules linked to this user

    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            form.instance.student = request.user
            form.save()
            return redirect('dashboard')
    else:
        form = AssignmentForm()

    return render(request, 'core/create_assignment.html', {'form': form, 'modules': modules})

@login_required
def my_assignments(request):
    assignments = Assignment.objects.filter(
        student=request.user
    ).order_by('is_completed', 'due_date')  # Show incomplete ones first
    return render(request, 'core/my_assignments.html', {
        'assignments': assignments
    })

@login_required
def mark_assignment_complete(request, assignment_id):
    assignment = get_object_or_404(Assignment, id=assignment_id, student=request.user)

    if request.method == 'POST':
        assignment.is_completed = True
        assignment.save()
        return redirect('my_assignments')
    

@login_required
def submit_assessment_mark(request):
    modules = request.user.modules.all()

    if request.method == 'POST':
        form = AssessmentMarkForm(request.POST)
        if form.is_valid():
            mark = form.save(commit=False)
            mark.student = request.user
            mark.save()
            return redirect('dashboard')
    else:
        form = AssessmentMarkForm()

    return render(request, 'core/submit_assessment_mark.html', {
        'form': form,
        'modules': modules
    })

@login_required
def dashboard(request):

    if request.method == 'POST':
        form = MoodCheckForm(request.POST)
        if form.is_valid():
            mood_check = form.save(commit=False)
            mood_check.student = request.user
            mood_check.timestamp = timezone.now()
            mood_check.save()
            return redirect('dashboard')
    # Module performance as before
    modules = request.user.modules.all()
    assessments = AssessmentMark.objects.filter(student=request.user)

    module_performance = []
    for module in modules:
        marks = assessments.filter(module=module)
        total_score = 0
        total_weight = 0

        for mark in marks:
            total_score += (mark.score / mark.total) * mark.weight
            total_weight += mark.weight

        avg = round((total_score / total_weight) * 100, 2) if total_weight > 0 else 0
        status = "At Risk" if avg < 50 else "Caution" if avg < 60 else "Stable"

        module_performance.append({
            'module': module,
            'average': avg,
            'status': status
        })

    chart_labels = [item['module'].code for item in module_performance]
    chart_data = [float(item['average']) for item in module_performance]

    # Mood Check
    today_check_exists = False
    if request.user.is_authenticated:
        today_check = MoodCheck.objects.filter(student=request.user, timestamp__date=date.today()).first()
        if today_check:
            today_check_exists = True
            print("Mood check exists for today:", today_check.timestamp)
        else:
            print("No mood check for today.")
    mood_form = MoodCheckForm()

    if request.method == 'POST' and 'submit_mood' in request.POST:
        mood_form = MoodCheckForm(request.POST)
        if mood_form.is_valid():
            mood = mood_form.save(commit=False)
            mood.student = request.user
            mood.save()
            return redirect('dashboard')
    # Mood history for the last 14 days (adjust range as needed)
    mood_history = MoodCheck.objects.filter(
        student=request.user
    ).order_by('timestamp')

    mood_labels = [entry.timestamp.strftime("%d %b") for entry in mood_history]
    mood_scores = [entry.stress_level for entry in mood_history]
    mood_emojis = [entry.mood for entry in mood_history]  # optional if you want to display mood emoji tooltips
    
    return render(request, 'core/dashboard.html', {
        'module_performance': module_performance,
        'chart_labels': chart_labels,
        'chart_data': chart_data,
        'mood_form': mood_form,
        'today_check_exists': today_check_exists,
         'mood_labels': mood_labels,
        'mood_scores': mood_scores, 
    })


@login_required
def wellness_check(request):
    if request.method == 'POST':
        form = MoodCheckForm(request.POST)
        if form.is_valid():
            mood_check = form.save(commit=False)
            mood_check.student = request.user
            mood_check.timestamp = datetime.now()  # Use datetime.now() to set the timestamp
            mood_check.save()

            # Fetch breathing exercise message and audio URL based on the mood
         
            
            # Return the updated form with the last saved mood data
            return render(request, 'core/wellness_check.html', {
                'form': MoodCheckForm(),  # Empty form for next entry
                'last_mood': mood_check,

            })
    else:
        form = MoodCheckForm()

    return render(request, 'core/wellness_check.html', {'form': form})