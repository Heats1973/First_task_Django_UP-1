from django.db import models

# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100, null=True)
    e_mail = models.EmailField(max_length=90)
    ROLE_CHOICES = (
        ("admin", "Administrator"),
        ("moderator", "Moderator"),
        ("user", "User"),
    ) 
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    age = models.IntegerField(null=True)

#Модель Task
class Task(models.Model):
    name = models.CharField(max_length=100)
    desc = models.TextField()
    STATUSES = (
    ('UNDONE', 'Undone'),
    ('IN PROCESS', 'In Process'),
    ('DONE', 'Done'),)
    
    status = models.CharField(max_length=20, choices=STATUSES, default='UNDONE')

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True
    )



#Модель Пост
class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    date_of_publication = models.DateField()


#Модель коментар
class Comment(models.Model):
    comment_author = models.CharField(max_length=100)
    text = models.TextField()
    date_of_publication = models.DateTimeField()

    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE
    )
    user = models.ForeignKey(
            User,
            on_delete=models.SET_NULL,
            null=True
        )