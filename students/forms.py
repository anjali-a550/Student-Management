from django import forms
from .models import Student

git init
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "age", "email", "course"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Enter student name"}),
            "age": forms.NumberInput(attrs={"min": "1", "placeholder": "Enter age"}),
            "email": forms.EmailInput(attrs={"placeholder": "Enter email address"}),
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if not name:
            raise forms.ValidationError("Name cannot be empty.")
        return name

    def clean_age(self):
        age = self.cleaned_data["age"]
        if age < 1 or age > 120:
            raise forms.ValidationError("Enter an age between 1 and 120.")
        return age
