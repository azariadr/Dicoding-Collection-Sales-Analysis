from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

HIGHLIGHT, MUTED = "#3A8FB7", "#D3D3D3"
AGE_ORDER = ["Youth", "Adults", "Seniors"]

st.set_page_config(page_title="Dicoding Collection Dashboard", layout="wide")


@st.cache_data
def load_data():
    path = Path(__file__).parent / "all_data.csv"
    return pd.read_csv(path, parse_dates=["order_date", "delivery_date"])


def bar_chart(data, category, value, value_title, sort, highlight="max", x_max=None):
    """Horizontal bar chart with one highlighted bar and value labels."""
    target = data[value].max() if highlight == "max" else data[value].min()
    base = alt.Chart(data).encode(
        y=alt.Y(f"{category}:N", sort=sort, title=None, axis=alt.Axis(labelLimit=220)),
        x=alt.X(f"{value}:Q", title=value_title, scale=alt.Scale(domain=[0, x_max]) if x_max else alt.Undefined),
    )
    bars = base.mark_bar().encode(
        color=alt.condition(alt.datum[value] == int(target), alt.value(HIGHLIGHT), alt.value(MUTED)),
        tooltip=[category, value],
    )
    labels = base.mark_text(align="left", dx=4, color="gray").encode(text=f"{value}:Q")
    return (bars + labels).properties(height=max(180, 34 * len(data)))


def line_chart(data, value, title):
    return (
        alt.Chart(data)
        .mark_line(point=True, color=HIGHLIGHT)
        .encode(
            x=alt.X("yearmonth(order_date):O", title=None, axis=alt.Axis(format="%b %Y", labelAngle=-45)),
            y=alt.Y(f"{value}:Q", title=title),
            tooltip=[alt.Tooltip("yearmonth(order_date):O", title="Month"), alt.Tooltip(f"{value}:Q", title=title, format=",")],
        )
        .properties(height=300)
    )


all_df = load_data()
first_date, last_date = all_df["order_date"].min().date(), all_df["order_date"].max().date()

# ---------- Sidebar filters ----------
with st.sidebar:
    st.header("Filters")
    dates = st.date_input("Order date", value=(first_date, last_date), min_value=first_date, max_value=last_date)
    states = st.multiselect("State", sorted(all_df["state"].unique()), placeholder="All states")
    types = st.multiselect("Product type", sorted(all_df["product_type"].unique()), placeholder="All types")

if len(dates) != 2:
    st.info("Select an end date to continue.")
    st.stop()

df = all_df[all_df["order_date"].between(pd.Timestamp(dates[0]), pd.Timestamp(dates[1]))]
if states:
    df = df[df["state"].isin(states)]
if types:
    df = df[df["product_type"].isin(types)]

st.title("Dicoding Collection Sales Dashboard")
st.caption(f"Data from {first_date:%d %b %Y} to {last_date:%d %b %Y}")

if df.empty:
    st.warning("No data for this filter.")
    st.stop()

# ---------- KPIs ----------
orders = df.drop_duplicates("order_id")
kpis = st.columns(5)
kpis[0].metric("Revenue", f"{df['total_price'].sum():,.0f}")
kpis[1].metric("Orders", f"{len(orders):,}")
kpis[2].metric("Units sold", f"{df['quantity'].sum():,}")
kpis[3].metric("Customers", f"{df['customer_id'].nunique():,}")
kpis[4].metric("Avg delivery", f"{orders['delivery_time'].mean():.1f} days")

# ---------- Monthly trend ----------
st.subheader("Monthly trend")
monthly = (
    df.resample("MS", on="order_date")
    .agg(order_count=("order_id", "nunique"), revenue=("total_price", "sum"))
    .reset_index()
)
left, right = st.columns(2)
left.altair_chart(line_chart(monthly, "order_count", "Orders"), width="stretch")
right.altair_chart(line_chart(monthly, "revenue", "Revenue"), width="stretch")
if dates[1] == last_date:
    st.caption(f"The last month is incomplete: data ends on {last_date:%d %b %Y}.")

# ---------- Products ----------
st.subheader("Products")
products = df.groupby(["product_type", "product_name"], as_index=False)["quantity"].sum()
products["product"] = products["product_name"] + " (" + products["product_type"] + ")"
left, right = st.columns(2)
# Both product charts share one scale so bar lengths are comparable
product_max = int(products["quantity"].max() * 1.1) + 1
for column, title, data, order, mark in [
    (left, "Top 5 best sellers", products.nlargest(5, "quantity"), "-x", "max"),
    (right, "Top 5 worst sellers", products.nsmallest(5, "quantity"), "x", "min"),
]:
    column.markdown(f"**{title}**")
    column.altair_chart(bar_chart(data, "product", "quantity", "Units sold", order, mark, product_max), width="stretch")

# ---------- Demographics ----------
st.subheader("Customer demographics")
for column, field, title, order in zip(
    st.columns(3),
    ["age_group", "gender", "state"],
    ["Age group", "Gender", "State"],
    [AGE_ORDER, "-x", "-x"],
):
    counts = df.groupby(field, as_index=False)["customer_id"].nunique()
    column.markdown(f"**{title}**")
    column.altair_chart(bar_chart(counts, field, "customer_id", "Customers", order), width="stretch")

# ---------- RFM ----------
st.subheader("Top customers (RFM)")
rfm = df.groupby("customer_id", as_index=False).agg(
    last_order=("order_date", "max"),
    frequency=("order_id", "nunique"),
    monetary=("total_price", "sum"),
)
rfm["recency"] = (df["order_date"].max() - rfm["last_order"]).dt.days

averages = st.columns(3)
averages[0].metric("Average recency", f"{rfm['recency'].mean():.1f} days")
averages[1].metric("Average frequency", f"{rfm['frequency'].mean():.2f} orders")
averages[2].metric("Average monetary", f"{rfm['monetary'].mean():,.0f}")

for column, field, title, ascending in zip(
    st.columns(3),
    ["recency", "frequency", "monetary"],
    ["Recency (days)", "Frequency (orders)", "Monetary"],
    [True, False, False],
):
    top = rfm.sort_values([field, "customer_id"], ascending=[ascending, True]).head(5)
    column.markdown(f"**{title}**")
    column.dataframe(
        top[["customer_id", field]].rename(columns={"customer_id": "Customer ID", field: title}),
        hide_index=True,
        width="stretch",
    )
