from django import forms
from django.forms import widgets

from .models import Contact,GrievanceRedressalForm,ReExamination


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["name", "phone", "email", "message"]
        widgets = {
            "name": widgets.TextInput(
                attrs={"class": "required form-control", "placeholder": "Your Name"}
            ),
            "phone": widgets.TextInput(
                attrs={"class": "required form-control", "placeholder": "Your Phone"}
            ),
            "email": widgets.EmailInput(
                attrs={
                    "class": "required form-control",
                    "placeholder": "Your Email Address",
                }
            ),
            "message": widgets.Textarea(
                attrs={
                    "class": "required form-control",
                    "placeholder": "Type Your Message",
                }
            ),
        }


class GrievanceRedressalForm(forms.ModelForm):
    class Meta:
        model = GrievanceRedressalForm
        fields = ['name', 'phone', 'email', 'message']
        widgets = {
            "name": widgets.TextInput(attrs={"class": "required form-control", "placeholder": "Your Name"}),
            "phone": widgets.TextInput(attrs={"class": "required form-control", "placeholder": "Your Phone"}),
            "email": widgets.EmailInput(attrs={"class": "required form-control","placeholder": "Your Email Address",}),
            "message": widgets.Textarea(attrs={"class": "required form-control","placeholder": "Type Your Message",}),
        }

class ReExaminationForm(forms.ModelForm):
    class Meta:
        model = ReExamination
        fields = ['name', 'phone', 'email', 'message']
        widgets = {
            "name": widgets.TextInput(attrs={"class": "required form-control", "placeholder": "Your Name"}),
            "phone": widgets.TextInput(attrs={"class": "required form-control", "placeholder": "Your Phone"}),
            "email": widgets.EmailInput(attrs={"class": "required form-control","placeholder": "Your Email Address",}),
            "message": widgets.Textarea(attrs={"class": "required form-control","placeholder": "Type Your Message",}),
        }