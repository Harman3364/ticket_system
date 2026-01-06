from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Train, Ticket


class TrainSerializer(serializers.ModelSerializer):
    class Meta:
        model = Train
        fields = [
            'id',
            'train_number',
            'train_name',
            'source',
            'destination'
        ]


class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = [
            'id',
            'user',
            'train',
            'journey_date',
            'seat_number'
        ]
