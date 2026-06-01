# Bitcoin Sentiment Trader Analysis

## Overview

This project analyzes the relationship between Bitcoin market sentiment (Fear & Greed Index) and trader performance using Hyperliquid historical trading data.

The objective is to identify behavioral patterns, profitability trends, leverage usage, and trading outcomes under different market sentiment conditions.

## Dataset

### 1. Bitcoin Market Sentiment Dataset

* Date
* Classification (Fear / Greed)

### 2. Hyperliquid Historical Trader Dataset

* Account
* Symbol
* Execution Price
* Size
* Side
* Leverage
* ClosedPnL
* Start Position
* Event
* Timestamp

## Analysis Performed

* PnL comparison across Fear and Greed periods
* Win-rate analysis by sentiment
* Long vs Short positioning behavior
* Top trader performance analysis
* Daily profit trend visualization

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

## Key Insights

* Traders behaved differently during Fear and Greed periods.
* Market sentiment influenced profitability and position direction.
* High-performing traders demonstrated distinct sentiment-based strategies.

## Outputs

* pnl_by_sentiment.png
* winrate_by_sentiment.png
* long_short_sentiment.png
* top_traders_sentiment.png
* daily_pnl_timeline.png
* summary_results.csv

## Author

Aditya Rawat
B.Tech Artificial Intelligence & Machine Learning
AKGEC, Ghaziabad
