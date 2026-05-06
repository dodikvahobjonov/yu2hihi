from django.shortcuts import render
from .models import Savol

def quiz_view(request):
    savollar = Savol.objects.all() # Bazadagi hamma savollarni yig'ib oladi
    return render(request, 'quiz/index.html', {'savollar': savollar})