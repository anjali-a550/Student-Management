import csv
import json
from pathlib import Path
from django.conf import settings
from django.contrib import messages
from django.http import JsonResponse, FileResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import csrf_exempt

from .models import Student, Course
from .forms import StudentForm


def register_student(form):
    return form.save()



def home(request):
    students = Student.objects.all()
    courses = Course.objects.all()
    search = request.GET.get("q", "")

    if search:
        students = students.filter(name__icontains=search)

    return render(request, "index.html", {
        "students": students,
        "courses": courses,
        "form": StudentForm(),
        "search": search
    })

def student_add(request):
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            register_student(form)
            messages.success(request, "Student added successfully")
        else:
            messages.error(request, "Invalid student details")

    return redirect("home")



def student_edit(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    form = StudentForm(request.POST or None, instance=student)

    if form.is_valid():
        form.save()
        messages.success(request, "Student updated successfully")
        return redirect("home")

    return render(request, "edit.html", {
        "form": form,
        "student": student
    })


def student_delete(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully")

    return redirect("home")


def csv_file_path():
    return Path(settings.BASE_DIR) / "students.csv"



def write_students_csv():
    with open(csv_file_path(), "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Age", "Email", "Course"])

        for s in Student.objects.select_related("course"):
            writer.writerow([
                s.id, s.name, s.age, s.email, s.course.name
            ])


def read_students_csv():
    if not csv_file_path().exists():
        write_students_csv()

    with open(csv_file_path(), "r", encoding="utf-8") as file:
        return list(csv.reader(file))


def update_csv_file_record(student_id, new_name):
    rows = read_students_csv()

    for row in rows[1:]:
        if row[0] == str(student_id):
            row[1] = new_name

            with open(csv_file_path(), "w", newline="", encoding="utf-8") as file:
                csv.writer(file).writerows(rows)

            return True

    return False


def export_csv(request):
    write_students_csv()

    return FileResponse(
        open(csv_file_path(), "rb"),
        as_attachment=True,
        filename="students.csv"
    )



def update_csv_record(request):
    if request.method == "POST":
        student_id = request.POST.get("student_id")
        new_name = request.POST.get("new_name", "").strip()

        if student_id and student_id.isdigit() and new_name:
            write_students_csv()

            if update_csv_file_record(student_id, new_name):
                messages.success(request, "CSV updated")
            else:
                messages.error(request, "Student not found")

    return redirect("home")


@csrf_exempt
def api_students(request):

    if request.method == "GET":
        data = list(Student.objects.values(
            "id", "name", "age", "email", "course_id"
        ))
        return JsonResponse(data, safe=False)

    elif request.method == "POST":
        try:
            data = json.loads(request.body)
            form = StudentForm(data)

            if form.is_valid():
                student = form.save()

                return JsonResponse({
                    "message": "Student added",
                    "id": student.id
                }, status=201)

            return JsonResponse({"errors": form.errors.get_json_data()}, status=400)

        except (ValueError, json.JSONDecodeError):
            return JsonResponse({"error": "Invalid JSON"}, status=400)

    return JsonResponse({"error": "Method not allowed"}, status=405)


@csrf_exempt
def api_student_detail(request, student_id):

    student = get_object_or_404(Student, id=student_id)

    if request.method == "GET":
        return JsonResponse({
            "id": student.id,
            "name": student.name,
            "age": student.age,
            "email": student.email,
            "course_id": student.course_id
        })

    elif request.method == "PUT":
        try:
            data = json.loads(request.body)
            form = StudentForm(data, instance=student)

            if form.is_valid():
                form.save()
                return JsonResponse({"message": "Student updated"})

            return JsonResponse({"errors": form.errors.get_json_data()}, status=400)

        except (ValueError, json.JSONDecodeError):
            return JsonResponse({"error": "Invalid JSON"}, status=400)

    elif request.method == "DELETE":
        student.delete()
        return JsonResponse({"message": "Student deleted"})

    return JsonResponse({"error": "Method not allowed"}, status=405)
