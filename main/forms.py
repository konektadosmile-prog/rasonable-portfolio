from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['full_name', 'email', 'subject', 'message']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'id': 'id_full_name',
                'class': 'form-input',
                'placeholder': 'Your full name',
                'autocomplete': 'name',
                'required': True,
            }),
            'email': forms.EmailInput(attrs={
                'id': 'id_email',
                'class': 'form-input',
                'placeholder': 'you@example.com',
                'autocomplete': 'email',
                'required': True,
            }),
            'subject': forms.TextInput(attrs={
                'id': 'id_subject',
                'class': 'form-input',
                'placeholder': 'What would you like to talk about?',
                'required': True,
            }),
            'message': forms.Textarea(attrs={
                'id': 'id_message',
                'class': 'form-input form-textarea',
                'placeholder': 'Write your message here...',
                'rows': 5,
                'required': True,
            }),
        }

    def clean_full_name(self):
        name = self.cleaned_data.get('full_name', '').strip()
        if len(name) < 2:
            raise forms.ValidationError('Please enter your full name (at least 2 characters).')
        return name

    def clean_subject(self):
        subject = self.cleaned_data.get('subject', '').strip()
        if len(subject) < 3:
            raise forms.ValidationError('Please enter a subject of at least 3 characters.')
        return subject

    def clean_message(self):
        message = self.cleaned_data.get('message', '').strip()
        if len(message) < 10:
            raise forms.ValidationError('Please write a message of at least 10 characters.')
        return message
