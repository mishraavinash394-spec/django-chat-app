from django.shortcuts import render, redirect
from .models import Message

def home(request):

    if request.method == "POST":
        user = request.POST['user']
        text = request.POST['text']

        Message.objects.create(
            user=user,
            text=text
        )

        return redirect('/')

    messages = Message.objects.all()

    return render(request, 'index.html', {
        'messages': messages
    })