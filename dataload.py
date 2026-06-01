import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load datasets
trader_df = pd.read_csv('historical_trader_data.csv')
sentiment_df = pd.read_csv('fear_greed_index.csv')

# Fix dates in trader data
trader_df['date'] = pd.to_datetime(trader_df['Timestamp'], unit='ms').dt.date

# Sentiment already has 'date' column
sentiment_df['date'] = pd.to_datetime(sentiment_df['date']).dt.date

# Check for nulls
print(trader_df.isnull().sum())
print(sentiment_df.isnull().sum())

# Drop rows with no PnL
trader_df = trader_df.dropna(subset=['Closed PnL'])

# Merge on date
merged_df = pd.merge(trader_df, sentiment_df, on='date', how='inner')
print(merged_df.shape)
print(merged_df[['date', 'Closed PnL', 'classification']].head())

# Average PnL per sentiment class
pnl_by_sentiment = merged_df.groupby('classification')['Closed PnL'].mean().sort_values()
print(pnl_by_sentiment)

pnl_by_sentiment.plot(kind='bar', color='steelblue', figsize=(8,5))
plt.title('Average Trader PnL by Market Sentiment')
plt.xlabel('Sentiment')
plt.ylabel('Avg Closed PnL (USD)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('pnl_by_sentiment.png')
plt.show()

# Win rate
merged_df['is_win'] = merged_df['Closed PnL'] > 0
win_rate = merged_df.groupby('classification')['is_win'].mean() * 100
print(win_rate)

win_rate.plot(kind='bar', color='green', figsize=(8,5))
plt.title('Win Rate (%) by Market Sentiment')
plt.ylabel('Win Rate %')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('winrate_by_sentiment.png')
plt.show()

# Long vs Short trades
side_counts = merged_df.groupby(['classification', 'Side']).size().unstack()
print(side_counts)

side_counts.plot(kind='bar', figsize=(10,5))
plt.title('Long vs Short Trades by Sentiment')
plt.ylabel('Number of Trades')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('long_short_sentiment.png')
plt.show()

# Top traders
top_traders = merged_df.groupby('Account')['Closed PnL'].sum().nlargest(10).index
top_df = merged_df[merged_df['Account'].isin(top_traders)]
top_pnl = top_df.groupby('classification')['Closed PnL'].mean()
print(top_pnl)

top_pnl.plot(kind='bar', color='purple', figsize=(8,5))
plt.title('Top Traders: Avg PnL by Sentiment')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('top_traders_sentiment.png')
plt.show()

# Daily PnL timeline
daily_pnl = merged_df.groupby(['date', 'classification'])['Closed PnL'].sum().reset_index()
plt.figure(figsize=(14,5))
for label, group in daily_pnl.groupby('classification'):
    plt.scatter(group['date'], group['Closed PnL'], label=label, alpha=0.6, s=10)
plt.title('Daily Total PnL Over Time by Sentiment')
plt.xlabel('Date')
plt.ylabel('Total PnL')
plt.legend()
plt.tight_layout()
plt.savefig('daily_pnl_timeline.png')
plt.show()

# Summary
summary = merged_df.groupby('classification').agg(
    total_trades=('Closed PnL', 'count'),
    avg_pnl=('Closed PnL', 'mean'),
    total_pnl=('Closed PnL', 'sum'),
    win_rate=('is_win', 'mean'),
).round(2)
print(summary)
summary.to_csv('summary_results.csv')