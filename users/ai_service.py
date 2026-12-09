import logging
import os
from typing import Dict, Optional

from django.conf import settings
from langchain_core.messages import AIMessage, HumanMessage
from langchain_groq.chat_models import ChatGroq
from langgraph.graph.message import MessageGraph

logger = logging.getLogger(__name__)


def _get_groq_config():
    model_name = getattr(settings, 'GROQ_MODEL', None) or os.environ.get('GROQ_MODEL') or 'llama-3.1-8b-instant'
    api_key = getattr(settings, 'GROQ_API_KEY', None) or os.environ.get('GROQ_API_KEY')
    return model_name, api_key


def _build_groq_client() -> ChatGroq:
    model_name, api_key = _get_groq_config()
    if not api_key:
        raise ValueError('Missing Groq API key. Set GROQ_API_KEY in settings or environment.')
    return ChatGroq(
        model_name=model_name,
        groq_api_key=api_key,
        temperature=0.2,
        max_tokens=1400,
        stop=['###'],
    )


def _compose_context_header(project_name: Optional[str]) -> str:
    if project_name:
        return f"Project context: {project_name}\n"
    return ''


def _compose_analysis_prompt(objective: str, workflow_type: str, project_name: Optional[str] = None) -> str:
    if workflow_type == 'self_healing':
        objective_desc = 'Review the following QA objective from the perspective of self-healing automation and broken test script repair.'
    elif workflow_type == 'bug_prediction':
        objective_desc = 'Review the following QA objective from the perspective of defect prediction, risk analysis, and high-risk test areas.'
    else:
        objective_desc = 'Review the following QA objective from the perspective of generative test case creation and test automation planning.'

    return (
        f"You are an expert AI-driven software testing architect.\n"
        f"The system uses Generative AI and Agentic AI to transform testing objectives into concrete QA workflows.\n"
        f"{objective_desc}\n"
        f"{_compose_context_header(project_name)}"
        f"Objective:\n{objective}\n\n"
        f"Produce a short analysis with three sections:\n"
        f"1. Summary of the objective\n"
        f"2. Important QA risks and coverage gaps\n"
        f"3. A concise agentic action plan for the next testing step.\n"
        f"Use bullet points and keep the answer focused on practical testing outcomes."
    )


def _compose_translation_prompt(analysis: str, objective: str, workflow_type: str, project_name: Optional[str] = None) -> str:
    if workflow_type == 'self_healing':
        guidance = (
            'Generate a self-healing testing workflow, including broken locator repair strategies, script validation checks, and automation maintenance steps.'
        )
    elif workflow_type == 'bug_prediction':
        guidance = (
            'Generate a bug prediction workflow that highlights likely defect sources, test scenarios for high-risk areas, and risk mitigation suggestions.'
        )
    else:
        guidance = (
            'Generate a generative test case workflow that includes positive, negative, and edge test scenarios, plus automation execution notes.'
        )

    return (
        f"You are an AI translator for QA workflows.\n"
        f"Use the analysis output below to create a concrete testing workflow or automation strategy.\n"
        f"{_compose_context_header(project_name)}"
        f"Objective:\n{objective}\n\n"
        f"Analysis:\n{analysis}\n\n"
        f"{guidance}\n"
        f"Return the result as a list of workflow steps and explain how the plan supports quality assurance."
    )


def _compose_evaluation_prompt(workflow: str, analysis: str, objective: str, project_name: Optional[str] = None) -> str:
    return (
        f"You are an AI tester that reviews generated QA workflows for quality, risk, and improvements.\n"
        f"{_compose_context_header(project_name)}"
        f"Objective:\n{objective}\n\n"
        f"Analysis:\n{analysis}\n\n"
        f"Generated workflow:\n{workflow}\n\n"
        f"Identify the top three strengths, the top three weaknesses, and any agentic risk factors.\n"
        f"Also propose one practical improvement or mitigation for the generated workflow."
    )


def _invoke_node(client: ChatGroq, prompt: str) -> str:
    response = client.invoke([HumanMessage(content=prompt)])
    return getattr(response, 'content', str(response))


def run_survey_table_analysis(query: str, survey_rows: list) -> Dict[str, str]:
    if not query or not query.strip():
        return {'analysis': 'Query is required.'}
    client = _build_groq_client()
    table_text = '\n'.join([
        f"- {row['technology']}: adoption count {row['adoption_count']}, satisfaction score {row['satisfaction_score']} / 5. Notes: {row['notes']}"
        for row in survey_rows
    ])
    prompt = (
        f'You are an expert QA analyst. Use the survey table below to answer the user question with a concise, practical response. ' \
        f'Provide insight that emphasizes adoption, satisfaction, and AI testing trends.\n\n'
        f'Survey Data:\n{table_text}\n\n'
        f'User query: {query}\n'
        f'Response:'
    )
    response = _invoke_node(client, prompt)
    return {'analysis': response}


def run_agentic_workflow(objective: str, workflow_type: str = 'test_generation', project_name: Optional[str] = None) -> Dict[str, Optional[str]]:
    if not objective or not objective.strip():
        return {'error': 'Objective is required.'}

    try:
        client = _build_groq_client()
        graph = MessageGraph()

        def analyzer(state):
            prompt = _compose_analysis_prompt(state[0].content, workflow_type, project_name=project_name)
            return [AIMessage(content=_invoke_node(client, prompt))]

        def translator(state):
            analysis_text = state[-1].content
            prompt = _compose_translation_prompt(analysis_text, state[0].content, workflow_type, project_name=project_name)
            return [AIMessage(content=_invoke_node(client, prompt))]

        def tester(state):
            workflow_text = state[-1].content
            analysis_text = state[-2].content if len(state) >= 3 else ''
            prompt = _compose_evaluation_prompt(workflow_text, analysis_text, state[0].content, project_name=project_name)
            return [AIMessage(content=_invoke_node(client, prompt))]

        graph.add_node('analyzer', analyzer)
        graph.add_node('translator', translator)
        graph.add_node('tester', tester)
        graph.add_edge('analyzer', 'translator')
        graph.add_edge('translator', 'tester')
        graph.set_entry_point('analyzer').set_finish_point('tester')

        compiled = graph.compile()
        messages = compiled.invoke([HumanMessage(content=objective)])

        analysis = getattr(messages[1], 'content', '') if len(messages) > 1 else ''
        workflow = getattr(messages[2], 'content', '') if len(messages) > 2 else ''
        review = getattr(messages[3], 'content', '') if len(messages) > 3 else ''

        return {
            'objective': objective,
            'workflow_type': workflow_type,
            'analysis': analysis,
            'workflow': workflow,
            'review': review,
        }
    except Exception as exc:
        logger.exception('Agentic workflow failed for objective=%s', objective)
        return {'error': str(exc)}
