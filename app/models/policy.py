from dataclasses import dataclass, field
from typing import List, Dict

@dataclass
class Policy:
    p1_keywords: List[str] = field(default_factory=lambda: [
        'production outage','prod outage','system down','cannot login','trading halted',
        'data loss','security breach','regulatory breach','p0','sev1'
    ])
    p2_keywords: List[str] = field(default_factory=lambda: [
        'degraded','latency','slow','intermittent','partial outage','payment delays'
    ])
    force_lower_if_nonprod: bool = True
    nonprod_markers: List[str] = field(default_factory=lambda: ['uat','sit','dev','test','non prod','non-prod','staging'])

    def apply(self, text: str) -> Dict[str,bool]:
        t = text.lower()
        flags = {
            'p1_keyword_hit': any(k in t for k in self.p1_keywords),
            'p2_keyword_hit': any(k in t for k in self.p2_keywords),
            'nonprod_marker': any(k in t for k in self.nonprod_markers),
        }
        return flags
