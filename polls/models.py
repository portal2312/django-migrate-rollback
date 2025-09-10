from django.db import models

# Create your models here.


class A(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class B(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class C(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
