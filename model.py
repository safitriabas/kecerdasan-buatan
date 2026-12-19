from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "data" / "Dataset_ADAPTIF_KEL_2.xlsx"
MODEL_PATH = BASE_DIR / "models" / "decision_tree.joblib"

# Fitur yang sengaja TIDAK dipakai:
# - Skor_Total : kategori ditentukan langsung dari skor total (data leakage).
# - Waktu_Menit: nilainya simulasi yang dibuat mengikuti kategori, sehingga
#   menghasilkan prediksi tidak masuk akal pada kasus ekstrem.
FEATURES = ["Skor_KomputerGrafis", "Skor_Bitmap", "Skor_Vektor"]
TARGET = "Target_Kategori"
LEVEL_MATERI = {"Rendah": "Dasar", "Sedang": "Menengah", "Tinggi": "Lanjut"}


def train_and_save():
    df = pd.read_excel(DATA_PATH, sheet_name="Dataset_Training")
    X, y = df[FEATURES], df[TARGET]

    # Evaluasi 1: pembagian data 80:20
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    model = DecisionTreeClassifier(max_depth=4, random_state=42)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    labels = ["Rendah", "Sedang", "Tinggi"]
    print("=== Evaluasi data uji (20%) ===")
    print(classification_report(y_test, y_pred, labels=labels, zero_division=0))
    print("Confusion matrix (baris=aktual, kolom=prediksi):")
    print(pd.DataFrame(confusion_matrix(y_test, y_pred, labels=labels),
                       index=labels, columns=labels))

    # Evaluasi 2: cross-validation, lebih stabil untuk data sedikit
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    scores = cross_val_score(
        DecisionTreeClassifier(max_depth=4, random_state=42), X, y, cv=cv
    )
    print(f"\nAkurasi cross-validation 5-fold: {scores.mean():.2%} (+/- {scores.std():.2%})")

    # Model akhir dilatih dengan seluruh data lalu disimpan
    final_model = DecisionTreeClassifier(max_depth=4, random_state=42)
    final_model.fit(X, y)

    print("\n=== Pentingnya fitur ===")
    for name, imp in sorted(zip(FEATURES, final_model.feature_importances_),
                            key=lambda t: -t[1]):
        print(f"{name:22s} {imp:.3f}")
    print("\n=== Aturan pohon keputusan ===")
    print(export_text(final_model, feature_names=FEATURES))

    MODEL_PATH.parent.mkdir(exist_ok=True)
    joblib.dump({"model": final_model, "features": FEATURES}, MODEL_PATH)
    print(f"Model disimpan ke: {MODEL_PATH}")


def load_model():
    return joblib.load(MODEL_PATH)


def predict_level(skor_kg, skor_bitmap, skor_vektor):
    """Memprediksi kategori dan level materi dari skor per topik."""
    bundle = load_model()
    data = pd.DataFrame(
        [[skor_kg, skor_bitmap, skor_vektor]],
        columns=bundle["features"],
    )
    kategori = bundle["model"].predict(data)[0]
    return kategori, LEVEL_MATERI[kategori]


if __name__ == "__main__":
    train_and_save()