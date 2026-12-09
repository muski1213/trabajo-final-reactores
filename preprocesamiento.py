import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin

class ImputadorPorRegimen(BaseEstimator, TransformerMixin):
    def __init__(self):
        self.variables_numericas = [
            'reactor_temp',
            'reactor_pressure',
            'feed_flow_rate',
            'coolant_flow_rate'
        ]

    def fit(self, X, y=None):
        self.medianas_ = X.groupby('operating_regime')[self.variables_numericas].median()
        self.mediana_general_ = X[self.variables_numericas].median()
        return self

    def transform(self, X):
        X = X.copy()
        for columna in self.variables_numericas:
            X[columna] = X[columna].fillna(
                X['operating_regime'].map(self.medianas_[columna])
            )
            X[columna] = X[columna].fillna(
                self.mediana_general_[columna]
            )
        return X
