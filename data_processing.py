import pandas as pd
import numpy as np

def build_track_dataframe(tracks, features):
    feature_map = {f["id"]: f for f in features if f}
    rows = []
    for t in tracks:
        if not t: continue
        f = feature_map.get(t["id"])
        if not f: continue
        rows.append({
            "track_name": t["name"],
            "artist_names": ", ".join([a["name"] for a in t["artists"]]),
            "valence": f["valence"],
            "energy": f["energy"],
            "popularity": t.get("popularity", 0)
        })
    return pd.DataFrame(rows)

def compute_mood_score(df, valence_weight=0.7, energy_weight=0.3):
    df["mood_score"] = valence_weight * df["valence"] + energy_weight * df["energy"]
    df["mood_category"] = pd.cut(df["mood_score"], bins=[0,0.3,0.7,1.0], labels=["Low", "Medium", "High"])
    return df