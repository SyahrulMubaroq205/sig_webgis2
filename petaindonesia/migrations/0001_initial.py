from django.db import migrations, models


def add_initial_statistics(apps, schema_editor):
    StatistikProvinsi = apps.get_model("petaindonesia", "StatistikProvinsi")
    database = schema_editor.connection.alias
    rows = [
        ("31", "DKI Jakarta", 2024, "660.98", 10684900, 13416, "498.31"),
        ("32", "Jawa Barat", 2024, "37053.33", 50345200, 3249879, "1475362.09"),
        ("33", "Jawa Tengah", 2024, "34347.43", 37892300, 4218349, "1554777.14"),
        ("34", "DI Yogyakarta", 2024, "3170.64", 3759500, 431133, "96976.13"),
        ("35", "Jawa Timur", 2024, "48036.84", 41814500, 5676717, "1616985.05"),
        ("36", "Banten", 2024, "9352.77", 12431400, 609226, "299090.79"),
    ]
    StatistikProvinsi.objects.using(database).bulk_create(
        [
            StatistikProvinsi(
                kode=kode,
                nama=nama,
                tahun=tahun,
                luas_km2=luas_km2,
                populasi=populasi,
                jumlah_petani=jumlah_petani,
                luas_panen_padi_ha=luas_panen,
            )
            for kode, nama, tahun, luas_km2, populasi, jumlah_petani, luas_panen in rows
        ]
    )


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="StatistikProvinsi",
            fields=[
                ("kode", models.CharField(max_length=2, primary_key=True, serialize=False)),
                ("nama", models.CharField(max_length=80)),
                ("tahun", models.PositiveSmallIntegerField()),
                ("luas_km2", models.DecimalField(decimal_places=2, max_digits=12)),
                ("populasi", models.PositiveBigIntegerField()),
                ("jumlah_petani", models.PositiveBigIntegerField()),
                ("luas_panen_padi_ha", models.DecimalField(decimal_places=2, max_digits=14)),
            ],
            options={
                "verbose_name": "Statistik provinsi",
                "verbose_name_plural": "Statistik provinsi",
                "ordering": ("kode",),
            },
        ),
        migrations.RunPython(add_initial_statistics, migrations.RunPython.noop),
    ]
