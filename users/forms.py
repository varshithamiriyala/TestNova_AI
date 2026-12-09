from django import forms
from .models import AgenticRiskAssessment, UserRegistrationModel


class UserRegistrationForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={'pattern': '[a-zA-Z]+'}), required=True, max_length=100)
    loginid = forms.CharField(widget=forms.TextInput(attrs={'pattern': '[a-zA-Z]+'}), required=True, max_length=100)
    password = forms.CharField(widget=forms.PasswordInput(attrs={'pattern': '(?=.*\d)(?=.*[a-z])(?=.*[A-Z]).{8,}',
                                                                 'title': 'Must contain at least one number and one uppercase and lowercase letter, and at least 8 or more characters'}),
                               required=True, max_length=100)
    mobile = forms.CharField(widget=forms.TextInput(attrs={'pattern': '[56789][0-9]{9}'}), required=True,
                             max_length=100)
    email = forms.CharField(widget=forms.TextInput(attrs={'pattern': '[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$'}),
                            required=True, max_length=100)
    locality = forms.CharField(widget=forms.TextInput(), required=True, max_length=100)
    address = forms.CharField(widget=forms.Textarea(attrs={'rows': 4, 'cols': 22}), required=True, max_length=250)
    city = forms.CharField(widget=forms.TextInput(
        attrs={'autocomplete': 'off', 'pattern': '[A-Za-z ]+', 'title': 'Enter Characters Only '}), required=True,
        max_length=100)
    state = forms.CharField(widget=forms.TextInput(
        attrs={'autocomplete': 'off', 'pattern': '[A-Za-z ]+', 'title': 'Enter Characters Only '}), required=True,
        max_length=100)
    status = forms.CharField(widget=forms.HiddenInput(), initial='waiting', max_length=100)

    class Meta():
        model = UserRegistrationModel
        fields = '__all__'


class AgenticRiskAssessmentForm(forms.ModelForm):
    autonomy_level = forms.IntegerField(min_value=0, max_value=100)
    human_oversight = forms.IntegerField(min_value=0, max_value=100)
    data_sensitivity = forms.IntegerField(min_value=0, max_value=100)
    transparency_level = forms.IntegerField(min_value=0, max_value=100)
    temporal_adaptivity = forms.IntegerField(min_value=0, max_value=100)
    bias_exposure = forms.IntegerField(min_value=0, max_value=100)
    safety_impact = forms.IntegerField(min_value=0, max_value=100)

    class Meta:
        model = AgenticRiskAssessment
        fields = [
            'system_name',
            'domain',
            'use_case',
            'autonomy_level',
            'human_oversight',
            'data_sensitivity',
            'transparency_level',
            'temporal_adaptivity',
            'bias_exposure',
            'safety_impact',
            'policy_context',
        ]
        widgets = {
            'system_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Example: autonomous loan approval agent'}),
            'domain': forms.Select(attrs={'class': 'form-control'}),
            'use_case': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Describe what the agent does, decisions it can make, and affected users.'}),
            'policy_context': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Optional: local policy, EU AI Act concern, ISO risk note, or internal control.'}),
        }

    def __init__(self, *args, **kwargs):
        super(AgenticRiskAssessmentForm, self).__init__(*args, **kwargs)
        for field_name in [
            'autonomy_level',
            'human_oversight',
            'data_sensitivity',
            'transparency_level',
            'temporal_adaptivity',
            'bias_exposure',
            'safety_impact',
        ]:
            self.fields[field_name].widget.attrs.update({
                'class': 'form-control',
                'placeholder': '0 to 100',
            })


class AgenticWorkflowForm(forms.Form):
    project_name = forms.CharField(
        required=False,
        max_length=120,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Example: Self-healing automation for checkout flow'})
    )
    objective = forms.CharField(
        required=True,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Describe the testing objective, application feature, or defect pattern you want the AI agents to analyze.'})
    )
    workflow_type = forms.ChoiceField(
        choices=[
            ('test_generation', 'Test Case Generation'),
            ('self_healing', 'Self-Healing Script Review'),
            ('bug_prediction', 'Bug Prediction & Risk'),
        ],
        widget=forms.Select(attrs={'class': 'form-control'})
    )


