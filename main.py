import streamlit as st
from auth.login import login
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Старий Млин",
    page_icon="🍽",
    layout="wide"
)

# ---------- CSS ----------

with open("styles/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

if "logged" not in st.session_state:
    st.session_state["logged"] = False

if not st.session_state["logged"]:
    login()
    st.stop()

# ---------- DATA ----------

sales = pd.read_csv("data/sales.csv")
guests = pd.read_csv("data/guests.csv")
menu = pd.read_csv("data/menu.csv")
expenses = pd.read_csv("data/expenses.csv")

# ---------- CALCULATIONS ----------

revenue = sales["revenue"].sum()
profit = sales["profit"].sum()
orders = sales["orders"].sum()
guest_count = guests["guests"].sum()

avg_check = int(
    sales["avg_check"].mean()
)

total_expenses = expenses["amount"].sum()

clean_profit = revenue - total_expenses

menu["dish_profit"] = (
    menu["price"] - menu["cost"]
) * menu["sold"]

# ---------- SIDEBAR ----------

st.sidebar.title("🍽 Старий Млин")

page = st.sidebar.selectbox(
    "Оберіть сторінку",
    [
        "Головна",
        "Продажі",
        "Гості",
        "Меню",
        "Фінанси",
        "Аналітика",
        "Прогноз",
        "Адміністратор"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    """
Система аналітики ресторану.

Версія: 1.0
"""
)

st.sidebar.markdown("---")

st.sidebar.success(
    "🟢 Ресторан працює"
)

st.sidebar.metric(
    "Активних столів",
    7
)

st.sidebar.metric(
    "Онлайн бронювань",
    4
)

st.sidebar.metric(
    "Середній чек",
    f"{avg_check} грн"
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    """
📍 **Локація:**  
Старий Млин  
м. Броди  
Львівська область
"""
)

# ---------- HOME ----------

if page == "Головна":

    st.title(
        "📊 Аналітичний дашборд ресторану"
    )

    a, b, c, d, e = st.columns(5)

    a.metric(
        "👥 Гості",
        guest_count
    )

    b.metric(
        "🧾 Замовлення",
        orders
    )

    c.metric(
        "💰 Дохід",
        f"{revenue} грн"
    )

    d.metric(
        "📈 Прибуток",
        f"{profit} грн"
    )

    e.metric(
        "🛒 Середній чек",
        f"{avg_check} грн"
    )

    st.markdown("## 🔥 Live AI Analytics")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
<div class="live-box">
<h4>📈 AI прогноз</h4>
Очікується збільшення продажів у п'ятницю на 18%
</div>
""",
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
<div class="live-box">
<h4>🍴 Популярна страва</h4>
Кава Американо стала лідером продажів
</div>
""",
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
<div class="live-box">
<h4>👥 Пік відвідуваності</h4>
Найбільше гостей приходить після 18:00
</div>
""",
            unsafe_allow_html=True
        )

    st.divider()

    left, right = st.columns(2)

    with left:

        fig = px.line(
            sales,
            x="date",
            y="revenue",
            markers=True,
            title="Динаміка продажів"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.divider()

        st.subheader("📈 AI Аналіз продажів")

        sales1, sales2 = st.columns(2)

        with sales1:
            best_profit = sales.loc[
                sales["profit"].idxmax()
            ]

            st.success(
                f"🔥 Найбільший прибуток був {best_profit['date']}"
            )

        with sales2:
            worst_profit = sales.loc[
                sales["profit"].idxmin()
            ]

            st.error(
                f"📉 Найслабший день: {worst_profit['date']}"
            )

        st.divider()

        st.subheader("🧾 Історія продажів")

        st.dataframe(
            sales.sort_values(
                by="revenue",
                ascending=False
            ),
            use_container_width=True
        )

        csv = sales.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇ Завантажити звіт CSV",
            csv,
            "sales_report.csv",
            "text/csv"
        )

    with right:

        fig2 = px.bar(
            guests,
            x="date",
            y="guests",
            color="guests",
            title="Відвідуваність ресторану"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    st.divider()

    st.subheader("🔥 AI Бізнес аналітика")

    ai1, ai2, ai3 = st.columns(3)

    with ai1:
        st.success(
            "📈 Очікується ріст прибутку на вихідних"
        )

    with ai2:
        st.info(
            "☕ Кава Американо приносить найбільший прибуток"
        )

    with ai3:
        st.warning(
            "👥 Пік навантаження: 18:00 - 21:00"
        )

    st.divider()

    st.subheader("🪑 Статус столів")

    t1, t2, t3, t4 = st.columns(4)

    t1.success("Стіл №1 🟢")
    t2.error("Стіл №2 🔴")
    t3.success("VIP 🟢")
    t4.warning("Стіл №4 🟡")

    st.divider()

    st.subheader("📍 Інформація про ресторан")

    st.markdown(
        """
### Старий Млин

📍 м. Броди, Львівська область

🍽 Українська кухня

⭐ Рейтинг: 4.8

🕒 Графік:
10:00 - 23:00
"""
    )

    st.divider()

    st.subheader("🌦 Live інформація")

    weather1, weather2, weather3 = st.columns(3)

    weather1.metric(
        "Температура",
        "22°C"
    )

    weather2.metric(
        "Заповненість",
        "78%"
    )

    weather3.metric(
        "Онлайн бронювання",
        "12"
    )

    st.divider()

    st.subheader("📅 Бронювання столів")

    bookings = pd.DataFrame({
        "Ім'я": [
            "Іван",
            "Марія",
            "Олександр",
            "Наталія"
        ],
        "Стіл": [
            2,
            5,
            1,
            "VIP"
        ],
        "Час": [
            "18:00",
            "19:30",
            "20:00",
            "21:00"
        ]
    })

    st.dataframe(
        bookings,
        use_container_width=True
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        pie = px.pie(
            menu,
            names="category",
            values="sold",
            hole=0.5,
            title="Популярність категорій"
        )

        st.plotly_chart(
            pie,
            use_container_width=True
        )

    with col2:
        top_menu = px.bar(
            menu.sort_values(
                by="sold",
                ascending=False
            ),
            x="dish",
            y="sold",
            color="category",
            title="ТОП страви"
        )

        st.plotly_chart(
            top_menu,
            use_container_width=True
        )

# ---------- SALES ----------

elif page == "Продажі":

    st.title("💰 Продажі")

    filter_period = st.selectbox(
        "📅 Період",
        [
            "7 днів",
            "30 днів",
            "Весь час"
        ]
    )

    st.info(
        f"Обраний період: {filter_period}"
    )

    top_day = sales.loc[
        sales["revenue"].idxmax()
    ]

    st.success(
        f"🔥 Найкращий день: {top_day['date']}"
    )

    x1, x2, x3 = st.columns(3)

    x1.metric(
        "Макс дохід",
        f"{sales['revenue'].max()} грн"
    )

    x2.metric(
        "Макс прибуток",
        f"{sales['profit'].max()} грн"
    )

    x3.metric(
        "Середній чек",
        f"{avg_check} грн"
    )

    date_filter = st.selectbox(
        "Фільтр періоду",
        [
            "Останні 7 днів",
            "Останні 30 днів",
            "Весь період"
        ]
    )

    st.info(
        f"Поточний фільтр: {date_filter}"
    )

    st.dataframe(sales)

    fig = px.area(
        sales,
        x="date",
        y="profit",
        title="Прибуток ресторану"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ---------- GUESTS ----------

elif page == "Гості":

    st.title("👥 Аналіз гостей")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=guests["date"],
            y=guests["morning"],
            mode="lines+markers",
            name="Ранок"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=guests["date"],
            y=guests["afternoon"],
            mode="lines+markers",
            name="Обід"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=guests["date"],
            y=guests["evening"],
            mode="lines+markers",
            name="Вечір"
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.dataframe(
        guests,
        use_container_width=True
    )

    st.divider()

    st.subheader("🧠 AI Аналіз гостей")

    g1, g2, g3 = st.columns(3)

    g1.metric(
        "Середньо гостей",
        int(guests["guests"].mean())
    )

    g2.metric(
        "Максимум гостей",
        guests["guests"].max()
    )

    g3.metric(
        "Мінімум гостей",
        guests["guests"].min()
    )

    st.success(
        "🔥 Найбільше гостей приходить у вечірній час"
    )

# ---------- MENU ----------
elif page == "Меню":

    st.markdown("""
    <div style='background: linear-gradient(135deg,#1a1a2e,#16213e);
                padding:30px;
                border-radius:20px;
                margin-bottom:25px;
                border:1px solid #ffffff15;'>

        <h1 style='color:white;'>🍴 Меню ресторану</h1>

        <p style='color:#9ca3af;'>
        Аналітика меню • Старий Млин • Brody
        </p>

    </div>
    """, unsafe_allow_html=True)

    # KPI

    total_dishes = len(menu)

    total_sold = menu["sold"].sum()

    best = menu.loc[
        menu["sold"].idxmax()
    ]

    total_profit_menu = int(
        menu["dish_profit"].sum()
    )

    m1,m2,m3,m4 = st.columns(4)

    m1.metric(
        "🍽 Страв",
        total_dishes
    )

    m2.metric(
        "🔥 Продано",
        total_sold
    )

    m3.metric(
        "🏆 ТОП страва",
        best["dish"]
    )

    m4.metric(
        "💰 Прибуток",
        f"{total_profit_menu} грн"
    )

    st.divider()

    # SEARCH

    search = st.text_input(
        "🔍 Пошук страви"
    )

    category = st.selectbox(
        "📂 Категорія",
        ["Всі"] + list(menu["category"].unique())
    )

    filtered_menu = menu.copy()

    if search:

        filtered_menu = filtered_menu[
            filtered_menu["dish"].str.contains(
                search,
                case=False
            )
        ]

    if category != "Всі":

        filtered_menu = filtered_menu[
            filtered_menu["category"] == category
        ]

    st.dataframe(
        filtered_menu,
        use_container_width=True
    )

    st.divider()

    tab1,tab2,tab3 = st.tabs(
        [
            "📊 Продажі",
            "💰 Прибуток",
            "🧠 AI Аналіз"
        ]
    )

    with tab1:

        fig = px.bar(
            filtered_menu,
            x="dish",
            y="sold",
            color="category",
            title="Продажі страв"
        )

        fig.update_layout(
            paper_bgcolor="#111827",
            plot_bgcolor="#111827",
            font_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with tab2:

        profit_chart = px.scatter(
            filtered_menu,
            x="price",
            y="dish_profit",
            size="sold",
            color="category",
            hover_name="dish",
            title="Прибутковість меню"
        )

        profit_chart.update_layout(
            paper_bgcolor="#111827",
            plot_bgcolor="#111827",
            font_color="white"
        )

        st.plotly_chart(
            profit_chart,
            use_container_width=True
        )

    with tab3:

        st.success(
            f"🔥 Найкраща страва: {best['dish']}"
        )

        st.info(
            "☕ Напої приносять найбільший стабільний прибуток"
        )

        st.warning(
            "📉 Деякі гарячі страви мають низьку маржу"
        )

        ai_chart = px.pie(
            menu,
            names="category",
            values="dish_profit",
            hole=0.6,
            title="AI Аналіз прибутку"
        )

        ai_chart.update_layout(
            paper_bgcolor="#111827",
            plot_bgcolor="#111827",
            font_color="white"
        )

        st.plotly_chart(
            ai_chart,
            use_container_width=True
        )

    st.divider()

    csv = filtered_menu.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "⬇ Завантажити меню CSV",
        csv,
        "menu.csv",
        "text/csv"
    )

# ---------- FINANCE ----------

elif page == "Фінанси":

    st.title("📈 Фінансовий аналіз")

    x, y, z = st.columns(3)

    x.metric(
        "Дохід",
        f"{revenue} грн"
    )

    y.metric(
        "Витрати",
        f"{total_expenses} грн"
    )

    z.metric(
        "Чистий прибуток",
        f"{clean_profit} грн"
    )

    finance_chart = px.bar(
        expenses,
        x="category",
        y="amount",
        color="category",
        title="Структура витрат"
    )

    st.plotly_chart(
        finance_chart,
        use_container_width=True
    )

    st.divider()

    st.subheader("🤖 AI Фінансовий аудит")

    if clean_profit > 0:
        st.success(
            "Бізнес працює прибутково"
        )
    else:
        st.error(
            "Прибуток негативний"
        )

    st.info(
        "Рекомендується збільшити продажі напоїв"
    )

    st.warning(
        "Витрати на продукти виросли на 12%"
    )

    st.divider()

    st.subheader("💸 Структура фінансів")

    finance_pie = px.pie(
        expenses,
        names="category",
        values="amount",
        hole=0.5
    )

    st.plotly_chart(
        finance_pie,
        use_container_width=True
    )

# ---------- ANALYTICS ----------

elif page == "Аналітика":

    st.title("📊 Бізнес аналітика")

    best_day = sales.loc[
        sales["revenue"].idxmax()
    ]

    st.success(
        f"Найкращий день: {best_day['date']} | Дохід: {best_day['revenue']} грн"
    )

    st.warning(
        f"Середній чек ресторану: {avg_check} грн"
    )

    st.info(
        f"Середня кількість гостей за день: {int(guests['guests'].mean())}"
    )

# ---------- FORECAST ----------

elif page == "Прогноз":

    st.title("🔮 AI Прогнозування")

    future_guests = int(
        guests["guests"].mean() + 6
    )

    future_profit = int(
        sales["profit"].mean() * 1.18
    )

    f1, f2, f3 = st.columns(3)

    f1.metric(
        "Майбутні гості",
        future_guests
    )

    f2.metric(
        "Очікуваний прибуток",
        f"{future_profit} грн"
    )

    f3.metric(
        "Ріст продажів",
        "+18%"
    )

    st.divider()

    forecast_chart = px.line(
        sales,
        x="date",
        y="profit",
        markers=True,
        title="AI прогноз прибутку"
    )

    st.plotly_chart(
        forecast_chart,
        use_container_width=True
    )

    st.divider()

    st.success(
        "AI прогнозує високий попит у вихідні"
    )

    st.warning(
        "Рекомендується збільшити персонал після 18:00"
    )

    st.info(
        "Очікується ріст онлайн бронювань"
    )

# ---------- ADMIN ----------

elif page == "Адміністратор":

    st.title("⚙ Панель адміністратора")
    st.markdown("### Управління рестораном")
    st.divider()

    st.subheader("🧑‍💼 Управління персоналом")

    staff = pd.DataFrame({
        "Працівник": [
            "Іван",
            "Марія",
            "Олег",
            "Наталія"
        ],
        "Посада": [
            "Офіціант",
            "Адміністратор",
            "Кухар",
            "Бармен"
        ],
        "Зміна": [
            "День",
            "Вечір",
            "День",
            "Вечір"
        ]
    })

    st.dataframe(
        staff,
        use_container_width=True
    )

    st.divider()

    st.subheader("📡 Стан систем")

    st.success("Database Online")
    st.success("Analytics Active")
    st.success("AI Module Connected")
    st.info("Backup completed")

    st.divider()

    # KPI

    st.subheader("📊 KPI ресторану")

    st.metric(
        "Загальний дохід",
        f"{revenue} грн"
    )

    st.metric(
        "Чистий прибуток",
        f"{clean_profit} грн"
    )

    st.metric(
        "Кількість гостей",
        guest_count
    )

    st.metric(
        "Середній чек",
        f"{avg_check} грн"
    )

    st.divider()

    # SALES FORM

    st.subheader("💰 Додати продаж")

    with st.form("sales_form"):

        sale_date = st.text_input(
            "Дата"
        )

        sale_orders = st.number_input(
            "Кількість замовлень",
            0
        )

        sale_revenue = st.number_input(
            "Дохід",
            0
        )

        sale_profit = st.number_input(
            "Прибуток",
            0
        )

        submit_sale = st.form_submit_button(
            "Зберегти продаж"
        )

        if submit_sale:
            st.success(
                "Продаж успішно додано"
            )

    st.divider()

    # GUESTS FORM

    st.subheader("👥 Додати гостей")

    with st.form("guest_form"):

        guest_date = st.text_input(
            "Дата гостей"
        )

        guest_total = st.number_input(
            "Кількість гостей",
            0
        )

        morning = st.number_input(
            "Ранкові гості",
            0
        )

        afternoon = st.number_input(
            "Гості на обід",
            0
        )

        evening = st.number_input(
            "Вечірні гості",
            0
        )

        submit_guest = st.form_submit_button(
            "Зберегти гостей"
        )

        if submit_guest:
            st.success(
                "Гостей успішно додано"
            )

    st.divider()

    # MENU

    st.subheader("🍴 Управління меню")

    selected_category = st.selectbox(
        "Категорія",
        menu["category"].unique()
    )

    filtered_menu = menu[
        menu["category"] == selected_category
    ]

    st.dataframe(filtered_menu)

    st.divider()

    # EMPLOYEES

    st.subheader("👨‍🍳 Працівники")

    employee = st.selectbox(
        "Працівник",
        [
            "Іван",
            "Марія",
            "Олег",
            "Наталія"
        ]
    )

    st.metric(
        "Обслужено столів",
        28
    )

    st.metric(
        "Рейтинг",
        "4.9"
    )

    st.metric(
        "Продажі",
        "21 500 грн"
    )

    st.divider()

    # TABLES

    st.subheader("🪑 Столи ресторану")

    st.checkbox("Стіл №1")
    st.checkbox("Стіл №2")
    st.checkbox("Стіл №3")
    st.checkbox("VIP Стіл")

    st.divider()

    # EXPORT

    csv = sales.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "⬇ Завантажити CSV",
        csv,
        "restaurant_sales.csv",
        "text/csv"
    )

    st.divider()

    # UPLOAD

    st.subheader("📤 Завантаження Excel")

    uploaded_file = st.file_uploader(
        "Оберіть Excel файл"
    )

    if uploaded_file:
        st.success(
            "Файл успішно завантажено"
        )

    st.divider()

    st.subheader(
        "📦 Склад ресторану"
    )

    inventory = pd.DataFrame({
        "Продукт": [
            "Кава",
            "Молоко",
            "М'ясо",
            "Сир",
            "Овочі"
        ],
        "Залишок": [
            12,
            8,
            15,
            6,
            20
        ]
    })

    st.dataframe(
        inventory,
        use_container_width=True
    )

    st.divider()

    st.subheader(
        "🔔 Повідомлення системи"
    )

    st.warning(
        "Закінчується молоко на складі"
    )

    st.info(
        "Оновлено фінансовий звіт"
    )

    st.success(
        "Система резервного копіювання активна"
    )

    st.divider()

    st.subheader("🟢 Live статус")

    st.success(
        "Система працює стабільно"
    )

    st.info(
        "Активних столів: 7"
    )

    st.warning(
        "Високе навантаження після 18:00"
    )
