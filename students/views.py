from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from .forms import SignUpForm, StudentForm
from .models import Student


def home(request):
    return render(request, 'students/home.html')

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('students:home')
    else:
        form = SignUpForm()
    return render(request, 'students/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            next = request.POST.get('next') or 'students:home'
            return redirect(next)
    else:
        form = AuthenticationForm()
    return render(request, 'students/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('students:home')

@login_required
def student_list(request):
    students = Student.objects.all().order_by('student_id')
    return render(request, 'students/student_list.html', {'students': students})

@login_required
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('students:student_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Add Student'})

@login_required
def student_detail(request, pk):
    s = get_object_or_404(Student, pk=pk)
    return render(request, 'students/student_detail.html', {'student': s})

@login_required
def student_edit(request, pk):
    s = get_object_or_404(Student, pk=pk)
    return render(request, 'students/student_edit.html', {'student': s})

@login_required
def student_update(request, pk):
    s = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=s)
        if form.is_valid():
            form.save()
            return redirect('students:student_detail', pk=s.pk)
    else:
        form = StudentForm(instance=s)
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Edit Student'})

@login_required
def student_delete(request, pk):
    s = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        s.delete()
        return redirect('students:student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': s})
