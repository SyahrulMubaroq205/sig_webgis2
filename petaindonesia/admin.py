from django.contrib import admin

from .models import StatistikProvinsi


@admin.register(StatistikProvinsi)
class StatistikProvinsiAdmin(admin.ModelAdmin):
    list_display = ("kode", "nama", "tahun", "jumlah_petani", "luas_panen_padi_ha")
    list_display_links = ("kode", "nama")
    search_fields = ("kode", "nama")
    ordering = ("kode",)
