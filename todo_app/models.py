from django.db import models

# Create your models here.
#create table todo(id int primary key, title varchar(200));

class Todo(models.Model):
    title = models.CharField(max_length=200)

#if there is any changes in models.py then always run following commands:
# python manage.py makemigrations
# python manage.py migrate

    def __str__ (self):
        return self.title
    
    
    
    


