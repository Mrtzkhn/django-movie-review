from django.contrib.auth.forms import UserCreationForm, UserChangeForm, PasswordChangeForm
from django.utils.safestring import mark_safe
from django.utils.text import slugify
from django import forms

from .models import User


class RegisterForm(UserCreationForm):
    username = forms.CharField(
        max_length=30, label='',
        help_text='Required. 30 characters or fewer. Letters, digits, and @/./+/-/_ only',
        widget=forms.TextInput(attrs={'placeholder': "Username"}))

    first_name = forms.CharField(
        max_length=30, label='',
        widget=forms.TextInput(attrs={'placeholder': "First Name"}))

    last_name = forms.CharField(
        max_length=30, label='',
        widget=forms.TextInput(attrs={'placeholder': "Last Name"}))

    email = forms.EmailField(
        label='',
        widget=forms.EmailInput(attrs={'placeholder': "Email"}))

    password1 = forms.CharField(
        label='',
        help_text=mark_safe(
            '<li>Your password must be at least 8 characters long.</li>'
            '<li>It must contain letters and numbers.</li>'
            '<li>It must not be too similar to your other personal information.</li>'
        ),
        widget=forms.PasswordInput(attrs={'placeholder': "Password", 'class': 'pr-10'}))

    password2 = forms.CharField(
        label='',
        widget=forms.PasswordInput(attrs={'placeholder': "Confirm password", 'class': 'pr-10'}))

    avatar = forms.ImageField(
        label='Choose File',
        required=False,
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2', 'avatar']

    def __init__(self, *args, **kwargs):

        super(RegisterForm, self).__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs['class'] = ('text-inputTextColor focus:outline-none border border-inputBorderColor '
                                           'focus:border-inputFocusColor font-normal h-10 rounded '
                                           'pl-3 bg-inputColor w-full ' +
                                           field.widget.attrs.get('class', ''))

        # Remove autofocus from username field
        self.fields['username'].widget.attrs.pop('autofocus', None)

    def save(self, commit=True):
        # Call the parent class's save method to handle the main user data
        user = super().save(commit=False)

        # Access the cleaned_data for the avatar field
        avatar = self.cleaned_data.get('avatar')

        # If an avatar is uploaded, set it on the user instance
        if avatar:
            # Concatenate the avatar name with the username to ensure uniqueness
            avatar.name = f"{slugify(user.username)}_{avatar.name}"
            user.avatar = avatar

        # Save the user object if commit is True
        if commit:
            user.save()

        return user


class UpdateInfoForm(UserChangeForm):
    username = forms.CharField(
        max_length=30, label='',
        help_text='30 characters or fewer. Letters, digits, and @/./+/-/_ only',
        widget=forms.TextInput(attrs={'placeholder': "Username"}))

    first_name = forms.CharField(
        max_length=30, label='',
        widget=forms.TextInput(attrs={'placeholder': "First Name"}))

    last_name = forms.CharField(
        max_length=30, label='',
        widget=forms.TextInput(attrs={'placeholder': "Last Name"}))

    email = forms.EmailField(
        label='',
        widget=forms.EmailInput(attrs={'placeholder': "Email"}))

    avatar = forms.ImageField(
        label='Choose File',
        required=False,
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'avatar']

    def __init__(self, *args, **kwargs):
        super(UpdateInfoForm, self).__init__(*args, **kwargs)
        self.original_avatar = self.instance.avatar

        for field in self.fields.values():
            field.widget.attrs['class'] = ('text-inputTextColor focus:outline-none border border-inputBorderColor '
                                           'focus:border-inputFocusColor font-normal h-10 rounded '
                                           'pl-3 bg-inputColor w-full ' +
                                           field.widget.attrs.get('class', ''))

    def save(self, commit=True):
        # Call the parent class's save method to handle the main user data
        user = super().save(commit=False)

        # Access the cleaned_data for the avatar field
        avatar = self.cleaned_data.get('avatar')

        # Check if the avatar has changed
        if avatar and self.original_avatar != avatar:
            # Concatenate the avatar name with the username to ensure uniqueness
            avatar.name = f"{slugify(user.username)}_{avatar.name}"
            user.avatar = avatar

        # Save the user object if commit is True
        if commit:
            user.save()

        return user


class UpdatePasswordForm(PasswordChangeForm):
    old_password = forms.CharField(
        label='',
        widget=forms.PasswordInput(attrs={'placeholder': "Current Password", 'class': 'pr-10'}))

    new_password1 = forms.CharField(
        label='',
        widget=forms.PasswordInput(attrs={'placeholder': "New Password", 'class': 'pr-10'}))

    new_password2 = forms.CharField(
        label='',
        widget=forms.PasswordInput(attrs={'placeholder': "Confirm New Password", 'class': 'pr-10'}))

    class Meta:
        model = User
        fields = ['old_password', 'new_password1', 'new_password2']

    def __init__(self, *args, **kwargs):
        super(UpdatePasswordForm, self).__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs['class'] = ('text-inputTextColor focus:outline-none border border-inputBorderColor '
                                           'focus:border-inputFocusColor font-normal h-10 rounded '
                                           'pl-3 bg-inputColor w-full ' +
                                           field.widget.attrs.get('class', ''))

