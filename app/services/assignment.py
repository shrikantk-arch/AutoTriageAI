import pandas as pd
from typing import Dict, List
import math
import os
from ..config import DATA_DIR

ENGINEERS_CSV = os.path.join(DATA_DIR, 'engineers.csv')


def load_engineers() -> pd.DataFrame:
    return pd.read_csv(ENGINEERS_CSV)


def jaccard(a: set, b: set) -> float:
    if not a and not b:
        return 0.0
    return len(a & b) / len(a | b)


def score_engineer(incident: Dict, eng: Dict, weights: Dict) -> float:
    req_skills = set((incident.get('required_skills') or '').split(',')) if incident.get('required_skills') else set()
    eng_skills = set((eng.get('skills') or '').split(','))

    skill_match = jaccard({s.strip().lower() for s in req_skills}, {s.strip().lower() for s in eng_skills})
    domain_match = 1.0 if (incident.get('domain','').lower() in (eng.get('domains','').lower())) else 0.5
    availability = 1.0 if str(eng.get('is_oncall')).lower() in ('1','true','yes') else 0.7
    workload_penalty = float(eng.get('workload',0)) / max(1.0, float(eng.get('max_concurrent',5)))
    sla_urgency = 1.0 if incident.get('final_severity') in ('P1','P2') else 0.6

    return (weights.get('w1',0.35)*skill_match +
            weights.get('w2',0.2)*domain_match +
            weights.get('w3',0.15)*availability +
            weights.get('w4',0.2)*sla_urgency -
            weights.get('w5',0.1)*workload_penalty)


def rank_engineers(incident: Dict, weights: Dict = None, top_n: int = 3) -> List[Dict]:
    weights = weights or {}
    df = load_engineers()
    scored = []
    for _, row in df.iterrows():
        s = score_engineer(incident, row.to_dict(), weights)
        scored.append({**row.to_dict(), 'score': round(s,3)})
    ranked = sorted(scored, key=lambda x: x['score'], reverse=True)[:top_n]
    return ranked
