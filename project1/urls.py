"""
URL configuration for project1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,re_path
from catalog import views

urlpatterns = [

    # Главная
    path("", views.index, name="index"),

    # Курсы
    path("courses/", views.courses_list, name="courses"),
    path("courses/<int:course_id>/", views.course_detail, name="course_detail"),

    # Авторы
    path("authors/", views.authors_list, name="authors"),
    path("authors/<int:author_id>/", views.author_detail, name="author_detail"), 

    # Info
    path("info/", views.info, name="info"),

    path("not-found/", views.not_found_page, name="not_found_page"),

    re_path(r"^.*$", views.not_found_page),
]
