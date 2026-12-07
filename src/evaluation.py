import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error

def regression_metrics(y_true, y_pred) -> dict[str, float]:
    a=np.asarray(y_true,dtype=float); p=np.asarray(y_pred,dtype=float)
    denom=np.maximum((np.abs(a)+np.abs(p))/2, 1e-8)
    direction=float(np.mean(np.sign(np.diff(a)) == np.sign(np.diff(p)))) if len(a)>1 else float("nan")
    return {"mae":float(mean_absolute_error(a,p)),"rmse":float(np.sqrt(mean_squared_error(a,p))),"smape_pct":float(np.mean(np.abs(a-p)/denom)*100),"directional_accuracy_pct":direction*100}
