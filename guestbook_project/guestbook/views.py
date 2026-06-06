from django.shortcuts import render
from .models import GuestBook


def guestbook_list(request):
    entries = GuestBook.objects.filter(status='active').order_by('-created_at')

    context = {
        'entries': entries
    }

    return render(
        request,
        'guestbook_list.html',
        context
    )