# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
def list_methods() -> dict:
    return {
        "forecast_methods": [
            {"id": "arima", "label": "ARIMA (5,1,0)"},
            {"id": "ets", "label": "Holt-Winters (ETS)"}
        ],
        "stationarity_methods": [
            {"id": "adf", "label": "Augmented Dickey-Fuller"},
            {"id": "kpss", "label": "KPSS"}
        ],
        "decomposition_methods": [
            {"id": "stl", "label": "STL Decomposition"}
        ],
        "regression_methods": [{"id": "capm", "label": "CAPM / Factor OLS"}],
        "causality_methods":  [{"id": "granger", "label": "Granger Causality"}],
        "regime_methods":     [{"id": "markov", "label": "Markov Switching (2-state)"}],
    }
