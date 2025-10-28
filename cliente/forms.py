from django import forms
from .models import Cliente

class ClienteForm(forms.ModelForm):
    class Meta:
        model=Cliente
        fields=['nombre', 'apellido', 'telefono', 'correo', 'fecha_registro']
        labels={
            'nombre':'Nombre',
            'apellido':'Tipo',
            'telefono':'Capacidad',
            'correo':'Estado',
            'fecha_registro':'Altura minima',
        }
        widgets={
            'nombre':forms.TextInput(attrs={'class':'form-control'}),
            'apellido':forms.TextInput(attrs={'class':'form-control'}),
            'telefono':forms.TextInput(attrs={'class':'form-control'}),
            'correo':forms.TextInput(attrs={'class':'form-control'}),
            'fecha_registro': forms.NumberInput(attrs={'step': '0.01'}),
        }