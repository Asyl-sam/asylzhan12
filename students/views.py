from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from .models import Student, Profile
from .forms import RegisterForm


# 🔹 ТІРКЕЛУ (РЕГИСТРАЦИЯ)
def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"]
            )
            # 🔸 Әр қолданушыға автоматты түрде профиль ашылады
            Profile.objects.create(user=user)
            login(request, user)
            messages.success(request, "Сіз сәтті тіркелдіңіз!")
            return redirect("student_list")
        else:
            messages.error(request, "Формада қате бар. Қайта тексеріңіз.")
    else:
        form = RegisterForm()
    return render(request, "students/register.html", {"form": form})


# 🔹 ПРОФИЛЬ БЕТІ
@login_required
def profile(request):
    profile = Profile.objects.get(user=request.user)
    return render(request, "students/profile.html", {"profile": profile})


# 🔹 БАСТЫ БЕТ (ПРОФИЛЬ + СТУДЕНТТЕР)
@login_required
def student_list(request):
    students = Student.objects.all()
    profile = Profile.objects.get(user=request.user)
    return render(request, "students/index.html", {
        "students": students,
        "profile": profile
    })


# 🔹 ЖАҢА СТУДЕНТ ҚОСУ
@login_required
def add_student(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        age = request.POST.get("age")
        group = request.POST.get("group")
        photo = request.FILES.get("photo")

        Student.objects.create(
            first_name=first_name,
            last_name=last_name,
            age=age,
            group_id=group,
            photo=photo
        )
        messages.success(request, "Жаңа студент қосылды!")
        return redirect("student_list")

    return render(request, "students/add_student.html")


# 🔹 СТУДЕНТ ТУРАЛЫ ТОЛЫҚ АҚПАРАТ
@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, "students/detail.html", {"student": student})


# 🔹 СТУДЕНТТІ ӨҢДЕУ
@login_required
def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        student.first_name = request.POST.get("first_name")
        student.last_name = request.POST.get("last_name")
        student.age = request.POST.get("age")
        student.group_id = request.POST.get("group")
        if request.FILES.get("photo"):
            student.photo = request.FILES.get("photo")
        student.save()
        messages.success(request, "Студент сәтті өңделді!")
        return redirect("student_list")

    return render(request, "students/edit_student.html", {"student": student})


# 🔹 СТУДЕНТТІ ЖОЮ
@login_required
def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    messages.info(request, "Студент өшірілді.")
    return redirect("student_list")
