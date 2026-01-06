from django.contrib import admin
from .models import Train, Ticket


@admin.register(Train)
class TrainAdmin(admin.ModelAdmin):
    list_display = (
        'train_number',
        'train_name',
        'source',
        'destination',
    )


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'train',
        'journey_date',
        'seat_number',
    )
