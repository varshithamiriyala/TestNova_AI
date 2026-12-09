from django.db import models

# Create your models here.
class UserRegistrationModel(models.Model):
    name = models.CharField(max_length=100)
    loginid = models.CharField(unique=True, max_length=100)
    password = models.CharField(max_length=100)
    mobile = models.CharField(unique=True, max_length=100)
    email = models.CharField(unique=True, max_length=100)
    locality = models.CharField(max_length=100)
    address = models.CharField(max_length=1000)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    status = models.CharField(max_length=100)

    def __str__(self):
        return self.loginid

    class Meta:
        db_table = 'UserRegistrations'


class AgenticRiskAssessment(models.Model):
    DOMAIN_CHOICES = (
        ('healthcare', 'Healthcare'),
        ('finance', 'Finance'),
        ('autonomous', 'Autonomous Systems'),
    )

    RISK_CHOICES = (
        ('minimal', 'Minimal'),
        ('limited', 'Limited'),
        ('high', 'High'),
        ('unacceptable', 'Unacceptable'),
    )

    loginid = models.CharField(max_length=100)
    user_name = models.CharField(max_length=100, blank=True)
    system_name = models.CharField(max_length=150)
    domain = models.CharField(max_length=30, choices=DOMAIN_CHOICES)
    use_case = models.TextField()
    autonomy_level = models.IntegerField()
    human_oversight = models.IntegerField()
    data_sensitivity = models.IntegerField()
    transparency_level = models.IntegerField()
    temporal_adaptivity = models.IntegerField()
    bias_exposure = models.IntegerField()
    safety_impact = models.IntegerField()
    policy_context = models.TextField(blank=True)
    risk_tier = models.CharField(max_length=30, choices=RISK_CHOICES)
    risk_score = models.FloatField()
    violation_probability = models.FloatField()
    compliance_status = models.CharField(max_length=80)
    triggered_rules = models.TextField(blank=True)
    shap_explanation = models.TextField(blank=True)
    agent_summary = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return '%s - %s' % (self.system_name, self.risk_tier)

    class Meta:
        db_table = 'AgenticRiskAssessments'
        ordering = ['-created_at']



