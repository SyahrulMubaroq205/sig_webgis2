from django.db import models


class StatistikProvinsi(models.Model):
    kode = models.CharField(max_length=2, primary_key=True)
    nama = models.CharField(max_length=80)
    tahun = models.PositiveSmallIntegerField()
    luas_km2 = models.DecimalField(max_digits=12, decimal_places=2)
    populasi = models.PositiveBigIntegerField()
    jumlah_petani = models.PositiveBigIntegerField()
    luas_panen_padi_ha = models.DecimalField(max_digits=14, decimal_places=2)

    class Meta:
        ordering = ("kode",)
        verbose_name = "Statistik provinsi"
        verbose_name_plural = "Statistik provinsi"

    def __str__(self):
        return f"{self.nama} ({self.tahun})"
