from django import forms 
from .models import Uy

class UyForm(forms.ModelForm):
    
    class Meta:
        model = Uy
        fields = ('nomi', 'manzili',  'xonalar_soni' , 'maydoni', 'narhi', 'tavsif', 'rasm')

    def clean_maydoni(self):
        maydoni = self.cleaned_data["maydoni"]
        if maydoni < 20:
            raise forms.ValidationError('uyning maydoni 20  kv.m dan katta bulishi kerak')
        return maydoni

    
    def clean_narhi(self):
        narhi = self.cleaned_data["narhi"]
        if narhi <= 0:
            raise forms.ValidationError('uyning narhi 0 dan katta bulishi kerak')
        return narhi


    def clean(self):
        cleaned_data = super().clean()
        xonalar_soni : int = self.cleaned_data.get('xonalar_soni')
        maydoni : int = self.cleaned_data.get('maydoni')

        if xonalar_soni > 5:
            if maydoni < 120:
                raise forms.ValidationError('honalar soni 5 tadan kop bulsa uyning maydoni kamida 120 kv.m bulishi kerak')
        return cleaned_data
    