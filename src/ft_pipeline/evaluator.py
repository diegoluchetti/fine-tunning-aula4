from sklearn.metrics import accuracy_score, confusion_matrix, precision_recall_fscore_support


EVALUATION_LABELS = ["functional", "non_functional"]


def compute_metrics(y_true, y_pred):
    precision_macro, recall_macro, f1_macro, _ = precision_recall_fscore_support(
        y_true,
        y_pred,
        labels=EVALUATION_LABELS,
        average="macro",
        zero_division=0,
    )
    matrix = confusion_matrix(y_true, y_pred, labels=EVALUATION_LABELS)

    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "precision_macro": precision_macro,
        "recall_macro": recall_macro,
        "f1_macro": f1_macro,
        "confusion_matrix": matrix.tolist(),
        "labels": list(EVALUATION_LABELS),
    }
