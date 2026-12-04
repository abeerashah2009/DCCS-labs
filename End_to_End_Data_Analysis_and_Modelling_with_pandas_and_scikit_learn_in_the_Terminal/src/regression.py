"""Predict disease progression on sklearn's diabetes dataset."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression, RidgeCV
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import KFold, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

data = load_diabetes(as_frame=True)
X, y = data.data, data.target
print(f"Diabetes dataset: {X.shape[0]} rows, {X.shape[1]} features")
print("Target summary:", y.describe()[["mean", "std", "min", "max"]].round(1).to_dict())

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
models = {
    "linear": LinearRegression(),
    "ridge_cv": make_pipeline(StandardScaler(), RidgeCV(alphas=np.logspace(-3, 3, 13))),
    "random_forest": RandomForestRegressor(n_estimators=300, min_samples_leaf=3, random_state=42, n_jobs=-1),
}
cv = KFold(n_splits=5, shuffle=True, random_state=42)
rows, preds = [], {}
for name, model in models.items():
    cv_r2 = cross_val_score(model, X_train, y_train, cv=cv, scoring="r2")
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    preds[name] = pred
    rows.append({"model": name, "cv_r2_mean": cv_r2.mean(), "cv_r2_std": cv_r2.std(),
                 "test_r2": r2_score(y_test, pred),
                 "test_rmse": float(np.sqrt(mean_squared_error(y_test, pred))),
                 "test_mae": mean_absolute_error(y_test, pred)})

results = pd.DataFrame(rows).sort_values("cv_r2_mean", ascending=False)
print()
print(results.round(4).to_string(index=False))
results.to_csv("reports/regression_results.csv", index=False)

ridge = models["ridge_cv"][-1]
coefs = pd.Series(ridge.coef_, index=X.columns).sort_values(key=np.abs, ascending=False)
print(f"\nRidge chosen alpha: {ridge.alpha_}")
print("Standardised Ridge coefficients (largest first):")
print(coefs.round(2).head(5).to_string())

best = results.iloc[0]["model"]
fig, ax = plt.subplots(figsize=(6, 6))
ax.scatter(y_test, preds[best], alpha=0.7)
lims = [y.min(), y.max()]
ax.plot(lims, lims, "r--", label="perfect prediction")
ax.set(xlabel="Actual progression", ylabel="Predicted progression",
       title=f"Diabetes: {best} on hold-out set")
ax.legend()
fig.tight_layout()
fig.savefig("reports/figures/diabetes_pred_vs_actual.png", dpi=120)
print(f"\nBest model by CV: {best}; figure saved to reports/figures/diabetes_pred_vs_actual.png")
