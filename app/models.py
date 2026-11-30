
from django.db import models
from django.core.validators import MinValueValidator


class Plant(models.Model):

    CHOICES = [('WIND', 'Wind'),('SOLAR', 'Solar'),]
    name = models.CharField(max_length=100,primary_key=True)

    plant_type = models.CharField(max_length=10,choices=CHOICES)

    location = models.CharField(max_length=100)

    capacity_mw = models.PositiveIntegerField(validators=[MinValueValidator(1)])

    def __str__(self):
        return self.name


class Reading(models.Model):

    plant = models.ForeignKey(Plant,on_delete=models.CASCADE,related_name='readings')
    date = models.DateField()
    generation_mwh = models.PositiveIntegerField(validators=[MinValueValidator(0)])

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['plant', 'date'],
                name='unique_plant_reading_per_day')]

    def __str__(self):
        return f"{self.plant.name} - {self.date}"

    
    @property
    def cuf(self):
            return (
        self.generation_mwh /
        (self.plant.capacity_mw * 24)
    ) * 100

