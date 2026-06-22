from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User


class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'zb-input', 'placeholder': 'you@example.com'})
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'class': 'zb-input', 'placeholder': 'Имя пользователя'})
        self.fields['password1'].widget.attrs.update({'class': 'zb-input', 'placeholder': 'Пароль'})
        self.fields['password2'].widget.attrs.update({'class': 'zb-input', 'placeholder': 'Повторите пароль'})

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Этот email уже зарегистрирован.')
        return email


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'zb-input', 'placeholder': 'Имя пользователя'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'zb-input', 'placeholder': 'Пароль'}))


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'phone')
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'zb-input'}),
            'last_name': forms.TextInput(attrs={'class': 'zb-input'}),
            'email': forms.EmailInput(attrs={'class': 'zb-input'}),
            'phone': forms.TextInput(attrs={'class': 'zb-input', 'placeholder': '+7 999 000-00-00'}),
        }
