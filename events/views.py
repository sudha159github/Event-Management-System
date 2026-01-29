from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from .models import Event, Booking

def event_list(request):
    events = Event.objects.all()
    return render(request, 'events/event_list.html', {'events': events})

def event_detail(request, id):
    event = get_object_or_404(Event, id=id)
    return render(request, 'events/event_detail.html', {'event': event})



@login_required
def book_ticket(request, id):
    event = get_object_or_404(Event, id=id)

    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 0))

        if quantity <= 0:
            messages.error(request, "Please enter a valid ticket quantity.")
            return redirect('event_detail', id=id)

        if quantity > event.available_seats:
            messages.error(request, "Not enough seats available.")
            return redirect('event_detail', id=id)

        total_price = quantity * event.price

        Booking.objects.create(
            user=request.user,
            event=event,
            quantity=quantity,
            total_price=total_price
        )

        event.available_seats -= quantity
        event.save()

        messages.success(request, "Ticket booked successfully!")
        return redirect('event_list')

    return redirect('event_detail', id=id)



@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).select_related('event')
    return render(request, 'events/my_bookings.html', {'bookings': bookings})
