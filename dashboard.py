import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Economic Dashboard", layout="wide")

# MENU
page = st.sidebar.selectbox("Navigation", ["Dashboard 1", "Dashboard 2"])

# ======================
# DASHBOARD 1
# ======================
if page == "Dashboard 1":

    st.title("📊 Spain vs France - Economic Comparison")

    years = [2019, 2020, 2021, 2022, 2023]

    # SPAIN
    gdp_es = [2.0, -11.3, 5.5, 5.8, 2.5]
    inflation_es = [0.8, -0.3, 3.1, 8.4, 3.5]
    unemployment_es = [14.1, 15.5, 14.8, 12.9, 12.2]
    debt_es = [95, 120, 118, 113, 110]
    trade_es = [1, -2, 1, 3, 2]
    fdi_es = [2, 1, 3, 4, 3]

    # FRANCE
    gdp_fr = [1.8, -8.0, 6.4, 2.5, 1.0]
    inflation_fr = [1.1, 0.5, 2.1, 5.9, 4.0]
    unemployment_fr = [8.5, 8.0, 7.9, 7.3, 7.1]
    debt_fr = [98, 115, 113, 112, 110]
    trade_fr = [-1, -3, -4, -5, -6]
    fdi_fr = [3, 2, 4, 5, 4]

    # KPIs
    col1, col2, col3 = st.columns(3)
    col1.metric("Spain GDP (2023)", "2.5%")
    col2.metric("France GDP (2023)", "1.0%")
    col3.metric("Spain Unemployment", "12.2%")

    # -------- GRAPHIQUES -------- #

    def plot_graph(title, data_es, data_fr):
        fig, ax = plt.subplots()
        ax.plot(years, data_es, label="Spain")
        ax.plot(years, data_fr, label="France")
        ax.set_title(title)
        ax.legend()
        st.pyplot(fig)

    plot_graph("GDP Growth (%)", gdp_es, gdp_fr)
    plot_graph("Inflation (%)", inflation_es, inflation_fr)
    plot_graph("Unemployment (%)", unemployment_es, unemployment_fr)
    plot_graph("Public Debt (% of GDP)", debt_es, debt_fr)
    plot_graph("Trade Balance (% of GDP)", trade_es, trade_fr)
    plot_graph("Foreign Direct Investment (% of GDP)", fdi_es, fdi_fr)

    # ANALYSE
    st.subheader("📌 Economic Analysis")

    st.write("""
    Spain experienced a stronger economic rebound after COVID-19 compared to France,
    but it still suffers from higher unemployment.

    Inflation peaked in both countries in 2022 but remains slightly higher in France in 2023.

    Spain has improved its trade balance, while France continues to run a deficit.

    Public debt is high in both countries, showing potential vulnerability.

    Overall, Spain is growing faster but remains more fragile due to unemployment.
    """)

# ======================
# DASHBOARD 2
# ======================
elif page == "Dashboard 2":

    st.title("💶 ECB Monetary Policy Analysis")

    years = [2019, 2020, 2021, 2022, 2023]
    rates = [0, 0, 0, 2.5, 4.0]

    # GRAPHIQUE TAUX
    fig, ax = plt.subplots()
    ax.plot(years, rates)
    ax.set_title("ECB Interest Rates (%)")
    st.pyplot(fig)

    st.subheader("📌 Policy Explanation")

    st.write("""
    The European Central Bank increased interest rates sharply between 2022 and 2023
    to fight inflation. This is called a restrictive monetary policy.

    Before 2022, interest rates were very low to support economic growth.
    """)

    st.subheader("📌 Impact on Spain and France")

    st.write("""
    - Higher interest rates make loans more expensive for households and firms  
    - Investment decreases  
    - Consumption slows down  
    - Inflation decreases  

    For Spain:
    The impact is stronger because of higher unemployment and economic fragility.

    For France:
    The economy is more stable, but growth is slower.
    """)

    st.subheader("📌 Conclusion")

    st.write("""
    ECB policy is effective in reducing inflation but slows down economic activity.

    Spain benefits from inflation control but risks slower recovery,
    while France remains more stable but with weaker growth.
    """)