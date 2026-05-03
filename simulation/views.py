from django.shortcuts import render
from django.http import JsonResponse
from .models import RapportSimulation
import json

def index(request):
    matrice_markov = [
        [0.85, 0.10, 0.05],
        [0.20, 0.60, 0.20],
        [0.05, 0.30, 0.65]
    ]
    theorie_files = {'lambda_base': 0.02, 'mu_base': 0.05}
    
    context = {
        'matrice_markov_json': json.dumps(matrice_markov),
        'files_attente_json': json.dumps(theorie_files),
        'titre_projet': "Smart Traffic Simulation Pro"
    }
    return render(request, 'simulation/index.html', context)

def sauvegarder_rapport(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        RapportSimulation.objects.create(
            scenario=data['scenario'],
            vehicules_total=data['vehicules_total'],
            attente_moyenne=data['attente_moyenne'],
            vitesse_moyenne=data['vitesse_moyenne']
        )
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error'}, status=400)