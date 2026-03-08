from django.db import models


class Hall(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название зала')
    rows = models.IntegerField(verbose_name='Количество рядов')
    seats_per_row = models.IntegerField(verbose_name='Мест в ряду')
    is_active = models.BooleanField(default=True, verbose_name='Активен')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Зал'
        verbose_name_plural = 'Залы'


class Seat(models.Model):
    SEAT_TYPES = [
        ('standard', 'Обычное'),
        ('vip', 'VIP'),
    ]
    hall = models.ForeignKey(Hall, on_delete=models.CASCADE, related_name='seats', verbose_name='Зал')
    row = models.IntegerField(verbose_name='Ряд')
    seat_number = models.IntegerField(verbose_name='Номер места')
    seat_type = models.CharField(max_length=10, choices=SEAT_TYPES, default='standard', verbose_name='Тип места')

    def __str__(self):
        return f'Ряд {self.row}, Место {self.seat_number} ({self.seat_type})'

    class Meta:
        verbose_name = 'Место'
        verbose_name_plural = 'Места'


class Film(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    poster = models.ImageField(upload_to='posters/', blank=True, null=True, verbose_name='Постер')
    duration = models.IntegerField(verbose_name='Длительность (мин)')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Фильм'
        verbose_name_plural = 'Фильмы'


class Session(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE, related_name='sessions', verbose_name='Фильм')
    hall = models.ForeignKey(Hall, on_delete=models.CASCADE, related_name='sessions', verbose_name='Зал')
    date = models.DateField(verbose_name='Дата')
    time_start = models.TimeField(verbose_name='Начало сеанса')
    price_standard = models.DecimalField(max_digits=8, decimal_places=2, verbose_name='Цена обычного места')
    price_vip = models.DecimalField(max_digits=8, decimal_places=2, verbose_name='Цена VIP места')

    def __str__(self):
        return f'{self.film} — {self.date} {self.time_start}'

    class Meta:
        verbose_name = 'Сеанс'
        verbose_name_plural = 'Сеансы'


class Booking(models.Model):
    session = models.ForeignKey(Session, on_delete=models.CASCADE, related_name='bookings', verbose_name='Сеанс')
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE, related_name='bookings', verbose_name='Место')
    name = models.CharField(max_length=100, verbose_name='Имя')
    email = models.EmailField(verbose_name='Email')
    booking_code = models.CharField(max_length=50, unique=True, verbose_name='Код бронирования')
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True, null=True, verbose_name='QR-код')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return f'Бронь {self.booking_code} — {self.name}'

    class Meta:
        verbose_name = 'Бронирование'
        verbose_name_plural = 'Бронирования'