from django import forms
from app.models import Plant
from .models import Reading

class PlantForm(forms.ModelForm):
      class Meta:
        model = Plant
        fields = ['name', 'plant_type', 'location', 'capacity_mw']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'plant_type': forms.Select(attrs={
                'class': 'form-control'
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'capacity_mw': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
        }





class ReadingForm(forms.ModelForm):

    def __init__(self, *args, plant=None, **kwargs):
        self.plant = plant
        super().__init__(*args, **kwargs)

    class Meta:
        model = Reading
        fields = ['date', 'generation_mwh']

    def clean(self):
        cleaned_data = super().clean()

        reading_date = cleaned_data.get('date')
        generation = cleaned_data.get('generation_mwh')

        if self.plant and generation is not None:
            maximum_generation = self.plant.capacity_mw * 24

            if generation > maximum_generation:
                self.add_error(
                    'generation_mwh',
                    f'Generation cannot exceed {maximum_generation} MWh.'
                )

        if self.plant and reading_date:
            existing = Reading.objects.filter(
                plant=self.plant,
                date=reading_date
            )

            if self.instance.pk:
                existing = existing.exclude(pk=self.instance.pk)

            if existing.exists():
                self.add_error(
                    'date',
                    'A reading already exists for this plant on this date.'
                )

        return cleaned_data
