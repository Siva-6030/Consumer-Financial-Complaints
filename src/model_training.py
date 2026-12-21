import joblib
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder
from xgboost import XGBClassifier
from feature_engineering import CATEGORICAL

def build_models(y_train):
    def onehot():
        return ColumnTransformer([("categorical", OneHotEncoder(handle_unknown="ignore", min_frequency=20), CATEGORICAL)],
                                 remainder="passthrough")
    ordinal = ColumnTransformer([("categorical", OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1), CATEGORICAL)],
                                remainder="passthrough")
    weight = (y_train == 0).sum() / (y_train == 1).sum()
    return {
        "Logistic Regression": make_pipeline(onehot(), LogisticRegression(max_iter=2000, C=0.5, class_weight="balanced")),
        "Random Forest": make_pipeline(onehot(), RandomForestClassifier(
            n_estimators=200, min_samples_leaf=3, class_weight="balanced_subsample", n_jobs=-1, random_state=42)),
        "HistGradientBoosting": make_pipeline(ordinal, HistGradientBoostingClassifier(
            categorical_features=list(range(len(CATEGORICAL))), class_weight="balanced", early_stopping=True, random_state=42)),
        "XGBoost": make_pipeline(onehot(), XGBClassifier(
            n_estimators=300, learning_rate=0.05, max_depth=6, subsample=0.8, colsample_bytree=0.8,
            scale_pos_weight=weight, eval_metric="aucpr", n_jobs=-1, random_state=42)),
    }

def train_best_model(X_train, y_train, model_path):
    models = build_models(y_train)
    folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    scores = {name: cross_val_score(model, X_train, y_train, cv=folds, scoring="average_precision").mean()
              for name, model in models.items()}
    for model in models.values():
        model.fit(X_train, y_train)
    best = max(scores, key=scores.get)
    joblib.dump(models[best], model_path)
    print("Best model:", best)
    return models, best
