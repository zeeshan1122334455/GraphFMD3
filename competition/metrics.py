from sklearn.metrics import f1_score
import numpy as np

def get_f1_score(y_true, y_pred):
    y_true = np.array(y_true).astype(int)
    y_true_mapped = np.where(y_true == 1, 1, 0)
    y_pred = np.array(y_pred)
    if y_pred.dtype.kind in 'fc': # if float
        y_pred_binary = (y_pred > 0.5).astype(int)
    else:
        y_pred_binary = y_pred.astype(int)
    return f1_score(y_true_mapped, y_pred_binary, pos_label=1, zero_division=0)