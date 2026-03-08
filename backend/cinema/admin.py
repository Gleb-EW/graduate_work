from django.contrib import admin
from .models import Hall, Seat, Film, Session, Booking


@admin.register(Hall)
class HallAdmin(admin.ModelAdmin):
    list_display = ('name', 'rows', 'seats_per_row', 'is_active')
    list_editable = ('is_active',)


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ('hall', 'row', 'seat_number', 'seat_type')
    list_filter = ('hall', 'seat_type')


@admin.register(Film)
class FilmAdmin(admin.ModelAdmin):
    list_display = ('title', 'duration')
    search_fields = ('title',)


@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ('film', 'hall', 'date', 'time_start', 'price_standard', 'price_vip')
    list_filter = ('date', 'hall')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('booking_code', 'name', 'email', 'session', 'seat', 'created_at')
    search_fields = ('booking_code', 'email', 'name')
    readonly_fields = ('booking_code', 'qr_code', 'created_at')