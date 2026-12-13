from django.shortcuts import render, redirect
from .models import User

def create_user(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        surname = request.POST.get('surname')
        e_mail = request.POST.get('e_mail')
        age = request.POST.get('age')

        user = User.objects.create(
            name=name,
            surname=surname,
            e_mail=e_mail,
            role='user',
            age=age
        )

        return redirect('users')

    return render(request, 'create_user.html')

def change_role(request, user_id):
    user = User.objects.get(id=user_id)
    user.role = 'admin'
    user.save()