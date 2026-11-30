from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from app.models import Plant,Reading
from app.forms import PlantForm,ReadingForm
from django.db import connection



from django.db.models import Sum, Count

def plant_list(request):
    plants = Plant.objects.annotate(
        total_generation=Sum('readings__generation_mwh'),
        reading_count=Count('readings')
    ).order_by('name')

    # Total number of plants
    total_plants = Plant.objects.count()

    # Total installed capacity
    total_capacity = Plant.objects.aggregate(
        total=Sum('capacity_mw')
    )['total'] or 0

    # Total energy generation
    total_generation = Reading.objects.aggregate(
        total=Sum('generation_mwh')
    )['total'] or 0

    # Average CUF across all readings
    readings = Reading.objects.select_related('plant')

    average_cuf = (
        sum(reading.cuf for reading in readings) / readings.count()
        if readings.exists() else 0
    )

    # Plant type counts
    wind_count = Plant.objects.filter(
        plant_type='WIND'
    ).count()

    solar_count = Plant.objects.filter(
        plant_type='SOLAR'
    ).count()

    context = {
        'plants': plants,
        'total_plants': total_plants,
        'total_capacity': total_capacity,
        'total_generation': total_generation,
        'average_cuf': average_cuf,
        'wind_count': wind_count,
        'solar_count': solar_count,
    }

    return render(request, 'plants/plant_list.html', context)

def plant_directory(request):
    plants = Plant.objects.annotate(
        total_generation=Sum('readings__generation_mwh'),
        reading_count=Count('readings')
    ).order_by('name')
    solar_count = Plant.objects.filter(plant_type='SOLAR').count()
    wind_count = Plant.objects.filter(plant_type='WIND').count()

    return render(request, 'plants/plant_directory.html', {
        'plants': plants,
        'solar_count': solar_count,
    'wind_count': wind_count,
    })

def plant_create(request):

    if request.method == 'POST':
        form = PlantForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Plant added successfully!')
            return redirect('plant_list')

    else:
        form = PlantForm()

    return render(request, 'plants/plant_form.html', {
        'form': form,
        'title': 'Add Plant'
    })


def plant_update(request, pk):

    plant = get_object_or_404(Plant, pk=pk)

    if request.method == 'POST':
        form = PlantForm(request.POST, instance=plant)

        if form.is_valid():
            form.save()
            messages.success(request, 'Plant updated successfully!')
            return redirect('plant_list')

    else:
        form = PlantForm(instance=plant)

    return render(request, 'plants/plant_form.html', {
        'form': form,
        'title': 'Edit Plant'
    })


def plant_delete(request, pk):

    plant = get_object_or_404(Plant, pk=pk)

    if request.method == 'POST':
        plant.delete()
        messages.success(request, 'Plant deleted successfully!')

    return redirect('plant_list')



def plant_detail(request, pk):

    plant = get_object_or_404(Plant, pk=pk)

    if request.method == 'POST':
        form = ReadingForm(request.POST, plant=plant)

        if form.is_valid():
            reading = form.save(commit=False)
            reading.plant = plant
            reading.save()

            messages.success(request, 'Reading added successfully!')
            return redirect('plant_detail', pk=plant.pk)

    else:
        form = ReadingForm(plant=plant)

    readings = Reading.objects.filter(
        plant=plant
    ).order_by('-date')

    total_generation = sum(
        reading.generation_mwh for reading in readings
    )

    average_cuf = (
        sum(reading.cuf for reading in readings) / readings.count()
        if readings.exists() else 0
    )

    return render(request, 'plants/plant_detail.html', {
        'plant': plant,
        'readings': readings,
        'form': form,
        'total_generation': total_generation,
        'average_cuf': average_cuf,
    })
def reports(request):

    with connection.cursor() as cursor:

        cursor.execute("""
            SELECT
                p.name,
                COUNT(r.id) AS reading_count,
                COALESCE(SUM(r.generation_mwh), 0) AS total_generation
            FROM app_plant p
            LEFT JOIN app_reading r
                ON p.name = r.plant_id
            GROUP BY p.name
            ORDER BY p.name
        """)

        report_a = cursor.fetchall()

        cursor.execute("""
            SELECT
                p.plant_type,
                COUNT(p.name) AS plant_count,
                SUM(p.capacity_mw) AS total_capacity,
                COALESCE(SUM(pg.total_generation), 0) AS total_generation
            FROM app_plant p
            LEFT JOIN (
                SELECT
                    plant_id,
                    SUM(generation_mwh) AS total_generation
                FROM app_reading
                GROUP BY plant_id
            ) pg
                ON p.name = pg.plant_id
            GROUP BY p.plant_type
        """)

        report_b = cursor.fetchall()

        limit_value = request.GET.get('limit', '100')

        try:
            limit_value = int(limit_value)
        except ValueError:
            limit_value = 100

        cursor.execute("""
            SELECT
                p.name,
                r.date,
                r.generation_mwh
            FROM app_reading r
            JOIN app_plant p
                ON r.plant_id = p.name
            WHERE r.generation_mwh < %s
            ORDER BY r.generation_mwh ASC
        """, [limit_value])

        report_c = cursor.fetchall()
    return render(request, 'plants/reports.html', {
        'report_a': report_a,
        'report_b': report_b,
        'report_c': report_c,
        'limit_value': limit_value,
    })