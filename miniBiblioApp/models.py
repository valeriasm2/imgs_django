from django.db import models
from django.contrib.auth.models import AbstractUser

class Llibre (models.Model):
    titol = models.CharField(max_length=100)
    autor = models.CharField(max_length=200)
    resum = models.TextField(null=True,blank=True)
    data_edicio = models.DateField()
    imatge = models.ImageField(upload_to='llibres/',null=True,blank=True)
    def __str__(self):
        return self.titol + " (" + self.autor + ")"


 
class Usuari(AbstractUser):
    auth_token = models.CharField(max_length=32,blank=True,null=True)

    # models.py
class Imatge(models.Model):
    llibre = models.ForeignKey(Llibre, related_name='imatges', on_delete=models.CASCADE)
    imatge = models.ImageField(upload_to='llibres/')
    
    def __str__(self):
        return f"Imatge de {self.llibre.titol}"