
import duckdb
import pandas as pd
import numpy as np

from scipy.optimize import linear_sum_assignment
from scipy import stats


# --------------------------------------------------
# 1. CONNECT TO DATABASE
# --------------------------------------------------

con = duckdb.connect("tomato_ads.duckdb", read_only=True)

print("Database connected successfully")


# --------------------------------------------------
# 2. LOAD RESTAURANT DETAILS
# --------------------------------------------------

restaurants = con.execute("""
    SELECT
        restaurant_id,
        city,
        cuisine
    FROM restaurants
""").df()


# --------------------------------------------------
# 3. FIND FIRST CAMPAIGN DATE
# --------------------------------------------------

campaigns = con.execute("""
    SELECT
        restaurant_id,
        MIN(CAST(start_date AS DATE)) AS launch_date
    FROM campaigns
    GROUP BY restaurant_id
""").df()

campaigns["launch_date"] = pd.to_datetime(campaigns["launch_date"])


# --------------------------------------------------
# 4. LOAD DAILY DELIVERED GMV
# --------------------------------------------------

daily = con.execute("""
    SELECT
        restaurant_id,
        CAST(order_ts AS DATE) AS order_date,
        SUM(items_value_inr) AS daily_gmv
    FROM orders_final_clean
    WHERE LOWER(status) = 'delivered'
    GROUP BY restaurant_id, CAST(order_ts AS DATE)
""").df()

daily["order_date"] = pd.to_datetime(daily["order_date"])

daily_lookup = {
    (row.restaurant_id, row.order_date): row.daily_gmv
    for row in daily.itertuples(index=False)
}


# --------------------------------------------------
# 5. FUNCTION TO CALCULATE GMV
# --------------------------------------------------

def get_gmv(restaurant_id, start_date, end_date):

    start_date = pd.Timestamp(start_date)
    end_date = pd.Timestamp(end_date)

    total = 0

    for (rid, order_date), gmv in daily_lookup.items():

        if rid == restaurant_id and start_date <= order_date < end_date:
            total += gmv

    return total


# --------------------------------------------------
# 6. PREPARE TREATMENT AND CONTROL GROUPS
# --------------------------------------------------

treated_df = (
    campaigns
    .merge(restaurants, on="restaurant_id", how="left")
)

# Eligible treatment restaurants:
# Campaign starts on/after June 1
# Full 28-day post period available by October 5

treated_df = treated_df[
    (treated_df["launch_date"] >= pd.Timestamp("2026-06-01"))
    &
    (
        treated_df["launch_date"] + pd.Timedelta(days=28)
        <= pd.Timestamp("2026-10-05")
    )
].copy()


# Restaurants that never ran campaigns are controls

control_df = restaurants[
    ~restaurants["restaurant_id"].isin(campaigns["restaurant_id"])
].copy()


# --------------------------------------------------
# 7. ONE-TO-ONE MATCHING
# --------------------------------------------------

matched = []

for (city, cuisine), treatment_group in treated_df.groupby(
    ["city", "cuisine"]
):

    control_group = control_df[
        (control_df["city"] == city)
        &
        (control_df["cuisine"] == cuisine)
    ]

    if len(control_group) == 0:
        continue

    treatment_group = treatment_group.reset_index(drop=True)
    control_group = control_group.reset_index(drop=True)

    cost_matrix = np.zeros(
        (len(treatment_group), len(control_group))
    )

    treatment_pre = []
    control_pre = []

    # Calculate two pre-period GMVs

    for t in treatment_group.itertuples():

        launch = t.launch_date

        pre1_start = launch - pd.Timedelta(days=28)
        pre2_start = launch - pd.Timedelta(days=56)

        t_pre1 = get_gmv(
            t.restaurant_id,
            pre1_start,
            launch
        )

        t_pre2 = get_gmv(
            t.restaurant_id,
            pre2_start,
            pre1_start
        )

        treatment_pre.append((t_pre1, t_pre2))

    for c in control_group.itertuples():

        # Each control is evaluated using the treatment
        # restaurant's launch date during matching.

        control_pre.append(c.restaurant_id)

    # Matching cost:
    # Difference in log-transformed pre-period GMV

    for i, t in enumerate(treatment_group.itertuples()):

        launch = t.launch_date

        t_pre1, t_pre2 = treatment_pre[i]

        for j, c in enumerate(control_group.itertuples()):

            c_pre1 = get_gmv(
                c.restaurant_id,
                launch - pd.Timedelta(days=28),
                launch
            )

            c_pre2 = get_gmv(
                c.restaurant_id,
                launch - pd.Timedelta(days=56),
                launch - pd.Timedelta(days=28)
            )

            cost_matrix[i, j] = (
                abs(np.log1p(t_pre1) - np.log1p(c_pre1))
                +
                abs(np.log1p(t_pre2) - np.log1p(c_pre2))
            )

    # Hungarian algorithm:
    # One treatment restaurant gets one unique control

    row_indices, col_indices = linear_sum_assignment(cost_matrix)

    for i, j in zip(row_indices, col_indices):

        t = treatment_group.iloc[i]
        c = control_group.iloc[j]

        launch = t["launch_date"]

        pre1_start = launch - pd.Timedelta(days=28)
        pre2_start = launch - pd.Timedelta(days=56)
        post_end = launch + pd.Timedelta(days=28)

        t_pre1 = get_gmv(
            t["restaurant_id"],
            pre1_start,
            launch
        )

        t_pre2 = get_gmv(
            t["restaurant_id"],
            pre2_start,
            pre1_start
        )

        t_post = get_gmv(
            t["restaurant_id"],
            launch,
            post_end
        )

        c_pre1 = get_gmv(
            c["restaurant_id"],
            pre1_start,
            launch
        )

        c_pre2 = get_gmv(
            c["restaurant_id"],
            pre2_start,
            pre1_start
        )

        c_post = get_gmv(
            c["restaurant_id"],
            launch,
            post_end
        )

        matched.append({
            "treatment_id": t["restaurant_id"],
            "control_id": c["restaurant_id"],
            "t_pre1": t_pre1,
            "t_pre2": t_pre2,
            "t_post": t_post,
            "c_pre1": c_pre1,
            "c_pre2": c_pre2,
            "c_post": c_post
        })


# --------------------------------------------------
# 8. CALCULATE DIFFERENCE-IN-DIFFERENCES
# --------------------------------------------------

results = pd.DataFrame(matched)

if len(results) < 2:

    print("ERROR: Not enough matched pairs.")

else:

    results["did"] = (
        results.t_post - results.t_pre1
        - results.c_post + results.c_pre1
    )

    # Pre-trend difference

    results["pretrend_gap"] = (
        results.t_pre1 - results.t_pre2
        - results.c_pre1 + results.c_pre2
    )


    # --------------------------------------------------
    # 9. PRE-TREND STATISTICAL TEST
    # --------------------------------------------------

    pre_values = results["pretrend_gap"].to_numpy()

    pretrend_test = stats.ttest_1samp(pre_values, 0)

    pretrend_ci = stats.t.interval(
        0.95,
        df=len(pre_values) - 1,
        loc=np.mean(pre_values),
        scale=stats.sem(pre_values)
    )

    print("\nPRE-TREND STATISTICAL CHECK")
    print("--------------------------------")
    print("Mean pre-trend gap:", round(np.mean(pre_values), 2))
    print(
        "95% CI:",
        round(pretrend_ci[0], 2),
        "to",
        round(pretrend_ci[1], 2)
    )
    print("P-value:", round(pretrend_test.pvalue, 4))


    # --------------------------------------------------
    # 10. BOOTSTRAP CONFIDENCE INTERVAL
    # --------------------------------------------------

    values = results.did.to_numpy()

    rng = np.random.default_rng(42)

    bootstrap = np.array([
        rng.choice(values, len(values), replace=True).mean()
        for _ in range(5000)
    ])

    lower, upper = np.percentile(
        bootstrap,
        [2.5, 97.5]
    )
    results.to_csv("m3_matched_pairs.csv", index=False)
    print("Matched pairs saved successfully.")

    # --------------------------------------------------
    # 11. FINAL RESULTS
    # --------------------------------------------------

    print("\nONE-TO-ONE MATCHED DID ANALYSIS")
    print("--------------------------------")

    print("Eligible treatment restaurants:", len(treated_df))
    print("Matched pairs:", len(results))
    print("Unique control restaurants:", results.control_id.nunique())
    print("Repeated controls:", results.control_id.duplicated().sum())
    print("Unmatched treatment restaurants:", len(treated_df) - len(results))

    print("\nRESULTS")

    print(
        "Incremental GMV per restaurant (28 days):",
        round(values.mean(), 2)
    )

    print(
        "95% Bootstrap CI:",
        round(lower, 2),
        "to",
        round(upper, 2)
    )

    print(
        "Pre-trend difference:",
        round(results.pretrend_gap.mean(), 2)
    )

    print("\nNote: Preliminary observational estimate.")
    print("Parallel trends and other causal assumptions require validation.")


# --------------------------------------------------
# 12. CLOSE DATABASE
# --------------------------------------------------

con.close()

print("\nAnalysis completed.")
