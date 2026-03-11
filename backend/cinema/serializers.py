from rest_framework import serializers
from .models import Film, Hall, Session, Seat, Booking


class FilmSerializer(serializers.ModelSerializer):
    class Meta:
        model = Film
        fields = ['id', 'title', 'description', 'poster', 'duration']


class HallSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hall
        fields = ['id', 'name', 'rows', 'seats_per_row', 'is_active']


class SessionSerializer(serializers.ModelSerializer):
    film = FilmSerializer()
    hall = HallSerializer()

    class Meta:
        model = Session
        fields = ['id', 'film', 'hall', 'date', 'time_start', 'price_standard', 'price_vip']


class SeatSerializer(serializers.ModelSerializer):
    is_taken = serializers.BooleanField(read_only=True)

    class Meta:
        model = Seat
        fields = ['id', 'row', 'seat_number', 'seat_type', 'is_taken']


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id', 'booking_code', 'qr_code', 'name', 'email', 'session', 'seat']