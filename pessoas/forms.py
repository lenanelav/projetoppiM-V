from django import forms
from django.contrib.auth.forms import UserCreationForm 
from django.contrib.auth.models import User
from .models import Perfil

class UserRegisterForm(UserCreationForm):
    # Campos adicionais do modelo Perfil
    telefone = forms.CharField(
        max_length=15, 
        required=False,
        label="Telefone",
        widget=forms.TextInput(attrs={
            'placeholder': '(84) 4002-8922'})
        )
    biografia = forms.CharField(
        max_length=500, 
        required=False,
        label="Biografia",
        widget=forms.Textarea(attrs={'rows': 3,
            'placeholder': 'Quem é você? Não surta!'}),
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