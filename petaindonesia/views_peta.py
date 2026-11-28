from django.http import JsonResponse
from django.shortcuts import render

from .models import StatistikProvinsi


def petani_jawa(request):
    return render(request, "petaindonesia/petani_jawa.html")


def statistik_provinsi(request):
    rows = list(
        StatistikProvinsi.objects.order_by("kode").values(
            "kode",
            "nama",
            "tahun",
            "luas_km2",
            "populasi",
            "jumlah_petani",
            "luas_panen_padi_ha",
        )
    )
    return JsonResponse(rows, safe=False)
