# ── IMPORTS ────────────────────────────────────────────────
import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px
import emoji
import time
from streamlit_autorefresh import st_autorefresh


# ── LOGIN SYSTEM ───────────────────────────────────────────
def check_login(username, password):
    users = {
        "officer1": {"password": "officer123", "role": "officer"},
        "officer2": {"password": "officer456", "role": "officer"},
        "admin":    {"password": "admin123",   "role": "admin"},
    }
    if username in users and users[username]["password"] == password:
        return users[username]["role"]
    return None

# ── LOGIN PAGE ─────────────────────────────────────────────
if "role" not in st.session_state:
    st.session_state.role     = None
    st.session_state.username = None

if st.session_state.role is None:
    st.markdown("""
    <h1 style='text-align:center; color:red; font-size:48px;'>
    🚔 SecureCheck Login
    </h1>
    """, unsafe_allow_html=True)

    st.markdown("""
    <h3 style='text-align:center; color:#FFD700;'>
    Police Vehicle Monitoring System
    </h3>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("---")
        username = st.text_input("👤 Username")
        password = st.text_input("🔑 Password", type="password")
        login    = st.button("🔐 Login", use_container_width=True)

        if login:
            role = check_login(username, password)
            if role:
                st.session_state.role     = role
                st.session_state.username = username
                st.success(f"Welcome {username}! Logged in as {role.upper()}")
                st.rerun()
            else:
                st.error("Invalid username or password.")

        st.markdown("---")
        st.caption("Officer login: officer1 / officer123")
        st.caption("Admin login: admin / admin123")

    st.stop()

# ── AUTO REFRESH ───────────────────────────────────────────
st_autorefresh(interval=30000, key="autorefresh")

# ── PAGE CONFIG ────────────────────────────────────────────
st.set_page_config(page_title="secure_Check Police Dashboard", layout="wide")

# ── LOAD CSV ───────────────────────────────────────────────
police_check = pd.read_csv("C:/VIsualStudio/.venv/Secure Check/traffic_stops.csv", low_memory=False)
police_check.columns = police_check.columns.str.strip()

# ── DB CONNECTION ──────────────────────────────────────────
def create_connection():
    try:
        connection = mysql.connector.connect(
           host="localhost",
           user="root",
           password="135792468",
           database="secure_check",
        )
        return connection
    except Exception as e:
        st.error(f"Database Connection Error: {e}")
        return None

# ── FETCH DATA ─────────────────────────────────────────────
def fetch_data(query):
    connection = create_connection()
    if connection:
        try:
            with connection.cursor() as cursor:
                start_time = time.time()
                cursor.execute(query)
                result = cursor.fetchall()
                end_time = time.time()
                elapsed = round((end_time - start_time) * 1000, 2)
                st.caption(f"⏱ Query executed in {elapsed} ms")
                columns = [col[0] for col in cursor.description]
                police_check_final = pd.DataFrame(result, columns=columns)
                return police_check_final
        finally:
            connection.close()
    else:
        return pd.DataFrame()

# ── UPDATE FLAGGED VEHICLES ────────────────────────────────
def update_flagged_vehicles():
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute("""
                INSERT INTO flagged_vehicles (vehicle_number, last_flagged)
                SELECT vehicle_number, NOW()
                FROM traffic_stops
                WHERE drugs_related_stop = TRUE
                GROUP BY vehicle_number
                HAVING COUNT(*) >= 1
                ON DUPLICATE KEY UPDATE last_flagged = NOW();
            """)
            connection.commit()
        except Exception as e:
            st.error(f"Error updating flagged vehicles: {e}")
        finally:
            connection.close()

# ── SIDEBAR ────────────────────────────────────────────────
role     = st.session_state.role
username = st.session_state.username


with st.sidebar:
    st.markdown("## 🚔 SecureCheck")
    st.markdown(f"### 👤 Logged in as: `{username}`")
    st.markdown(f"### 🔐 Role: `{role.upper()}`")
    st.markdown("---")

    if st.button("🚪 Logout"):
        st.session_state.role     = None
        st.session_state.username = None
        st.rerun()

    st.markdown("---")
    st.markdown("### 📌 Quick Stats")

    total_data    = fetch_data("SELECT COUNT(*) as total FROM traffic_stops")
    flagged_data  = fetch_data("SELECT COUNT(*) as flagged FROM flagged_vehicles")
    arrest_data   = fetch_data("SELECT COUNT(*) as arrested FROM traffic_stops WHERE is_arrested = 1")
    drug_data     = fetch_data("SELECT COUNT(*) as drug_stops FROM traffic_stops WHERE drugs_related_stop = 1")

    st.metric("🚗 Total Logs",        total_data['total'].iloc[0])
    st.metric("🚨 Flagged Vehicles",  flagged_data['flagged'].iloc[0])
    st.metric("🔒 Total Arrests",     arrest_data['arrested'].iloc[0])
    st.metric("💊 Drug Stops",        drug_data['drug_stops'].iloc[0])

    st.markdown("---")
    st.markdown("### 🔄 Last Refreshed")
    st.caption(f"{pd.Timestamp.now().strftime('%d-%m-%Y %H:%M:%S')}")
    st.markdown("---")

    # ── NAVIGATION ─────────────────────────────────────────
    st.markdown("### 📂 Navigation")
    st.markdown("""
    <a href='#logs' style='display:block; padding:8px 12px; margin:4px 0; 
    background-color:#1B4F72; color:white; border-radius:5px; 
    text-decoration:none;'>📋 Police Logs Overview</a>

    <a href='#metrics' style='display:block; padding:8px 12px; margin:4px 0; 
    background-color:#1B4F72; color:white; border-radius:5px; 
    text-decoration:none;'>📈 Key Metrics</a>

    <a href='#flagged' style='display:block; padding:8px 12px; margin:4px 0; 
    background-color:#1B4F72; color:white; border-radius:5px; 
    text-decoration:none;'>🚨 Flagged Vehicles</a>
                
    <a href='#reports' style='display:block; padding:8px 12px; margin:4px 0; 
    background-color:#1B4F72; color:white; border-radius:5px; 
    text-decoration:none;'>📝 Reports & Logs</a>

    <a href='#insights' style='display:block; padding:8px 12px; margin:4px 0; 
    background-color:#1B4F72; color:white; border-radius:5px; 
    text-decoration:none;'>📊 Insights</a>

    <a href='#advanced' style='display:block; padding:8px 12px; margin:4px 0; 
    background-color:#1B4F72; color:white; border-radius:5px; 
    text-decoration:none;'>🔬 Advanced Insights</a>

    <a href='#addlog' style='display:block; padding:8px 12px; margin:4px 0; 
    background-color:#1B4F72; color:white; border-radius:5px; 
    text-decoration:none;'>➕ Add New Log</a>
    """, unsafe_allow_html=True)

# ── HEADER ─────────────────────────────────────────────────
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

st.markdown("<div id='logs'></div>", unsafe_allow_html=True)
st.markdown("""
<h2 style='text-align:center; color:#FFD700;'>
Police Logs Overview
</h2>
""", unsafe_allow_html=True)

# ── MAIN DATA QUERY ────────────────────────────────────────
query = """
SELECT 
    ts.*,
    d.driver_gender,
    d.driver_age,
    d.driver_race,
    v.violation_type AS violation
FROM traffic_stops ts
JOIN drivers d ON ts.driver_id = d.driver_id
JOIN violations v ON ts.violation_id = v.violation_id
"""
data = fetch_data(query)
all_data = data.copy()


# ── COUNTRY FILTER ─────────────────────────────────────────
country_filter = st.selectbox(
    "Filter by Country",
    ["All"] + list(data['country_name'].dropna().unique())
)
if country_filter != "All":
    data = data[data['country_name'] == country_filter]

# ── STYLED DATAFRAME ───────────────────────────────────────
display_data = data.head(100)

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

# ── KPI CARDS (4 EXISTING) ─────────────────────────────────
st.markdown("<div id='metrics'></div>", unsafe_allow_html=True)
st.header("📈 Key Metrics")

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

# ── KPI CARDS (2 NEW) ──────────────────────────────────────
col5, col6 = st.columns(2)

with col5:
    total = data.shape[0]
    violated = data[
        (data['drugs_related_stop'].astype(int) == 1) |
        (data['search_conducted'].astype(int) == 1)
    ].shape[0]
    detection_rate = round((violated / total) * 100, 2) if total > 0 else 0
    col5.markdown(f"""
    <div style="background-color:#e67e22;padding:20px;border-radius:10px;text-align:center">
    <h3>Violation Detection Rate</h3>
    <h2>{detection_rate}%</h2>
    </div>
    """, unsafe_allow_html=True)

with col6:
    total_arrests = data[data['is_arrested'].astype(int) == 1].shape[0]
    arrest_rate = round((total_arrests / total) * 100, 2) if total > 0 else 0
    col6.markdown(f"""
    <div style="background-color:#c0392b;padding:20px;border-radius:10px;text-align:center">
    <h3>Arrest Rate</h3>
    <h2>{arrest_rate}%</h2>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.markdown("""
<h2 style='text-align:center; color:#FF0000;'>
🚨 Flagged Vehicles 🚨
</h2>
""", unsafe_allow_html=True)

flagged_query = """
SELECT 
    f.vehicle_number,
    f.last_flagged,
    COUNT(ts.stop_id) AS total_drug_stops,
    ts.country_name
FROM flagged_vehicles f
JOIN traffic_stops ts ON f.vehicle_number = ts.vehicle_number
WHERE ts.drugs_related_stop = TRUE
GROUP BY f.vehicle_number, f.last_flagged, ts.country_name
ORDER BY total_drug_stops DESC
"""
flagged_vehicles_data = fetch_data(flagged_query)

if not flagged_vehicles_data.empty:
    # ── FLAGGED KPI ────────────────────────────────────────
    col1, col2 = st.columns(2)

    with col1:
        col1.markdown(f"""
        <div style="background-color:#c0392b;padding:20px;border-radius:10px;text-align:center">
        <h3>🚨 Total Flagged Vehicles</h3>
        <h2>{flagged_vehicles_data['vehicle_number'].nunique()}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        col2.markdown(f"""
        <div style="background-color:#922b21;padding:20px;border-radius:10px;text-align:center">
        <h3>💊 Total Drug Stops</h3>
        <h2>{flagged_vehicles_data['total_drug_stops'].sum()}</h2>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── FLAGGED TABLE ──────────────────────────────────────
    def highlight_flagged(row):
        return ['background-color: #FADBD8; color: black'] * len(row)

    styled_flagged = flagged_vehicles_data.style.apply(
        highlight_flagged, axis=1
    )
    st.dataframe(styled_flagged, use_container_width=True, height=300)

    # ── FLAGGED CHART ──────────────────────────────────────
    fig = px.bar(
        flagged_vehicles_data.head(10),
        x="vehicle_number",
        y="total_drug_stops",
        color="total_drug_stops",
        title="Top 10 Flagged Vehicles by Drug Stops",
        labels={
            "vehicle_number": "Vehicle Number",
            "total_drug_stops": "Total Drug Stops"
        },
        color_continuous_scale="Reds"
    )
    st.plotly_chart(fig, use_container_width=True)

else:
    st.warning("No flagged vehicles found.")    

  

# ── INSIGHTS SECTION ───────────────────────────────────────
def load_sql(file_name):
    with open(f"queries/{file_name}.sql", "r") as file:
        return file.read()

query_map = {
    "Top 10 Vehicles involved in Drug-Related Stops": load_sql("top_drug_vehicles"),
    "Frequent Vehicle": load_sql("frequent_vehicle"),
    "Driver Age Group with Highest Arrest Rate": load_sql("driver_age_arrest_rate"),
    "Gender Distribution of Drivers across Countries": load_sql("gender_distribution"),
    "Race and Gender Highes Search Rate": load_sql("race_and_gender_highest_search_rate"),
    "Time of the Day with Most Traffic Stops": load_sql("most_daytime_delay"),
    "Average Stop Duration for Violation": load_sql("avg_violation_stop_duration"),
    "Night Stops Leading to Arrest": load_sql("night_stops_leading_toarrest"),
    "Most Violations with Searches and Arrest": load_sql("most_violations_searches_arrest"),
    "Young Violating Drivers": load_sql("young_violating_drivers"),
    "Least Violations with Searches and Arrest": load_sql("least_violations_searches_arrest"),
    "Country with High Drug Rate": load_sql("country_high_drug_rate"),
    "Arrest Rate by Country and Violations": load_sql("arrestrate_country_violation"),
    "Country with Most Stops": load_sql("country_with_most_stops")
}

st.markdown("<div id='insights'></div>", unsafe_allow_html=True)
st.subheader("📊 Insights")                                    

selected_query = st.selectbox("Select a Query to Run", list(query_map.keys()))
run = st.button("🚀 Run Query", key="run_insights")

# ── REPORTS & LOGS ─────────────────────────────────────────
st.markdown("<div id='reports'></div>", unsafe_allow_html=True)
st.markdown("---")
st.subheader("📝 Automated Reports & System Logs")

if role == "admin":

    # System Logs
    st.markdown("#### 📋 System Logs")
    logs_data = fetch_data("""
        SELECT log_id, report_name, generated_at, status, notes
        FROM system_logs
        ORDER BY generated_at DESC
        LIMIT 20
    """)

    if not logs_data.empty:
        st.dataframe(logs_data, use_container_width=True, height=300)
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Reports",  len(logs_data))
        col2.metric("Successful", len(logs_data[logs_data['status'] == 'Success']))
        col3.metric("Failed",     len(logs_data[logs_data['status'] == 'Failed']))
    else:
        st.warning("No system logs found.")

    # CSV Reports
    st.markdown("#### 📂 Generated CSV Reports")
    import os
    reports_dir = "reports"
    if os.path.exists(reports_dir):
        report_files = sorted(
            [f for f in os.listdir(reports_dir) if f.endswith('.csv')],
            reverse=True
        )
        st.metric("Total CSV Reports", len(report_files))
        for report in report_files[:10]:
            report_path = os.path.join(reports_dir, report)
            with open(report_path, "rb") as f:
                st.download_button(
                    label=f"Download {report}",
                    data=f,
                    file_name=report,
                    mime="text/csv",
                    key=report
                )
    else:
        st.warning("No reports folder found.")

else:
    st.warning("Reports & Logs are restricted to Admin only.")



st.subheader("Insights")

selected_query = st.selectbox("Select a Query to Run", list(query_map.keys()), key="insights_query")
run = st.button("🚀 Run Query")

if run:
    result = fetch_data(query_map[selected_query])
    if not result.empty:
        st.subheader(f"📊 {selected_query}")
    st.dataframe(result, use_container_width=True)

    if selected_query == "Top 10 Vehicles involved in Drug-Related Stops":
        result = result.sort_values(by=result.columns[1], ascending=False)
        fig = px.bar(result, x="vehicle_number", y=result.columns[1],
                     title="Top Vehicles in Drug Related Stops", color=result.columns[1])
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Frequent Vehicle":
        fig = px.bar(result, x="vehicle_number", y="frequent_searches",
                     title="Most Frequently Checked Vehicles", color="frequent_searches")
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Driver Age Group with Highest Arrest Rate":
        result = result.sort_values(by="arrest_rate", ascending=False)
        fig = px.bar(result, x="age_group", y="arrest_rate",
                     title="Arrest Rate by Driver Age Group", color="arrest_rate")
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Gender Distribution of Drivers across Countries":
        fig = px.bar(result, x="country_name", y="gender_distribution",
                     color="driver_gender", barmode="group",
                     title="Gender Distribution Across Countries")
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Race and Gender with Highest Search Rate":
        result = result.sort_values(by="highest_search_rate", ascending=False)
        fig = px.bar(result, x="driver_race", y="highest_search_rate",
                     color="driver_gender", title="Race & Gender with Highest Search Rate",
                     barmode="group")
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Time of the Day with Most Traffic Stops":
        fig = px.pie(result, names="time_of_day", values="total_stops",
                     title="Traffic Stops by Time of Day")
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Average Stop Duration for Violation":
        fig = px.bar(result, x="violation_type", y="avg_stop_duration",
                     title="Average Stop Duration by Violation", color="avg_stop_duration")
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Night Stops Leading to Arrest":
        fig = px.line(result, x="time_of_day", y="arrest_rate_percent",
                      title="Arrest Rate by Time of Day", markers=True,
                      text="arrest_rate_percent")
        fig.update_traces(line=dict(color="#2E86C1", width=3), textposition="top center")
        fig.update_layout(xaxis_title="Time of Day", yaxis_title="Arrest Rate (%)")
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Most Violations with Searches and Arrest":
        result = result.sort_values(by="search_rate", ascending=False)
        fig = px.bar(result, x="violation_type", y="search_rate",
                     color="arrest_rate", title="Search and Arrest Rate by Violation")
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Young Violating Drivers":
        fig = px.bar(result, x="violation_type", y="frequent_violations",
                     title="Most Common Violations by Young Drivers",
                     color="frequent_violations")
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Least Violations with Searches and Arrest":
        result = result.sort_values(by=["search_rate", "arrested_rate"],
                                    ascending=[True, True])
        fig = px.bar(result, x="violation", y="search_rate", color="arrested_rate",
                     hover_data=["total_violations", "searches", "arrested"],
                     title="Least Violations with Searches and Arrest")
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Country with High Drug Rate":
        fig = px.bar(result, x="country_name", y="drug_stop_rate",
                     color="drug_stop_rate",
                     title="Countries with Highest Drug Related Stops")
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Arrest Rate by Country and Violations":
        result = result.sort_values(by=["country_name", "arrest_rate"],
                                    ascending=[True, False])
        fig = px.bar(result, x="country_name", y="arrest_rate",
                     color="violation_type", barmode="group",
                     title="Arrest Rate by Country and Violation Type")
        st.plotly_chart(fig, use_container_width=True)

    elif selected_query == "Country with Most Stops":
        result = result.sort_values(by="total_searches", ascending=False)
        fig = px.bar(result, x="country_name", y="total_searches",
                     color="total_searches",
                     title="Countries with Highest Traffic Stops")
        st.plotly_chart(fig, use_container_width=True)

# ── ADVANCED INSIGHTS ──────────────────────────────────────
query_map = {
    "Yearly Breakdown of Stops and Arrest by Country": load_sql("yearly_breakdown_stops_arrest"),
    "Driver Violation based on Age and Race": load_sql("driver_violation_basedon_race_age"),
    "Time Period Analsysis": load_sql("time_period_analysis"),
    "Violation with High Search and Arrest Rate": load_sql("violation_high_search_arrest_rate"),
    "Driver Demography Country": load_sql("driver_demogrphy_country"),
    "Violation with High Arrest Rate": load_sql("violations_high_arrest_rate")
}

st.markdown("<div id='advanced'></div>", unsafe_allow_html=True)
st.markdown("""
<h1 style='text-align: center; color: red; font-size:48px;'>
📊 Advance Insights 📊
</h1>
""", unsafe_allow_html=True)

selected_query = st.selectbox("Select a Query to Run", list(query_map.keys()), key="advanced_query")
run = st.button("🚀 Generate Report", key="run_advanced")

if run:
    result = fetch_data(query_map[selected_query])
    if not result.empty:
        st.subheader(f"📊 {selected_query}")
        st.dataframe(result, use_container_width=True)

        if selected_query == "Yearly Breakdown of Stops and Arrest by Country":
            fig = px.bar(result, x="stop_year", y="total_stops",
                         color="country_name", barmode="group",
                         title="Yearly Breakdown of Traffic Stops by Country")
            st.plotly_chart(fig, use_container_width=True)

        elif selected_query == "Driver Violation based on Age and Race":
            fig = px.bar(result, x="driver_race", y="percent_of_violation",
                         color="age_group", facet_col="violation_type",
                         title="Driver Violation based on Age and Race")
            st.plotly_chart(fig, use_container_width=True)

        elif selected_query == "Time Period Analsysis":
            fig = px.bar(result, x="stop_month", color="stop_year",
                         barmode="group", title="Monthly Stops by Year")
            st.plotly_chart(fig, use_container_width=True)

        elif selected_query == "Violation with High Search and Arrest Rate":
            fig = px.bar(result, x="violation_type", y="search_rate_percent",
                         color="arrest_rate_percent",
                         title="Search and Arrest Rate by Violation",
                         labels={"search_rate_percent": "Search Rate (%)",
                                 "arrest_rate_percent": "Arrest Rate (%)",
                                 "violation": "Violation Type"})
            st.plotly_chart(fig, use_container_width=True)

        elif selected_query == "Driver Demography Country":
            fig = px.bar(result, x="country_name", y="total_stops",
                         color="age_group", facet_col="driver_gender",
                         title="Driver Demographics by Country")
            st.plotly_chart(fig, use_container_width=True)

        elif selected_query == "Violation with High Arrest Rate":
            fig = px.bar(result, x="violation_type", y="arrest_rate_percent",
                         title="Top Violations with Highest Arrest Rates",
                         color="arrest_rate_percent")
            st.plotly_chart(fig, use_container_width=True)

# ── ADD NEW LOG & PREDICT ──────────────────────────────────
st.markdown("<div id='addlog'></div>", unsafe_allow_html=True)
st.header("Add New Police Log & Predict Outcome and Violation")

with st.form("new log form"):
    stop_date = st.date_input("Stop Date")
    stop_time = st.time_input("Stop Time")
    country_name = st.selectbox("Country Name", data['country_name'].dropna().unique())
    driver_gender = st.selectbox("Driver Gender", ["Male", "Female"])
    driver_age = st.number_input("Driver Age", min_value=16, max_value=100, value=27)

    if 'driver_race' in all_data.columns:
        driver_race = st.selectbox("Driver Race", all_data['driver_race'].dropna().unique())
    else:
        driver_race = st.text_input("Driver Race (manual input)")

    search_conducted = st.selectbox("Was a Search Conducted?", ["0", "1"])
    search_type = st.selectbox(
        "Search Type",
        data['search_type'].dropna().unique() if 'search_type' in data.columns else ["N/A"]
    )
    drugs_related_stop = st.selectbox("Was it Drug Related?", ["0", "1"])
    stop_duration = st.selectbox(
        "Stop Duration",
        data['stop_duration'].dropna().unique() if 'stop_duration' in data.columns else ["Unknown"]
    )
    vehicle_number_input = st.text_input("Vehicle Number")
    submitted = st.form_submit_button("Predict Outcome and Violation")

# ── PREDICTION RESULTS ─────────────────────────────────────
if submitted:
    if driver_age < 16:
        st.error("Driver age must be at least 16.")
    else:
        # ── MAP GENDER TO DB FORMAT ─────────────────────────
        gender_map = {"Male": "M", "Female": "F"}
        gender_filter = gender_map[driver_gender]

        # ── FILTER DATA ─────────────────────────────────────
        filtered_data = all_data[
            (all_data['driver_gender'] == gender_filter) &
            (all_data['driver_age'] == driver_age) &
            (all_data['search_conducted'] == int(search_conducted)) &
            (all_data['stop_duration'] == stop_duration) &
            (all_data['drugs_related_stop'] == int(drugs_related_stop))
        ]

        # ── PREDICTION ──────────────────────────────────────
        if not filtered_data.empty:
            predicted_outcome   = filtered_data['stop_outcome'].mode()[0]
            predicted_violation = filtered_data['violation'].mode()[0]
            vehicle_number      = filtered_data['vehicle_number'].iloc[0]
        else:
            predicted_outcome   = "Warning"
            predicted_violation = "Speeding"
            vehicle_number      = vehicle_number_input or "Unknown"

        # ── SUMMARY ─────────────────────────────────────────
        summary = f"""
        A {driver_age} year old {driver_gender.lower()} driver from {country_name}
        belonging to {driver_race} race was stopped at {stop_time.strftime('%I:%M %p')}
        on {stop_date.strftime('%d-%m-%y')}.
        Vehicle Number: {vehicle_number_input or vehicle_number}.
        Search Conducted: {"Yes" if search_conducted == "1" else "No"}.
        Drug Related Stop: {"Yes" if drugs_related_stop == "1" else "No"}.
        """.strip()

        st.success("Prediction Results")
        st.write(summary)
        st.write("Predicted Outcome:",   predicted_outcome)
        st.write("Predicted Violation:", predicted_violation)

        # ── STATS ────────────────────────────────────────────
        st.markdown("---")
        st.subheader("📊 Stats for Similar Stops")

        base_data     = filtered_data if not filtered_data.empty else all_data
        total_similar = len(base_data)

        violated = base_data[
            (base_data['drugs_related_stop'].astype(int) == 1) |
            (base_data['search_conducted'].astype(int) == 1)
        ].shape[0]
        detection_rate = round((violated / total_similar) * 100, 2) if total_similar > 0 else 0

        total_arrested = base_data[
            base_data['is_arrested'].astype(int) == 1
        ].shape[0]
        arrest_rate = round((total_arrested / total_similar) * 100, 2) if total_similar > 0 else 0

        m1, m2, m3 = st.columns(3)
        m1.metric(label="Similar Stops Found",      value=total_similar)
        m2.metric(label="Violation Detection Rate", value=f"{detection_rate}%")
        m3.metric(label="Arrest Rate",              value=f"{arrest_rate}%")