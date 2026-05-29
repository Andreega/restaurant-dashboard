import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Меню | Старий Млин", page_icon="🍴", layout="wide")

with open("styles/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if not st.session_state.get("logged"):
    st.error("🔐 Потрібна авторизація. Поверніться на головну сторінку.")
    st.stop()

menu = pd.read_csv("data/menu.csv")
menu["dish_profit"] = (menu["price"] - menu["cost"]) * menu["sold"]
menu["margin_pct"] = round((menu["price"] - menu["cost"]) / menu["price"] * 100, 1)

total_profit = int(menu["dish_profit"].sum())
total_sold = menu["sold"].sum()
best_dish = menu.loc[menu["sold"].idxmax(), "dish"]
best_profit_dish = menu.loc[menu["dish_profit"].idxmax(), "dish"]

# HEADER
st.markdown("""
<div style='background: linear-gradient(135deg, #1a2e1a, #162e20); padding: 30px; border-radius: 20px; margin-bottom: 24px; border: 1px solid #4ade8033;'>
    <h1 style='color:white; margin:0; font-size:2.2rem;'>🍴 Меню ресторану</h1>
    <p style='color:#888; margin:6px 0 0 0;'>Ресторан «Старий Млин» • Аналіз страв</p>
</div>
""", unsafe_allow_html=True)

# KPI
c1, c2, c3, c4 = st.columns(4)
c1.metric("🍽 Страв у меню", len(menu))
c2.metric("💰 Прибуток меню", f"{total_profit:,} грн")
c3.metric("🏆 Хіт продажів", best_dish)
c4.metric("💎 Найприбутковіша", best_profit_dish)

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["📊 Аналіз", "🏆 Рейтинг", "💰 Маржинальність", "🔍 Пошук"])

with tab1:
    col_filter, _ = st.columns([1, 3])
    with col_filter:
        cat_filter = st.selectbox("Категорія", ["Всі"] + list(menu["category"].unique()))

    filtered = menu if cat_filter == "Всі" else menu[menu["category"] == cat_filter]

    col1, col2 = st.columns(2)
    with col1:
        fig_profit = px.bar(
            filtered.sort_values("dish_profit", ascending=False),
            x="dish", y="dish_profit", color="category",
            title="Прибуток по стравах",
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig_profit.update_layout(
            paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
            font_color="white", xaxis=dict(gridcolor="#2a2a2a", tickangle=45),
            yaxis=dict(gridcolor="#2a2a2a")
        )
        st.plotly_chart(fig_profit, use_container_width=True)

    with col2:
        fig_sold = px.bar(
            filtered.sort_values("sold", ascending=False),
            x="dish", y="sold", color="category",
            title="Популярність страв",
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig_sold.update_layout(
            paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
            font_color="white", xaxis=dict(gridcolor="#2a2a2a", tickangle=45),
            yaxis=dict(gridcolor="#2a2a2a")
        )
        st.plotly_chart(fig_sold, use_container_width=True)

    col3, col4 = st.columns(2)
    with col3:
        pie_cat = px.pie(
            menu, names="category", values="dish_profit",
            hole=0.55, title="Прибуток по категоріях",
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        pie_cat.update_layout(paper_bgcolor="#1B1B1B", font_color="white")
        st.plotly_chart(pie_cat, use_container_width=True)

    with col4:
        scatter = px.scatter(
            menu, x="price", y="sold",
            size="dish_profit", color="category",
            hover_name="dish", title="Ціна vs Популярність",
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        scatter.update_layout(
            paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
            font_color="white", xaxis=dict(gridcolor="#2a2a2a"),
            yaxis=dict(gridcolor="#2a2a2a")
        )
        st.plotly_chart(scatter, use_container_width=True)

with tab2:
    top = menu.sort_values("sold", ascending=False).reset_index(drop=True)
    top.index += 1
    medals = ["🥇", "🥈", "🥉"] + [""] * (len(top) - 3)
    top.insert(0, "Місце", medals)

    st.dataframe(
        top[["Місце", "dish", "category", "sold", "price", "dish_profit", "margin_pct"]].rename(columns={
            "dish": "Страва", "category": "Категорія", "sold": "Продано",
            "price": "Ціна", "dish_profit": "Прибуток", "margin_pct": "Маржа %"
        }),
        use_container_width=True
    )

    # TOP 3 cards
    st.divider()
    st.subheader("🏆 Топ-3 страви")
    cols = st.columns(3)
    for i, (col, (_, row)) in enumerate(zip(cols, top.head(3).iterrows())):
        medal = ["🥇", "🥈", "🥉"][i]
        color = ["#ffd700", "#c0c0c0", "#cd7f32"][i]
        with col:
            st.markdown(f"""
            <div style='background:#1a1a1a; border:1px solid {color}44; border-radius:16px; padding:20px; text-align:center;'>
                <div style='font-size:2rem;'>{medal}</div>
                <div style='color:{color}; font-weight:800; font-size:1.1rem; margin:8px 0;'>{row['dish']}</div>
                <div style='color:#888; font-size:0.85rem;'>{row['category']}</div>
                <div style='color:white; font-weight:700; margin-top:8px;'>{row['sold']} продажів</div>
                <div style='color:#4ade80; font-size:0.9rem;'>{int(row['dish_profit']):,} грн прибутку</div>
            </div>
            """, unsafe_allow_html=True)

with tab3:
    fig_margin = px.bar(
        menu.sort_values("margin_pct", ascending=False),
        x="dish", y="margin_pct",
        color="category", title="Маржинальність страв (%)",
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig_margin.update_layout(
        paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
        font_color="white", xaxis=dict(gridcolor="#2a2a2a", tickangle=45),
        yaxis=dict(gridcolor="#2a2a2a")
    )
    st.plotly_chart(fig_margin, use_container_width=True)

    high_margin = menu[menu["margin_pct"] >= 50].sort_values("margin_pct", ascending=False)
    low_margin = menu[menu["margin_pct"] < 50].sort_values("margin_pct")

    col1, col2 = st.columns(2)
    with col1:
        st.success(f"✅ Висока маржа (≥50%): {len(high_margin)} страв")
        st.dataframe(high_margin[["dish", "category", "margin_pct"]].rename(
            columns={"dish": "Страва", "category": "Категорія", "margin_pct": "Маржа %"}
        ), use_container_width=True)
    with col2:
        st.warning(f"⚠️ Низька маржа (<50%): {len(low_margin)} страв")
        st.dataframe(low_margin[["dish", "category", "margin_pct"]].rename(
            columns={"dish": "Страва", "category": "Категорія", "margin_pct": "Маржа %"}
        ), use_container_width=True)

with tab4:
    search = st.text_input("🔍 Пошук страви", placeholder="Введіть назву...")
    if search:
        result = menu[menu["dish"].str.contains(search, case=False)]
        if len(result) > 0:
            st.success(f"Знайдено {len(result)} страв")
            st.dataframe(result, use_container_width=True)
        else:
            st.error("Нічого не знайдено")
    else:
        st.dataframe(menu, use_container_width=True)

    csv = menu.to_csv(index=False).encode("utf-8")
    st.download_button("⬇ Завантажити меню CSV", csv, "menu.csv", "text/csv")
