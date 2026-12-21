import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.append(str(ROOT / "src"))

from data_preprocessing import load_data, clean_data
from feature_engineering import build_features, split_data
from model_training import train_best_model
from model_evaluation import evaluate

BASE = Path(r"D:\AI & ML\Consumer_Financial_Complaints")
RAW_PATH = BASE / "Dataset" / "Consumer Financial Complaints.csv"
CLEAN_PATH = BASE / "Dataset" / "Consumer_Financial_Complaints_Cleaned.csv"
MODEL_DIR = BASE / "Model_Outputs"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

data = clean_data(load_data(RAW_PATH))
data.to_csv(CLEAN_PATH, index=False)

X_train, X_test, y_train, y_test = split_data(*build_features(data))
models, best = train_best_model(X_train, y_train, MODEL_DIR / "trained_model.pkl")
evaluate(models, best, X_test, y_test, ROOT / "results")
print("Done. Check the results/ folder.")
