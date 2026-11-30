from django.http import JsonResponse
from django.views import generic
from .models import Footballer

class FootballerListView(generic.ListView):
    model = Footballer
    template_name = "footballers/index.html"
    context_object_name = "footballers"
    queryset = Footballer.objects.order_by("-goals") 

class FootballerDetailView(generic.DetailView):
    model = Footballer
    template_name = "footballers/detail.html"

def footballer_list_json(request):
    players = Footballer.objects.all()

    data = []
    for player in players:
        data.append({
            "id": player.id,
            "name": player.name,
            "club": player.club,
            "position": player.position,
            "goals": player.goals,
            "is_faborite": player.is_favorite,
            "added_at": player.added_at.strftime("%Y-%m-%d %H:%M:%S"),
            })

    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii':False, 'indent': 2})