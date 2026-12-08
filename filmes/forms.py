from django import forms
from .models import Filme, extrair_id_youtube

class FilmeForm(forms.ModelForm):
    class Meta:
        model = Filme
        fields = ['titulo', 'diretor','descricao', 'ano_lancamento', 'duracao',
                   'capa', 'categoria', 'trailer', 'video']
    def clean_trailer(self):
        url = self.cleaned_data.get('trailer')
        if url and not extrair_id_youtube(url):
            raise forms.ValidationError('Link inválido do YouTube, infromar link válido.')
        return url

    def clean_video(self):
        url = self.cleaned_data.get('video')
        if url and not extrair_id_youtube(url):
            raise forms.ValidationError('Link inválido do YouTube, infromar link válido.')
        return url

