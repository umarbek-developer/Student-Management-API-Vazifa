from django.db import models

# Create your models here.


class Students(models.Model):
    full_name = models.CharField(max_length=255)
    age = models.PositiveIntegerField()
    phone = models.IntegerField()
    email = models.CharField(max_length=255)
    group_name = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.group_name}"

