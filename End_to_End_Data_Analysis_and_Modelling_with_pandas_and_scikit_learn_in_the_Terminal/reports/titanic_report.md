# Titanic survival model: hold-out evaluation report
Automatically generated parameterised report.

    Run label: default
    Model sklearn 1.9.1
    Hold-out passengers: 179 threshold: 0.5


## Metrics at the chosen threshold




    accuracy     0.799
    precision    0.800
    recall       0.638
    f1           0.710
    roc_auc      0.848
    dtype: float64



                  precision    recall  f1-score   support

            died       0.80      0.90      0.85       110
        survived       0.80      0.64      0.71        69

        accuracy                           0.80       179
       macro avg       0.80      0.77      0.78       179
    weighted avg       0.80      0.80      0.79       179



## Confusion matrix and ROC curve



![png](titanic_report_files/titanic_report_8_0.png)



## Threshold trade-off




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>threshold</th>
      <th>precision</th>
      <th>recall</th>
      <th>f1</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>0.3</td>
      <td>0.667</td>
      <td>0.841</td>
      <td>0.744</td>
    </tr>
    <tr>
      <th>1</th>
      <td>0.4</td>
      <td>0.754</td>
      <td>0.754</td>
      <td>0.754</td>
    </tr>
    <tr>
      <th>2</th>
      <td>0.5</td>
      <td>0.800</td>
      <td>0.638</td>
      <td>0.710</td>
    </tr>
    <tr>
      <th>3</th>
      <td>0.6</td>
      <td>0.820</td>
      <td>0.594</td>
      <td>0.689</td>
    </tr>
    <tr>
      <th>4</th>
      <td>0.7</td>
      <td>0.848</td>
      <td>0.565</td>
      <td>0.678</td>
    </tr>
  </tbody>
</table>
</div>



    {
      "run_label": "default",
      "threshold": 0.5,
      "accuracy": 0.799,
      "precision": 0.8,
      "recall": 0.638,
      "f1": 0.71,
      "roc_auc": 0.848
    }
