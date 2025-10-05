from rest_framework import serializers
from .models import *


class UserShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["first_name", "last_name"]


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "category_name"]


class SubCategoryForCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ["id", "sub_category_name"]


class CategoryDetailSerializer(serializers.ModelSerializer):
    sub_categories = SubCategoryForCategorySerializer(many=True)

    class Meta:
        model = Category
        fields = ["category_name", "sub_categories"]


class SubCategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ["id", "sub_category_name"]


class CourseForSubCategorySerializer(serializers.ModelSerializer):
    created_by = UserShortSerializer()

    class Meta:
        model = Course

        fields = ["id", "course_name", "level", "price", "created_by"]


class SubCategoryDetailSerializer(serializers.ModelSerializer):
    sub_category_course = CourseForSubCategorySerializer(many=True)

    class Meta:
        model = SubCategory
        fields = ["sub_category_name", "sub_category_course"]


class CourseListSerializer(serializers.ModelSerializer):
    created_by = UserShortSerializer()

    class Meta:
        model = Course
        fields = ["id", "course_name", "level", "price", "created_by"]


class CourseDetailSerializer(serializers.ModelSerializer):
    created_by = UserShortSerializer()

    class Meta:
        model = Course
        fields = ["id", "course_name", "level", "price", "created_by"]


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email", "username"]


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = "__all__"


class AssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = "__all__"


class ExamListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exam
        fields = ["id", "exam_name"]


class ExamDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exam
        fields = ["exam_name", "duration"]


class CertificateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = "__all__"


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = "__all__"
