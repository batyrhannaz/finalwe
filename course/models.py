from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    ROLE_CHOICES = [
        ('student', 'Студент'),
        ('teacher', 'Преподаватель'),
        ('admin', 'Администратор'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    full_name = models.CharField(max_length=255)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)  # только для преподавателей

    def __str__(self):
        return self.username



class Course(models.Model):
    LEVEL_CHOICES = [
        ('beginner', 'Начальный'),
        ('intermediate', 'Средний'),
        ('advanced', 'Продвинутый'),
    ]
    course_name = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(max_length=100)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name="courses")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.course_name



class Lesson(models.Model):
    lesson_name = models.CharField(max_length=255)
    video_url = models.URLField(blank=True, null=True)
    content = models.TextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")

    def __str__(self):
        return f"{self.course.course_name} - {self.lesson_name}"



class Assignment(models.Model):
    assignment_name = models.CharField(max_length=255)
    description = models.TextField()
    due_date = models.DateTimeField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="assignments")
    students = models.ManyToManyField(User, related_name="assignments_submitted", blank=True)

    def __str__(self):
        return self.assignment_name



class Exam(models.Model):
    exam_name = models.CharField(max_length=255)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="exams")
    passing_score = models.IntegerField()
    duration = models.DurationField()

    def __str__(self):
        return f'{self.exam_name}, {self.course}'

class Questions(models.Model):
    exam=models.ForeignKey(Exam,on_delete=models.CASCADE)
    question_title=models.CharField(max_length=50)
    passing_score=models.PositiveSmallIntegerField()

    def __str__(self):
        return f'{self.exam}, {self.question_title}'

class Option(models.Model):
    questions=models.ForeignKey(Questions,on_delete=models.CASCADE)
    option_title = models.CharField(max_length=32)
    answer = models.BooleanField()

    def __str__(self):
        return f'{self.questions}, {self.option_title}'






class Certificate(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name="certificates")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="certificates")
    issued_at = models.DateTimeField(auto_now_add=True)
    certificate_url = models.URLField()

    def __str__(self):
        return f"Сертификат {self.student.username} - {self.course.course_name}"



class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="reviews")
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Отзыв {self.user.username} на {self.course.course_name}"


class Category(models.Model):
    category_name = models.CharField(max_length=255)

    def __str__(self):
        return self.category_name


class SubCategory(models.Model):
    sub_category_name = models.CharField(max_length=255)
    category = models.ForeignKey(Category, related_name="sub_categories", on_delete=models.CASCADE
    )

class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
       return f'{self.user}'

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.cart__user}, {self.course}'

