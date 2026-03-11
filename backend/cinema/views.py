from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Hall, Seat, Film, Session, Booking


def admin_login(request):
    error = None
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user is None:
            from django.contrib.auth.models import User
            try:
                u = User.objects.get(email=email)
                user = authenticate(request, username=u.username, password=password)
            except User.DoesNotExist:
                pass
        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_index')
        else:
            error = 'Неверный email или пароль'
    return render(request, 'admin_panel/login.html', {'error': error})


def admin_logout(request):
    logout(request)
    return redirect('admin_login')


@login_required(login_url='admin_login')
def admin_index(request):
    halls = Hall.objects.all()
    films = Film.objects.all()
    return render(request, 'admin_panel/index.html', {
        'halls': halls,
        'films': films,
    })


@login_required(login_url='admin_login')
def create_hall(request):
    if request.method == 'POST':
        count = Hall.objects.count() + 1
        Hall.objects.create(name=f'Зал {count}', rows=10, seats_per_row=8)
    return redirect('admin_index')


@login_required(login_url='admin_login')
def delete_hall(request, hall_id):
    hall = get_object_or_404(Hall, id=hall_id)
    hall.delete()
    return redirect('admin_index')


@login_required(login_url='admin_login')
def configure_hall(request):
    if request.method == 'POST':
        hall_id = request.POST.get('hall_id')
        rows = request.POST.get('rows')
        seats = request.POST.get('seats')
        if not hall_id:
            return redirect('admin_index')
        try:
            hall = get_object_or_404(Hall, id=int(hall_id))
            hall.rows = int(rows)
            hall.seats_per_row = int(seats)
            hall.save()
            # Удаляем старые места и создаём новые
            Seat.objects.filter(hall=hall).delete()
            for row in range(1, hall.rows + 1):
                for seat_num in range(1, hall.seats_per_row + 1):
                    Seat.objects.create(
                        hall=hall,
                        row=row,
                        seat_number=seat_num,
                        seat_type='standard'
                    )
        except (ValueError, TypeError):
            return redirect('admin_index')
    return redirect('admin_index')


@login_required(login_url='admin_login')
def set_prices(request):
    if request.method == 'POST':
        hall_id = request.POST.get('hall_id')
        price_standard = request.POST.get('price_standard')
        price_vip = request.POST.get('price_vip')
        if not hall_id:
            return redirect('admin_index')
        try:
            sessions = Session.objects.filter(hall_id=int(hall_id))
            sessions.update(price_standard=price_standard, price_vip=price_vip)
        except (ValueError, TypeError):
            return redirect('admin_index')
    return redirect('admin_index')


@login_required(login_url='admin_login')
def add_film(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        duration = request.POST.get('duration')
        poster = request.FILES.get('poster')
        Film.objects.create(title=title, description=description, duration=duration, poster=poster)
        return redirect('admin_index')
    return render(request, 'admin_panel/add_film.html')


@login_required(login_url='admin_login')
def open_sales(request):
    if request.method == 'POST':
        Hall.objects.update(is_active=True)
    return redirect('admin_index')
@login_required(login_url='admin_login')
def add_session(request):
    if request.method == 'POST':
        film_id = request.POST.get('film_id')
        hall_id = request.POST.get('hall_id')
        date = request.POST.get('date')
        time_start = request.POST.get('time_start')
        price_standard = request.POST.get('price_standard')
        price_vip = request.POST.get('price_vip')
        Session.objects.create(
            film_id=film_id,
            hall_id=hall_id,
            date=date,
            time_start=time_start,
            price_standard=price_standard,
            price_vip=price_vip,
        )
        return redirect('admin_index')
    films = Film.objects.all()
    halls = Hall.objects.all()
    return render(request, 'admin_panel/add_session.html', {
        'films': films,
        'halls': halls,
    })


@login_required(login_url='admin_login')
def view_bookings(request):
    bookings = Booking.objects.all().order_by('-created_at')
    return render(request, 'admin_panel/bookings.html', {'bookings': bookings})
import uuid
import qrcode
from io import BytesIO
from django.core.files import File
from datetime import date, timedelta


def client_index(request):
    today = date.today()
    selected_date = request.GET.get('date', str(today))
    try:
        selected_date = date.fromisoformat(selected_date)
    except ValueError:
        selected_date = today

    days = []
    weekdays = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']
    for i in range(7):
        d = today + timedelta(days=i)
        days.append({
            'date': d,
            'weekday': weekdays[d.weekday()],
            'is_today': d == today,
            'is_chosen': d == selected_date,
            'is_weekend': d.weekday() >= 5,
        })

    sessions = Session.objects.filter(date=selected_date, hall__is_active=True).select_related('film', 'hall')
    films_dict = {}
    for session in sessions:
        film = session.film
        if film not in films_dict:
            films_dict[film] = {}
        hall = session.hall
        if hall not in films_dict[film]:
            films_dict[film][hall] = []
        films_dict[film][hall].append(session)

    films = []
    for film, halls in films_dict.items():
        film.sessions_by_hall = halls
        films.append(film)

    return render(request, 'client/index.html', {
        'days': days,
        'films': films,
        'selected_date': selected_date,
    })


def hall_view(request, session_id):
    session = get_object_or_404(Session, id=session_id)
    hall = session.hall
    taken_seat_ids = Booking.objects.filter(session=session).values_list('seat_id', flat=True)

    seats_qs = Seat.objects.filter(hall=hall).order_by('row', 'seat_number')
    seats_by_row = {}
    for seat in seats_qs:
        if seat.row not in seats_by_row:
            seats_by_row[seat.row] = []
        seat.is_taken = seat.id in taken_seat_ids
        seats_by_row[seat.row].append(seat)

    seats = list(seats_by_row.values())

    return render(request, 'client/hall.html', {
        'session': session,
        'seats': seats,
    })


def booking_view(request, session_id):
    session = get_object_or_404(Session, id=session_id)
    if request.method == 'POST':
        seat_ids = request.POST.get('seat_ids', '')
        if not seat_ids:
            return redirect('hall', session_id=session_id)

        seat_id_list = [int(s) for s in seat_ids.split(',') if s]
        seats = Seat.objects.filter(id__in=seat_id_list)

        total_price = 0
        for seat in seats:
            if seat.seat_type == 'vip':
                total_price += session.price_vip
            else:
                total_price += session.price_standard

        return render(request, 'client/payment.html', {
            'session': session,
            'seats': seats,
            'seat_ids': seat_ids,
            'total_price': total_price,
            'name': '',
            'email': '',
        })
    return redirect('hall', session_id=session_id)


def confirm_booking(request):
    if request.method == 'POST':
        session_id = request.POST.get('session_id')
        seat_ids = request.POST.get('seat_ids', '')
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()

        # Валидация
        if not session_id or not seat_ids or not name or not email:
            return redirect('client_index')

        session = get_object_or_404(Session, id=session_id)
        seat_id_list = [int(s) for s in seat_ids.split(',') if s]

        if not seat_id_list:
            return redirect('hall', session_id=session_id)

        # Проверяем что места не заняты
        already_taken = Booking.objects.filter(
            session=session,
            seat_id__in=seat_id_list
        ).exists()

        if already_taken:
            return redirect('hall', session_id=session_id)

        booking = None
        for seat_id in seat_id_list:
            seat = get_object_or_404(Seat, id=seat_id)
            booking_code = f'BOOK-{uuid.uuid4().hex[:8].upper()}'

            qr = qrcode.make(f'Код: {booking_code} | Фильм: {session.film.title} | Зал: {session.hall.name} | Ряд: {seat.row}, Место: {seat.seat_number} | Сеанс: {session.date} {session.time_start}')
            buffer = BytesIO()
            qr.save(buffer, format='PNG')
            buffer.seek(0)

            booking = Booking(
                session=session,
                seat=seat,
                name=name,
                email=email,
                booking_code=booking_code,
            )
            booking.qr_code.save(f'{booking_code}.png', File(buffer), save=False)
            booking.save()

        return redirect('ticket', booking_id=booking.id)
    return redirect('client_index')


def ticket_view(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    return render(request, 'client/ticket.html', {'booking': booking})
@login_required(login_url='admin_login')
def delete_film(request, film_id):
    film = get_object_or_404(Film, id=film_id)
    film.delete()
    return redirect('admin_index')
@login_required(login_url='admin_login')
def edit_session(request, session_id):
    session = get_object_or_404(Session, id=session_id)
    if request.method == 'POST':
        film_id = request.POST.get('film_id')
        hall_id = request.POST.get('hall_id')
        date = request.POST.get('date')
        time_start = request.POST.get('time_start')
        price_standard = request.POST.get('price_standard')
        price_vip = request.POST.get('price_vip')
        session.film_id = film_id
        session.hall_id = hall_id
        session.date = date
        session.time_start = time_start
        session.price_standard = price_standard
        session.price_vip = price_vip
        session.save()
        return redirect('admin_index')
    films = Film.objects.all()
    halls = Hall.objects.all()
    return render(request, 'admin_panel/edit_session.html', {
        'session': session,
        'films': films,
        'halls': halls,
    })


@login_required(login_url='admin_login')
def delete_session(request, session_id):
    session = get_object_or_404(Session, id=session_id)
    session.delete()
    return redirect('admin_index')

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import FilmSerializer, SessionSerializer, SeatSerializer, BookingSerializer


@api_view(['GET'])
def api_sessions(request):
    date_str = request.GET.get('date')
    if date_str:
        sessions = Session.objects.filter(date=date_str, hall__is_active=True).select_related('film', 'hall')
    else:
        sessions = Session.objects.filter(hall__is_active=True).select_related('film', 'hall')
    serializer = SessionSerializer(sessions, many=True, context={'request': request})
    return Response(serializer.data)


@api_view(['GET'])
def api_hall(request, session_id):
    session = get_object_or_404(Session, id=session_id)
    taken_seat_ids = set(Booking.objects.filter(session=session).values_list('seat_id', flat=True))
    seats = Seat.objects.filter(hall=session.hall).order_by('row', 'seat_number')
    for seat in seats:
        seat.is_taken = seat.id in taken_seat_ids
    serializer = SeatSerializer(seats, many=True)
    return Response({
        'session': SessionSerializer(session, context={'request': request}).data,
        'seats': serializer.data,
    })


@api_view(['POST'])
def api_booking(request):
    session_id = request.data.get('session_id')
    seat_ids = request.data.get('seat_ids', [])
    name = request.data.get('name', '').strip()
    email = request.data.get('email', '').strip()

    if not session_id or not seat_ids or not name or not email:
        return Response({'error': 'Заполните все поля'}, status=400)

    session = get_object_or_404(Session, id=session_id)

    already_taken = Booking.objects.filter(session=session, seat_id__in=seat_ids).exists()
    if already_taken:
        return Response({'error': 'Одно или несколько мест уже заняты'}, status=400)

    booking = None
    for seat_id in seat_ids:
        seat = get_object_or_404(Seat, id=seat_id)
        booking_code = f'BOOK-{uuid.uuid4().hex[:8].upper()}'

        qr = qrcode.make(f'Код: {booking_code} | Фильм: {session.film.title} | Зал: {session.hall.name} | Ряд: {seat.row}, Место: {seat.seat_number} | Сеанс: {session.date} {session.time_start}')
        buffer = BytesIO()
        qr.save(buffer, format='PNG')
        buffer.seek(0)

        booking = Booking(session=session, seat=seat, name=name, email=email, booking_code=booking_code)
        booking.qr_code.save(f'{booking_code}.png', File(buffer), save=False)
        booking.save()

    serializer = BookingSerializer(booking, context={'request': request})
    return Response(serializer.data)


@api_view(['GET'])
def api_ticket(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    serializer = BookingSerializer(booking, context={'request': request})
    return Response(serializer.data)