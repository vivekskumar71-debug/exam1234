from django.db import models

from django.conf import settings

class StatusChoices(models.TextChoices) :

    PENDING = 'pending','pending'

    COMPLETED = 'completed','completed'

class Task(models.Model) :

    title = models.CharField(max_length=50)

    description = models.TextField()

    due_date = models.DateField()

    status = models.CharField(max_length=15,choices=StatusChoices.choices,default='pending')

    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)

    # Keep your other fields here

    class Meta :

        verbose_name = 'Tasks'

        verbose_name_plural = 'Tasks'

    def __str__(self) :

        return self.title
