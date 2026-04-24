from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from typing import List, Dict
import pandas as pd
from .models.embedder import TFIDFEmbedder
from .models.classifier import SeverityClassifier, LABELS
from .models.llm_client import classify_with_mock
from .models.policy import Policy
from .services.assignment import rank_engineers
from .utils import log_decision

app = FastAPI(title="Incident Severity & Assignment – POC")

embedder = TFIDFEmbedder().load()
classifier = SeverityClassifier().load()
policy = Policy()

class IncidentIn(BaseModel):
    short_description: str
    description: str = ""
    category: str = ""
    subcategory: str = ""
    cmdb_ci: str = ""
    impact: str = ""
    urgency: str = ""
    domain: str = "Customer Onboarding"
    required_skills: str = ""

class PredictionOut(BaseModel):
    llm_severity: str
    rationale: str
    evidence_terms: List[str]
    confidence: float
    final_severity: str
    policy_flags: Dict[str, bool]


@app.post("/classify", response_model=PredictionOut)
async def classify(inc: IncidentIn):
    text = " ".join([
        inc.short_description or "",
        inc.description or "",
        inc.category or "",
        inc.subcategory or "",
        inc.cmdb_ci or "",
        f"impact:{inc.impact} urgency:{inc.urgency}"
    ])

    llm = classify_with_mock(text)

    X = embedder.transform([text])
    probs = classifier.predict_proba(X)[0]
    labels = LABELS
    conf = float(max(probs))

    flags = policy.apply(text)

    # Fusion logic
    final = llm["severity"]
    if flags.get('p1_keyword_hit') and final != 'P1':
        final = 'P1'
    else:
        top_idx = int(probs.argmax())
        top_label = labels[top_idx]
        if top_label != final and conf >= 0.75:
            final = top_label

    result = {
        "llm_severity": llm["severity"],
        "rationale": llm["rationale"],
        "evidence_terms": llm.get("evidence_terms", []),
        "confidence": round(conf,3),
        "final_severity": final,
        "policy_flags": flags
    }

    log_decision({"type":"classification","input":inc.dict(),"result":result})
    return result


@app.post("/assign")
async def assign(inc: IncidentIn):
    # For assignment, we assume final severity is from classify endpoint in real flow
    incident = inc.dict()
    incident['final_severity'] = incident.get('final_severity','P3')
    ranked = rank_engineers(incident)
    log_decision({"type":"assignment","input":incident,"result":ranked})
    return {"candidates": ranked}


@app.post("/batch")
async def batch(file: UploadFile = File(...)):
    df = pd.read_excel(file.file, engine='openpyxl')
    outputs = []
    for _, row in df.iterrows():
        inc = IncidentIn(
            short_description=str(row.get('short_description','')),
            description=str(row.get('description','')),
            category=str(row.get('category','')),
            subcategory=str(row.get('subcategory','')),
            cmdb_ci=str(row.get('cmdb_ci','')),
            impact=str(row.get('impact','')),
            urgency=str(row.get('urgency','')),
            domain=str(row.get('domain','Customer Onboarding')),
            required_skills=str(row.get('required_skills','')),
        )
        text = " ".join([
            inc.short_description or "",
            inc.description or "",
            inc.category or "",
            inc.subcategory or "",
            inc.cmdb_ci or "",
            f"impact:{inc.impact} urgency:{inc.urgency}"
        ])
        llm = classify_with_mock(text)
        X = embedder.transform([text])
        probs = classifier.predict_proba(X)[0]
        conf = float(max(probs))
        flags = policy.apply(text)
        final = llm['severity']
        if flags.get('p1_keyword_hit') and final != 'P1':
            final = 'P1'
        else:
            import numpy as np
            top_idx = int(np.argmax(probs))
            labels = ['P1','P2','P3','P4']
            top_label = labels[top_idx]
            if top_label != final and conf >= 0.75:
                final = top_label
        outputs.append({
            **row.to_dict(),
            'llm_severity': llm['severity'],
            'rationale': llm['rationale'],
            'evidence_terms': ",".join(llm.get('evidence_terms', [])),
            'confidence': round(conf,3),
            'final_severity': final
        })
    out_df = pd.DataFrame(outputs)
    return out_df.to_dict(orient='records')
