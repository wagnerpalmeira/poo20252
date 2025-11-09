from django.db import models


class Category(models.Model):
    title = models.CharField(max_length=255, null=False)

    def __str__(self):
        return self.title

class Tag(models.Model):
    title = models.CharField(max_length=255, null=False)
    
    def __str__(self):
        return self.title

class Product(models.Model):
    title = models.CharField(max_length=255, null=False)
    description = models.CharField(max_length=255, null=False)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    url = models.URLField()
    
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    tags = models.ManyToManyField(Tag)
    
    def __str__(self):
        return self.title