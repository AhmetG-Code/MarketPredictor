import yfinance as yf
import pandas as pd
import os

tickers = ['AAPL', 'MSFT', 'GOOGL', 'META',
           'COST', 'WMT', 'TGT', 'NKE',
           'JNJ', 'PFE', 'UNH', 'JPM',
           'BAC', 'GS', 'MCD', 'SBUX',
           'KO', 'PEP', 'CAT', 'HON']

all_earnings = []

for ticker in tickers:
    try:
        stock = yf.Ticker(ticker)
        df = stock.earnings_dates
        df['Ticker'] = ticker
        all_earnings.append(df)
        print(f"✓ {ticker}")
    except Exception as e:
        print(f"✗ {ticker}: {e}")

master_df = pd.concat(all_earnings)

import numpy as np

# Clean the data
master_df = master_df.dropna(subset=['Surprise(%)'])
master_df = master_df.sort_index()

# Split into first half (train) and second half (test)
midpoint = len(master_df) // 2
train_df = master_df.iloc[:midpoint]
test_df = master_df.iloc[midpoint:]

print(f"Train set: {len(train_df)} earnings events")
print(f"Test set: {len(test_df)} earnings events")

# Apply our 30% cutoff to BOTH sets separately
def get_signals(df):
    return df[df['Surprise(%)'] > 30].copy()

train_signals = get_signals(train_df)
test_signals = get_signals(test_df)

print(f"\nTrain BUY signals: {len(train_signals)}")
print(f"Test BUY signals: {len(test_signals)}")

# Calculate returns for both sets
def calc_returns(signals):
    returns = []
    for idx, row in signals.iterrows():
        try:
            ticker = row['Ticker']
            date = idx.date()
            prices = yf.download(ticker,
                        start=date,
                        end=date + pd.Timedelta(days=10),
                        progress=False)
            buy_price = float(prices['Close'].iloc[0].squeeze())
            sell_price = float(prices['Close'].iloc[5].squeeze())
            return_pct = (sell_price - buy_price) / buy_price * 100
            returns.append({
                'Ticker': ticker,
                'Date': date,
                'Surprise_%': row['Surprise(%)'],
                'Return_%': round(return_pct, 2)
            })
        except:
            pass
    return pd.DataFrame(returns)

print("\nCalculating train returns...")
train_results = calc_returns(train_signals)
print("Calculating test returns...")
test_results = calc_returns(test_signals)

print(f"\n--- TRAIN RESULTS ---")
print(f"Trades: {len(train_results)}")
print(f"Win Rate: {(train_results['Return_%'] > 0).mean():.1%}")
print(f"Avg Return: {train_results['Return_%'].mean():.2f}%")

print(f"\n--- TEST RESULTS ---")
print(f"Trades: {len(test_results)}")
print(f"Win Rate: {(test_results['Return_%'] > 0).mean():.1%}")
print(f"Avg Return: {test_results['Return_%'].mean():.2f}%")
