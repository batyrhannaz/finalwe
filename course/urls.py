from django.urls import path, include, re_path
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register("courses", CourseViewSet, basename="course")
router.register("lessons", LessonViewSet, basename="lesson")
router.register("assignments", AssignmentViewSet, basename="assignment")
router.register("exams", ExamViewSet, basename="exam")
router.register("certificates", CertificateViewSet, basename="certificate")
router.register("reviews", ReviewViewSet, basename="review")


urlpatterns = [
    path("category/", CategoryListAPIView.as_view(), name="category-list"),
    path("category/<int:pk>/", CategoryDetailAPIView.as_view(), name="category-detail"),
    path("sub_category/", SubCategoryListAPIView.as_view(), name="subcategory-list"),
    path("sub_category/<int:pk>/", SubCategoryDetailAPIView.as_view(), name="subcategory-detail"),
    path("", include(router.urls)),
    re_path(r'^auth/',include('djoser.urls')),

]
