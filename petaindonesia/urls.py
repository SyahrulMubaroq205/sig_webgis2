from django.urls import path

from . import views_peta


app_name = "petaindonesia"

urlpatterns = [
    path("petani_jawa/", views_peta.petani_jawa, name="petani_jawa"),
    path("api/statistik/", views_peta.statistik_provinsi, name="statistik_provinsi"),
]
