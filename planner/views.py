# views.py

from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from django.contrib.auth.models import User

from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout

from django.contrib.auth.decorators import login_required

from datetime import datetime

from .models import Task
from .models import UserProfile
from .models import Subject


# HOME
def index(request):

    return render(
        request,
        'index.html'
    )


# REGISTER
def register_view(request):

    if request.method == 'POST':

        username = request.POST[
            'username'
        ]

        email = request.POST[
            'email'
        ]

        password = request.POST[
            'password'
        ]

        confirm_password = request.POST[
            'confirm_password'
        ]

        if password != confirm_password:

            return render(
                request,
                'register.html',
                {
                    'error':
                    'Passwords do not match'
                }
            )

        if User.objects.filter(
            username=username
        ).exists():

            return render(
                request,
                'register.html',
                {
                    'error':
                    'Username already exists'
                }
            )

        user = User.objects.create_user(

            username=username,

            email=email,

            password=password

        )

        user.save()

        return redirect('login')

    return render(
        request,
        'register.html'
    )


# LOGIN
def login_view(request):

    if request.method == 'POST':

        username = request.POST[
            'username'
        ]

        password = request.POST[
            'password'
        ]

        user = authenticate(

            request,

            username=username,

            password=password

        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        else:

            return render(
                request,
                'login.html',
                {
                    'error':
                    'Invalid username or password'
                }
            )

    return render(
        request,
        'login.html'
    )


# DASHBOARD
@login_required
def dashboard(request):

    tasks = Task.objects.filter(
        user=request.user
    )

    total_tasks = tasks.count()

    pending_tasks = tasks.filter(
        status__in=[
            'Pending',
            'Not Started'
        ]
    ).count()

    completed_tasks = tasks.filter(
        status='Completed'
    ).count()

    if total_tasks > 0:

        academic_progress = int(
            (completed_tasks / total_tasks) * 100
        )

    else:

        academic_progress = 0

    context = {

        'tasks': tasks,

        'total_tasks': total_tasks,

        'pending_tasks': pending_tasks,

        'completed_tasks': completed_tasks,

        'academic_progress':
        academic_progress,

    }

    return render(
        request,
        'dashboard.html',
        context
    )


# STUDY TASKS
@login_required
def tasks(request):

    tasks = Task.objects.filter(
        user=request.user
    )

    return render(
        request,
        'study_tasks.html',
        {
            'tasks': tasks
        }
    )


# ADD TASK
@login_required
def add_task(request):

    subjects = Subject.objects.filter(
        user=request.user
    )

    if request.method == 'POST':

        study_guide_file = None

        if 'study_guide_file' in request.FILES:

            study_guide_file = request.FILES[
                'study_guide_file'
            ]

        Task.objects.create(

            user=request.user,

            title=request.POST[
                'title'
            ],

            study_guide=request.POST.get(
                'study_guide'
            ),

            study_guide_file=study_guide_file,

            subject=request.POST[
                'subject'
            ],

            description=request.POST[
                'description'
            ],

            deadline=request.POST[
                'deadline'
            ],

            status=request.POST[
                'status'
            ]

        )

        return redirect(
            'study_tasks'
        )

    return render(
        request,
        'add_task.html',
        {
            'subjects': subjects
        }
    )

# EDIT TASK
@login_required
def edit_task(request, id):

    task = Task.objects.get(
        id=id,
        user=request.user
    )

    subjects = Subject.objects.filter(
        user=request.user
    )

    if request.method == 'POST':

        task.title = request.POST.get(
            'title'
        )

        task.study_guide = request.POST.get(
            'study_guide'
        )

        if 'study_guide_file' in request.FILES:

            task.study_guide_file = request.FILES[
                'study_guide_file'
            ]

        task.subject = request.POST.get(
            'subject'
        )

        task.description = request.POST.get(
            'description'
        )

        task.deadline = request.POST.get(
            'deadline'
        )

        task.status = request.POST.get(
            'status'
        )

        task.save()

        return redirect(
            'study_tasks'
        )

    return render(
        request,
        'edit_task.html',
        {
            'task': task,
            'subjects': subjects
        }
    )

# DELETE TASK
@login_required
def delete_task(request, id):

    task = get_object_or_404(

        Task,

        id=id,

        user=request.user

    )

    task.delete()

    return redirect(
        'study_tasks'
    )


# ACADEMIC PROGRESS
@login_required
def academic_progress(request):

    tasks = Task.objects.filter(
        user=request.user
    )

    subjects = {}

    for task in tasks:

        subject = task.subject

        if subject not in subjects:

            subjects[subject] = {

                'total': 0,

                'completed': 0,

                'progress': 'Not Started'

            }

        subjects[subject]['total'] += 1

        if task.status == 'Completed':

            subjects[subject]['completed'] += 1

    for subject, data in subjects.items():

        if data['completed'] == data['total']:

            data['progress'] = 'Completed'

        elif data['completed'] > 0:

            data['progress'] = 'Pending'

        else:

            data['progress'] = 'Not Started'

    total_tasks = tasks.count()

    completed_tasks = tasks.filter(
        status='Completed'
    ).count()

    if total_tasks > 0:

        overall_progress = int(
            (completed_tasks / total_tasks) * 100
        )

    else:

        overall_progress = 0

    return render(
        request,
        'academic_progress.html',
        {
            'subjects': subjects,
            'overall_progress':
            overall_progress,
            'total_subjects':
            len(subjects),
        }
    )


# SUBJECT LIST
@login_required
def subjects(request):

    subjects = Subject.objects.filter(
        user=request.user
    )

    return render(
        request,
        'subjects.html',
        {
            'subjects': subjects
        }
    )


# ADD SUBJECT
@login_required
def add_subject(request):

    if request.method == 'POST':

        subject_name = request.POST.get(
            'subject_name'
        )

        subject_code = request.POST.get(
            'subject_code'
        )

        instructor = request.POST.get(
            'instructor'
        )

        description = request.POST.get(
            'description'
        )

        Subject.objects.create(

            user=request.user,

            subject_name=subject_name,

            subject_code=subject_code,

            instructor=instructor,

            description=description

        )

        return redirect(
            'subjects'
        )

    return render(
        request,
        'add_subject.html'
    )


# EDIT SUBJECT
@login_required
def edit_subject(request, id):

    subject = Subject.objects.get(
        id=id,
        user=request.user
    )

    if request.method == 'POST':

        subject.subject_name = request.POST.get(
            'subject_name'
        )

        subject.subject_code = request.POST.get(
            'subject_code'
        )

        subject.instructor = request.POST.get(
            'instructor'
        )

        subject.description = request.POST.get(
            'description'
        )

        subject.save()

        return redirect(
            'subjects'
        )

    return render(
        request,
        'edit_subject.html',
        {
            'subject': subject
        }
    )

# DELETE SUBJECT
@login_required
def delete_subject(request, id):

    subject = get_object_or_404(

        Subject,

        id=id,

        user=request.user

    )

    subject.delete()

    return redirect(
        'subjects'
    )


# PROFILE
@login_required
def profile(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        request.user.username = request.POST.get(
            'username'
        )

        request.user.email = request.POST.get(
            'email'
        )

        request.user.save()

        profile.first_name = request.POST.get(
            'first_name'
        )

        profile.middle_name = request.POST.get(
            'middle_name',
            ''
        )

        profile.last_name = request.POST.get(
            'last_name'
        )

        profile.suffix = request.POST.get(
            'suffix',
            ''
        )

        profile.course = request.POST.get(
            'course'
        )

        birthday = request.POST.get(
            'birthday'
        )

        if birthday:

            profile.birthday = datetime.strptime(

                birthday,

                '%Y-%m-%d'

            ).date()

        profile.year_level = request.POST.get(
            'year_level'
        )

        if 'profile_picture' in request.FILES:

            profile.profile_picture = request.FILES[
                'profile_picture'
            ]

        profile.save()

        password = request.POST.get(
            'password'
        )

        confirm_password = request.POST.get(
            'confirm_password'
        )

        if password and confirm_password:

            if password == confirm_password:

                request.user.set_password(
                    password
                )

                request.user.save()

                return redirect(
                    'login'
                )

        return redirect(
            'profile'
        )

    return render(
        request,
        'profile.html',
        {
            'profile': profile
        }
    )


# LOGOUT
def logout_view(request):

    logout(request)

    return render(
        request,
        'logout.html'
    )