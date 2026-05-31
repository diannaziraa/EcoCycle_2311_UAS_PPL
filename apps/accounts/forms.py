from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import (
    AuthenticationForm,
    UserCreationForm,
)

User = get_user_model()


class CustomUserCreationForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan email aktif'
            }
        )
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'first_name',
            'last_name',
            'role',
            'phone',
            'address',
            'city',
            'password1',
            'password2',
        ]

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan username'
            }),

            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nama depan'
            }),

            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nama belakang'
            }),

            'role': forms.Select(attrs={
                'class': 'form-select'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nomor telepon'
            }),

            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Alamat lengkap'
            }),

            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Kota'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Pilihan role
        self.fields['role'].choices = [
            (User.USER, 'User Rumah Tangga'),
            (User.PARTNER, 'Mitra Daur Ulang'),
        ]

        self.fields['role'].help_text = (
            'Pilih peran Anda pada platform.'
        )

        # Optional fields
        self.fields['phone'].required = False
        self.fields['address'].required = False
        self.fields['city'].required = False

        # Styling password field
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Masukkan password'
        })

        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Konfirmasi password'
        })

    # Validasi username unik
    def clean_username(self):
        username = self.cleaned_data.get('username')

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError(
                'Username sudah digunakan.'
            )

        return username

    # Validasi email unik
    def clean_email(self):
        email = self.cleaned_data.get('email')

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                'Email sudah digunakan.'
            )

        return email


class CustomAuthenticationForm(AuthenticationForm):

    username = forms.CharField(
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan username'
            }
        )
    )

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan password'
            }
        )
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)