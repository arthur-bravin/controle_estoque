from django.shortcuts import render
from django.http import HttpResponse
from .models.user import User

def home(request):
    if request.method == "GET":
        return render(request, "home.html")
    else:
        name = request.POST.get("nome")

        user = User(
            name=name
        )
        user.save()

        return HttpResponse(name)
        