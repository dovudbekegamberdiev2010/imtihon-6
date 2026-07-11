from django.db import models

# Create your models here.
class Uy(models.Model):
    nomi = models.CharField( max_length=100)
    manzili = models.CharField( max_length=200)
    xonalar_soni = models.PositiveIntegerField()
    maydoni = models.PositiveIntegerField()
    narhi = models.DecimalField( max_digits=15, decimal_places=2)
    tavsif = models.TextField()
    rasm = models.ImageField(upload_to= 'media')
    

    def __str__(self):
        return self.name
