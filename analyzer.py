import pandas as pd

# Mock database of current exchange rates
mock_rates = {
    "AUD_USD": 0.65,
    "AUD_CAD": 0.89,
    "AUD_EUR": 0.60,
    "AUD_INR": 54.20
}

# The thresholds we want to track
THRESHOLDS = {
    "AUD_USD": 0.64,
    "AUD_CAD": 0.90,
    "AUD_EUR": 0.62,
    "AUD_INR": 55.00
}

def check_breaches():
    df = pd.DataFrame(list(mock_rates.items()), columns=['Pair', 'Current_Rate'])
    df['Threshold'] = df['Pair'].map(THRESHOLDS)
    # A breach occurs if the current rate drops below our threshold
    df['Breach'] = df['Current_Rate'] < df['Threshold']
    return df