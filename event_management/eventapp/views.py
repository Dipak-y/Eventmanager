from django.shortcuts import redirect, render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from eventapp.forms import BookingForm
from .models import Event, Booking

def index(request):
    return render(request, 'index.html')

def event(request):
    dict_eve = {
        'eve': Event.objects.all()
    }
    return render(request, 'event.html', dict_eve)

@login_required
def booking(request):
    if request.user.is_superuser:
        messages.warning(request, "Administrators are not allowed to book events.")
        return redirect('event')
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            event_id = request.POST.get('name')
            try:
                event_obj = Event.objects.get(id=event_id)
                current_bookings = Booking.objects.filter(name=event_obj).count()
                
                if current_bookings >= event_obj.attendees:
                    messages.error(request, f"Sorry, this event has reached its maximum capacity of {event_obj.attendees} attendees.")
                    return redirect('event')
                
                booking_instance = form.save(commit=False)
                booking_instance.user = request.user
                booking_instance.booking_date = event_obj.date
                booking_instance.save()
                messages.success(request, "Booking confirmed successfully!")
                return redirect('my_bookings')
            except Event.DoesNotExist:
                messages.error(request, "Selected event does not exist.")
                return redirect('event')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        event_id = request.GET.get('event_id')
        initial_data = {'cus_name': request.user.username}
        if event_id:
            initial_data['name'] = event_id
        form = BookingForm(initial=initial_data)
    
    return render(request, 'booking.html', {'form': form})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-booked_on')
    return render(request, 'my_bookings.html', {'bookings': bookings})

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == 'POST':
        messages.success(request, "Your message has been sent. We will get back to you soon!")
        return redirect('contact')
    return render(request, 'contact.html')

