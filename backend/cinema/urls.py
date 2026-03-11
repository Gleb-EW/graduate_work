from django.urls import path
from . import views

urlpatterns = [
    path('admin-panel/login/', views.admin_login, name='admin_login'),
    path('admin-panel/logout/', views.admin_logout, name='admin_logout'),
    path('admin-panel/', views.admin_index, name='admin_index'),
    path('admin-panel/create-hall/', views.create_hall, name='create_hall'),
    path('admin-panel/delete-hall/<int:hall_id>/', views.delete_hall, name='delete_hall'),
    path('admin-panel/configure-hall/', views.configure_hall, name='configure_hall'),
    path('admin-panel/set-prices/', views.set_prices, name='set_prices'),
    path('admin-panel/add-film/', views.add_film, name='add_film'),
    path('admin-panel/open-sales/', views.open_sales, name='open_sales'),
    path('admin-panel/add-session/', views.add_session, name='add_session'),
    path('admin-panel/bookings/', views.view_bookings, name='view_bookings'),

    path('', views.client_index, name='client_index'),
    path('session/<int:session_id>/hall/', views.hall_view, name='hall'),
    path('session/<int:session_id>/booking/', views.booking_view, name='booking'),
    path('confirm-booking/', views.confirm_booking, name='confirm_booking'),
    path('ticket/<int:booking_id>/', views.ticket_view, name='ticket'),
    path('admin-panel/delete-film/<int:film_id>/', views.delete_film, name='delete_film'),
    path('admin-panel/edit-session/<int:session_id>/', views.edit_session, name='edit_session'),
    path('admin-panel/delete-session/<int:session_id>/', views.delete_session, name='delete_session'),
    path('api/sessions/', views.api_sessions, name='api_sessions'),
    path('api/hall/<int:session_id>/', views.api_hall, name='api_hall'),
    path('api/booking/', views.api_booking, name='api_booking'),
    path('api/ticket/<int:booking_id>/', views.api_ticket, name='api_ticket'),
]