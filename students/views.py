
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q

from .models import Student
from .forms import StudentForm


# View all students and search students
def student_list(request):
    query = request.GET.get('q', '')

    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(student_name__icontains=query) |
            Q(roll_number__icontains=query)
        )

    total_students = Student.objects.count()

    context = {
        'students': students,
        'query': query,
        'total_students': total_students,
    }

    return render(request, 'student_list.html', context)


# Add a new student
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
            return redirect('student_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentForm()

    return render(request, 'add_student.html', {'form': form})


# Edit student details
def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('student_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'edit_student.html',
        {'form': form, 'student': student}
    )


# Delete a student
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
    else:
        messages.error(request, 'Invalid delete request.')

    return redirect('student_list')
