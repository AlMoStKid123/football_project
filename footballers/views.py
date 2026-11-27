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