import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("India Air Quality Analysis")
st.write("Upload the India Air Quality CSV file to begin.")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file is not None:
    # 1. Load data
    df = pd.read_csv(uploaded_file, encoding="latin1")

    # 2. Preview
    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.write("Columns in the dataset:")
    st.write(df.columns.tolist())

    # 3. Column selection
    st.subheader("Select Columns for Analysis")
    year_col = st.selectbox("Select Year column", df.columns)
    pollutant_col = st.selectbox(
        "Select Pollutant (e.g. NO2, SO2, PM)", df.columns
    )

    # 4. Cleaning
    plot_df = df[[year_col, pollutant_col]].copy()
    plot_df[year_col] = pd.to_numeric(plot_df[year_col], errors="coerce")
    plot_df[pollutant_col] = pd.to_numeric(plot_df[pollutant_col], errors="coerce")
    plot_df = plot_df.dropna()

    # 5. Aggregation
    yearly_avg = (
        plot_df.groupby(year_col)[pollutant_col]
        .mean()
        .reset_index()
    )

    # 6. Plot
    st.subheader(f"Year-wise Average {pollutant_col}")
    fig, ax = plt.subplots()
    ax.plot(yearly_avg[year_col], yearly_avg[pollutant_col], marker="o")
    ax.set_xlabel("Year")
    ax.set_ylabel(pollutant_col)
    ax.set_title(f"Year-wise {pollutant_col} Trend in India")
    st.pyplot(fig)

    st.subheader("Location-wise Analysis")

    location_col = st.selectbox(
    "Select Location column (State / City)",
    df.columns
    )
    # Prepare location-wise data
    loc_df = df[[location_col, pollutant_col]].copy()

    loc_df[pollutant_col] = pd.to_numeric(loc_df[pollutant_col], errors="coerce")
    loc_df = loc_df.dropna()

    # Average pollution per location
    loc_avg = (
    loc_df
    .groupby(location_col)[pollutant_col]
    .mean()
    .sort_values(ascending=False)
    .head(10)   # top 10 polluted locations
    )

    # Plot
    st.subheader(f"Top 10 Locations by Average {pollutant_col}")

    fig2, ax2 = plt.subplots()
    loc_avg.plot(kind="bar", ax=ax2)
    ax2.set_ylabel(pollutant_col)
    ax2.set_xlabel(location_col)
    ax2.set_title(f"Most Polluted Locations by {pollutant_col}")

    st.pyplot(fig2)

    # 7. Insight
    st.subheader("Insight")
    st.write(
        f"The plot shows how average {pollutant_col} levels in India "
        "have changed over the years, indicating trends in air pollution."
    )
    st.subheader("Final Conclusion")

    st.write("""
    This analysis highlights both temporal and spatial patterns in air pollution
    across India.

    Key observations:
    - Pollution levels vary significantly over the years.
    - Certain states/cities consistently show higher pollution levels.
    - Gaseous pollutants like NO2 and particulate matter indicate urban
    and industrial impact.

    Such insights can help policymakers and researchers focus on
    high-risk regions and long-term trends.
    """)

else:
    st.info("Please upload a CSV file to continue.")

    