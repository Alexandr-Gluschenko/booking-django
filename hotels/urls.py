from django.urls import path, re_path

import hotels.views
from hotels import views
from hotels.views import BookingListView, HotelListView, RoomTypeListView, RoomListView, BookingCreateView, \
    RoomDetailView, HotelDetailView

app_name = "hotels"

urlpatterns = [
    # Home page
    path('', views.index, name='index'),
    # Hotels
    path('hotels/', HotelListView.as_view(), name='hotel_list'),
    path('hotels/<int:pk>/', HotelDetailView.as_view(), name='hotel_detail'),

    # Rooms and types
    path('room-types/', RoomTypeListView.as_view(), name='room_type_list'),
    path('rooms/', RoomListView.as_view(), name='room_list'),
    path('rooms/<int:pk>/', RoomDetailView.as_view(), name='room_detail'),

    # Bookings
    path('bookings/', BookingListView.as_view(), name='booking_list'),
    path('bookings/create/', BookingCreateView.as_view(), name='booking_create'),
]