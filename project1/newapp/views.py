from django.shortcuts import render, redirect
from .models import Card

def home(request):
    cards = Card.objects.all()
    return render(request, 'home.html', {'cards': cards})

def place_order(request):
    if request.method == 'POST':
        card_id = request.POST.get('card_id')
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        print(f"Order placed for card {card_id} by {name}, phone: {phone}")
        return redirect('home')
    return render(request, 'place_order.html')  # Optional: show form or message



