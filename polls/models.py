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


class D(models.Model):
    name = models.CharField(max_length=100)
    a = models.ForeignKey(A, models.CASCADE, default=None)

    def __str__(self):
        return self.name


class E(models.Model):
    name = models.CharField(max_length=100)
    c = models.ForeignKey(C, models.CASCADE, default=None)

    def __str__(self):
        return self.name
