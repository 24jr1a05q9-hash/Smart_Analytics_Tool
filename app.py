import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Smart Analytics Tool")

st.write("Upload a CSV file and analyze your data.")

uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")

    st.dataframe(df.head())

    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    st.subheader("Missing Value Analysis")

    missing_values = df.isnull().sum()

    st.dataframe(missing_values[missing_values > 0])

    st.subheader("Statistical Summary")

    st.dataframe(df.describe())

    st.subheader("Dynamic Visualizations")

    numeric_columns = df.select_dtypes(include='number').columns.tolist()

    if len(numeric_columns) > 0:

        selected_column = st.selectbox(
            "Select a Numeric Column",
            numeric_columns
        )

        # Histogram
        fig1 = px.histogram(
            df,
            x=selected_column,
            title=f"Histogram of {selected_column}"
        )
        st.plotly_chart(fig1)

        # Box Plot
        fig2 = px.box(
            df,
            y=selected_column,
            title=f"Box Plot of {selected_column}"
        )
        st.plotly_chart(fig2)

        # Bar Chart
        value_counts = df[selected_column].value_counts().head(10)

        fig3 = px.bar(
            x=value_counts.index,
            y=value_counts.values,
            title=f"Top 10 Values of {selected_column}"
        )
        st.plotly_chart(fig3)