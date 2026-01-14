from pyexpat.errors import messages
from django.shortcuts import redirect, render, get_object_or_404
from django.http import HttpResponse
from .models import Admin, Plainte  
from django.contrib import messages
from django.utils import timezone
from datetime import date

def home(request):
    return render(request, 'home.html')


def create_plainte(request):
    if request.method == 'POST':

        nom = request.POST.get('nom_etudiant')
        chambre = request.POST.get('chambre')
        numero_cite = request.POST.get('numero_cite')
        types = request.POST.get('types')
        password = request.POST.get('password')
        description = request.POST.get('description')

        # Enregistrement dans la DB
        Plainte.objects.create(
            nom_etudiant=nom,
            chambre=chambre,
            numero_cite=numero_cite,
            types=types,
            password=password,
            description=description,
            date_soumission=date.today()  # Enregistre la date et l'heure actuelles
        )

        return redirect('home')  # Redirection après succès

    return render(request, 'create_plainte.html')

def follow(request):
    status = None
    details = None
    plainte = None
    erreur = None

    if request.method == 'POST':
        nom_etudiant = request.POST.get('nom_etudiant')  
        password = request.POST.get('password')

        try:
            plainte = Plainte.objects.get(nom_etudiant=nom_etudiant, password=password)
            status = plainte.status 
            details = plainte.description
        except Plainte.DoesNotExist:
            erreur = "Aucune plainte trouvée avec ce nom et ce mot de passe."

    return render(request, 'follow_plainte.html', {
        'status': status,
        'details': details,
        'plainte': plainte,
        'erreur': erreur,
    })


def edit_plainte(request, id_plainte):
    plainte = Plainte.objects.get(id=id_plainte, password=request.POST.get('password'))
    if request.method == 'POST':
        plainte.nom_etudiant = request.POST.get('nom')
        plainte.chambre = request.POST.get('chambre')
        plainte.type_plainte = request.POST.get('types')
        plainte.description = request.POST.get('description')
        plainte.save()
        return HttpResponse("Plainte modifiée avec succès.")
    else:
        return render(request, 'follow_plainte.html', {'plainte': plainte})

def admin_dashboard(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')
    else:
        admin = Admin.objects.get(id=request.session['admin_id'])
    plaintes = Plainte.objects.all()
    return render(request, 'dashboard_admin.html', {'plaintes': plaintes})

def update_plaint_status(request, plainte_id):
    plainte = get_object_or_404(Plainte, id=plainte_id)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        plainte.status = new_status
        plainte.save()
    return redirect('admin_dashboard')

def plaint_delete(request, id):
    plainte = get_object_or_404(Plainte, id=id)
    plainte.delete()
    messages.success(request, "La plainte a été supprimée avec succès.")
    return redirect('admin_dashboard')  # Assure-toi que ce nom correspond bien à ta route

def admin_login(request):
    erreur = None

    if request.method == 'POST':
        nom = request.POST.get('nom')
        password = request.POST.get('password')

        try:
            admin = Admin.objects.get(nom=nom, password=password)
            # On peut stocker l’état connecté dans la session
            request.session['admin_id'] = admin.id
            return redirect('admin_dashboard')  # vers la page d’accueil de l’admin
        except Admin.DoesNotExist:
            erreur = "Identifiants incorrects."

    return render(request, 'admin_login.html', {'erreur': erreur})
        
    