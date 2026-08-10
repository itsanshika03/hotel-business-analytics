import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="Hotel Business Analytics",
    page_icon="🏨",
    layout="wide"
)


# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

@st.cache_data
def load_data():
    df = pd.read_csv("data/hotel_bookings_data.csv")
    return df


df = load_data()

# ---------------------------------------------------------
# CUSTOM THEME
# ---------------------------------------------------------

st.markdown("""
<style>

/* =========================================================
   MAIN APP
   ========================================================= */

.stApp {
    background-color: #F7F5EF !important;
}

/* Main content text */
[data-testid="stMain"] {
    color: #17324D !important;
}

[data-testid="stMain"] p,
[data-testid="stMain"] span,
[data-testid="stMain"] label,
[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h4,
[data-testid="stMain"] h5,
[data-testid="stMain"] h6 {
    color: #17324D !important;
}

/* =========================================================
   MAIN CONTENT TYPOGRAPHY
   ========================================================= */

[data-testid="stMain"] {
    font-size: 17px !important;
}

/* Normal paragraph text */
[data-testid="stMain"] p {
    font-size: 17px !important;
    line-height: 1.7 !important;
}

/* Captions */
[data-testid="stCaptionContainer"] {
    font-size: 15px !important;
}

/* =========================================================
   SIDEBAR
   ========================================================= */

[data-testid="stSidebar"] {
    background: #17324D !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

/* Sidebar general text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
}

/* Navigation spacing */
[data-testid="stSidebar"] [data-testid="stRadio"] > div {
    gap: 7px;
}

/* Navigation items */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    display: block !important;
    padding: 13px 15px !important;
    margin: 4px 0 !important;
    border-radius: 11px !important;
    border: 1px solid transparent !important;

    color: #EAF3F8 !important;
    font-size: 17px !important;
    font-weight: 600 !important;

    cursor: pointer;
    transition: all 0.25s ease;
}

/* Navigation hover */
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(255, 255, 255, 0.12) !important;
    border: 1px solid rgba(255, 255, 255, 0.20) !important;

    transform: translateX(5px);

    box-shadow:
        0 5px 15px rgba(0, 0, 0, 0.18);

    color: #FFFFFF !important;
}

/* Selected navigation item */
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: linear-gradient(
        135deg,
        rgba(20, 184, 166, 0.28),
        rgba(255, 255, 255, 0.10)
    ) !important;

    border: 1px solid rgba(20, 184, 166, 0.55) !important;

    color: #FFFFFF !important;
    font-weight: 700 !important;

    box-shadow:
        0 5px 18px rgba(0, 0, 0, 0.20),
        inset 4px 0 0 #14B8A6;
}

/* Sidebar radio circles */
[data-testid="stSidebar"] [data-testid="stRadio"] label div[role="radio"] {
    accent-color: #14B8A6 !important;
}

/* Sidebar divider */
[data-testid="stSidebar"] hr {
    border-color: rgba(255, 255, 255, 0.16) !important;
}

/* Sidebar headings */
[data-testid="stSidebar"] h1 {
    font-size: 26px !important;
}

[data-testid="stSidebar"] h2 {
    font-size: 21px !important;
}

[data-testid="stSidebar"] h3 {
    font-size: 19px !important;
}

/* Go to text */
[data-testid="stSidebar"] p {
    font-size: 16px !important;
}

/* Sidebar information box */
.sidebar-info {
    background: rgba(255, 255, 255, 0.08) !important;

    border: 1px solid rgba(255, 255, 255, 0.13) !important;
    border-radius: 12px;

    padding: 17px !important;
    margin-top: 20px;

    color: #EAF4FA !important;
    font-size: 16px !important;
    line-height: 1.65 !important;

    transition: all 0.25s ease;
}

.sidebar-info:hover {
    background: rgba(255, 255, 255, 0.14) !important;

    transform: translateY(-2px);

    box-shadow:
        0 8px 20px rgba(0, 0, 0, 0.20);
}

/* =========================================================
   PAGE TITLE
   ========================================================= */

.main-title {
    color: #17324D !important;

    font-size: 40px !important;
    font-weight: 800 !important;

    margin-bottom: 7px !important;
}

.sub-title {
    color: #159A9C !important;

    font-size: 23px !important;
    font-weight: 700 !important;

    margin-bottom: 8px !important;
}

.description {
    color: #5B6770 !important;

    font-size: 17px !important;
    line-height: 1.7 !important;

    margin-bottom: 28px !important;
}

/* =========================================================
   MAIN CONTENT HEADINGS
   ========================================================= */

[data-testid="stMain"] h1 {
    color: #17324D !important;
    font-size: 36px !important;
    font-weight: 800 !important;
}

[data-testid="stMain"] h2 {
    color: #17324D !important;
    font-size: 29px !important;
    font-weight: 750 !important;
    margin-top: 25px !important;
    margin-bottom: 12px !important;
}

[data-testid="stMain"] h3 {
    color: #17324D !important;
    font-size: 22px !important;
    font-weight: 700 !important;
    margin-top: 18px !important;
    margin-bottom: 10px !important;
}

[data-testid="stMain"] h4 {
    color: #17324D !important;
    font-size: 19px !important;
    font-weight: 700 !important;
}

/* =========================================================
   DEFAULT STREAMLIT METRIC
   ========================================================= */

[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.72) !important;

    border: 1px solid rgba(255, 255, 255, 0.85) !important;
    border-left: 4px solid #159A9C !important;

    border-radius: 18px !important;

    padding: 20px !important;

    box-shadow:
        0 8px 25px rgba(23, 50, 77, 0.10),
        inset 0 1px 1px rgba(255, 255, 255, 0.90);

    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);

    transition: all 0.25s ease;
}

/* Metric hover */
[data-testid="stMetric"]:hover {
    transform: translateY(-6px);

    box-shadow:
        0 14px 35px rgba(23, 50, 77, 0.18),
        0 0 0 1px rgba(21, 154, 156, 0.20);

    border-color: rgba(21, 154, 156, 0.45) !important;
}

/* Metric label */
[data-testid="stMetricLabel"] {
    color: #5B6770 !important;

    font-size: 15px !important;
    font-weight: 600 !important;
}

/* Metric value */
[data-testid="stMetricValue"] {
    color: #17324D !important;

    font-size: 32px !important;
    font-weight: 800 !important;
}

/* =========================================================
   GLASS KPI CARDS
   ========================================================= */

.glass-kpi {
    position: relative;

    background: rgba(255, 255, 255, 0.72) !important;

    border: 1px solid rgba(255, 255, 255, 0.90) !important;

    border-radius: 18px;

    padding: 22px 22px 20px 22px;

    min-height: 145px;

    box-shadow:
        0 8px 25px rgba(23, 50, 77, 0.10),
        inset 0 1px 1px rgba(255, 255, 255, 0.90);

    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);

    overflow: hidden;

    transition:
        transform 0.25s ease,
        box-shadow 0.25s ease,
        border-color 0.25s ease;
}

/* KPI hover */
.glass-kpi:hover {
    transform: translateY(-7px);

    box-shadow:
        0 16px 38px rgba(23, 50, 77, 0.18),
        0 0 0 1px rgba(21, 154, 156, 0.20);

    border-color: rgba(21, 154, 156, 0.45) !important;
}

/* Decorative glass circle */
.glass-kpi::before {
    content: "";

    position: absolute;

    top: -45px;
    right: -45px;

    width: 115px;
    height: 115px;

    background: rgba(21, 154, 156, 0.10);

    border-radius: 50%;
}

/* =========================================================
   KPI ICON
   ========================================================= */

.kpi-icon {
    position: relative;

    font-size: 30px !important;

    margin-bottom: 9px !important;
}

/* =========================================================
   KPI LABEL
   ========================================================= */

.kpi-label {
    position: relative;

    color: #5B6770 !important;

    font-size: 16px !important;
    font-weight: 600 !important;

    margin-bottom: 7px !important;
}

/* =========================================================
   KPI VALUE
   ========================================================= */

.kpi-value {
    position: relative;

    color: #17324D !important;

    font-size: 34px !important;
    font-weight: 800 !important;

    letter-spacing: -0.5px;

    line-height: 1.1;
}

/* =========================================================
   KPI DESCRIPTION
   ========================================================= */

.kpi-subtitle {
    position: relative;

    color: #657581 !important;

    font-size: 14px !important;

    margin-top: 8px !important;
}

/* =========================================================
   OLD KPI CARD SUPPORT
   ========================================================= */

.kpi-card {
    padding: 22px !important;

    min-height: 145px !important;

    border-radius: 18px !important;
}

/* ==============================
   INSIGHT / TAKEAWAY BOXES
   ============================== */

.takeaway-box {
    background: #E8F3F7 !important;
    border-left: 5px solid #159A9C !important;
    border-radius: 14px !important;

    padding: 20px 24px !important;
    margin-top: 22px !important;
    margin-bottom: 20px !important;

    color: #17324D !important;

    box-shadow:
        0 6px 18px rgba(23, 50, 77, 0.08) !important;

    transition: all 0.25s ease !important;
}

.takeaway-box:hover {
    transform: translateY(-3px);
    box-shadow:
        0 10px 25px rgba(23, 50, 77, 0.13) !important;
    border-left-color: #14B8A6 !important;
}

/* Force every element inside the insight box to dark text */

.takeaway-box h3,
.takeaway-box h4 {
    color: #17324D !important;
    font-size: 23px !important;
    font-weight: 700 !important;
    margin-top: 0 !important;
    margin-bottom: 14px !important;
}

.takeaway-box p {
    color: #17324D !important;
    font-size: 17px !important;
    line-height: 1.7 !important;
    margin-bottom: 12px !important;
}

.takeaway-box b,
.takeaway-box strong {
    color: #0F6170 !important;
    font-weight: 700 !important;
}

/* =========================================================
   CHART CONTAINERS
   ========================================================= */

.chart-container {
    background: rgba(255, 255, 255, 0.75);

    border-radius: 16px;

    padding: 10px;

    box-shadow:
        0 6px 20px rgba(23, 50, 77, 0.08);
}

/* =========================================================
   STREAMLIT ALERT / SUCCESS BOX
   ========================================================= */

[data-testid="stAlert"] {
    border-radius: 10px !important;
}

/* =========================================================
   REMOVE EXCESS TOP SPACE
   ========================================================= */

.block-container {
    padding-top: 3.5rem !important;
    padding-bottom: 2rem !important;
}

/* =========================================================
   RESPONSIVE KPI CARDS
   ========================================================= */

@media (max-width: 900px) {

    .glass-kpi {
        min-height: 135px;
        padding: 18px;
    }

    .kpi-value {
        font-size: 28px !important;
    }

    .kpi-label {
        font-size: 14px !important;
    }
}

/* ==============================
   INSIGHT BOXES
   ============================== */

.insight-box {
    background: #EAF4F7 !important;
    border-left: 5px solid #159A9C;
    border-radius: 12px;
    padding: 18px 22px;
    margin-top: 15px;
    margin-bottom: 20px;
    color: #17324D !important;
    box-shadow: 0 4px 14px rgba(23, 50, 77, 0.08);
}

.insight-box h4 {
    color: #17324D !important;
    font-size: 20px !important;
    font-weight: 700 !important;
    margin-top: 0 !important;
    margin-bottom: 12px !important;
}

.insight-box p {
    color: #17324D !important;
    font-size: 15px !important;
    line-height: 1.7 !important;
    margin: 8px 0 !important;
}

.insight-box b {
    color: #0F7779 !important;
    font-weight: 700 !important;
}

/* =====================================================
   FIX - TAKEAWAY / INSIGHT BOX TEXT
   ===================================================== */

[data-testid="stMain"] .takeaway-box {
    background-color: #EAF4F7 !important;
    color: #17324D !important;

    border-left: 5px solid #159A9C !important;
    border-radius: 12px !important;

    padding: 20px 24px !important;
    margin-top: 20px !important;
    margin-bottom: 20px !important;

    box-shadow: 0 6px 18px rgba(23, 50, 77, 0.10) !important;
}


/* Insight heading */

[data-testid="stMain"] .takeaway-box h3,
[data-testid="stMain"] .takeaway-box h4 {
    color: #17324D !important;

    font-size: 23px !important;
    font-weight: 700 !important;

    margin-top: 0 !important;
    margin-bottom: 14px !important;
}


/* Insight paragraph */

[data-testid="stMain"] .takeaway-box p {
    color: #17324D !important;

    font-size: 17px !important;
    font-weight: 400 !important;

    line-height: 1.7 !important;

    margin-top: 8px !important;
    margin-bottom: 8px !important;
}


/* Bold words inside insight */

[data-testid="stMain"] .takeaway-box b,
[data-testid="stMain"] .takeaway-box strong {
    color: #0F7779 !important;
    font-weight: 700 !important;
}


/* Make every nested HTML element visible */

[data-testid="stMain"] .takeaway-box,
[data-testid="stMain"] .takeaway-box *,
[data-testid="stMain"] .takeaway-box p,
[data-testid="stMain"] .takeaway-box div,
[data-testid="stMain"] .takeaway-box span,
[data-testid="stMain"] .takeaway-box h3,
[data-testid="stMain"] .takeaway-box h4,
[data-testid="stMain"] .takeaway-box b {
    opacity: 1 !important;
    visibility: visible !important;
}


/* Hover effect */

[data-testid="stMain"] .takeaway-box:hover {
    transform: translateY(-2px) !important;

    box-shadow:
        0 10px 25px rgba(23, 50, 77, 0.14) !important;

    border-left-color: #14B8A6 !important;

    transition: all 0.25s ease !important;
}

/* =====================================================
   INSIGHT BOXES - HOTEL TYPE & SEASONALITY
   ===================================================== */

.hotel-insight-box {
    background: #E8F3F7 !important;
    border-left: 5px solid #159A9C !important;
    border-radius: 14px !important;
    padding: 20px 24px !important;
    margin-top: 18px !important;
    margin-bottom: 20px !important;

    box-shadow:
        0 5px 18px rgba(23, 50, 77, 0.08) !important;

    color: #17324D !important;
}

/* Force every element inside the box to use dark text */
.hotel-insight-box,
.hotel-insight-box *,
.hotel-insight-box h3,
.hotel-insight-box h4,
.hotel-insight-box p,
.hotel-insight-box b,
.hotel-insight-box strong,
.hotel-insight-box div {
    color: #17324D !important;
}

/* Insight heading */
.hotel-insight-box h3 {
    font-size: 23px !important;
    font-weight: 700 !important;
    margin-top: 0 !important;
    margin-bottom: 14px !important;
}

/* Insight paragraphs */
.hotel-insight-box p {
    font-size: 17px !important;
    line-height: 1.7 !important;
    margin: 8px 0 !important;
}

/* Bold values */
.hotel-insight-box b,
.hotel-insight-box strong {
    font-weight: 700 !important;
    color: #0F4C5C !important;
}

/* Keep chart areas visually centered instead of stretched */
/* =====================================================
   CONSTRAIN LARGE CHARTS
   ===================================================== */

.chart-container {
    max-width: 1000px !important;
    margin-left: auto !important;
    margin-right: auto !important;

    padding: 16px !important;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>

/* -------------------------------------------- */
/* EXECUTIVE INSIGHT BANNER */
/* -------------------------------------------- */

.executive-banner {
    background: linear-gradient(
        90deg,
        rgba(52, 152, 219, 0.12),
        rgba(46, 204, 113, 0.10)
    );

    border-left: 4px solid #42A5C9;

    padding: 16px 20px;

    border-radius: 10px;

    font-size: 16px;

    line-height: 1.6;

    color: #2F4053;

    margin-top: 10px;

    margin-bottom: 10px;
}

.insight-banner {
    background: linear-gradient(
        90deg,
        rgba(223, 245, 246, 0.95),
        rgba(215, 234, 223, 0.85)
    );
    border-left: 3px solid #4a9fb0;
    padding: 16px 20px;
    border-radius: 10px;
    color: #34495e;
    font-size: 15px;
    line-height: 1.6;
    box-shadow: 0 4px 12px rgba(0,0,0,0.05);
}


.banner-icon {
    font-size: 22px;
    margin-right: 10px;
}


/* -------------------------------------------- */
/* MANAGEMENT INSIGHT CARDS */
/* -------------------------------------------- */

.insight-card {

    background: rgba(255, 255, 255, 0.72);

    border: 1px solid rgba(52, 152, 219, 0.12);

    border-radius: 16px;

    padding: 22px;

    min-height: 170px;

    box-shadow:
        0px 8px 22px rgba(31, 38, 135, 0.08);

    transition: 0.3s ease;
}

.insight-card:hover {

    transform: translateY(-4px);

    box-shadow:
        0px 12px 28px rgba(31, 38, 135, 0.14);
}


.insight-icon {

    font-size: 28px;

    margin-bottom: 10px;
}


.insight-title {

    font-size: 17px;

    font-weight: 700;

    color: #2F4053;

    margin-bottom: 8px;
}


.insight-text {

    font-size: 14px;

    line-height: 1.6;

    color: #58697A;
}


/* -------------------------------------------- */
/* EXECUTIVE TAKEAWAY */
/* -------------------------------------------- */

.executive-takeaway {

    background: linear-gradient(
        90deg,
        rgba(255, 193, 7, 0.14),
        rgba(52, 152, 219, 0.10)
    );

    border-left: 4px solid #F4B942;

    border-radius: 10px;

    padding: 18px 22px;

    font-size: 16px;

    line-height: 1.6;

    color: #2F4053;
}


.takeaway-icon {

    font-size: 22px;

    margin-right: 8px;
}

/* =====================================================
   MANAGEMENT TAKEAWAY CONTAINER
   ===================================================== */

[data-testid="stMain"] [data-testid="stVerticalBlockBorderWrapper"] {
    background: #EAF4F7 !important;
    border: 1px solid #B9DDE5 !important;
    border-left: 5px solid #159A9C !important;
    border-radius: 14px !important;

    padding: 18px 22px !important;
    margin-top: 10px !important;
    margin-bottom: 20px !important;

    box-shadow: 0 6px 18px rgba(23, 50, 77, 0.08) !important;
}

/* -------------------------------------------------
   SIDEBAR BRAND CARD
------------------------------------------------- */

.brand-card {
    background: linear-gradient(
        135deg,
        #1f2937,
        #263b52
    );

    border: 1px solid #3d5a73;
    border-radius: 14px;

    padding: 22px 18px;
    margin-bottom: 20px;

    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.08);
}

.brand-name {
    font-size: 25px;
    font-weight: 700;
    color: #ffffff !important;
    margin-bottom: 8px;
}

.brand-tagline {
    font-size: 12px;
    font-style: italic;
    color: #b8c7d9 !important;
    margin-bottom: 14px;
}

.brand-subtitle {
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 1.5px;
    color: #63c5da !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# SIDEBAR NAVIGATION + GLOBAL FILTERS
# ---------------------------------------------------------

# ---------------------------------------------------------
# BRAND TITLE
# ---------------------------------------------------------

st.sidebar.markdown(
    """
    <div class="brand-card">
        <div class="brand-name">🏨 StayMetrics</div>
        <div class="brand-tagline">
            Where hotel data drives smarter decisions.
        </div>
        <div class="brand-subtitle">
            HOSPITALITY ANALYTICS PLATFORM
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown("### Navigation")

page = st.sidebar.radio(
    "",
    [
        "🏠 Executive Dashboard",
        "📊 Hotel Type & Seasonality",
        "📉 Stay Duration & Cancellation",
        "📅 Lead Time & Cancellation",
        "💡 Summary & Recommendations"
    ]
)

st.sidebar.divider()


# ---------------------------------------------------------
# GLOBAL FILTERS
# ---------------------------------------------------------

st.sidebar.markdown("### 🔍 Filters")


# Hotel Type Filter
hotel_options = ["All"] + sorted(
    df["hotel"].dropna().unique().tolist()
)

selected_hotel = st.sidebar.selectbox(
    "🏨 Hotel Type",
    hotel_options
)


# Arrival Year Filter
year_options = sorted(
    df["arrival_date_year"].dropna().unique().tolist()
)

selected_years = st.sidebar.multiselect(
    "📅 Arrival Year",
    year_options,
    default=year_options
)


# Booking Status Filter
status_options = [
    "All",
    "Completed",
    "Cancelled"
]

selected_status = st.sidebar.selectbox(
    "📌 Booking Status",
    status_options
)


st.sidebar.divider()


# ---------------------------------------------------------
# DASHBOARD INFORMATION
# ---------------------------------------------------------

st.sidebar.info(
    "This dashboard analyses hotel booking patterns, "
    "seasonality and cancellation behaviour."
)

# ---------------------------------------------------------
# APPLY GLOBAL FILTERS
# ---------------------------------------------------------

filtered_df = df.copy()


# Hotel Type Filter
if selected_hotel != "All":
    filtered_df = filtered_df[
        filtered_df["hotel"] == selected_hotel
    ]


# Arrival Year Filter
if selected_years:
    filtered_df = filtered_df[
        filtered_df["arrival_date_year"].isin(selected_years)
    ]


# Booking Status Filter
if selected_status == "Completed":
    filtered_df = filtered_df[
        filtered_df["is_canceled"] == 0
    ]

elif selected_status == "Cancelled":
    filtered_df = filtered_df[
        filtered_df["is_canceled"] == 1
    ]


# Prevent errors when no data matches the filters
if filtered_df.empty:
    st.warning(
        "⚠️ No bookings are available for the selected filters. "
        "Please modify your filter selection."
    )
    st.stop()

# Use filtered data throughout the dashboard

df = filtered_df.copy()

# =========================================================
# 1. EXECUTIVE DASHBOARD
# =========================================================

if page == "🏠 Executive Dashboard":

    # -----------------------------------------------------
    # PAGE HEADER
    # -----------------------------------------------------

    st.markdown(
        '<div class="main-title">🏨 Hotel Business Analytics</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">Executive Performance Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="description">'
        'A management-level overview of hotel demand, booking behaviour '
        'and cancellation risk to support data-driven business decisions.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)


    # -----------------------------------------------------
    # KPI CALCULATIONS
    # -----------------------------------------------------

    total_bookings = len(df)

    cancellation_rate = df["is_canceled"].mean() * 100

    city_bookings = (df["hotel"] == "City Hotel").sum()

    resort_bookings = (df["hotel"] == "Resort Hotel").sum()

    avg_lead_time = df["lead_time"].mean()

    city_share = (
        (city_bookings / total_bookings) * 100
        if total_bookings > 0 else 0
    )

    resort_share = (
        (resort_bookings / total_bookings) * 100
        if total_bookings > 0 else 0
    )


    # -----------------------------------------------------
    # DYNAMIC EXECUTIVE INSIGHT
    # -----------------------------------------------------

    st.markdown(
        f"""
        <div class="executive-banner">
            <span class="banner-icon">📊</span>
            <span>
                <b>{total_bookings:,} bookings</b> are currently in view,
                with <b>City Hotel contributing {city_share:.1f}%</b> of
                total demand. The current cancellation rate is
                <b>{cancellation_rate:.1f}%</b>.
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)


    # -----------------------------------------------------
    # KPI SECTION
    # -----------------------------------------------------

    st.markdown(
        '<h2>📌 Business Performance Overview</h2>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4, col5 = st.columns(5)


    with col1:

        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">🏨</div>
                <div class="kpi-label">Total Bookings</div>
                <div class="kpi-value">{total_bookings:,}</div>
                <div class="kpi-subtitle">
                    Across both hotel types
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    with col2:

        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">🏙️</div>
                <div class="kpi-label">City Hotel</div>
                <div class="kpi-value">{city_bookings:,}</div>
                <div class="kpi-subtitle">
                    {city_share:.1f}% of total demand
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    with col3:

        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">🌴</div>
                <div class="kpi-label">Resort Hotel</div>
                <div class="kpi-value">{resort_bookings:,}</div>
                <div class="kpi-subtitle">
                    {resort_share:.1f}% of total demand
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    with col4:

        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">📉</div>
                <div class="kpi-label">Cancellation Rate</div>
                <div class="kpi-value">
                    {cancellation_rate:.1f}%
                </div>
                <div class="kpi-subtitle">
                    Overall booking uncertainty
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    with col5:

        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">⏳</div>
                <div class="kpi-label">Average Lead Time</div>
                <div class="kpi-value">
                    {avg_lead_time:.0f}
                </div>
                <div class="kpi-subtitle">
                    Days before arrival
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    st.markdown("<br>", unsafe_allow_html=True)


    # -----------------------------------------------------
    # MANAGEMENT SNAPSHOT
    # -----------------------------------------------------

    st.markdown(
        '<h2>💡 Management Snapshot</h2>',
        unsafe_allow_html=True
    )

    insight_col1, insight_col2, insight_col3 = st.columns(3)


    with insight_col1:

        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-icon">🏨</div>
                <div class="insight-title">
                    Strongest Demand Segment
                </div>
                <div class="insight-text">
                    City Hotel contributes {city_share:.1f}% of all
                    bookings, making it the primary demand driver.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    with insight_col2:

        if cancellation_rate >= 35:
            risk_text = "High cancellation exposure"
            risk_icon = "⚠️"
        elif cancellation_rate >= 20:
            risk_text = "Moderate cancellation exposure"
            risk_icon = "🟡"
        else:
            risk_text = "Low cancellation exposure"
            risk_icon = "🟢"


        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-icon">{risk_icon}</div>
                <div class="insight-title">
                    Cancellation Risk
                </div>
                <div class="insight-text">
                    The overall cancellation rate is
                    {cancellation_rate:.1f}%, indicating
                    {risk_text.lower()}.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    with insight_col3:

        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-icon">🎯</div>
                <div class="insight-title">
                    Management Focus
                </div>
                <div class="insight-text">
                    Reduce cancellation risk while using demand patterns
                    to improve pricing and operational planning.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    st.markdown("<br>", unsafe_allow_html=True)


    # -----------------------------------------------------
    # DEMAND & CANCELLATION OVERVIEW
    # -----------------------------------------------------

    st.markdown(
        '<h2>📊 Demand & Cancellation Overview</h2>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)


    # -----------------------------------------------------
    # CHART 1 — BOOKING DISTRIBUTION
    # -----------------------------------------------------

    with col1:

        st.markdown(
            '<h3>🏨 Booking Distribution by Hotel Type</h3>',
            unsafe_allow_html=True
        )

        hotel_counts = df["hotel"].value_counts()

        fig, ax = plt.subplots(figsize=(7, 4.5))

        bars = ax.bar(
            hotel_counts.index,
            hotel_counts.values,
            color=["#42A5C9", "#F7B267"],
            edgecolor="white",
            linewidth=1
        )

        ax.set_ylabel("Number of Bookings")
        ax.set_xlabel("Hotel Type")

        for bar in bars:

            height = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + (height * 0.01),
                f"{int(height):,}",
                ha="center",
                va="bottom",
                fontweight="bold",
                fontsize=11
            )

        ax.grid(
            axis="y",
            alpha=0.25,
            linestyle="--"
        )

        ax.set_axisbelow(True)

        plt.tight_layout()

        st.pyplot(
            fig,
            use_container_width=True
        )

        plt.close(fig)


    # -----------------------------------------------------
    # CHART 2 — CANCELLATION RATE
    # -----------------------------------------------------

    with col2:

        st.markdown(
            '<h3>📉 Cancellation Rate by Hotel Type</h3>',
            unsafe_allow_html=True
        )

        cancellation_by_hotel = (
            df.groupby("hotel")["is_canceled"]
            .mean() * 100
        )

        fig, ax = plt.subplots(figsize=(7, 4.5))

        bars = ax.bar(
            cancellation_by_hotel.index,
            cancellation_by_hotel.values,
            color=["#F06C7A", "#7CC6B8"],
            edgecolor="white",
            linewidth=1
        )

        ax.set_ylabel("Cancellation Rate (%)")
        ax.set_xlabel("Hotel Type")

        ax.set_ylim(
            0,
            cancellation_by_hotel.max() + 10
        )

        for bar in bars:

            height = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + 0.8,
                f"{height:.1f}%",
                ha="center",
                va="bottom",
                fontweight="bold",
                fontsize=11
            )

        ax.grid(
            axis="y",
            alpha=0.25,
            linestyle="--"
        )

        ax.set_axisbelow(True)

        plt.tight_layout()

        st.pyplot(
            fig,
            use_container_width=True
        )

        plt.close(fig)


    st.markdown("<br>", unsafe_allow_html=True)


    # -----------------------------------------------------
    # EXECUTIVE TAKEAWAY
    # -----------------------------------------------------

    city_cancel_rate = (
        df[df["hotel"] == "City Hotel"]["is_canceled"]
        .mean() * 100
    )

    resort_cancel_rate = (
        df[df["hotel"] == "Resort Hotel"]["is_canceled"]
        .mean() * 100
    )


    st.markdown(
        '<h2>🎯 Executive Takeaway</h2>',
        unsafe_allow_html=True
    )


    if city_cancel_rate > resort_cancel_rate:

        takeaway = (
            f"City Hotel dominates booking volume with "
            f"{city_share:.1f}% of total demand, but its cancellation "
            f"rate ({city_cancel_rate:.1f}%) is higher than Resort Hotel "
            f"({resort_cancel_rate:.1f}%). Management should prioritise "
            f"cancellation reduction strategies for City Hotel."
        )

    else:

        takeaway = (
            f"Resort Hotel shows a higher cancellation rate "
            f"({resort_cancel_rate:.1f}%) compared with City Hotel "
            f"({city_cancel_rate:.1f}%). Management should investigate "
            f"booking behaviour and strengthen cancellation controls."
        )


    st.markdown(
        f"""
        <div class="executive-takeaway">
            <span class="takeaway-icon">💡</span>
            <span>{takeaway}</span>
        </div>
        """,
        unsafe_allow_html=True
    )

# =========================================================
# 2. HOTEL TYPE & SEASONALITY
# =========================================================

elif page == "📊 Hotel Type & Seasonality":

    # -----------------------------------------------------
    # PAGE HEADER
    # -----------------------------------------------------

    st.markdown(
        '<div class="main-title">📊 Hotel Type & Seasonality</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">Hotel Demand & Seasonal Booking Patterns</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="description">'
        'Explore booking demand across City and Resort Hotels and identify '
        'monthly patterns that can support pricing and capacity planning.'
        '</div>',
        unsafe_allow_html=True
    )

    # -----------------------------------------------------
    # DATA CALCULATIONS
    # -----------------------------------------------------

    hotel_counts = df["hotel"].value_counts()

    city_bookings = hotel_counts.get("City Hotel", 0)
    resort_bookings = hotel_counts.get("Resort Hotel", 0)

    total_bookings = len(df)

    city_share = (city_bookings / total_bookings) * 100
    resort_share = (resort_bookings / total_bookings) * 100

    # Month order
    month_order = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]

    monthly_bookings = (
        df["arrival_date_month"]
        .value_counts()
        .reindex(month_order)
        .fillna(0)
    )

    peak_month = monthly_bookings.idxmax()
    peak_bookings = int(monthly_bookings.max())

    low_month = monthly_bookings.idxmin()
    low_bookings = int(monthly_bookings.min())

    dominant_hotel = hotel_counts.idxmax()

    # -----------------------------------------------------
    # DYNAMIC INSIGHT BANNER
    # -----------------------------------------------------

    st.markdown(
        f"""
        <div class="insight-banner">
            <span class="banner-icon">📊</span>
            <b>{total_bookings:,}</b> bookings are currently in view.
            <b>{dominant_hotel}</b> contributes
            <b>{hotel_counts[dominant_hotel] / total_bookings * 100:.1f}%</b>
            of total demand, while
            <b>{peak_month}</b> is the peak booking month.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # -----------------------------------------------------
    # KPI SECTION
    # -----------------------------------------------------

    st.markdown(
        '<h2>📌 Demand Performance Overview</h2>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">🏙️</div>
                <div class="kpi-label">City Hotel Bookings</div>
                <div class="kpi-value">{city_bookings:,}</div>
                <div class="kpi-subtitle">
                    {city_share:.1f}% of total demand
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">🌴</div>
                <div class="kpi-label">Resort Hotel Bookings</div>
                <div class="kpi-value">{resort_bookings:,}</div>
                <div class="kpi-subtitle">
                    {resort_share:.1f}% of total demand
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">🔥</div>
                <div class="kpi-label">Peak Demand Month</div>
                <div class="kpi-value">{peak_month}</div>
                <div class="kpi-subtitle">
                    {peak_bookings:,} bookings recorded
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:
        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">📉</div>
                <div class="kpi-label">Lowest Demand Month</div>
                <div class="kpi-value">{low_month}</div>
                <div class="kpi-subtitle">
                    {low_bookings:,} bookings recorded
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # -----------------------------------------------------
    # MANAGEMENT SNAPSHOT
    # -----------------------------------------------------

    st.markdown(
        '<h2>💡 Demand Management Snapshot</h2>',
        unsafe_allow_html=True
    )

    insight1, insight2, insight3 = st.columns(3)

    with insight1:
        st.markdown(
            f"""
            <div class="management-card">
                <div class="snapshot-icon">🏨</div>
                <div class="snapshot-title">Primary Demand Driver</div>
                <div class="snapshot-text">
                    {dominant_hotel} contributes
                    {hotel_counts[dominant_hotel] / total_bookings * 100:.1f}%
                    of total bookings, making it the strongest demand segment.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with insight2:
        st.markdown(
            f"""
            <div class="management-card">
                <div class="snapshot-icon">🔥</div>
                <div class="snapshot-title">Peak Demand Period</div>
                <div class="snapshot-text">
                    Booking demand reaches its highest level in {peak_month}
                    with approximately {peak_bookings:,} reservations.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with insight3:
        st.markdown(
            f"""
            <div class="management-card">
                <div class="snapshot-icon">📅</div>
                <div class="snapshot-title">Seasonality Signal</div>
                <div class="snapshot-text">
                    Demand changes significantly throughout the year,
                    highlighting opportunities for seasonal pricing
                    and capacity planning.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # =====================================================
    # SECTION 1 – HOTEL TYPE
    # =====================================================

    st.markdown(
        '<h2>🏨 Booking Demand by Hotel Type</h2>',
        unsafe_allow_html=True
    )

    st.caption(
        "Compare booking volume and demand share between City Hotel and Resort Hotel."
    )

    col1, col2 = st.columns(2)

    # -----------------------------------------------------
    # CHART 1 — BOOKING VOLUME
    # -----------------------------------------------------

    with col1:

        st.markdown("### 📊 Booking Volume")

        fig, ax = plt.subplots(figsize=(6, 4))

        bars = ax.bar(
            hotel_counts.index,
            hotel_counts.values
        )

        ax.set_xlabel("Hotel Type")
        ax.set_ylabel("Number of Bookings")

        for bar in bars:

            height = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f"{int(height):,}",
                ha="center",
                va="bottom",
                fontweight="bold"
            )

        ax.grid(axis="y", alpha=0.25)

        plt.tight_layout()

        st.pyplot(fig, use_container_width=True)

        plt.close(fig)

    # -----------------------------------------------------
    # CHART 2 — BOOKING SHARE
    # -----------------------------------------------------

    with col2:

        st.markdown("### 📈 Booking Share")

        fig, ax = plt.subplots(figsize=(6, 4))

        hotel_labels = ["City Hotel", "Resort Hotel"]
        shares = [city_share, resort_share]

        bars = ax.bar(
            hotel_labels,
            shares
        )

        ax.set_xlabel("Hotel Type")
        ax.set_ylabel("Booking Share (%)")

        ax.set_ylim(0, 100)

        for bar, value in zip(bars, shares):

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                value,
                f"{value:.1f}%",
                ha="center",
                va="bottom",
                fontweight="bold"
            )

        ax.grid(axis="y", alpha=0.25)

        plt.tight_layout()

        st.pyplot(fig, use_container_width=True)

        plt.close(fig)

    # -----------------------------------------------------
    # HOTEL TYPE TAKEAWAY
    # -----------------------------------------------------

    st.subheader("💡 Hotel Type Insight")

    st.info(
        f"{dominant_hotel} is the primary demand driver, accounting for "
        f"{hotel_counts[dominant_hotel] / total_bookings * 100:.1f}% of "
        f"all bookings. This suggests that staffing, inventory allocation "
        f"and promotional strategies should give greater attention to this "
        f"segment while maintaining targeted strategies for the other hotel type."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # =====================================================
    # SECTION 2 – MONTHLY SEASONALITY
    # =====================================================

    st.markdown(
        '<h2>📅 Monthly Booking Seasonality</h2>',
        unsafe_allow_html=True
    )

    st.caption(
        "Identify monthly demand patterns to support pricing, staffing and capacity planning."
    )

    # -----------------------------------------------------
    # OVERALL MONTHLY BOOKING TREND
    # -----------------------------------------------------

    st.markdown("### 📈 Overall Monthly Booking Trend")

    left_space, chart_col, right_space = st.columns([1, 5, 1])

    with chart_col:

        fig, ax = plt.subplots(figsize=(11, 5))

        ax.plot(
            monthly_bookings.index,
            monthly_bookings.values,
            marker="o",
            linewidth=2
        )

        ax.set_xlabel("Month")
        ax.set_ylabel("Number of Bookings")

        ax.grid(axis="y", alpha=0.25)

        plt.xticks(rotation=45)

        plt.tight_layout()

        st.pyplot(fig, use_container_width=True)

        plt.close(fig)

    # -----------------------------------------------------
    # MONTHLY DEMAND BY HOTEL TYPE
    # -----------------------------------------------------

    st.markdown("### 🏨 Monthly Demand by Hotel Type")

    monthly_hotel = pd.crosstab(
        df["arrival_date_month"],
        df["hotel"]
    )

    monthly_hotel = (
        monthly_hotel
        .reindex(month_order)
        .fillna(0)
    )

    left_space, chart_col, right_space = st.columns([1, 5, 1])

    with chart_col:

        fig, ax = plt.subplots(figsize=(11, 6))

        monthly_hotel.plot(
            kind="bar",
            ax=ax
        )

        ax.set_xlabel("Month")
        ax.set_ylabel("Number of Bookings")

        ax.grid(axis="y", alpha=0.25)

        plt.xticks(rotation=45)

        plt.tight_layout()

        st.pyplot(fig, use_container_width=True)

        plt.close(fig)

    # -----------------------------------------------------
    # SEASONALITY TAKEAWAY
    # -----------------------------------------------------

    st.subheader("💡 Seasonality Takeaway")

    st.success(
        f"{peak_month} is the strongest demand month with approximately "
        f"{peak_bookings:,} bookings, while {low_month} records the "
        f"lowest volume at approximately {low_bookings:,} bookings. "
        f"Management can use these patterns to apply dynamic pricing, "
        f"increase staffing during high-demand periods and run promotional "
        f"campaigns during lower-demand months."
    )

# =========================================================
# 3. STAY DURATION & CANCELLATION
# =========================================================

elif page == "📉 Stay Duration & Cancellation":

    # =====================================================
    # PAGE HEADER
    # =====================================================

    st.markdown(
        '<div class="main-title">📉 Stay Duration & Cancellation</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">Stay Behaviour & Cancellation Risk Analysis</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="description">'
        'Analyse how the length of stay influences booking cancellation behaviour '
        'and identify stay patterns that may require management attention.'
        '</div>',
        unsafe_allow_html=True
    )

    # =====================================================
    # CREATE TOTAL STAY DURATION
    # =====================================================

    df["total_stay"] = (
        df["stays_in_weekend_nights"]
        + df["stays_in_weekdays_nights"]
    )

    # =====================================================
    # CREATE STAY CATEGORY
    # =====================================================

    stay_order = [
        "1 Night",
        "2–3 Nights",
        "4–5 Nights",
        "6–7 Nights",
        "8+ Nights"
    ]

    df["stay_category"] = pd.cut(
        df["total_stay"],
        bins=[-1, 1, 3, 5, 7, 100],
        labels=stay_order
    )

    # =====================================================
    # KPI CALCULATIONS
    # =====================================================

    avg_stay = df["total_stay"].mean()

    avg_stay_cancelled = (
        df.loc[df["is_canceled"] == 1, "total_stay"]
        .mean()
    )

    avg_stay_not_cancelled = (
        df.loc[df["is_canceled"] == 0, "total_stay"]
        .mean()
    )

    overall_cancel_rate = (
        df["is_canceled"].mean() * 100
    )

    # =====================================================
    # STAY CATEGORY ANALYSIS
    # =====================================================

    stay_category_counts = (
        df["stay_category"]
        .value_counts()
        .reindex(stay_order)
        .fillna(0)
    )

    cancellation_by_stay = (
        df.groupby(
            "stay_category",
            observed=False
        )["is_canceled"]
        .mean()
        .mul(100)
        .reindex(stay_order)
        .fillna(0)
    )

    most_common_stay = stay_category_counts.idxmax()
    most_common_stay_bookings = int(
        stay_category_counts.max()
    )

    highest_risk_category = (
        cancellation_by_stay.idxmax()
    )

    highest_risk_rate = (
        cancellation_by_stay.max()
    )

    # =====================================================
    # DYNAMIC INSIGHT BANNER
    # =====================================================

    st.markdown(
        f"""
        <div class="insight-banner">
            <span class="banner-icon">📉</span>
            The most common booking duration is
            <b>{most_common_stay}</b>, while
            <b>{highest_risk_category}</b> stays show the highest
            cancellation risk at
            <b>{highest_risk_rate:.1f}%</b>.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # =====================================================
    # KPI SECTION
    # =====================================================

    st.markdown(
        '<h2>📌 Stay Performance Overview</h2>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">🌙</div>
                <div class="kpi-label">Average Stay</div>
                <div class="kpi-value">{avg_stay:.1f}</div>
                <div class="kpi-subtitle">
                    Average nights per booking
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">❌</div>
                <div class="kpi-label">Cancelled Booking Stay</div>
                <div class="kpi-value">{avg_stay_cancelled:.1f}</div>
                <div class="kpi-subtitle">
                    Average nights for cancelled bookings
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">✅</div>
                <div class="kpi-label">Confirmed Booking Stay</div>
                <div class="kpi-value">{avg_stay_not_cancelled:.1f}</div>
                <div class="kpi-subtitle">
                    Average nights for completed bookings
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:
        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">📉</div>
                <div class="kpi-label">Cancellation Rate</div>
                <div class="kpi-value">{overall_cancel_rate:.1f}%</div>
                <div class="kpi-subtitle">
                    Overall booking cancellation risk
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # =====================================================
    # MANAGEMENT SNAPSHOT
    # =====================================================

    st.markdown(
        '<h2>💡 Stay Behaviour Snapshot</h2>',
        unsafe_allow_html=True
    )

    insight1, insight2, insight3 = st.columns(3)

    with insight1:

        st.markdown(
            f"""
            <div class="management-card">
                <div class="snapshot-icon">🛏️</div>
                <div class="snapshot-title">Most Common Stay</div>
                <div class="snapshot-text">
                    {most_common_stay} is the most common stay duration,
                    representing approximately
                    {most_common_stay_bookings:,} bookings.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with insight2:

        st.markdown(
            f"""
            <div class="management-card">
                <div class="snapshot-icon">⚠️</div>
                <div class="snapshot-title">Highest Risk Segment</div>
                <div class="snapshot-text">
                    {highest_risk_category} stays have the highest
                    cancellation rate at approximately
                    {highest_risk_rate:.1f}%.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with insight3:

        st.markdown(
            f"""
            <div class="management-card">
                <div class="snapshot-icon">🎯</div>
                <div class="snapshot-title">Management Opportunity</div>
                <div class="snapshot-text">
                    Stay-duration segments can be used to improve
                    deposit rules, pricing strategies and
                    cancellation controls.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # =====================================================
    # STAY DURATION & CANCELLATION ANALYSIS
    # =====================================================

    st.markdown(
        '<h2>📊 Stay Duration & Cancellation Patterns</h2>',
        unsafe_allow_html=True
    )

    st.caption(
        "Compare booking distribution and cancellation risk across different stay durations."
    )

    # -----------------------------------------------------
    # TWO CHARTS SIDE BY SIDE
    # -----------------------------------------------------

    chart1, chart2 = st.columns(2)

    # =====================================================
    # CHART 1 — BOOKING DISTRIBUTION
    # =====================================================

    with chart1:

        st.markdown("### 🛏️ Booking Distribution by Stay Duration")

        fig, ax = plt.subplots(figsize=(6, 4))

        bars = ax.bar(
            stay_category_counts.index,
            stay_category_counts.values
        )

        ax.set_xlabel("Stay Duration")
        ax.set_ylabel("Number of Bookings")

        ax.tick_params(
            axis="x",
            rotation=25
        )

        for bar, value in zip(
            bars,
            stay_category_counts.values
        ):

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                value,
                f"{int(value):,}",
                ha="center",
                va="bottom",
                fontsize=9,
                fontweight="bold"
            )

        ax.grid(
            axis="y",
            alpha=0.25
        )

        plt.tight_layout()

        st.pyplot(
            fig,
            use_container_width=True
        )

        plt.close(fig)

    # =====================================================
    # CHART 2 — CANCELLATION RATE
    # =====================================================

    with chart2:

        st.markdown("### 📉 Cancellation Risk by Stay Duration")

        fig, ax = plt.subplots(figsize=(6, 4))

        bars = ax.bar(
            cancellation_by_stay.index,
            cancellation_by_stay.values
        )

        ax.set_xlabel("Stay Duration")
        ax.set_ylabel("Cancellation Rate (%)")

        ax.tick_params(
            axis="x",
            rotation=25
        )

        ax.set_ylim(
            0,
            max(cancellation_by_stay.values) + 10
        )

        for bar, value in zip(
            bars,
            cancellation_by_stay.values
        ):

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                value,
                f"{value:.1f}%",
                ha="center",
                va="bottom",
                fontsize=9,
                fontweight="bold"
            )

        ax.grid(
            axis="y",
            alpha=0.25
        )

        plt.tight_layout()

        st.pyplot(
            fig,
            use_container_width=True
        )

        plt.close(fig)

    st.markdown("<br>", unsafe_allow_html=True)

    # =====================================================
    # SECTION — BOOKING STATUS COMPARISON
    # =====================================================

    st.markdown(
        '<h2>🔍 Average Stay by Booking Status</h2>',
        unsafe_allow_html=True
    )

    st.caption(
        "Compare the average stay duration between cancelled and non-cancelled bookings."
    )

    status_stay = (
        df.groupby("is_canceled")["total_stay"]
        .mean()
    )

    status_stay.index = [
        "Not Cancelled",
        "Cancelled"
    ]

    left_space, chart_col, right_space = st.columns(
        [1, 3, 1]
    )

    with chart_col:

        fig, ax = plt.subplots(
            figsize=(7, 4)
        )

        bars = ax.bar(
            status_stay.index,
            status_stay.values
        )

        ax.set_xlabel("Booking Status")
        ax.set_ylabel("Average Stay (Nights)")

        for bar, value in zip(
            bars,
            status_stay.values
        ):

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                value,
                f"{value:.1f} nights",
                ha="center",
                va="bottom",
                fontweight="bold"
            )

        ax.grid(
            axis="y",
            alpha=0.25
        )

        plt.tight_layout()

        st.pyplot(
            fig,
            use_container_width=True
        )

        plt.close(fig)

    # =====================================================
    # FINAL MANAGEMENT TAKEAWAY
    # =====================================================

    st.markdown(
        '<h2>💡 Management Takeaway</h2>',
        unsafe_allow_html=True
    )

    st.success(
        f"{most_common_stay} is the dominant stay pattern with "
        f"approximately {most_common_stay_bookings:,} bookings. "
        f"However, {highest_risk_category} stays show the highest "
        f"cancellation risk at {highest_risk_rate:.1f}%. "
        f"Management should apply targeted deposit requirements, "
        f"flexible pricing and stronger cancellation controls to "
        f"high-risk stay-duration segments."
    )

# =========================================================
# 4. LEAD TIME & CANCELLATION
# =========================================================

elif page == "📅 Lead Time & Cancellation":

    # =====================================================
    # PAGE HEADER
    # =====================================================

    st.markdown(
        '<div class="main-title">📅 Lead Time & Cancellation</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">Booking Lead Time & Cancellation Risk</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="description">'
        'Analyse how the number of days between booking and arrival '
        'influences cancellation behaviour and booking uncertainty.'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()


    # =====================================================
    # LEAD TIME CATEGORIES
    # =====================================================

    lead_time_bins = [-1, 30, 90, 180, 365, float("inf")]

    lead_time_labels = [
        "0–30 Days",
        "31–90 Days",
        "91–180 Days",
        "181–365 Days",
        "365+ Days"
    ]

    df["lead_time_category"] = pd.cut(
        df["lead_time"],
        bins=lead_time_bins,
        labels=lead_time_labels
    )


    # =====================================================
    # KPI CALCULATIONS
    # =====================================================

    avg_lead_time = df["lead_time"].mean()

    cancelled_avg_lead = df.loc[
        df["is_canceled"] == 1,
        "lead_time"
    ].mean()

    not_cancelled_avg_lead = df.loc[
        df["is_canceled"] == 0,
        "lead_time"
    ].mean()

    overall_cancel_rate = df["is_canceled"].mean() * 100


    # =====================================================
    # KPI CARDS
    # =====================================================

    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">⏳</div>
                <div class="kpi-label">Average Lead Time</div>
                <div class="kpi-value">{avg_lead_time:.0f}</div>
                <div class="kpi-subtitle">
                    Days before arrival
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    with col2:

        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">❌</div>
                <div class="kpi-label">Cancelled Bookings</div>
                <div class="kpi-value">{cancelled_avg_lead:.0f}</div>
                <div class="kpi-subtitle">
                    Average days before arrival
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    with col3:

        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">✅</div>
                <div class="kpi-label">Completed Bookings</div>
                <div class="kpi-value">{not_cancelled_avg_lead:.0f}</div>
                <div class="kpi-subtitle">
                    Average days before arrival
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    with col4:

        st.markdown(
            f"""
            <div class="glass-kpi">
                <div class="kpi-icon">📉</div>
                <div class="kpi-label">Cancellation Rate</div>
                <div class="kpi-value">{overall_cancel_rate:.1f}%</div>
                <div class="kpi-subtitle">
                    Overall booking uncertainty
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    st.markdown("<br>", unsafe_allow_html=True)


    # =====================================================
    # LEAD TIME ANALYSIS
    # =====================================================

    st.markdown(
        '<h2>⏳ Lead Time Behaviour</h2>',
        unsafe_allow_html=True
    )

    st.caption(
        "Compare booking volume and cancellation risk across different advance booking periods."
    )


    # =====================================================
    # CALCULATIONS
    # =====================================================

    lead_time_counts = (
        df["lead_time_category"]
        .value_counts()
        .reindex(lead_time_labels)
        .fillna(0)
    )


    cancellation_by_lead = (
        df.groupby(
            "lead_time_category",
            observed=False
        )["is_canceled"]
        .mean()
        .mul(100)
        .reindex(lead_time_labels)
        .fillna(0)
    )


    # =====================================================
    # CHART 1 & 2 SIDE BY SIDE
    # =====================================================

    col1, col2 = st.columns(2)


    # -----------------------------------------------------
    # CHART 1 – LEAD TIME DISTRIBUTION
    # -----------------------------------------------------

    with col1:

        st.markdown("### 📊 Booking Distribution")

        fig, ax = plt.subplots(figsize=(6, 4))

        bars = ax.bar(
            lead_time_counts.index,
            lead_time_counts.values
        )

        ax.set_xlabel("Lead Time Category")
        ax.set_ylabel("Number of Bookings")

        ax.tick_params(
            axis="x",
            rotation=35
        )

        ax.grid(
            axis="y",
            alpha=0.25
        )

        for bar in bars:

            height = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f"{int(height):,}",
                ha="center",
                va="bottom",
                fontsize=9,
                fontweight="bold"
            )

        plt.tight_layout()

        st.pyplot(
            fig,
            use_container_width=True
        )

        plt.close(fig)


    # -----------------------------------------------------
    # CHART 2 – CANCELLATION RATE
    # -----------------------------------------------------

    with col2:

        st.markdown("### 📉 Cancellation Risk")

        fig, ax = plt.subplots(figsize=(6, 4))

        bars = ax.bar(
            cancellation_by_lead.index,
            cancellation_by_lead.values
        )

        ax.set_xlabel("Lead Time Category")
        ax.set_ylabel("Cancellation Rate (%)")

        ax.tick_params(
            axis="x",
            rotation=35
        )

        ax.grid(
            axis="y",
            alpha=0.25
        )

        ax.set_ylim(
            0,
            cancellation_by_lead.max() + 10
        )

        for bar in bars:

            height = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f"{height:.1f}%",
                ha="center",
                va="bottom",
                fontsize=9,
                fontweight="bold"
            )

        plt.tight_layout()

        st.pyplot(
            fig,
            use_container_width=True
        )

        plt.close(fig)


    st.divider()


    # =====================================================
    # CANCELLATION BY LEAD TIME AND HOTEL TYPE
    # =====================================================

    st.markdown(
        '<h2>🏨 Lead Time Risk by Hotel Type</h2>',
        unsafe_allow_html=True
    )

    st.caption(
        "Compare how advance booking behaviour affects cancellation risk for City and Resort Hotels."
    )


    cancellation_lead_hotel = (
        df.groupby(
            ["lead_time_category", "hotel"],
            observed=False
        )["is_canceled"]
        .mean()
        .mul(100)
        .unstack()
        .reindex(lead_time_labels)
        .fillna(0)
    )


    chart_left, chart_center, chart_right = st.columns(
        [0.08, 0.84, 0.08]
    )


    with chart_center:

        fig, ax = plt.subplots(figsize=(9, 4.5))

        cancellation_lead_hotel.plot(
            kind="bar",
            ax=ax
        )

        ax.set_xlabel("Lead Time Category")
        ax.set_ylabel("Cancellation Rate (%)")

        ax.set_title(
            "Cancellation Risk by Lead Time and Hotel Type"
        )

        ax.tick_params(
            axis="x",
            rotation=30
        )

        ax.grid(
            axis="y",
            alpha=0.25
        )

        ax.legend(
            title="Hotel Type"
        )

        plt.tight_layout()

        st.pyplot(
            fig,
            use_container_width=True
        )

        plt.close(fig)


    # =====================================================
    # MANAGEMENT TAKEAWAY
    # =====================================================

    highest_risk_lead = cancellation_by_lead.idxmax()
    highest_risk_rate = cancellation_by_lead.max()

    most_common_lead = lead_time_counts.idxmax()
    most_common_lead_bookings = int(lead_time_counts.max())

    st.markdown(
        '<h2>💡 Management Takeaway</h2>',
        unsafe_allow_html=True
    )

    st.success(
        f"📅 Booking Pattern: {most_common_lead} is the most common "
        f"advance-booking period with approximately "
        f"{most_common_lead_bookings:,} bookings.\n\n"
    
        f"📉 Cancellation Risk: The highest cancellation rate is observed "
        f"for bookings made {highest_risk_lead} before arrival, at "
        f"approximately {highest_risk_rate:.1f}%.\n\n"
    
        f"🎯 Business Focus: Management should monitor high-risk advance "
        f"booking periods and use stronger confirmations, reminders, "
        f"deposit policies and revenue-management strategies to reduce "
        f"cancellation uncertainty."
    )

elif page == "💡 Summary & Recommendations":

    # =====================================================
    # PAGE HEADER
    # =====================================================

    st.markdown("""
    <div class="main-title">💡 Summary & Recommendations</div>
    <div class="description">
        A consolidated overview of the key booking patterns, cancellation risks
        and strategic actions identified from the hotel business analysis.
    </div>
    """, unsafe_allow_html=True)


    # =====================================================
    # KEY BUSINESS FINDINGS
    # =====================================================

    st.markdown("## 📊 Key Business Findings")

    st.markdown("""
    <div class="insight-box">
        <h4>🏨 Hotel Demand</h4>
        <p>
            <b>City Hotel</b> records the higher overall booking demand,
            contributing the largest share of total bookings compared with Resort Hotel.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="insight-box">
        <h4>📅 Seasonal Demand</h4>
        <p>
            Booking patterns show noticeable <b>seasonal variation across months</b>,
            indicating that hotel demand changes throughout the year and peak periods
            require stronger operational planning.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="insight-box">
        <h4>🏨 Stay Duration Risk</h4>
        <p>
            <b>Longer stays</b> show a relatively higher cancellation risk,
            creating greater uncertainty in expected occupancy and revenue.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="insight-box">
        <h4>⏳ Lead Time Risk</h4>
        <p>
            Bookings made further in advance show <b>higher cancellation rates</b>,
            particularly for longer lead-time periods. This highlights the importance
            of managing high-risk advance reservations.
        </p>
    </div>
    """, unsafe_allow_html=True)


    # =====================================================
    # BUSINESS RECOMMENDATIONS
    # =====================================================

    st.markdown("## 🎯 Business Recommendations")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="takeaway-box">
            <h4>🛡️ Strengthen Cancellation Controls</h4>
            <p>
                Apply stronger cancellation policies, confirmation procedures and
                monitoring for <b>long-stay bookings</b> and other high-risk reservations.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="takeaway-box">
            <h4>💳 Improve Advance Booking Policies</h4>
            <p>
                Consider <b>deposits or stricter cancellation conditions</b>
                for bookings made far in advance to reduce revenue uncertainty.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="takeaway-box">
            <h4>📈 Prepare for Peak Demand</h4>
            <p>
                Increase staffing, operational capacity and inventory planning
                during <b>high-demand seasonal periods</b>.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="takeaway-box">
            <h4>🔔 Reduce Avoidable Cancellations</h4>
            <p>
                Use booking reminders, proactive guest communication and
                controlled rescheduling options to help reduce unnecessary cancellations.
            </p>
        </div>
        """, unsafe_allow_html=True)


    # =====================================================
    # FINAL STRATEGIC ACTION
    # =====================================================

    st.markdown("## 🚀 Highest-Impact Strategic Action")

    st.markdown("""
    <div class="hotel-insight-box">
        <h3>🎯 Focus on High-Risk Advance Bookings</h3>
        <p>
            The most important business priority is to <b>reduce cancellation risk
            for long lead-time bookings</b>. Hotels should combine stronger booking
            policies, deposits, reminder systems and targeted cancellation monitoring
            to improve occupancy predictability and protect revenue.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.success(
        "Highest-impact action: Reduce cancellation risk for long lead-time "
        "bookings while using seasonal demand patterns to improve pricing, "
        "staffing and operational planning."
    )