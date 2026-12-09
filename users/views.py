# Create your views here.
import json
import logging

from django.shortcuts import render, HttpResponse
from django.contrib import messages
from .forms import UserRegistrationForm, AgenticRiskAssessmentForm, AgenticWorkflowForm
from .models import AgenticRiskAssessment, UserRegistrationModel
from .ai_service import run_agentic_workflow, run_survey_table_analysis
from django.conf import settings

logger = logging.getLogger(__name__)


# Create your views here.
def UserRegisterActions(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            logger.info('User registration created loginid=%s email=%s status=%s', user.loginid, user.email, user.status)
            messages.success(request, 'You have been successfully registered')
            form = UserRegistrationForm()
            return render(request, 'UserRegistrations.html', {'form': form})
        else:
            messages.success(request, 'Email or Mobile Already Existed')
            logger.warning('User registration validation failed errors=%s', form.errors.as_json())
    else:
        form = UserRegistrationForm()
    return render(request, 'UserRegistrations.html', {'form': form})


def UserLoginCheck(request):
    if request.method == "POST":
        loginid = request.POST.get('loginid')
        pswd = request.POST.get('pswd')
        logger.info('User login attempt loginid=%s', loginid)
        try:
            check = UserRegistrationModel.objects.get(loginid=loginid, password=pswd)
            status = check.status
            if status == "activated":
                request.session['id'] = check.id
                request.session['loggeduser'] = check.name
                request.session['loginid'] = loginid
                request.session['email'] = check.email
                logger.info('User login successful loginid=%s user_id=%s', loginid, check.id)
                return render(request, 'users/UserHomePage.html', {})
            else:
                logger.warning('User login blocked inactive account loginid=%s status=%s', loginid, status)
                messages.success(request, 'Your Account Not at activated')
                return render(request, 'UserLogin.html')
        except UserRegistrationModel.DoesNotExist:
            logger.warning('User login failed invalid credentials loginid=%s', loginid)
        except Exception:
            logger.exception('Unexpected user login error loginid=%s', loginid)
        messages.success(request, 'Invalid Login id and password')
    return render(request, 'UserLogin.html', {})


def UserHome(request):
    return render(request, 'users/UserHomePage.html', {})


def AgenticAIConsole(request):
    result = None
    if request.method == 'POST':
        form = AgenticWorkflowForm(request.POST)
        if form.is_valid():
            project_name = form.cleaned_data.get('project_name', '').strip()
            objective = form.cleaned_data.get('objective', '').strip()
            workflow_type = form.cleaned_data.get('workflow_type', 'test_generation')
            result = run_agentic_workflow(objective, workflow_type=workflow_type, project_name=project_name)
            if result.get('error'):
                messages.warning(request, 'Agentic AI workflow could not complete: %s' % result.get('error'))
        else:
            messages.warning(request, 'Please correct the highlighted fields to run the AI workflow.')
    else:
        form = AgenticWorkflowForm()
    return render(request, 'users/AgenticAIConsole.html', {'form': form, 'result': result})


def AgenticRiskAssessmentView(request):
    assessment = None
    if request.method == 'POST':
        form = AgenticRiskAssessmentForm(request.POST)
        if form.is_valid():
            assessment = form.save(commit=False)
            assessment.loginid = request.session.get('loginid', '')
            assessment.user_name = request.session.get('loggeduser', '')
            score_components = [
                assessment.autonomy_level * 0.22,
                (100 - assessment.human_oversight) * 0.16,
                assessment.data_sensitivity * 0.18,
                (100 - assessment.transparency_level) * 0.14,
                assessment.temporal_adaptivity * 0.1,
                assessment.bias_exposure * 0.1,
                assessment.safety_impact * 0.1,
            ]
            risk_score = min(100.0, sum(score_components))
            if risk_score < 35:
                risk_tier = 'minimal'
            elif risk_score < 60:
                risk_tier = 'limited'
            elif risk_score < 85:
                risk_tier = 'high'
            else:
                risk_tier = 'unacceptable'
            violation_probability = min(100.0, round(risk_score + 8.0, 1))
            compliance_status = 'Compliant' if risk_score < 60 else 'Needs Review'
            triggered = []
            if assessment.autonomy_level > 65:
                triggered.append('High autonomy level')
            if assessment.human_oversight < 40:
                triggered.append('Reduced oversight')
            if assessment.data_sensitivity > 70:
                triggered.append('Sensitive data')
            if assessment.transparency_level < 50:
                triggered.append('Low transparency')
            if assessment.safety_impact > 60:
                triggered.append('High safety impact')
            assessment.risk_score = round(risk_score, 1)
            assessment.risk_tier = risk_tier
            assessment.violation_probability = violation_probability
            assessment.compliance_status = compliance_status
            assessment.triggered_rules = ', '.join(triggered) or 'None'
            assessment.shap_explanation = (
                f'Risk is mostly driven by autonomy={assessment.autonomy_level}, '
                f'oversight={assessment.human_oversight}, data sensitivity={assessment.data_sensitivity}, '
                f'transparency={assessment.transparency_level}, and safety impact={assessment.safety_impact}.'
            )
            assessment.agent_summary = (
                f'Agentic risk assessment for "{assessment.system_name}" in domain {assessment.domain}. '
                f'The system is evaluated as {risk_tier} risk with a score of {assessment.risk_score}%. '
                f'Compliance status is {compliance_status}.'
            )
            assessment.save()
            messages.success(request, 'Agentic risk assessment saved for review.')
        else:
            messages.warning(request, 'Please correct the highlighted risk assessment details.')
    else:
        form = AgenticRiskAssessmentForm()
    return render(request, 'users/AgenticRiskAssessment.html', {'form': form, 'assessment': assessment})


def SurveyTablePage(request):
    survey_rows = [
        {
            'key': 'ai_test_case_generation',
            'technology': 'AI Test Case Generation',
            'adoption_count': 48,
            'satisfaction_score': 4.1,
            'notes': 'Strong interest for automation, especially in regression coverage.'
        },
        {
            'key': 'ai_bug_prediction',
            'technology': 'AI Bug Prediction',
            'adoption_count': 42,
            'satisfaction_score': 3.8,
            'notes': 'Moderate adoption; users want better explainability.'
        },
        {
            'key': 'self_healing_script_repair',
            'technology': 'Self-Healing Script Repair',
            'adoption_count': 34,
            'satisfaction_score': 4.2,
            'notes': 'High satisfaction for reduced maintenance effort.'
        },
        {
            'key': 'automated_regression_validation',
            'technology': 'Automated Regression Validation',
            'adoption_count': 39,
            'satisfaction_score': 4.0,
            'notes': 'Valued for speeding up release cycles.'
        },
        {
            'key': 'performance_anomaly_detection',
            'technology': 'Performance Anomaly Detection',
            'adoption_count': 29,
            'satisfaction_score': 3.7,
            'notes': 'Lower adoption due to integration and tooling gaps.'
        },
    ]
    query_text = ''
    dynamic_response = None
    if request.method == 'POST':
        for row in survey_rows:
            adoption_value = request.POST.get(f"adoption_{row['key']}", '').strip()
            satisfaction_value = request.POST.get(f"satisfaction_{row['key']}", '').strip()
            if adoption_value.isdigit():
                row['adoption_count'] = int(adoption_value)
            else:
                try:
                    row['adoption_count'] = int(float(adoption_value))
                except (ValueError, TypeError):
                    pass
            try:
                row['satisfaction_score'] = float(satisfaction_value)
            except (ValueError, TypeError):
                pass
        query_text = request.POST.get('survey_query', '').strip()
        if query_text:
            try:
                analysis_result = run_survey_table_analysis(query_text, survey_rows)
                dynamic_response = analysis_result.get('analysis')
            except Exception as exc:
                dynamic_response = f'Could not generate analysis: {exc}'
        else:
            dynamic_response = 'Please enter a query to analyze the survey table.'

    total_adoption = sum(row['adoption_count'] for row in survey_rows)
    for row in survey_rows:
        row['adoption_percent'] = round((row['adoption_count'] / total_adoption) * 100, 1) if total_adoption else 0.0
        row['satisfaction_percent'] = round((row['satisfaction_score'] / 5.0) * 100, 1)
        row['adoption_display'] = f"{row['adoption_percent']}%"
        row['satisfaction_display'] = f"{row['satisfaction_score']:.1f}/5 ({row['satisfaction_percent']}%)"

    sample_analysis_prompt = (
        'Analyze the survey table for AI testing technologies and summarize the main adoption drivers, ' \
        'the top satisfaction signals, and one recommendation for QA teams moving to AI-assisted testing.'
    )
    sample_analysis = (
        'The survey shows that AI-assisted test case generation and self-healing script repair have the highest ' \
        'satisfaction levels, while adoption remains strongest for test generation overall. Common adoption ' \
        'barriers are integration complexity, trust in AI outputs, and skills gaps. Recommendation: start with ' \
        'small pilot projects that combine AI-generated tests with human review, then expand to self-healing and ' \
        'regression validation once confidence grows.'
    )

    return render(request, 'users/SurveyTable.html', {
        'survey_rows': survey_rows,
        'sample_analysis_prompt': sample_analysis_prompt,
        'sample_analysis': sample_analysis,
        'dynamic_response': dynamic_response,
        'query_text': query_text,
    })

