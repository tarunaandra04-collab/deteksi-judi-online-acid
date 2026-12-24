"""Mengevaluasi ulang model yang dirilis pada dataset publik (data/halaman.csv).

Jalankan dari akar repositori:  python scripts/evaluasi_dataset.py
"""
from pathlib import Path

import joblib
import pandas as pd
import scipy.sparse as sp
from sklearn.metrics import accuracy_score, confusion_matrix, precision_recall_fscore_support, roc_auc_score

AKAR = Path(__file__).resolve().parent.parent
FITUR = ["FLNK_01_link_count", "FLNK_02_ext_ratio", "FLNK_03_gamb_link", "FSTR_01_iframe_count",
         "FSTR_02_has_hidden", "FSTR_03_dom_depth", "FMETA_01_meta_judi_flag", "FURL_01_url_flag"]


def main() -> None:
    data = pd.read_csv(AKAR / "data" / "halaman.csv", keep_default_na=False)
    vectorizer = joblib.load(AKAR / "backend" / "models" / "vectorizer.pkl")
    scaler = joblib.load(AKAR / "backend" / "models" / "scaler.pkl")
    model = {
        "Random Forest": joblib.load(AKAR / "backend" / "models" / "model.pkl"),
        "LightGBM": joblib.load(AKAR / "evaluasi" / "model_pembanding" / "model_lightgbm.pkl"),
    }
    for split in ("test", "holdout"):
        bagian = data[data["split"] == split]
        x = sp.hstack([vectorizer.transform(bagian["teks_bersih"]),
                       sp.csr_matrix(scaler.transform(bagian[FITUR].to_numpy(dtype=float)))]).tocsr()
        y = bagian["label"].to_numpy()
        for nama, m in model.items():
            peluang = m.predict_proba(x)[:, 1]
            prediksi = (peluang >= 0.5).astype(int)
            presisi, recall, f1, _ = precision_recall_fscore_support(y, prediksi, average="binary")
            tn, fp, fn, tp = confusion_matrix(y, prediksi).ravel()
            print(f"{split:8s} {nama:14s} n={len(y)} akurasi={accuracy_score(y, prediksi):.3f} presisi={presisi:.3f} "
                  f"recall={recall:.3f} f1={f1:.3f} roc_auc={roc_auc_score(y, peluang):.4f} TN={tn} FP={fp} FN={fn} TP={tp}")


if __name__ == "__main__":
    main()
