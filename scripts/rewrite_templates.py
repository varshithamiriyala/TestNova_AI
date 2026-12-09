from pathlib import Path

base = Path('d:/vscodeworkspace/EvolutionTestingAgenticAI/assets/templates/base.html')
index = Path('d:/vscodeworkspace/EvolutionTestingAgenticAI/assets/templates/index.html')
ulogin = Path('d:/vscodeworkspace/EvolutionTestingAgenticAI/assets/templates/UserLogin.html')
alogin = Path('d:/vscodeworkspace/EvolutionTestingAgenticAI/assets/templates/AdminLogin.html')
ureg = Path('d:/vscodeworkspace/EvolutionTestingAgenticAI/assets/templates/UserRegistrations.html')
admin_home = Path('d:/vscodeworkspace/EvolutionTestingAgenticAI/assets/templates/admins/AdminHome.html')
user_home = Path('d:/vscodeworkspace/EvolutionTestingAgenticAI/assets/templates/users/UserHomePage.html')

base.write_text('''{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>NeuroStack | AI Software Testing</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css" rel="stylesheet">
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
</head>
<body>
<nav class="navbar navbar-expand-lg navbar-dark">
    <div class="container">
        <a class="navbar-brand" href="{% url 'index' %}">
            <i class="fa-solid fa-brain"></i> NeuroStack
        </a>
        <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#nav">
            <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="nav">
            <ul class="navbar-nav ms-auto align-items-center">
                <li class="nav-item"><a class="nav-link" href="{% url 'index' %}">Home</a></li>
                <li class="nav-item"><a class="nav-link" href="{% url 'UserLogin' %}">Tester Login</a></li>
                <li class="nav-item"><a class="nav-link" href="{% url 'AdminLogin' %}">Admin Login</a></li>
                <li class="nav-item"><a class="nav-link" href="{% url 'UserRegister' %}">Register</a></li>
            </ul>
        </div>
    </div>
</nav>
<main>
    {% block contents %}
    {% endblock %}
</main>
<footer class="footer text-center">
    <div class="container py-4">
        <p class="mb-1">© 2026 NeuroStack — Generative + Agentic AI for Software Testing</p>
        <p class="small mb-0 text-muted">Quality Assurance, Test Automation, Self-Healing Scripts, and Responsible AI Adoption.</p>
    </div>
</footer>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
''','utf-8')

index.write_text('''{% extends 'base.html' %}
{% block contents %}
<section class="hero">
    <div class="container">
        <div class="row align-items-center">
            <div class="col-lg-7 hero-content">
                <span class="badge-soft">Generative + Agentic AI</span>
                <h1>Transform Software Testing with AI-driven QA</h1>
                <h3>Accelerate test coverage, build self-healing automation, and improve release confidence.</h3>
                <p>NeuroStack brings enterprise AI testing to teams by combining generative test case creation, self-healing script repair, intelligent prioritization, and automation code generation.</p>
                <div class="mt-4 d-flex flex-wrap gap-3">
                    <a href="{% url 'UserLogin' %}" class="btn btn-primary">Tester Login</a>
                    <a href="{% url 'UserRegister' %}" class="btn btn-secondary">Join the platform</a>
                </div>
            </div>
            <div class="col-lg-5 hero-panel">
                <div class="form-card">
                    <h2 class="mb-4">AI Testing Intelligence</h2>
                    <p class="text-muted">See why 40% of modern QA processes are increasingly delegated to AI for efficiency, accuracy, and faster delivery.</p>
                    <div class="stats-grid mt-4">
                        <div class="stat-card"><h3>70%</h3><p>Test Case Generation</p></div>
                        <div class="stat-card"><h3>60%</h3><p>Automation Code Generation</p></div>
                        <div class="stat-card"><h3>60%</h3><p>Agent-Driven Script Repair</p></div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>
<section class="section-block bg-dark">
    <div class="container">
        <div class="text-center mb-5">
            <h2>AI Testing Capabilities</h2>
            <p>Built for quality assurance teams seeking modern test automation, defect prediction, and intelligent risk-based coverage.</p>
        </div>
        <div class="cards-grid">
            <div class="feature-card"><i class="fa-solid fa-list-check"></i><h5>Generative Test Cases</h5><p>Automatically create positive, negative, edge case, and regression scenarios from user stories and code context.</p></div>
            <div class="feature-card"><i class="fa-solid fa-bolt"></i><h5>Self-Healing Automation</h5><p>AI agents detect broken locators, repair scripts, and keep test suites stable even as applications evolve.</p></div>
            <div class="feature-card"><i class="fa-solid fa-chart-line-up"></i><h5>Intelligent Prioritization</h5><p>Rank high-risk test cases using code changes, business impact, and historical defect patterns to maximize efficiency.</p></div>
            <div class="feature-card"><i class="fa-solid fa-code"></i><h5>Automation Code Generation</h5><p>Generate maintainable automation scripts and test data quickly for modern frameworks and CI/CD pipelines.</p></div>
        </div>
    </div>
</section>
<section class="section-block">
    <div class="container">
        <div class="row align-items-center gy-4">
            <div class="col-lg-6">
                <div class="section-panel">
                    <h2>Industry Survey Insights</h2>
                    <p>Surveyed testers, developers, and AI specialists report strong adoption for AI-generated test cases, automation generation, and agentic script repair across enterprise QA teams.</p>
                    <ul class="list-unstyled text-muted mt-4">
                        <li>• 70% adoption for AI test case generation</li>
                        <li>• 60% adoption for automation script generation</li>
                        <li>• 20-30% adoption for visual and performance AI testing</li>
                        <li>• Improved release velocity, defect detection, and QA confidence</li>
                    </ul>
                </div>
            </div>
            <div class="col-lg-6">
                <div class="section-panel">
                    <h2>Why Generative + Agentic AI?</h2>
                    <p>Traditional QA is slow, manual, and fragile. NeuroStack uses AI to reduce repetitive effort, broaden coverage, and empower test teams with adaptive automation.</p>
                    <div class="mt-4">
                        <div class="mb-3"><strong>Benefits:</strong> faster releases, higher accuracy, smarter planning, and reduced maintenance.</div>
                        <div><strong>Challenges solved:</strong> script flakiness, broken locators, test drift, and low automation ROI.</div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>
<section class="section-block bg-dark">
    <div class="container text-center">
        <h2>Core AI Testing Modules</h2>
        <div class="cards-grid mt-4">
            <div class="feature-card"><i class="fa-solid fa-microscope"></i><h5>Analysis</h5><p>Inspect requirements and code to discover testing gaps and risk areas.</p></div>
            <div class="feature-card"><i class="fa-solid fa-robot"></i><h5>Agent Planning</h5><p>Plan automated actions, repair paths, and testing sequences without manual oversight.</p></div>
            <div class="feature-card"><i class="fa-solid fa-database"></i><h5>Memory</h5><p>Persist testing history, heuristics, and previous fixes for continuous improvement.</p></div>
            <div class="feature-card"><i class="fa-solid fa-check-double"></i><h5>Governance</h5><p>Monitor QA workflows, maintain audit trails, and enforce enterprise quality policies.</p></div>
        </div>
    </div>
</section>
{% endblock %}
''','utf-8')

ulogin.write_text('''{% extends 'base.html' %}
{% block contents %}
<section class="hero">
    <div class="container">
        <div class="row align-items-center">
            <div class="col-lg-6 hero-content">
                <span class="badge-soft">AI Test Access</span>
                <h1>Tester Login</h1>
                <h3>Enter the NeuroStack QA console for intelligent software testing workflows.</h3>
                <p>Track agentic automation, generate test cases, and validate AI-driven quality checks with secure sign-on.</p>
            </div>
            <div class="col-lg-5 offset-lg-1 hero-panel">
                <div class="form-card">
                    <h2 class="mb-4">QA Team Access</h2>
                    <form action="{% url 'UserLoginCheck' %}" method="POST">
                        {% csrf_token %}
                        <div class="mb-3"><label class="form-label text-white">User ID</label><input type="text" name="loginid" class="form-control" placeholder="Enter User ID" required></div>
                        <div class="mb-3"><label class="form-label text-white">Password</label><input type="password" name="pswd" class="form-control" placeholder="Enter Password" required></div>
                        {% if messages %}{% for message in messages %}<div class="alert alert-warning">{{ message }}</div>{% endfor %}{% endif %}
                        <div class="d-grid gap-3 mt-4"><button class="btn btn-primary" type="submit"><i class="fa-solid fa-right-to-bracket me-2"></i>Sign In</button></div>
                    </form>
                    <div class="mt-4 text-muted small">AI-driven QA workflows, test automation orchestration, and self-healing diagnostics.</div>
                </div>
            </div>
        </div>
    </div>
</section>
{% endblock %}
''','utf-8')

alogin.write_text('''{% extends 'base.html' %}
{% block contents %}
<section class="hero">
    <div class="container">
        <div class="row align-items-center">
            <div class="col-lg-6 hero-content">
                <span class="badge-soft">Governance Portal</span>
                <h1>Administrator Login</h1>
                <h3>Secure access for AI testing governance, audit oversight, and enterprise QA administration.</h3>
                <p>Manage users, activation workflows, and the AI adoption lifecycle with centralized control.</p>
            </div>
            <div class="col-lg-5 offset-lg-1 hero-panel">
                <div class="form-card">
                    <h2 class="mb-4">Admin Access</h2>
                    <form action="{% url 'AdminLoginCheck' %}" method="POST">
                        {% csrf_token %}
                        <div class="mb-3"><label class="form-label text-white">Administrator ID</label><input type="text" name="loginid" class="form-control" placeholder="Enter Admin ID" required></div>
                        <div class="mb-3"><label class="form-label text-white">Password</label><input type="password" name="pswd" class="form-control" placeholder="Enter Password" required></div>
                        {% if messages %}{% for message in messages %}<div class="alert alert-warning">{{ message }}</div>{% endfor %}{% endif %}
                        <div class="d-grid gap-3 mt-4"><button class="btn btn-primary" type="submit"><i class="fa-solid fa-shield-halved me-2"></i>Access Console</button></div>
                    </form>
                    <div class="mt-4 text-muted small">Approve testing readiness, activate users, and supervise agentic QA adoption.</div>
                </div>
            </div>
        </div>
    </div>
</section>
{% endblock %}
''','utf-8')

ureg.write_text('''{% extends 'base.html' %}
{% block contents %}
<section class="hero">
    <div class="container">
        <div class="row align-items-center">
            <div class="col-lg-5 hero-content">
                <span class="badge-soft">Join AI QA</span>
                <h1>Create your NeuroStack account</h1>
                <h3>Register to participate in generative and agentic AI-driven software testing.</h3>
                <p>Sign up to access advanced QA automation, test case generation, and enterprise governance services.</p>
            </div>
            <div class="col-lg-7 hero-panel">
                <div class="form-card">
                    <h2 class="mb-4">Registration</h2>
                    <form action="{% url 'UserRegisterActions' %}" method="POST">
                        {% csrf_token %}
                        <div class="row g-3">
                            <div class="col-md-6"><label class="form-label text-white">Full Name</label>{{ form.name }}</div>
                            <div class="col-md-6"><label class="form-label text-white">User ID</label>{{ form.loginid }}</div>
                            <div class="col-md-6"><label class="form-label text-white">Password</label>{{ form.password }}</div>
                            <div class="col-md-6"><label class="form-label text-white">Mobile</label>{{ form.mobile }}</div>
                            <div class="col-md-6"><label class="form-label text-white">Email</label>{{ form.email }}</div>
                            <div class="col-md-6"><label class="form-label text-white">Locality</label>{{ form.locality }}</div>
                            <div class="col-md-6"><label class="form-label text-white">City</label>{{ form.city }}</div>
                            <div class="col-md-6"><label class="form-label text-white">State</label>{{ form.state }}</div>
                            <div class="col-12"><label class="form-label text-white">Address</label>{{ form.address }}</div>
                        </div>
                        {{ form.status }}
                        {% if messages %}{% for message in messages %}<div class="alert alert-warning mt-3">{{ message }}</div>{% endfor %}{% endif %}
                        <div class="d-grid mt-4"><button class="btn btn-primary" type="submit"><i class="fa-solid fa-user-plus me-2"></i>Create Account</button></div>
                    </form>
                    <div class="mt-4 text-muted small">Your account will be reviewed and activated for enterprise AI testing governance.</div>
                </div>
            </div>
        </div>
    </div>
</section>
{% endblock %}
''','utf-8')

admin_home.write_text('''{% extends 'admins/adminbase.html' %}
{% block contents %}
<section class="section-block">
    <div class="container">
        <div class="row g-4">
            <div class="col-lg-4"><div class="stat-card"><h3>Active</h3><p>Corporate AI testing adoption</p></div></div>
            <div class="col-lg-4"><div class="stat-card"><h3>70%</h3><p>AI Test Case Generation</p></div></div>
            <div class="col-lg-4"><div class="stat-card"><h3>60%</h3><p>Automation Generation</p></div></div>
        </div>
        <div class="mt-5 section-panel">
            <h2>Admin Dashboard</h2>
            <p>Monitor registered users, approve activations, and review enterprise AI testing readiness across modern QA workflows.</p>
            <div class="row mt-4 gy-4">
                <div class="col-md-6">
                    <div class="feature-card"><i class="fa-solid fa-user-check"></i><h5>Reviewer Access</h5><p>Approve or reject incoming registration requests for the QA platform.</p></div>
                </div>
                <div class="col-md-6">
                    <div class="feature-card"><i class="fa-solid fa-shield-halved"></i><h5>Governance Rules</h5><p>Enforce policy for AI agents, test automation, and quality assurance workflows.</p></div>
                </div>
            </div>
        </div>
    </div>
</section>
{% endblock %}
''','utf-8')

user_home.write_text('''{% extends 'users/userbase.html' %}
{% block contents %}
<section class="section-block">
    <div class="container">
        <div class="row align-items-center gy-4">
            <div class="col-lg-7">
                <h2>Welcome to NeuroStack QA</h2>
                <p>Access AI-powered software testing capabilities for generative test scenarios, automated script repair, and risk-based quality assurance.</p>
                <div class="cards-grid mt-4">
                    <div class="feature-card"><i class="fa-solid fa-list-check"></i><h5>Test Generation</h5><p>Build comprehensive test cases from requirements, code changes, and historical bug patterns.</p></div>
                    <div class="feature-card"><i class="fa-solid fa-bug"></i><h5>Bug Prediction</h5><p>Use AI to identify defect-prone areas and focus testing where it matters most.</p></div>
                </div>
            </div>
            <div class="col-lg-5">
                <div class="section-panel">
                    <h3>AI Testing Workflow</h3>
                    <p>Analyzer Agents inspect applications, Translator Agents generate automation scripts, and Tester Agents execute self-healing validation.</p>
                </div>
            </div>
        </div>
        <div class="mt-5 stats-grid">
            <div class="stat-card"><h3>83%</h3><p>LSTM-KNN prioritization accuracy</p></div>
            <div class="stat-card"><h3>91.5%</h3><p>AST+PDG clone detection accuracy</p></div>
            <div class="stat-card"><h3>40%</h3><p>AI adoption in QA processes</p></div>
        </div>
    </div>
</section>
{% endblock %}
''','utf-8')
print('rewritten templates')
