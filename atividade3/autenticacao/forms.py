from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm

class HotelLoginForm(AuthenticationForm):
    def clean(self):
        username = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        if username and password:
            usuario = get_user_model().objects.filter(
                username=username
            ).first()

            if usuario is None:
                raise forms.ValidationError('usuário incorreto.')

            if not usuario.check_password(password):
                raise forms.ValidationError('senha incorreta.')

        return super().clean()