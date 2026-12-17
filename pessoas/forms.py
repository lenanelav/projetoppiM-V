from django import forms
from django.contrib.auth.forms import UserCreationForm 
from django.contrib.auth.models import User
from .models import Perfil
import re


def validar_telefone(telefone):
    digitos = re.sub(r'\D', '', telefone or '')
    if telefone and not 10 <= len(digitos) <= 11:
        raise forms.ValidationError('Informe um telefone válido com DDD.')
    return telefone

class UserRegisterForm(UserCreationForm):
    # Campos adicionais do modelo Perfil
    telefone = forms.CharField(
        max_length=15, 
        required=False,
        label="Telefone",
        widget=forms.TextInput(attrs={
            'placeholder': '(00) 0000-0000'})
        )
    biografia = forms.CharField(
        max_length=500, 
        required=False,
        label="Biografia",
        widget=forms.Textarea(attrs={'rows': 3,
            'placeholder': 'Quem é você?'}),
        )
    foto = forms.ImageField(
        required=False,
        label="Foto de Perfil",
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + (
            'email', 'telefone', 'biografia', 'foto'
            )

    def clean_telefone(self):
        return validar_telefone(self.cleaned_data.get('telefone', ''))

    def save(self, commit=True):
        # Salva o usuário User
        user = super().save(commit=commit)

        # Cria ou atualiza o perfil associado ao usuário
        if commit:
            Perfil.objects.update_or_create(
                user=user,
                defaults=({
                    'telefone': self.cleaned_data.get('telefone'),
                    'biografia': self.cleaned_data.get('biografia'),
                    'foto': self.cleaned_data.get('foto'),}
                )
            )
        return user


# Edição do perfil: e-mail do User + dados do Perfil
class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField(required=True, label='E-mail')

    class Meta:
        model = User
        fields = ['email']

    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        if User.objects.filter(email__iexact=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('Este e-mail já está em uso.')
        return email


class PerfilForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ['telefone', 'biografia', 'foto']
        widgets = {
                    'telefone': forms.TextInput(attrs={'placeholder': '(00) 0000-0000'}),
                    'biografia': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Quem é você?'}),
                }

    def clean_telefone(self):
        return validar_telefone(self.cleaned_data.get('telefone', ''))