from django.db import models

class Savol(models.Model):
    matn = models.TextField()
    variant_a = models.CharField(max_length=200)
    variant_b = models.CharField(max_length=200)
    variant_c = models.CharField(max_length=200)
    variant_d = models.CharField(max_length=200)
    togri_javob = models.CharField(max_length=200)