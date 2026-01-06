from django.db import models
from accounts.models import User

class Train(models.Model):
    train_number = models.CharField(max_length=20,unique=True)
    train_name = models.CharField(max_length=100)
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.train_number} - {self.train_name}"


class Ticket(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    train = models.ForeignKey(Train, on_delete=models.CASCADE)
    journey_date = models.DateField()
    seat_number = models.CharField(max_length=10)

    def __str__(self):
        return f"Seat {self.seat_number}"

