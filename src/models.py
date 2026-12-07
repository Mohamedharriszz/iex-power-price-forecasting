from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor

def build_model(model_name: str = "lightgbm", random_state: int = 42):
    if model_name == "lightgbm":
        try:
            from lightgbm import LGBMRegressor
            return LGBMRegressor(n_estimators=500, learning_rate=.035, num_leaves=31, subsample=.85, colsample_bytree=.85, random_state=random_state, verbosity=-1)
        except ImportError:
            return HistGradientBoostingRegressor(max_iter=300, learning_rate=.06, random_state=random_state)
    if model_name == "random_forest":
        return RandomForestRegressor(n_estimators=300, min_samples_leaf=2, n_jobs=-1, random_state=random_state)
    raise ValueError(f"Unknown model: {model_name}")
