from django.shortcuts import render, redirect, get_object_or_404
from .models import GuestBook
from .forms import GuestBookForm, SearchForm

def guestbook_list(request):
    entries = GuestBook.objects.filter(
        status='active'
    ).order_by('-created_at')

    context = {
        'entries': entries
    }

    return render(
        request,
        'guestbook_list.html',
        context
    )

def guestbook_create(request):
    if request.method == 'POST':
        form = GuestBookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('guestbook_list')
    else:
        form = GuestBookForm()

    return render(request, 'guestbook_create.html', {
        'form': form
    })

def guestbook_edit(request, id):
    entry = get_object_or_404(GuestBook, id=id)

    if request.method == 'POST':
        form = GuestBookForm(request.POST, instance=entry)

        if form.is_valid():
            form.save()
            return redirect('guestbook_list')
    else:
        form = GuestBookForm(instance=entry)

    return render(request, 'entry_form.html', {
        'form': form
    })

def guestbook_delete(request, id):
    entry = get_object_or_404(GuestBook, id=id)
    error = None

    if request.method == 'POST':
        email = request.POST.get('email')

        if email == entry.author_email:
            entry.delete()
            return redirect('guestbook_list')
        else:
            error = "Email введён неверно!"

    return render(request, 'guestbook_delete.html', {
        'entry': entry,
        'error': error
    })

def guestbook_list(request):

    form = SearchForm(request.GET)

    entries = GuestBook.objects.filter(
        status='active'
    ).order_by('-created_at')

    if form.is_valid():
        author_name = form.cleaned_data.get(
            'author_name'
        )

        if author_name:
            entries = entries.filter(
                author_name__icontains=author_name
            )

    context = {
        'entries': entries,
        'form': form
    }

    return render(
        request,
        'guestbook_list.html',
        context
    )