from django.urls import path
from . import views

app_name = "footballers"
urlpatterns = [
    path("", views.FootballerListView.as_view(), name="index"),
    path("<int:pk>/", views.FootballerDetailView.as_view(), name="detail"),
]