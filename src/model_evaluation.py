import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score, classification_report

def evaluate(models, best, X_test, y_test, folder):
    accuracy, reports = {}, []
    for name, model in models.items():
        predicted = model.predict(X_test)
        accuracy[name] = accuracy_score(y_test, predicted)
        reports.append(f"{name}\n{classification_report(y_test, predicted, digits=4, zero_division=0)}")
    (folder / "classification_report.txt").write_text("\n".join(reports))

    pd.Series(accuracy).plot(kind="bar", figsize=(9, 5), title="Test Accuracy Comparison")
    plt.tight_layout()
    plt.savefig(folder / "accuracy_comparison.png")
    plt.close()

    ConfusionMatrixDisplay.from_estimator(models[best], X_test, y_test, display_labels=["No Relief", "Relief"])
    plt.title(f"Confusion Matrix - {best}")
    plt.tight_layout()
    plt.savefig(folder / "confusion_matrix.png")
    plt.close()

    output = X_test.copy()
    output["actual"] = y_test
    output["predicted"] = models[best].predict(X_test)
    output.to_csv(folder / "predictions" / "test_predictions.csv", index=False)
