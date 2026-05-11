from django.shortcuts import render

def home(request):
    return render(request, 'home/index.html')


def register(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")

        print(name, email, phone)  

    return render(request, 'home/register.html')