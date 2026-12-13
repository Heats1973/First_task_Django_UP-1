from django.shortcuts import render, redirect
from .models import User, Task, Post, Comment
from django.http import HttpResponse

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

def change_role_to_admin(request, user_id):
    user = User.objects.get(id=user_id)
    user.role = 'admin'
    user.save()

#tasks funcs

def change_task_status(request, new_status, task_id):
    task = Task.objects.get(id=task_id)

    allowed_statuses = [status[0] for status in Task.STATUSES]

    if new_status in allowed_statuses:
        task.status = new_status 
        task.save()

    return redirect('tasks')

#posts & comments funcs

def assign_comment_to_post(request, comment_id, post_id):    
    try:
        comment = Comment.objects.get(id=comment_id)
        post = Post.objects.get(id=post_id)
        comment.post = post
        comment.save()

    except Comment.DoesNotExist:
        return HttpResponse("Comment not found")

    except Post.DoesNotExist:
        return HttpResponse("Post not found")

    return redirect('comments')