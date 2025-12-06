import csv
from django.shortcuts import render, redirect
from django.http import HttpResponse
from datetime import date
from .models import Contact


# View All Contacts + Search + Birthday Reminder
def view_contacts(request):
    search_query = request.GET.get('search', '')

    if search_query:
        contacts = Contact.objects.filter(name__icontains=search_query)
    else:
        contacts = Contact.objects.all()

    # Birthday Logic
    today = date.today()
    todays_birthdays = Contact.objects.filter(
        birthday__month=today.month,
        birthday__day=today.day
    )

    return render(request, 'contacts/view_contacts.html', {
        'contacts': contacts,
        'todays_birthdays': todays_birthdays,
        'search_query': search_query,
    })


# Add Contact
def add_contact(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        birthday = request.POST.get('birthday')

        Contact.objects.create(
            name=name,
            email=email,
            phone=phone,
            birthday=birthday if birthday else None
        )

        return redirect('view_contacts')

    return render(request, 'contacts/add_contact.html')
# Edit Contact
def edit_contact(request, id):
    contact = Contact.objects.get(id=id)

    if request.method == 'POST':
        contact.name = request.POST['name']
        contact.email = request.POST['email']
        contact.phone = request.POST['phone']
        contact.birthday = request.POST.get('birthday') or None
        contact.save()

        return redirect('view_contacts')

    return render(request, 'contacts/edit_contact.html', {'contact': contact})


# Delete Contact
def delete_contact(request, id):
    contact = Contact.objects.get(id=id)
    contact.delete()
    return redirect('view_contacts')


# Export Contacts to CSV
def export_contacts_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="contacts.csv"'

    writer = csv.writer(response)
    writer.writerow(['Name', 'Email', 'Phone', 'Birthday'])

    for contact in Contact.objects.all():
        writer.writerow([
            contact.name,
            contact.email,
            contact.phone,
            contact.birthday
        ])

    return response
