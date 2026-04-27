# ============================================
# VALENTINE'S DAY SPIKE ANALYSIS
# INTERACTIVE DASHBOARD
# ============================================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ── PAGE CONFIGURATION ──────────────────────
# This sets up the browser tab title and layout
st.set_page_config(
    page_title="Valentine's Day Spike Analysis",
    page_icon="❤️",
    layout="wide"
)

# ── COLORS ──────────────────────────────────
PINK   = "#C62828"
LIGHT  = "#EF9A9A"
BLUE   = "#0288D1"
GOLD   = "#F5A623"
DARK   = "#424242"

# ── LOAD DATA FUNCTION ───────────────────────
# This recreates all 3 datasets when the dashboard loads
# Same data we built in Jupyter

@st.cache_data
def load_all_data():

    dates = pd.date_range(start="2024-01-01", end="2024-12-31", freq="D")

    # -- AMARA'S DATA --
    packaging_addon = 7500
    year1_sales = []
    year2_sales = []

    for date in dates:
        daily_orders = np.random.randint(1, 4)
        revenue = daily_orders * np.random.randint(45000, 200000)

        if date.month == 2 and date.day >= 12 and date.day <= 14:
            revenue = revenue * 1.8

        year1_sales.append({
            "date": date, "orders": daily_orders,
            "revenue": round(revenue, 0),
            "year": "Year 1 (Unprepared)"
        })

        daily_orders = np.random.randint(1, 4)
        revenue = daily_orders * np.random.randint(45000, 200000)

        if date.month == 2 and date.day >= 1 and date.day <= 14:
            days_to_val = 14 - date.day
            spike = 1 + (2.5 * (1 - days_to_val/14))
            revenue = revenue * spike
            packaging_orders = daily_orders * 0.6
            revenue += packaging_orders * packaging_addon

        year2_sales.append({
            "date": date, "orders": daily_orders,
            "revenue": round(revenue, 0),
            "year": "Year 2 (Planned)"
        })

    amara_df = pd.DataFrame(year1_sales + year2_sales)

    # -- COZYSTAY DATA --
    properties = {
        "The Nest":        {"grade": "Budget",   "nightly_rate": 75000,  "neighbourhood": "Lugbe"},
        "Urban Cozy":      {"grade": "Standard",  "nightly_rate": 110000, "neighbourhood": "Wuse 2"},
        "The Retreat":     {"grade": "Comfort",   "nightly_rate": 160000, "neighbourhood": "Maitama"},
        "Skyline Suite":   {"grade": "Premium",   "nightly_rate": 220000, "neighbourhood": "Asokoro"},
        "The Penthouse Pad":{"grade": "Luxury",   "nightly_rate": 320000, "neighbourhood": "Guzape"},
    }

    cozystay_data = []
    for property_name, details in properties.items():
        for date in dates:
            base_occupancy = {"Budget":0.75,"Standard":0.70,"Comfort":0.65,"Premium":0.60,"Luxury":0.50}[details["grade"]]
            is_booked = 1 if np.random.random() < base_occupancy else 0
            revenue = is_booked * details["nightly_rate"]

            if date.weekday() >= 5:
                is_booked = 1 if np.random.random() < (base_occupancy + 0.15) else 0
                revenue = is_booked * details["nightly_rate"]

            spike_start = {"Budget":12,"Standard":10,"Comfort":7,"Premium":5,"Luxury":3}[details["grade"]]
            price_multiplier = {"Budget":1.3,"Standard":1.5,"Comfort":1.8,"Premium":2.0,"Luxury":2.5}[details["grade"]]
            days_to_val = (pd.Timestamp("2024-02-14") - date).days

            if 0 <= days_to_val <= spike_start:
                is_booked = 1
                revenue = details["nightly_rate"] * price_multiplier

            cozystay_data.append({
                "date": date, "property": property_name,
                "grade": details["grade"],
                "neighbourhood": details["neighbourhood"],
                "base_rate": details["nightly_rate"],
                "revenue": round(revenue, 0),
                "is_booked": is_booked
            })

    cozystay_df = pd.DataFrame(cozystay_data)

    # -- MAISON ROUGE DATA --
    sittings = ["Brunch", "Lunch", "Dinner"]
    maison_data = []

    for date in dates:
        for sitting in sittings:
            base_covers = {"Brunch": np.random.randint(5,10),
                           "Lunch":  np.random.randint(7,12),
                           "Dinner": np.random.randint(10,15)}[sitting]
            avg_spend = np.random.randint(50000, 100000)
            revenue = base_covers * avg_spend

            if date.month == 2 and date.day == 14:
                covers = 15
                revenue = covers * 150000
                deposit_collected = covers * 50000
            elif date.month == 2 and date.day >= 10 and date.day <= 13:
                covers = np.random.randint(12, 15)
                revenue = covers * np.random.randint(75000, 100000)
                deposit_collected = covers * 50000
            else:
                covers = base_covers
                deposit_collected = 0

            maison_data.append({
                "date": date, "sitting": sitting,
                "covers": covers, "avg_spend": avg_spend,
                "revenue": round(revenue, 0),
                "deposit_collected": deposit_collected,
                "is_valentines_day": 1 if (date.month == 2 and date.day == 14) else 0
            })

    maison_df = pd.DataFrame(maison_data)

    return amara_df, cozystay_df, maison_df, properties

# Load all data
amara_df, cozystay_df, maison_df, properties = load_all_data()

print("✅ Data loaded!")
# ============================================
# SIDEBAR NAVIGATION
# ============================================

st.sidebar.image("https://img.icons8.com/color/96/hearts.png", width=80)
st.sidebar.title("❤️ Valentine's Analysis")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigate to:",
    ["🏠 Overview", 
     "💎 Amara's Gems", 
     "🏡 CozyStay", 
     "🍽️ Maison Rouge"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("**Project Details**")
st.sidebar.markdown("📍 Abuja, Nigeria")
st.sidebar.markdown("📅 2024 Analysis")
st.sidebar.markdown("🏢 3 Case Studies")

# ============================================
# PAGE 1 — OVERVIEW
# ============================================

if page == "🏠 Overview":

    # Header
    st.markdown(
        """
        <div style='background-color:#C62828; padding:30px; 
        border-radius:10px; text-align:center;'>
            <h1 style='color:white; font-size:36px;'>
                ❤️ Valentine's Day Spike Analysis
            </h1>
            <p style='color:#FFCDD2; font-size:16px;'>
                A Data-Driven Case Study | Abuja, Nigeria | 2024
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("###")

    # Intro text
    st.markdown(
        """
        Valentine's Day is one of the most significant commercial events 
        of the year, cutting across businesses of all sizes — from small 
        independent online stores to medium scale hospitality operators 
        and large high-end dining establishments.
        
        This dashboard explores how **three Abuja businesses** identified, 
        understood and capitalised on the Valentine's Day revenue spike 
        across three of the biggest beneficiary industries.
        """
    )

    st.markdown("---")

    # 3 business cards
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div style='background-color:#FFEBEE; padding:20px; 
            border-radius:10px; border-left:5px solid #C62828;'>
                <h3>💎 Amara's Gems</h3>
                <p><b>Scale:</b> Small Business</p>
                <p><b>Type:</b> Online Jewelry Store</p>
                <p><b>Location:</b> Abuja</p>
                <p><b>Strategy:</b> Early Ads + Packaging Add-on</p>
                <p><b>Result:</b> ₦4M+ extra February revenue</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div style='background-color:#E3F2FD; padding:20px; 
            border-radius:10px; border-left:5px solid #0288D1;'>
                <h3>🏡 CozyStay</h3>
                <p><b>Scale:</b> Medium Business</p>
                <p><b>Type:</b> 5 x 1 Bed Apartments</p>
                <p><b>Location:</b> Abuja</p>
                <p><b>Strategy:</b> Dynamic Pricing</p>
                <p><b>Result:</b> 30% - 150% rate increase</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div style='background-color:#FFF8E1; padding:20px; 
            border-radius:10px; border-left:5px solid #F5A623;'>
                <h3>🍽️ Maison Rouge</h3>
                <p><b>Scale:</b> Large Business</p>
                <p><b>Type:</b> Fine Dining Restaurant</p>
                <p><b>Location:</b> Abuja</p>
                <p><b>Strategy:</b> Scarcity + Set Menu</p>
                <p><b>Result:</b> ₦6.65M in one day</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("---")

    # Headline numbers
    st.subheader("📊 Headline Numbers")

    m1, m2, m3, m4 = st.columns(4)

    amara_extra = amara_df[
        (amara_df["year"] == "Year 2 (Planned)") &
        (amara_df["date"].dt.month == 2)
    ]["revenue"].sum() - amara_df[
        (amara_df["year"] == "Year 1 (Unprepared)") &
        (amara_df["date"].dt.month == 2)
    ]["revenue"].sum()

    val_day_total = maison_df[
        maison_df["is_valentines_day"] == 1
    ]["revenue"].sum()

    cozystay_feb = cozystay_df[
        cozystay_df["date"].dt.month == 2
    ]["revenue"].sum()

    with m1:
        st.metric("💎 Amara Extra Revenue", f"₦{amara_extra/1e6:.1f}M")
    with m2:
        st.metric("🏡 CozyStay Feb Revenue", f"₦{cozystay_feb/1e6:.1f}M")
    with m3:
        st.metric("🍽️ Maison Valentine's Day", f"₦{val_day_total/1e6:.2f}M")
    with m4:
        st.metric("📅 Industries Covered", "3")

    st.markdown("---")
    st.markdown(
        "👈 **Use the sidebar to explore each case study in detail!**"
    )
    # ============================================
# PAGE 2 — AMARA'S GEMS
# ============================================

elif page == "💎 Amara's Gems":

    st.markdown(
        """
        <div style='background-color:#C62828; padding:20px; 
        border-radius:10px;'>
            <h2 style='color:white;'>💎 Amara's Gems</h2>
            <p style='color:#FFCDD2;'>
                Small Business | Online Jewelry Store | Abuja
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("###")

    # Business profile
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📋 Business Profile")
        st.markdown("""
        | Detail | Info |
        |--------|------|
        | **Type** | Online Jewelry Store |
        | **Location** | Abuja, Nigeria |
        | **Channels** | Instagram, WhatsApp, Website |
        | **Price Range** | ₦45,000 — ₦200,000 |
        | **Avg Order Value** | ₦85,000 |
        | **Packaging Add-on** | ₦7,500 |
        | **Years in Business** | 1 Year |
        """)

    with col2:
        st.subheader("📖 The Story")
        st.markdown("""
        In **Year 1** Amara was unprepared — promoting too late, 
        running out of stock and missing the early buyer wave entirely.
        
        In **Year 2** she came back with a plan. She launched targeted 
        ads on Instagram and Facebook from February 1st, stocked up 
        early and introduced a ₦7,500 gift packaging add-on that 
        **60% of customers opted into.**
        
        The result? Over ₦4 million in additional February revenue.
        """)

    st.markdown("---")

    # Key metrics
    st.subheader("📊 Key Metrics — Year 1 vs Year 2")

    feb_y1 = amara_df[
        (amara_df["year"] == "Year 1 (Unprepared)") &
        (amara_df["date"].dt.month == 2)
    ]
    feb_y2 = amara_df[
        (amara_df["year"] == "Year 2 (Planned)") &
        (amara_df["date"].dt.month == 2)
    ]

    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.metric(
            "Year 1 Feb Revenue",
            f"₦{feb_y1['revenue'].sum()/1e6:.2f}M"
        )
    with m2:
        st.metric(
            "Year 2 Feb Revenue",
            f"₦{feb_y2['revenue'].sum()/1e6:.2f}M",
            delta=f"+₦{(feb_y2['revenue'].sum()-feb_y1['revenue'].sum())/1e6:.2f}M"
        )
    with m3:
        st.metric(
            "Year 1 Peak Day",
            f"₦{feb_y1['revenue'].max()/1e6:.2f}M"
        )
    with m4:
        st.metric(
            "Year 2 Peak Day",
            f"₦{feb_y2['revenue'].max()/1e6:.2f}M",
            delta=f"+₦{(feb_y2['revenue'].max()-feb_y1['revenue'].max())/1e6:.2f}M"
        )

    st.markdown("---")

    # Charts
    st.subheader("📈 Visual Analysis")

    col1, col2 = st.columns(2)

    with col1:
        # Line chart Year 1 vs Year 2
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.set_theme(style="whitegrid")

        ax.plot(feb_y1["date"].dt.day, feb_y1["revenue"],
                color="#EF9A9A", linewidth=2.5,
                marker="o", markersize=4,
                label="Year 1 — Unprepared")
        ax.plot(feb_y2["date"].dt.day, feb_y2["revenue"],
                color="#C62828", linewidth=2.5,
                marker="o", markersize=4,
                label="Year 2 — Planned")

        ax.axvline(x=14, color="red", linestyle="--",
                   linewidth=1.5, alpha=0.7)
        ax.text(14.2, feb_y2["revenue"].max() * 0.92,
                "❤️ Feb 14", color="red",
                fontsize=9, fontweight="bold")

        ax.set_title("February Revenue — Year 1 vs Year 2",
                     fontweight="bold")
        ax.set_xlabel("Day of February")
        ax.set_ylabel("Revenue (₦)")
        ax.legend(fontsize=9)
        ax.yaxis.set_major_formatter(
            plt.FuncFormatter(lambda x, _: f"₦{x/1e6:.1f}M")
        )
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    with col2:
        # Bar chart total revenue comparison
        fig, ax = plt.subplots(figsize=(8, 4))

        categories = ["Year 1\n(Unprepared)", "Year 2\n(Planned)"]
        values = [feb_y1["revenue"].sum(), feb_y2["revenue"].sum()]

        bars = ax.bar(categories, values,
                      color=["#EF9A9A", "#C62828"],
                      width=0.5, edgecolor="white")

        for bar, val in zip(bars, values):
            ax.text(bar.get_x() + bar.get_width()/2,
                    bar.get_height() + 100000,
                    f"₦{val/1e6:.2f}M",
                    ha="center", fontsize=11,
                    fontweight="bold")

        ax.set_title("Total February Revenue Comparison",
                     fontweight="bold")
        ax.set_ylabel("Revenue (₦)")
        ax.yaxis.set_major_formatter(
            plt.FuncFormatter(lambda x, _: f"₦{x/1e6:.1f}M")
        )
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    st.markdown("---")

    # Recommendations
    st.subheader("💡 Recommendations for Amara's Gems")

    rec_col1, rec_col2 = st.columns(2)

    with rec_col1:
        st.markdown("""
        ✅ Start Valentine's promotions on **February 1st**
        
        ✅ Always offer **gift packaging** as a paid add-on
        
        ✅ Send **WhatsApp broadcasts** to past customers by January 28th
        """)

    with rec_col2:
        st.markdown("""
        ✅ Prepare **stock 3 weeks** in advance
        
        ✅ Run **targeted Instagram and Facebook ads** from Feb 1st
        
        ✅ Post **daily Instagram content** building to Feb 14th
        """)
        # ============================================
# PAGE 3 — COZYSTAY
# ============================================

elif page == "🏡 CozyStay":

    st.markdown(
        """
        <div style='background-color:#0288D1; padding:20px; 
        border-radius:10px;'>
            <h2 style='color:white;'>🏡 CozyStay</h2>
            <p style='color:#E1F5FE;'>
                Medium Business | 5 x 1 Bedroom Apartments | Abuja
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("###")

    # Business profile
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📋 Property Portfolio")
        st.markdown("""
        | Property | Grade | Area | Normal Rate |
        |----------|-------|------|-------------|
        | The Nest | Budget | Lugbe | ₦75,000 |
        | Urban Cozy | Standard | Wuse 2 | ₦110,000 |
        | The Retreat | Comfort | Maitama | ₦160,000 |
        | Skyline Suite | Premium | Asokoro | ₦220,000 |
        | The Penthouse Pad | Luxury | Guzape | ₦320,000 |
        """)

    with col2:
        st.subheader("📖 The Story")
        st.markdown("""
        CozyStay manages **5 x 1 bedroom apartments** ranging from 
        the bustling streets of Lugbe to the serene high-end 
        environments of Guzape.
        
        For Valentine's Day, CozyStay uses **dynamic pricing** — 
        adjusting rates based on apartment grade and proximity 
        to February 14th.
        
        Luxury apartments book out **weeks in advance** while 
        budget options capture last minute romantic getaways.
        """)

    st.markdown("---")

    # Property selector
    st.subheader("🔍 Explore by Property")

    selected_property = st.selectbox(
        "Select a property to explore:",
        list(properties.keys())
    )

    prop_data = cozystay_df[
        cozystay_df["property"] == selected_property
    ]
    prop_feb = prop_data[prop_data["date"].dt.month == 2]
    prop_details = properties[selected_property]

    val_rate = prop_details["nightly_rate"] * {
        "Budget": 1.3, "Standard": 1.5,
        "Comfort": 1.8, "Premium": 2.0,
        "Luxury": 2.5
    }[prop_details["grade"]]

    # Property metrics
    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.metric("Normal Rate",
                  f"₦{prop_details['nightly_rate']:,}")
    with m2:
        st.metric("Valentine's Rate",
                  f"₦{val_rate:,.0f}",
                  delta=f"+{((val_rate-prop_details['nightly_rate'])/prop_details['nightly_rate'])*100:.0f}%")
    with m3:
        st.metric("Feb Revenue",
                  f"₦{prop_feb['revenue'].sum()/1e6:.2f}M")
    with m4:
        st.metric("Annual Occupancy",
                  f"{(prop_data['is_booked'].sum()/366)*100:.1f}%")

    st.markdown("---")

    # Charts
    st.subheader("📈 Visual Analysis")

    col1, col2 = st.columns(2)

    with col1:
        # February daily revenue for selected property
        fig, ax = plt.subplots(figsize=(8, 4))

        ax.fill_between(prop_feb["date"].dt.day,
                        prop_feb["revenue"],
                        alpha=0.3, color=BLUE)
        ax.plot(prop_feb["date"].dt.day,
                prop_feb["revenue"],
                color=BLUE, linewidth=2.5,
                marker="o", markersize=4)

        ax.axvline(x=14, color="red", linestyle="--",
                   linewidth=1.5, alpha=0.7)
        ax.text(14.2, prop_feb["revenue"].max() * 0.92,
                "❤️ Feb 14", color="red",
                fontsize=9, fontweight="bold")

        ax.set_title(f"{selected_property} — February Revenue",
                     fontweight="bold")
        ax.set_xlabel("Day of February")
        ax.set_ylabel("Revenue (₦)")
        ax.yaxis.set_major_formatter(
            plt.FuncFormatter(lambda x, _: f"₦{x/1e3:.0f}K")
        )
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    with col2:
        # All properties February revenue comparison
        fig, ax = plt.subplots(figsize=(8, 4))

        property_colors = {
            "The Nest": "#81D4FA",
            "Urban Cozy": "#4FC3F7",
            "The Retreat": "#0288D1",
            "Skyline Suite": "#01579B",
            "The Penthouse Pad": "#1A237E"
        }

        feb_by_prop = cozystay_df[
            cozystay_df["date"].dt.month == 2
        ].groupby("property")["revenue"].sum().reset_index()

        feb_by_prop = feb_by_prop.sort_values(
            "revenue", ascending=True
        )

        bars = ax.barh(
            feb_by_prop["property"],
            feb_by_prop["revenue"],
            color=[property_colors[p] for p in feb_by_prop["property"]],
            edgecolor="white"
        )

        for bar, val in zip(bars, feb_by_prop["revenue"]):
            ax.text(bar.get_width() + 50000,
                    bar.get_y() + bar.get_height()/2,
                    f"₦{val/1e6:.1f}M",
                    va="center", fontsize=9,
                    fontweight="bold")

        ax.set_title("February Revenue — All Properties",
                     fontweight="bold")
        ax.set_xlabel("Revenue (₦)")
        ax.xaxis.set_major_formatter(
            plt.FuncFormatter(lambda x, _: f"₦{x/1e6:.1f}M")
        )
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    st.markdown("---")

    # Recommendations
    st.subheader("💡 Recommendations for CozyStay")

    rec_col1, rec_col2 = st.columns(2)

    with rec_col1:
        st.markdown("""
        ✅ Implement **dynamic pricing** from February 1st
        
        ✅ Require **minimum 2 night stay** for Valentine's weekend
        
        ✅ Add **Valentine's themed touches** to each apartment
        """)

    with rec_col2:
        st.markdown("""
        ✅ Partner with **local restaurants** for bundle deals
        
        ✅ Start promoting on **January 20th** — luxury guests plan early
        
        ✅ Offer **early bird discounts** for bookings before January 31st
        """)
        # ============================================
# PAGE 4 — MAISON ROUGE
# ============================================

elif page == "🍽️ Maison Rouge":

    st.markdown(
        """
        <div style='background-color:#C62828; padding:20px; 
        border-radius:10px;'>
            <h2 style='color:white;'>🍽️ Maison Rouge</h2>
            <p style='color:#FFCDD2;'>
                Large Business | Fine Dining Restaurant | Abuja
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("###")

    # Business profile
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📋 Business Profile")
        st.markdown("""
        | Detail | Info |
        |--------|------|
        | **Type** | Fine Dining Restaurant |
        | **Location** | Abuja, Nigeria |
        | **Covers Per Sitting** | 10 - 15 |
        | **Sittings** | Brunch, Lunch, Dinner |
        | **Normal Spend** | ₦50,000 — ₦100,000 per head |
        | **Valentine's Menu** | ₦150,000 per head |
        | **Deposit** | ₦50,000 per person |
        """)

    with col2:
        st.subheader("📖 The Story")
        st.markdown("""
        Maison Rouge is a luxury fine dining restaurant in the 
        heart of Abuja, catering to just **10-15 covers per sitting** 
        and offering some of the best cooked meals in the city.
        
        With only **45 covers available** across all three Valentine's 
        Day sittings, demand far exceeds supply every single year.
        
        Scarcity is not a limitation for Maison Rouge — 
        **it is their most powerful asset.**
        """)

    st.markdown("---")

    # Key metrics
    st.subheader("📊 Valentine's Day Performance")

    val_data = maison_df[maison_df["is_valentines_day"] == 1]
    normal_days = maison_df[maison_df["is_valentines_day"] == 0]

    val_total = val_data["revenue"].sum()
    avg_normal = normal_days.groupby("date")["revenue"].sum().mean()
    spike_pct = ((val_total - avg_normal) / avg_normal) * 100
    val_by_sitting = val_data.groupby("sitting")["revenue"].sum()
    total_deposits = val_data["deposit_collected"].sum()

    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.metric("Valentine's Day Total",
                  f"₦{val_total/1e6:.2f}M")
    with m2:
        st.metric("Normal Day Average",
                  f"₦{avg_normal/1e6:.2f}M")
    with m3:
        st.metric("Spike vs Normal Day",
                  f"+{spike_pct:.0f}%")
    with m4:
        st.metric("Deposits Collected",
                  f"₦{total_deposits/1e6:.2f}M")

    st.markdown("---")

    # Sitting selector
    st.subheader("🔍 Explore by Sitting")

    selected_sitting = st.selectbox(
        "Select a sitting to explore:",
        ["All Sittings", "Brunch", "Lunch", "Dinner"]
    )

    if selected_sitting == "All Sittings":
        sitting_data = maison_df
    else:
        sitting_data = maison_df[
            maison_df["sitting"] == selected_sitting
        ]

    # February daily revenue for selected sitting
    feb_sitting = sitting_data[
        sitting_data["date"].dt.month == 2
    ].groupby("date")["revenue"].sum().reset_index()

    st.markdown("---")

    # Charts
    st.subheader("📈 Visual Analysis")

    col1, col2 = st.columns(2)

    with col1:
        # February daily revenue line chart
        fig, ax = plt.subplots(figsize=(8, 4))

        ax.fill_between(feb_sitting["date"].dt.day,
                        feb_sitting["revenue"],
                        alpha=0.3, color=PINK)
        ax.plot(feb_sitting["date"].dt.day,
                feb_sitting["revenue"],
                color=PINK, linewidth=2.5,
                marker="o", markersize=4)

        ax.axvline(x=14, color="red", linestyle="--",
                   linewidth=1.5, alpha=0.7)
        ax.text(14.2, feb_sitting["revenue"].max() * 0.92,
                "❤️ Feb 14", color="red",
                fontsize=9, fontweight="bold")

        ax.set_title(f"February Revenue — {selected_sitting}",
                     fontweight="bold")
        ax.set_xlabel("Day of February")
        ax.set_ylabel("Revenue (₦)")
        ax.yaxis.set_major_formatter(
            plt.FuncFormatter(lambda x, _: f"₦{x/1e6:.2f}M")
        )
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    with col2:
        # Valentine's Day by sitting bar chart
        fig, ax = plt.subplots(figsize=(8, 4))

        sitting_names = ["Brunch", "Lunch", "Dinner"]
        sitting_colors = ["#EF9A9A", "#C62828", "#424242"]
        sitting_values = [
            val_by_sitting.get(s, 0) for s in sitting_names
        ]

        bars = ax.bar(sitting_names, sitting_values,
                      color=sitting_colors,
                      width=0.5, edgecolor="white")

        for bar, val in zip(bars, sitting_values):
            ax.text(bar.get_x() + bar.get_width()/2,
                    bar.get_height() + 30000,
                    f"₦{val/1e6:.2f}M",
                    ha="center", fontsize=11,
                    fontweight="bold")

        ax.set_title("Valentine's Day Revenue by Sitting",
                     fontweight="bold")
        ax.set_ylabel("Revenue (₦)")
        ax.yaxis.set_major_formatter(
            plt.FuncFormatter(lambda x, _: f"₦{x/1e6:.1f}M")
        )
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    st.markdown("---")

    # Normal vs Valentine's Day comparison
    st.subheader("📊 Normal Day vs Valentine's Day")

    fig, ax = plt.subplots(figsize=(10, 4))

    categories = ["Normal Day\n(Average)", "Valentine's Day"]
    values = [avg_normal, val_total]
    colors = ["#EF9A9A", "#C62828"]

    bars = ax.bar(categories, values,
                  color=colors,
                  width=0.4, edgecolor="white")

    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width()/2,
                bar.get_height() + 50000,
                f"₦{val/1e6:.2f}M",
                ha="center", fontsize=12,
                fontweight="bold")

    ax.annotate(f"+{spike_pct:.0f}% spike!",
                xy=(1, val_total),
                xytext=(0.5, val_total * 0.7),
                fontsize=13, fontweight="bold",
                color=PINK,
                arrowprops=dict(arrowstyle="->", color=PINK))

    ax.set_title("Normal Day vs Valentine's Day — Total Revenue",
                 fontweight="bold")
    ax.set_ylabel("Revenue (₦)")
    ax.yaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, _: f"₦{x/1e6:.1f}M")
    )
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

    st.markdown("---")

    # Recommendations
    st.subheader("💡 Recommendations for Maison Rouge")

    rec_col1, rec_col2 = st.columns(2)

    with rec_col1:
        st.markdown("""
        ✅ Open **Valentine's reservations by January 20th** — 
        45 covers sell out fast
        
        ✅ Always require a **₦50,000 deposit** to protect revenue
        
        ✅ Create a **waitlist** for cancellations
        """)

    with rec_col2:
        st.markdown("""
        ✅ Offer **wine and champagne pairings** as add-ons
        
        ✅ Invest in **Valentine's ambiance** — flowers, candles, 
        live music
        
        ✅ **Capture content** on the night for next year's marketing
        """)
