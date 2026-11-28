import json
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# 1. Load your lists
with open("../data/games/handpicked.json") as f:
    handpicked_raw = json.load(f)

with open("../data/games/top1000games.json") as f:
    games_raw = json.load(f)

df_games = pd.DataFrame(games_raw)

# 2. FORCE matching on 'Name' since your handpicked list uses game titles
id_col = 'Name'
print(f"Using column '{id_col}' to match handpicked items.")

# 3. Clean and match handpicked items
if isinstance(handpicked_raw, list):
    handpicked_set = {str(x).strip().lower() for x in handpicked_raw}
    df_games['is_handpicked'] = df_games[id_col].astype(str).str.strip().str.lower().isin(handpicked_set).astype(int)
else:
    df_handpicked = pd.DataFrame([handpicked_raw]) if isinstance(handpicked_raw, dict) else pd.DataFrame(handpicked_raw)
    hp_ids = set(df_handpicked[id_col]) if id_col in df_handpicked.columns else set()
    df_games['is_handpicked'] = df_games[id_col].isin(hp_ids).astype(int)

matches_found = df_games['is_handpicked'].sum()
print(f"Total handpicked matches found: {matches_found}")

# Debug: If matches is 0, show a few examples of what it's trying to match
if matches_found == 0 and isinstance(handpicked_raw, list):
    print("\n--- DEBUG INFO ---")
    print("Sample items from handpicked.json:", handpicked_raw[:3])
    print("Sample game names from top1000games.json:", df_games['Name'].head(3).tolist())

# 4. Select actual numerical features available in your Steam dataset
feature_cols = [
    'Metacritic score', 
    'User score', 
    'Peak CCU', 
    'Price', 
    'Average playtime forever', 
    'positive_ratio', 
    'DLC count'
]
available_features = [col for col in feature_cols if col in df_games.columns]

if not available_features or matches_found == 0:
    print("\nSkipping model training due to 0 matches. Fix name matching first!")
else:
    for col in available_features:
        df_games[col] = pd.to_numeric(df_games[col], errors='coerce').fillna(0)

    df_model = df_games.dropna(subset=available_features + ['is_handpicked'])
    
    X = df_model[available_features]
    y = df_model['is_handpicked']

    # 5. Train Random Forest
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X, y)

    importances = pd.DataFrame({
        'feature': available_features,
        'importance': clf.feature_importances_
    }).sort_values('importance', ascending=False)

    print("\n--- Feature Importance Ranking ---")
    print(importances.to_string(index=False))
