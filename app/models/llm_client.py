import os
from typing import Dict, List
from .policy import Policy
from ..config import AZURE_OPENAI_API_KEY, AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_DEPLOYMENT

# Simple mock LLM: uses rules to emit severity, rationale, evidence

policy = Policy()

FEW_SHOT = [
    {
        "incident": "Production onboarding service down; all new account creations failing.",
        "label": "P1",
        "evidence": ["production","service down","all new account creations failing"],
        "rationale": "Production outage impacting all customer onboarding."
    },
    {
        "incident": "UAT KYC API timing out intermittently.",
        "label": "P3",
        "evidence": ["UAT","intermittent","KYC API"],
        "rationale": "Non-production environment; intermittent issue."
    },
]


def classify_with_mock(incident_text: str) -> Dict:
    t = incident_text.lower()
    flags = policy.apply(t)
    if flags['p1_keyword_hit'] or ('production' in t and ('down' in t or 'cannot' in t)):
        sev = 'P1'
        rat = 'Indicators of production outage or critical impact.'
        ev = ['production','outage','critical','cannot']
    elif flags['p2_keyword_hit'] or ('prod' in t and ('latency' in t or 'degraded' in t)):
        sev = 'P2'
        rat = 'Degradation in production impacting users but not complete outage.'
        ev = ['degraded','latency','prod']
    elif flags['nonprod_marker']:
        sev = 'P4'
        rat = 'Non-production environment; lower business impact.'
        ev = ['uat','sit','dev','test']
    else:
        sev = 'P3'
        rat = 'Functional issue likely impacting a subset of users.'
        ev = ['subset','functional issue']

    return {"severity": sev, "rationale": rat, "evidence_terms": ev}


# Placeholder for future Azure OpenAI call (not used by default in POC)
def classify_with_azure(prompt: str) -> Dict:
    if not (AZURE_OPENAI_API_KEY and AZURE_OPENAI_ENDPOINT):
        return None
    # Intentionally left as a stub to avoid external calls in POC environment.
    # Implement with azure-ai-openai SDK in production.
    return None
