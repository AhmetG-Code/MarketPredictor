# MarketPredictor 📈

A quantitative trading strategy built in Python that analyzes earnings surprises 
across 20 S&P 500 companies to find short-term trading opportunities.

## What It Does
- Pulls real earnings data for 20 major companies using yfinance
- Identifies stocks where actual EPS beat analyst estimates by more than 30%
- Backtests a 5-day holding strategy on every qualifying earnings event
- Compares results against the S&P 500 benchmark

## Key Findings
- Strategy showed a 57.6% win rate and 2.10% avg return on training data
- Results degraded on unseen data (52.6% win rate, 0.04% avg return)
- Identified COVID-era data as a key distortion in the dataset
- Concluded that regime dependence and overfitting are critical challenges

## Main Lesson
The market is incredibly hard to beat consistently. A strategy that works 
on historical data doesn't always hold up on new data — constant adaptation 
is required.

## How To Run
pip install yfinance pandas numpy matplotlib
python3 analysis.py

## Built With
Python, yfinance, pandas, numpy, matplotlib