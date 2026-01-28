from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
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
        quantity = int(request.POST.get('quantity'))

        if quantity <= event.available_seats:
            total_price = quantity * event.ticket_price

            Booking.objects.create(
                user=request.user,
                event=event,
                quantity=quantity,
                total_price=total_price
            )

            event.available_seats -= quantity
            event.save()

            return redirect('event_list')

    return redirect('event_detail', id=id)

