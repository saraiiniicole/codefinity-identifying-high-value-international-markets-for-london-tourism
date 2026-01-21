import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("international-visitors-london.csv")

# 1. Compute total visits by market
market_totals = (
    df
    .groupby('market')['visits']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# 2. Extract the top 10 market names
top_markets = market_totals.index.tolist()

# 3. Filter the original DataFrame for only those markets
top10_df = df[df['market'].isin(top_markets)]

# 4. Aggregate visits by year and market
yearly_trends = (
    top10_df
    .groupby(['year', 'market'])['visits']
    .sum()
    .reset_index()
)

# 5. Pivot for plotting
pivot_trends = yearly_trends.pivot(index='year', columns='market', values='visits')

# 6. Plot line chart
plt.figure(figsize=(12, 6))
for market in pivot_trends.columns:
    plt.plot(pivot_trends.index, pivot_trends[market], label=market)
plt.title("Yearly Visits for Top 10 Markets")
plt.xlabel("Year")
plt.ylabel("Visits (thousands)")
plt.legend(loc="upper left", bbox_to_anchor=(1,1))
plt.tight_layout()
plt.show()

# Calculate Compound Annual Growth Rate (CAGR) for each market
start_year = pivot_trends.index.min()
end_year = pivot_trends.index.max()
years_diff = end_year - start_year

cagr = (
    (pivot_trends.loc[end_year] / pivot_trends.loc[start_year]) ** (1 / years_diff)
    - 1
) * 100  # convert to percentage

cagr = cagr.sort_values(ascending=False)
print("CAGR (%) for each top market:")
print(cagr)

fastest_growing = cagr.idxmax()
print(f"\nFastest-growing market: {fastest_growing} ({cagr[fastest_growing]:.2f}%)")

# 7. Filter holiday visits and count by stay duration
holiday_df = df[df['purpose'] == "Holiday"]
duration_counts = (
    holiday_df
    .groupby('dur_stay')['visits']
    .sum()
    .sort_values(ascending=False)
)

# Display the counts for each duration bucket
print("\nTotal Holiday Visits by Stay Duration (thousands):")
print(duration_counts)