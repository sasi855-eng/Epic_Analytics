# Epic Games giveaway analytics

Run `pip install -r requirements.txt`, then `jupyter notebook Analysis.ipynb` from this folder. Dashboard: `streamlit run app.py`. MySQL 8: open sql/database.sql in Workbench and run, then queries.sql. SQLite is bundled.

In six selected 2022 giveaways, 5 of 6 games increased in the giveaway month and 4 of 6 increased in the following month versus baseline. Median changes were 22.0% and 26.2%. Paired two-sided t-tests on raw monthly averages: event p=0.232; following month p=0.380. Neither establishes causation.

Data provenance: source columns in annual.csv, giveaways.csv and activity.csv. Calendar-month proxy, convenience sample, no causal sales claims. MySQL and Streamlit UI not tested here.

Viva: Why paired test? Same games compared across months. Why no RFM? No individual transactions. Why retain outliers? Genuine promotional spikes may be informative. Why not causal? No control group and confounding.
