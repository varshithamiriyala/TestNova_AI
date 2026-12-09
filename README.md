# EvolutionTestingAgenticAI — NeuroStack QA Agentic AI

This Django application implements a PDF-inspired agentic AI workflow for software testing. It includes a user-facing QA objective console, an AI governance risk assessment form, and admin account management.

## What is included

- `users/ai_service.py`: LangGraph + Groq orchestration for a three-stage QA workflow.
- `assets/templates/users/AgenticAIConsole.html`: interface for submitting QA objectives.
- `assets/templates/users/AgenticRiskAssessment.html`: AI governance risk assessment form.
- `admins/views.py`: admin activation and delete-user support.
- `EvolutionTestingAgenticAI/urls.py`: root route wiring for the new pages.

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Configure your Groq key in `EvolutionTestingAgenticAI/settings.py` or via environment variables:

```bash
set GROQ_API_KEY=your_groq_key_here
set GROQ_MODEL=llama-3.1-8b-instant
```

3. Apply database migrations:

```bash
python manage.py migrate
```

4. Run the server:

```bash
python manage.py runserver
```

5. Open the app in a browser:

```text
http://127.0.0.1:8000/
```

## Important pages

- `/AgenticAI/` — Agentic AI workflow console
- `/AgenticRisk/` — Agentic risk assessment form
- `/SurveyTable/` — Survey adoption and satisfaction summary
- `/AdminHome/` — Admin dashboard
- `/RegisterUsersView/` — Registered users list
- `/DeleteUser/?uid=<id>` — Delete a user record

## Agentic AI console input

The `AgenticAIConsole` form accepts:

- `Project / Feature name` (optional)
- `Testing objective` (required)
- `Workflow type` (required): `Test Case Generation`, `Self-Healing`, or `Bug Prediction`

### Sample input

```text
Project / Feature name: Checkout flow self-healing
Testing objective: Analyze the checkout process and generate an AI-driven testing workflow that covers payment validation, cart updates, address selection, and automated self-healing strategies for flaky selectors.
Workflow type: Self-Healing
```

## Example output

The application returns an AI-generated result with three main sections:

- `analysis`: a short objective summary, QA risk findings, and next-step recommendations.
- `workflow`: a concrete QA workflow or self-healing automation plan.
- `review`: strengths, weaknesses, and agentic risk observations.

### Sample output structure

```text
Analyzer Summary:
- Checkout flow includes payment validation, cart updates, address selection, and order confirmation.
- Key risks include flaky selectors in the payment frame, incomplete negative-payment coverage, and fragile page transitions.
- Recommended action: generate self-healing selector fallback logic, add state verification before each checkout step, and validate order receipts.

Generated Workflow:
1. Map checkout page selectors and identify critical automation points for payment, shipping address, and place-order actions.
2. Create automated tests for valid payment, failed payment, expired card, cart quantity changes, and order cancellation.
3. Add self-healing strategies that retry alternate selectors, validate DOM state before clicking, and log locator drift.
4. Include assertions for order confirmation, transaction IDs, and cart reset behavior after purchase.

Review & Risk Findings:
- Strength: workflow balances coverage and resilience with a strong focus on flaky UI selectors.
- Weakness: backend error scenarios for payment timeouts and gateway failures should be expanded.
- Risk: third-party payment components increase selector fragility and require fallback handling.
```

## AI workflow details

The `users/ai_service.py` pipeline uses a LangGraph `MessageGraph` with three nodes:
- `analyzer`: analyzes the testing objective
- `translator`: turns the analysis into a concrete QA workflow
- `tester`: evaluates strengths, weaknesses, and agentic risk factors

The backend calls `ChatGroq.invoke()` for each node, so a valid `GROQ_API_KEY` is required.

## Notes

- `EvolutionTestingAgenticAI/settings.py` includes `DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'` to avoid Django warnings.
- The `AgenticAIConsole` form sends `project_name`, `objective`, and `workflow_type` into the AI pipeline.
- The risk assessment view stores calculated governance metrics in `AgenticRiskAssessment`.

## Troubleshooting

- If the AI workflow fails, verify that `GROQ_API_KEY` is set correctly.
- If Django reports missing apps or template errors, ensure `users` and `admins` are listed in `INSTALLED_APPS`.
- If you see `Auto-created primary key used`, the `DEFAULT_AUTO_FIELD` setting is already configured in `EvolutionTestingAgenticAI/settings.py`.
