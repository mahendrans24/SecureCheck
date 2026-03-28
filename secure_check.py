import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px
import emoji

police_check = pd.read_csv("C:/VIsualStudio/.venv/Secure Check/traffic_stops.csv")

police_check.columns = police_check.columns.str.strip()


def create_connection():
    try:
        connection = mysql.connector.connect(
           host="localhost",
           user="root",
           password="135792468",
           database = "secure_check",
        ) 
        return connection
    except Exception as e:
        st.error(f"Database Connection Error: {e}")
        return None


def fetch_data(query):
    connection = create_connection()
    if connection:
        try:
            with connection.cursor() as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                columns = [col[0] for col in cursor.description]
                police_check_final = pd.DataFrame(result, columns=columns)
                return police_check_final
        finally:    
            connection.close()
    else:
        return pd.DataFrame()

    
    
    
st.set_page_config(page_title="secure_Check Police Dashboard", layout="wide")

st.markdown("""
<h1 style='text-align: center; color: red; font-size:48px;'>
🚓 Secure Check Police Dashboard 🚓
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style='text-align: center; color: blue; font-size:48px;'>
🚨 Welcome to the police vehicle monitoring system 🚨
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<h2 style='text-align:center; color:#FFD700;'>
Police Logs Overview
</h2>
""", unsafe_allow_html=True)

query = "SELECT * FROM traffic_stops"
data = fetch_data(query)

country_filter = st.selectbox(
    "Filter by Country",
    ["All"] + list(data['country_name'].dropna().unique())
)

if country_filter != "All":
    data = data[data['country_name'] == country_filter]


display_data = data.head(100)

styled_df = display_data.style.set_table_styles([
    {
        'selector': 'th.col_heading',
        'props': [
            ('background-color', '#FFD700'),
            ('color', 'black'),
            ('font-size', '14px'),
            ('text-align', 'center')
        ]
    }
])

# Highlight arrests
def highlight_arrest(val):
    if val == 1:
        return 'background-color: green; color:white'
    return ''

styled_df = display_data.style \
    .applymap(highlight_arrest, subset=['is_arrested']) \
    .set_properties(**{
        'background-color': "#11B5BA",
        'color': 'black',
        'border-color': 'red'
    }) \
    .set_table_styles([
        {'selector': 'th',
         'props': [('background-color', "#CCFF00"),
                   ('color', 'black'),
                   ('font-size', '14px'),
                   ('text-align', 'center')]}
    ])

st.dataframe(styled_df, use_container_width=True, height=400)

st.header("📈Key Metrics")
 
col1, col2, col3, col4 = st.columns(4)


with col1:
    col1.markdown(f"""
    <div style="background-color:#1abc9c;padding:20px;border-radius:10px;text-align:center">
    <h3>Total Stops</h3>
    <h2>{data.shape[0]}</h2>
    </div>
    """, unsafe_allow_html=True)

with col2:
    col2.markdown(f"""
    <div style="background-color:#3498db;padding:20px;border-radius:10px;text-align:center">
    <h3>Total Arrests</h3>
    <h2>{data["is_arrested"].sum()}</h2>
    </div>
    """, unsafe_allow_html=True)

with col3:
    col3.markdown(f"""
    <div style="background-color:#9b59b6;padding:20px;border-radius:10px;text-align:center">
    <h3>Total Searches</h3>
    <h2>{data["search_conducted"].sum()}</h2>
    </div>
    """, unsafe_allow_html=True)

with col4:
    col4.markdown(f"""
    <div style="background-color:#e74c3c;padding:20px;border-radius:10px;text-align:center">
    <h3>Drug Related Stops</h3>
    <h2>{data["drugs_related_stop"].astype(int).sum()}</h2>
    </div>
    """, unsafe_allow_html=True)


def load_sql(file_name):
    with open(f"queries/{file_name}.sql", "r") as file:
        return file.read()
    
query_map = {
        "Top 10 Vehicles involved in Drug-Related Stops": load_sql("top_drug_vehicles"),
        "Frequent Vehicle": load_sql("frequent_vehicle"),
        "Driver Age Group with Highest Arrest Rate": load_sql("driver_age_arrest_rate"),
        "Gender Distribution of Drivers across Countries": load_sql("gender_distribution"),
        "Race and Gender Highes Search Rate" : load_sql("race_and_gender_highest_search_rate"),
        "Time of the Day with Most Traffic Stops": load_sql("most_daytime_delay"),
        "Average Stop Duration for Violation" : load_sql("avg_violation_stop_duration"),
        "Night Stops Leading to Arrest" : load_sql("night_stops_leading_toarrest"),
        "Most Violations with Searches and Arrest" : load_sql("most_violations_searches_arrest"),
        "Young Violating Drivers" : load_sql("young_violating_drivers"),
        "Least Violations with Searches and Arrest": load_sql("least_violations_searches_arrest"),
        "Country with High Drug Rate" : load_sql("country_high_drug_rate"),
        "Arrest Rate by Country and Violations" : load_sql("arrestrate_country_violation"),
        "Country with Most Stops" : load_sql("country_with_most_stops")
} 


st.markdown("""
<h1 style='text-align: center; color: red; font-size:48px;'>
📊 Insights 📊
</h1>
""", unsafe_allow_html=True)

selected_query = st.selectbox(
    "Select a Query to Run",
    list(query_map.keys())
)


run = st.button("🚀 Run Query")

if run:
    result = fetch_data(query_map[selected_query])

    if not result.empty:

        st.subheader(f"📊 {selected_query}")

    st.dataframe(result, use_container_width=True)

    if selected_query == "Top 10 Vehicles involved in Drug-Related Stops":
        result = result.sort_values(by=result.columns[1], ascending=False)

        fig = px.bar(
            result,
            x="vehicle_number",
            y=result.columns[1],
            title="Top Vehicles in Drug Related Stops",
            color=result.columns[1]
        )
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Frequent Vehicle":

        fig = px.bar(
            result,
            x="vehicle_number",
            y="frequent_searches",
            title="Most Frequently Checked Vehicles",
            color="frequent_searches"
        )
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Driver Age Group with Highest Arrest Rate":
        result = result.sort_values(by="arrest_rate", ascending=False)

        fig = px.bar(
            result,
            x="age_group",
            y="arrest_rate",
            title="Arrest Rate by Driver Age Group",
            color="arrest_rate"
        )
        st.plotly_chart(fig, use_container_width=True)


    elif selected_query == "Gender Distribution of Drivers across Countries":

        fig = px.bar(
            result,
            x="country_name",
            y="gender_distribution",
            color="driver_gender",
            barmode="group",
            title="Gender Distribution Across Countries"
        )
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Race and Gender with Highest Search Rate":
        result = result.sort_values(by="highest_search_rate", ascending=False)

        fig = px.bar(
            result,
            x="driver_race",
            y="highest_search_rate",
            color="driver_gender",
            title="Race & Gender with Highest Search Rate",
            barmode="group"
        )
        st.plotly_chart(fig, use_container_width=True)    


    elif selected_query == "Time of the Day with Most Traffic Stops":

        fig = px.pie(
            result,
            names="time_of_day",
            values="total_stops",
            title="Traffic Stops by Time of Day"
        )
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Average Stop Duration for Violation":

        fig = px.bar(
            result,
            x="violation_type",
            y="avg_stop_duration",
            title="Average Stop Duration by Violation",
            color="avg_stop_duration"
        )
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Night Stops Leading to Arrest":

        fig = px.line(
            result,
            x="time_of_day",
            y="arrest_rate_percent",
            title="Arrest Rate by Time of Day",
            markers=True,              # shows dots on each data point
            text="arrest_rate_percent" # shows value labels on the line
        )
        fig.update_traces(
            line=dict(color="#2E86C1", width=3),
            textposition="top center"
        )
        fig.update_layout(
            xaxis_title="Time of Day",
            yaxis_title="Arrest Rate (%)"
        )
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Most Violations with Searches and Arrest":
        result = result.sort_values(by="search_rate", ascending=False)

        fig = px.bar(
            result,
            x="violation_type",
            y="search_rate",
            color="arrest_rate",
            title="Search and Arrest Rate by Violation"
        )
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Young Violating Drivers":

        fig = px.bar(
            result,
            x="violation_type",
            y="frequent_violations",
            title="Most Common Violations by Young Drivers",
            color="frequent_violations"
        )
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Least Violations with Searches and Arrest":
        result = result.sort_values(by=["search_rate", "arrested_rate"], ascending=[True, True])

        fig = px.bar(
            result,
            x="violation",
            y="search_rate",
            color="arrested_rate",
            hover_data=["total_violations", "searches", "arrested"],
            title="Least Violations with Searches and Arrest"
        )
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Country with High Drug Rate":

        fig = px.bar(
            result,
            x="country_name",
            y="drug_stop_rate",
            color="drug_stop_rate",
            title="Countries with Highest Drug Related Stops"
        )
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Arrest Rate by Country and Violations":
        result = result.sort_values(by=["country_name", "arrest_rate"], ascending=[True, False])

        fig = px.bar(
            result,
            x="country_name",
            y="arrest_rate",
            color="violation_type",
            barmode="group",
            title="Arrest Rate by Country and Violation Type"
        )
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Country with Most Stops":
        result = result.sort_values(by="total_searches", ascending=False)

        fig = px.bar(
            result,
            x="country_name",
            y="total_searches",
            color="total_searches",
            title="Countries with Highest Traffic Stops"
        )
        st.plotly_chart(fig, use_container_width=True)  



def load_sql(file_name):
    with open(f"queries/{file_name}.sql", "r") as file:
        return file.read()
    
query_map = {
        "Yearly Breakdown of Stops and Arrest by Country": load_sql("yearly_breakdown_stops_arrest"),
        "Driver Violation based on Age and Race": load_sql("driver_violation_basedon_race_age"),
        "Time Period Analsysis": load_sql("time_period_analysis"),
        "Violation with High Search and Arrest Rate": load_sql("violation_high_search_arrest_rate"),
        "Driver Demography Country": load_sql("driver_demogrphy_country"),
        "Violation with High Arrest Rate" : load_sql("violations_high_arrest_rate")
        
} 


st.markdown("""
<h1 style='text-align: center; color: red; font-size:48px;'>
📊 Advance Insights 📊
</h1>
""", unsafe_allow_html=True)

selected_query = st.selectbox(
    "Select a Query to Run",
    list(query_map.keys())
)

run = st.button("🚀 Generate Report")

if run:
    result = fetch_data(query_map[selected_query])

    if not result.empty:    

        st.subheader(f"📊 {selected_query}")
        st.dataframe(result, use_container_width=True)

        if selected_query == "Yearly Breakdown of Stops and Arrest by Country":

            fig = px.bar(
                result,
                x="stop_year",
                y="total_stops",
                color="country_name",
                barmode="group",
                title="Yearly Breakdown of Traffic Stops by Country"
            )
            st.plotly_chart(fig, use_container_width=True)

        elif selected_query == "Driver Violation based on Age and Race":

            fig = px.bar(
                result,
                x="driver_race",        
                y="percent_of_violation",
                color="age_group",
                facet_col="violation_type",
                title="Driver Violation based on Age and Race"
            )
            st.plotly_chart(fig, use_container_width=True)

        elif selected_query == "Time Period Analsysis":

            fig = px.bar(
                result,
                x="stop_month",
                color="stop_year",
                barmode="group",
                title="Monthly Stops by Year"
            )    
            st.plotly_chart(fig, use_container_width=True)

        elif selected_query == "Violation with High Search and Arrest Rate":

            fig = px.bar(
                result,
                x="violation_type",
                y="search_rate_percent",
                color="arrest_rate_percent",
                title="Search and Arrest Rate by Violation",
                labels={
                    "search_rate_percent": "Search Rate (%)",
                    "arrest_rate_percent": "Arrest Rate (%)",
                    "violation": "Violation Type"
    }
            )
            st.plotly_chart(fig, use_container_width=True)

        elif selected_query == "Driver Demography Country":

            fig = px.bar(
                result,
                x="country_name",
                y="total_stops",
                color="age_group",
                facet_col="driver_gender",
                title="Driver Demographics by Country"
            )
            st.plotly_chart(fig, use_container_width=True)

        elif selected_query == "Violation with High Arrest Rate":

            fig = px.bar(
                result,
                x="violation_type",
                y="arrest_rate_percent",
                title="Top Violations with Highest Arrest Rates",
                color="arrest_rate_percent"
            )
            st.plotly_chart(fig, use_container_width=True)
       

st.header("Add New Police Log & Predict Outcome and Violation")


with st.form("new log form"):
    stop_date = st.date_input("Stop Date")
    stop_time = st.time_input("Stop Time")
    
    country_name = st.selectbox("Country Name", data['country_name'].dropna().unique())
    driver_gender = st.selectbox("Driver Gender", ["Male", "Female"])
    driver_age = st.number_input("Driver Age", min_value=16, max_value=100, value=27)
    
    # Handle driver_race robustly
    if 'driver_race' in data.columns:
        driver_race = st.selectbox("Driver Race", data['driver_race'].dropna().unique())
    else:
        driver_race = st.text_input("Driver Race (manual input)")
    
    search_conducted = st.selectbox("Was a Search Conducted?", ["0", "1"])
    search_type = st.selectbox(
        "Search Type", data['search_type'].dropna().unique() if 'search_type' in data.columns else ["N/A"]
    )
    
    drugs_related_stop = st.selectbox("Was it Drug Related?", ["0", "1"])
    stop_duration = st.selectbox(
        "Stop Duration", data['stop_duration'].dropna().unique() if 'stop_duration' in data.columns else ["Unknown"]
    )
    
    vehicle_number_input = st.text_input("Vehicle Number")
    
    submitted = st.form_submit_button("Predict Outcome and Violation")

if submitted:
    # Filter only if columns exist
    filter_conditions = [
        (data['driver_gender'] == driver_gender),
        (data['driver_age'] == driver_age),
        (data['search_conducted'] == int(search_conducted)),
        (data['stop_duration'] == stop_duration),
        (data['drugs_related_stop'] == int(drugs_related_stop))
    ]
    
    filtered_data = data
    for cond in filter_conditions:
        filtered_data = filtered_data[cond]
    
    if not filtered_data.empty:
        predicted_outcome = filtered_data['stop_outcome'].mode()[0]
        predicted_violation = filtered_data['violation'].mode()[0]
        vehicle_number = filtered_data['vehicle_number'].iloc[0] 
    else:
        predicted_outcome = "warning"
        predicted_violation = "speeding"
        vehicle_number = "Unknown"

    summary = f"""
    A {driver_age} year old {driver_gender.lower()} driver from {country_name} belonging to {driver_race} race was stopped at {stop_time.strftime('%I:%M %p')} on {stop_date.strftime('%d-%m-%y')}.
    Vehicle Number: {vehicle_number}.
    Search Conducted: {"Yes" if search_conducted == "1" else "No"}.
    Drug Related Stop: {"Yes" if drugs_related_stop == "1" else "No"}.
    """.strip()

    st.success("Prediction Results")
    st.write(summary)
    st.write("Predicted Outcome:", predicted_outcome)
    st.write("Predicted Violation:", predicted_violation)
