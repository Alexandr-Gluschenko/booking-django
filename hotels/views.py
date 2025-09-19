from django.shortcuts import render
from django.urls import reverse_lazy

from .models import Hotel, RoomType, Room, Booking
from django.views.generic import ListView, DetailView, CreateView, UpdateView


def index(request):
    return render(request, 'hotels/index.html')

class HotelListView(ListView):
    model = Hotel
    template_name = "hotels/hotel_list.html"
    context_object_name = "hotels"


class HotelDetailView(DetailView):
    model = Hotel
    template_name = "hotels/hotel_detail.html"
    context_object_name = "hotel"


class RoomTypeListView(ListView):
    model = RoomType
    template_name = "hotels/room_type_list.html"
    context_object_name = "room_types"


class RoomListView(ListView):
    model = Room
    template_name = "hotels/room_list.html"
    context_object_name = "rooms"


class RoomDetailView(DetailView):
    model = Room
    template_name = "hotels/room_detail.html"
    context_object_name = "room"


class BookingCreateView(CreateView):
    model = Booking
    template_name = "hotels/booking_create.html"
    success_url = reverse_lazy("bookings:list")

    def form_valid(self, form):
        booking = form.save(commit=False)
        booking.user = self.request.user

        nights = (booking.check_out - booking.check_in).days
        booking.total_price = booking.room.price_per_night * nights * booking.guests
        booking.save()
        return super().form_valid(form)


class BookingListView(ListView):
    model = Booking
    template_name = "hotels/booking_list.html"
    context_object_name = "bookings"

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)