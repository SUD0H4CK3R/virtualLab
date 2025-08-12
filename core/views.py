from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm
from .models import Profile

def home(request):
    return render(request, 'base.html')

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            login(request, user)
            return redirect('student-dashboard')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})

@login_required
def student_dashboard(request):
    profile = Profile.objects.get(user=request.user)
    rooms = [
        {'id':1, 'title':'Intro to Linux', 'difficulty':'Easy'},
        {'id':2, 'title':'Web Exploitation Basics', 'difficulty':'Medium'},
    ]
    return render(request, 'student/dashboard.html', {'profile': profile, 'rooms': rooms})

@login_required
def staff_dashboard(request):
    if not request.user.is_staff:
        return redirect('student-dashboard')
    students = Profile.objects.select_related('user').all()
    return render(request, 'staff/dashboard.html', {'students': students})

@login_required
def lab_room(request, room_id):
    room = {'id': room_id, 'title': f'Room {room_id}', 'description': 'Hands-on lab environment.'}
    return render(request, 'lab/room.html', {'room': room})