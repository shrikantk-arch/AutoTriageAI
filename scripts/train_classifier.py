import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import pandas as pd
from app.models.embedder import TFIDFEmbedder
from app.models.classifier import SeverityClassifier
from app.config import DATA_DIR

if __name__ == "__main__":
    data_path = Path(DATA_DIR) / 'sample_incidents.xlsx'
    df = pd.read_excel(data_path, engine='openpyxl')

    # Build text field
    texts = (
        df['short_description'].fillna('') + ' ' +
        df['description'].fillna('') + ' ' +
        df['category'].fillna('') + ' ' +
        df['subcategory'].fillna('') + ' ' +
        df['cmdb_ci'].fillna('') + ' impact:' + df['impact'].fillna('') + ' urgency:' + df['urgency'].fillna('')
    ).tolist()

    y = df['final_severity'].fillna('P3').tolist()

    embedder = TFIDFEmbedder()
    embedder.fit(texts)

    X = embedder.transform(texts)

    clf = SeverityClassifier()
    clf.fit(X, y)

    print("Training completed. Artifacts saved in app/data/models/")
