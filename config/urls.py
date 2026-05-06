from django.contrib import admin
from django.urls import path
from quiz.views import quiz_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', quiz_view), # Bu qator sayt ochilishi bilan bizning savollarni ko'rsatadi
]