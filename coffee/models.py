from django.db import models


class Coffee(models.Model):
    CATEGORY_CHOICES = (
        ('hot', 'Hot Coffee'),
        ('cold', 'Cold Coffee'),
        ('snack', 'Snacks'),
    )

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    quantity = models.IntegerField(default=0)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to='coffee_images/', blank=True, null=True)

    def __str__(self):
        return self.name
