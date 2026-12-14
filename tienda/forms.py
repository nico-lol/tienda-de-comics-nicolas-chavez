from django import forms
from django.core.validators import RegexValidator
from tienda.models import Comic
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class FormReserva(forms.Form):
    id_comic = forms.CharField(widget=forms.HiddenInput())
    nombre = forms.CharField()
    correo = forms.EmailField()
    rut = forms.CharField(
        min_length=8,
        max_length=9,
        validators=[
            RegexValidator(
                regex=r'^[0-9]+[Kk]?$',
                message='El RUT debe contener números y puede terminar con la letra K.',
            )
        ],
    )
    cantidad_de_ejemplares = forms.IntegerField(min_value=1, max_value=3)

    id_comic.widget.attrs.update({'class': 'form-control'})
    nombre.widget.attrs.update({'class': 'form-control'})
    correo.widget.attrs.update({'class': 'form-control'})
    rut.widget.attrs.update({'class': 'form-control'})
    cantidad_de_ejemplares.widget.attrs.update({'class': 'form-control'})

    def clean_cantidad_de_ejemplares(self):
        id_comic = self.cleaned_data.get('id_comic')
        cantidad_de_ejemplares = self.cleaned_data['cantidad_de_ejemplares']

        if not id_comic:
            return cantidad_de_ejemplares

        comic = Comic.objects.filter(pk=id_comic).first()
        if comic is None:
            raise forms.ValidationError('El cómic seleccionado no existe.')

        if cantidad_de_ejemplares > comic.stock:
            raise forms.ValidationError(
                f'Solo hay {comic.stock} en el stock.'
            )

        return cantidad_de_ejemplares

class FormRegistroUsuario(UserCreationForm):
    username = forms.CharField(label='Nombre de usuario', max_length=150)
    nombre = forms.CharField(label='Primer nombre', max_length=150)
    email = forms.EmailField(label='Correo electrónico')

    class Meta:
        model = User
        fields = ('username', 'nombre', 'email')

    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('Este correo electrónico ya está registrado.')
        return email