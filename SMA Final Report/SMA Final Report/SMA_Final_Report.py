import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

data = pd.read_csv("Dataset.csv")

data.insert(0,'Node_ID', range(1,len(data)+1))
data1 = data
data1.to_excel("dataset1.xlsx", index=False)

#Correlation of number values
#cortable1 = data1.groupby(data1.columns[0]).apply(lambda x:x.iloc[:,1].corr(x.iloc[:,3])).reset_index(name='Corr_Budget/TheaterCount')
#cortable1.to_excel("cortable1.xlsx", index=False)

covariance = data1.iloc[:,1].cov(data1.iloc[:,3])
print(covariance)

cor_budget24 = data1.iloc[:,1].corr(data1.iloc[:,3])
print(cor_budget24, "budget/theater")

cor_budget54 = data1.iloc[:,4].corr(data1.iloc[:,3])
print(cor_budget54, "theater/source_material")

cor_budget10 = data1.iloc[:,10].corr(data1.iloc[:,3])
print(cor_budget10)

#visualizing Plots
##visualizing Plot1
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=data1,
    x="production_budget_million_usd",
    y="source_material_popularity_score",
    hue="genre",
    size="theater_count_release",
    sizes=(30, 400),
    alpha=0.75
)

plt.title("Plot 1.Movie Characteristics and Theatrical Reach")
plt.tight_layout()
plt.show()

##Plot2
fig, axes = plt.subplots(1, 2, figsize=(13, 5), sharey=True)

for ax, sequel in zip(axes, [False, True]):
    subset = data1[data1["is_franchise_sequel"] == sequel]

    sns.scatterplot(
        data=subset,
        x="studio_tier",
        y="theater_count_release",
        hue="international_release",
        size="production_budget_million_usd",
        sizes=(30, 300),
        alpha=0.75,
        ax=ax
    )

    ax.set_title(f"Plot2. Franchise sequel: {sequel}")

plt.tight_layout()
plt.show()
##Plot3
plt.figure(figsize=(12, 6))

sns.scatterplot(
    data=data1,
    x="week_of_year",
    y="theater_count_release",
    hue="genre",
    size="total_anime_movie_releases",
    sizes=(30, 350),
    alpha=0.75
)

plt.title("Plot3.Release Timing and Market Competition")
plt.tight_layout()
plt.show()
##Plot4
fig, axes = plt.subplots(1, 2, figsize=(13, 5), sharey=True)

for ax, sequel in zip(axes, [False, True]):
    subset = data1[data1["is_franchise_sequel"] == sequel]

    sns.scatterplot(
        data=subset,
        x="source_material_popularity_score",
        y="theater_count_release",
        hue="studio_tier",
        size="production_budget_million_usd",
        sizes=(30, 300),
        alpha=0.75,
        ax=ax
    )

    ax.set_title(f"Franchise sequel: {sequel}")

plt.tight_layout()
plt.show()