from django import forms


class QRCodeForm(forms.Form):
    restaurant_name = forms.CharField(label="Restaurant name", max_length=100, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter Restaurant Name'
    }))
    url = forms.URLField(label='Menu URL', max_length=200,
                         widget=forms.URLInput(attrs={
                             'class': 'form-control',
                             'placeholder': 'Enter the Url of Your online menu'
                         })
                         )
