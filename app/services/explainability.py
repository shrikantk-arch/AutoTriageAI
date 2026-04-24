from typing import Dict, List

# SHAP can be integrated later; for POC we expose top features from TF-IDF terms via coefficients.

def simple_explain(probabilities, labels=("P1","P2","P3","P4")) -> Dict:
    top_idx = max(range(len(probabilities)), key=lambda i: probabilities[i])
    return {
        "top_label": labels[top_idx],
        "confidence": float(probabilities[top_idx])
    }
