import streamlit as st
import pandas as pd
import plotly.express as px

# --- НАСТРОЙКИ СТРАНИЦЫ ---
st.set_page_config(
    page_title="CalorieCraft — Здоровое питание и баланс белка",
    page_icon="🥗",
    layout="wide"
    st.markdown(
    '<script>document.documentElement.lang = "ru";</script>',
    unsafe_allow_html=True
)
)

# --- СТИЛИЗАЦИЯ ИНТЕРФЕЙСА И ВЕРХНЕГО МЕНЮ ---
st.markdown("""
    <style>
    button[data-baseweb="tab"] {
        padding-left: 24px !important;
        padding-right: 24px !important;
    }
    button[data-baseweb="tab"] p {
        font-size: 16px !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.6px;
    }
    div[data-baseweb="tab-highlight"] {
        background-color: #2E7D32 !important;
        height: 3px !important;
    }
    div[data-testid="stMetric"] {
        background-color: #F4F9F4;
        border: 1px solid #C8E6C9;
        padding: 15px 20px;
        border-radius: 12px;
    }
    </style>
""", unsafe_allow_html=True)

# --- ШАПКА САЙТА ---
st.title("🥗 CalorieCraft")
st.caption("Научный подход к здоровому питанию, балансу белка и построению персонального рациона")

# --- ВЕРХНЯЯ НАВИГАЦИЯ ---
tab_main, tab_loss, tab_gain, tab_calc = st.tabs([
    "ГЛАВНАЯ",
    "РАЦИОН ДЛЯ ПОХУДЕНИЯ",
    "РАЦИОН ДЛЯ НАБОРА МАССЫ",
    "КАЛЬКУЛЯТОР БЕЛКА"
])
# ==============================================================================
# 0. ГЛАВНАЯ СТРАНИЦА (РАСШИРЕННАЯ)
# ==============================================================================
with tab_main:
    st.header("Почему правильное питание и достаток белка — фундамент здоровья?")

    st.markdown("""
    Правильное питание — это не жёсткие ограничения и отказ от любимой еды, а **сбалансированное поступление энергии и строительных нутриентов**, 
    необходимых каждой клетке нашего тела. Главную роль в этом процессе играет **белок (протеин)** — основной строительный материал 
    для мышц, кожи, гормонов, ферментов и иммунной системы.
    """)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.success(
            "🧬 **Строительный материал**\n\n"
            "Аминокислоты из белка ежедневно обновляют мышечные волокна, связки, кожу и клетки крови. "
            "Без него организм начинает разрушать собственные ткани."
        )
    with col2:
        st.info(
            "🛡️ **Иммунитет и гормоны**\n\n"
            "Антитела, защищающие нас от вирусов, а также важнейшие гормоны (инсулин, гормон роста) "
            "имеют белковую природу."
        )
    with col3:
        st.warning(
            "🔥 **Термический эффект**\n\n"
            "Белок дольше всего переваривается, даёт стабильное чувство сытости и тратит до **25–30%** "
            "своей калорийности только на собственное усвоение."
        )
    with col4:
        st.error(
            "🧠 **Нейромедиаторы и фокус**\n\n"
            "Аминокислоты тирозин и триптофан необходимы для синтеза дофамина и серотонина — "
            "гормонов концентрации, мотивации и хорошего сна."
        )

    st.markdown("---")
    st.subheader("🧪 За что отвечает каждый элемент (БЖУ) в организме?")
    st.write("Любая пища состоит из трёх макронутриентов. Каждый из них выполняет незаменимую задачу:")

    bju_c1, bju_c2, bju_c3 = st.columns(3)
    with bju_c1:
        st.info(
            "### 🥩 Белки (4 ккал на 1 г)\n"
            "**Главная роль: строительство и защита**\n\n"
            "* Формируют мышечную ткань, коллаген кожи, волосы и ногти.\n"
            "* Создают ферменты для переваривания пищи и антитела иммунной системы.\n"
            "* Транспортируют кислород и железо (гемоглобин) по всему организму.\n"
            "* **Источники:** мясо, рыба, яйца, творог, бобовые, тофу."
        )
    with bju_c2:
        st.warning(
            "### 🥑 Жиры (9 ккал на 1 г)\n"
            "**Главная роль: гормоны, мозг и защита клеток**\n\n"
            "* Строят оболочки (мембраны) каждой клетки нашего тела и на 60% формируют ткани мозга.\n"
            "* Необходимы для синтеза половых гормонов и витамина D.\n"
            "* Помогают усваиваться жирорастворимым витаминам **A, D, E и K**.\n"
            "* **Источники:** жирная рыба, авокадо, орехи, оливковое и сливочное масло, желтки."
        )
    with bju_c3:
        st.success(
            "### 🌾 Углеводы (4 ккал на 1 г)\n"
            "**Главная роль: чистое топливо и энергия**\n\n"
            "* Главный источник энергии для работы мозга, нервной системы и мышц во время нагрузок.\n"
            "* Запасаются в мышцах и печени в виде **гликогена** на случай физической активности.\n"
            "* Сложные углеводы содержат **клетчатку**, которая кормит полезную микрофлору кишечника.\n"
            "* **Источники:** крупы, цельнозерновой хлеб, овощи, фрукты, ягоды, бобовые."
        )

    st.markdown("---")
    st.subheader("⏰ Почему так важно соблюдать режим питания и сна?")
    reg_c1, reg_c2 = st.columns(2)
    with reg_c1:
        st.markdown("""
        Наш организм живёт по **циркадным ритмам (биологическим часам)**. Выработка ферментов, инсулина и гормонов голода напрямую привязана ко времени суток:
        * **Стабильный уровень сахара в крови.** Приёмы пищи в одно и то же время избавляют от резких скачков глюкозы, внезапной усталости и тяги к сладкому.
        * **Контроль гормонов голода и сытости.** Хаотичные перекусы и голодание весь день сбивают работу **грелина** (гормона голода) и **лептина** (гормона насыщения), что почти всегда приводит к вечернему перееданию.
        """)
    with reg_c2:
        st.markdown("""
        * **Качественное пищеварение.** Желудочно-кишечный тракт заранее готовится к приёму пищи и выделяет ферменты к привычному часу, благодаря чему еда усваивается легче и без тяжести.
        * **Связь режима питания со сном.** Плотный ужин прямо перед сном мешает выработке **мелатонина** и гормона роста. Оптимально завершать последний приём пищи за **2.5–3 часа до сна**.
        """)

    st.markdown("---")
    st.subheader("📊 Наглядный баланс здорового рациона и роль макронутриентов")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        plate_df = pd.DataFrame({
            "Компонент тарелки": [
                "Овощи, зелень и клетчатка (50%)",
                "Полноценный белок (25%)",
                "Сложные углеводы и полезные жиры (25%)"
            ],
            "Доля (%)": [50, 25, 25]
        })
        fig_plate = px.pie(
            plate_df,
            values="Доля (%)",
            names="Компонент тарелки",
            hole=0.45,
            title="🍽️ Принцип Гарвардской тарелки (каждый приём пищи)",
            color_discrete_sequence=["#43A047", "#EF5350", "#FFA726"]
        )
        fig_plate.update_traces(textinfo="percent+label", textposition="inside")
        fig_plate.update_layout(showlegend=False, height=400, margin=dict(t=50, b=20, l=20, r=20))
        st.plotly_chart(fig_plate, use_container_width=True, key="main_plate")

    with chart_col2:
        protein_roles = pd.DataFrame({
            "Функция в организме": [
                "Мышцы и опорно-двигательный аппарат",
                "Ферменты и обмен веществ",
                "Иммунная защита (антитела)",
                "Кожа, волосы, ногти и коллаген",
                "Транспорт кислорода и гормоны"
            ],
            "Значимость (%)": [40, 25, 15, 10, 10]
        })
        fig_roles = px.bar(
            protein_roles,
            x="Значимость (%)",
            y="Функция в организме",
            orientation="h",
            text="Значимость (%)",
            title="💪 Куда организм направляет белок из пищи",
            color="Значимость (%)",
            color_continuous_scale="Greens"
        )
        fig_roles.update_traces(textposition="outside")
        fig_roles.update_layout(
            showlegend=False,
            coloraxis_showscale=False,
            height=400,
            xaxis_range=[0, 48],
            margin=dict(t=50, b=20, l=20, r=20),
            yaxis=dict(autorange="reversed")
        )
        st.plotly_chart(fig_roles, use_container_width=True, key="main_roles")

    st.markdown("---")
    st.subheader("🔬 Усвояемость белка и сравнение БЖУ под разные цели")

    chart_col3, chart_col4 = st.columns(2)

    with chart_col3:
        digest_df = pd.DataFrame({
            "Источник белка": [
                "Яичный белок / Сывороточный протеин",
                "Рыба и морепродукты",
                "Курица, индейка, постная говядина",
                "Творог и кисломолочные продукты",
                "Соя и тофу",
                "Чечевица, нут, фасоль",
                "Орехи и злаки"
            ],
            "Биодоступность (%)": [98, 95, 92, 90, 86, 75, 65]
        })
        fig_digest = px.bar(
            digest_df,
            x="Биодоступность (%)",
            y="Источник белка",
            orientation="h",
            text="Биодоступность (%)",
            title="🧬 Индекс усвояемости разных источников белка (%)",
            color="Биодоступность (%)",
            color_continuous_scale="Teal"
        )
        fig_digest.update_traces(textposition="outside")
        fig_digest.update_layout(
            showlegend=False,
            coloraxis_showscale=False,
            height=400,
            xaxis_range=[0, 110],
            margin=dict(t=50, b=20, l=20, r=20),
            yaxis=dict(autorange="reversed")
        )
        st.plotly_chart(fig_digest, use_container_width=True, key="main_digest")

    with chart_col4:
        macro_compare_df = pd.DataFrame({
            "Цель": [
                "Похудение", "Похудение", "Похудение",
                "Поддержание", "Поддержание", "Поддержание",
                "Набор массы", "Набор массы", "Набор массы"
            ],
            "Нутриент": ["Белки", "Жиры", "Углеводы"] * 3,
            "Доля калорий (%)": [32, 28, 40, 25, 30, 45, 25, 25, 50]
        })
        fig_macro = px.bar(
            macro_compare_df,
            x="Цель",
            y="Доля калорий (%)",
            color="Нутриент",
            barmode="group",
            text="Доля калорий (%)",
            title="⚖️ Как меняется баланс БЖУ в зависимости от цели",
            color_discrete_map={"Белки": "#EF5350", "Жиры": "#42A5F5", "Углеводы": "#FFA726"}
        )
        fig_macro.update_traces(textposition="outside")
        fig_macro.update_layout(height=400, yaxis_range=[0, 60], margin=dict(t=50, b=20, l=20, r=20))
        st.plotly_chart(fig_macro, use_container_width=True, key="main_macro")

    st.markdown("---")
    st.subheader("📌 5 золотых правил здорового рациона на каждый день")
    r1, r2 = st.columns(2)
    with r1:
        st.markdown("""
        1. **Правило 30 г белка на завтрак.** Утренний приём пищи с высоким содержанием белка снижает тягу к сладкому вечером на 40–50%.
        2. **Минимум 400 г овощей и фруктов в день.** Клетчатка питает микробиом кишечника и замедляет скачки сахара в крови.
        3. **Не бойтесь полезных жиров.** Омега-3 из рыбы, авокадо, орехи и нерафинированные масла критически важны для мозга и сосудов.
        """)
    with r2:
        st.markdown(
            """
            4. **Пейте достаточно воды.** Ориентируйтесь на жажду и учитывайте уровень активности и погоду.
            5. **Придерживайтесь регулярного режима питания.** Выбирайте сбалансированные блюда и подходящий именно вам график.
            """
        )
# ==============================================================================
# 1. ВКЛАДКА: РАЦИОН ДЛЯ ПОХУДЕНИЯ (РАСШИРЕННЫЙ)
# ==============================================================================
with tab_loss:
    st.header("📉 Персональный рацион для здорового похудения")
    st.write(
        "Укажите ваши параметры — система рассчитает безопасный дефицит калорий (−18% от нормы расхода), "
        "повышенную норму белка для защиты мышц и построит прогноз снижения веса."
    )

    lc1, lc2, lc3 = st.columns(3)
    with lc1:
        l_weight = st.number_input("Ваш вес (кг):", min_value=35.0, max_value=220.0, value=75.0, step=0.5, key="loss_w")
        l_height = st.number_input("Ваш рост (см):", min_value=120, max_value=230, value=175, step=1, key="loss_h")
    with lc2:
        l_age = st.number_input("Ваш возраст (лет):", min_value=18, max_value=100, value=30, step=1, key="loss_a")
        l_gender = st.radio("Ваш пол:", ["Мужской", "Женский"], horizontal=True, key="loss_g")
    with lc3:
        l_activity = st.selectbox("Уровень активности:", [
            "Минимальный (сидячая работа)",
            "Лёгкий (1–3 тренировки в неделю)",
            "Средний (3–5 тренировок в неделю)",
            "Высокий (активный спорт каждый день)"
        ], index=1, key="loss_act")

    if l_gender == "Мужской":
        l_bmr = (10 * l_weight) + (6.25 * l_height) - (5 * l_age) + 5
        min_safe_cal = 1500
    else:
        l_bmr = (10 * l_weight) + (6.25 * l_height) - (5 * l_age) - 161
        min_safe_cal = 1200

    act_multipliers = {
        "Минимальный (сидячая работа)": 1.2,
        "Лёгкий (1–3 тренировки в неделю)": 1.375,
        "Средний (3–5 тренировок в неделю)": 1.55,
        "Высокий (активный спорт каждый день)": 1.725
    }
    l_tdee = l_bmr * act_multipliers[l_activity]
    l_target_cal = max(round(l_tdee * 0.82), min_safe_cal)

    l_protein = round(l_weight * 1.7)
    l_fats = round((l_target_cal * 0.27) / 9)
    l_carbs = max(round((l_target_cal - (l_protein * 4) - (l_fats * 9)) / 4), 50)
    l_water = round(l_weight * 0.032, 1)

    k_loss = l_target_cal / 1650.0

    st.markdown("---")
    lm1, lm2, lm3, lm4, lm5 = st.columns(5)
    lm1.metric("🔥 Норма на похудение", f"{l_target_cal} ккал", f"Расход: {round(l_tdee)} ккал")
    lm2.metric("🥩 Белки в день", f"{l_protein} г", "Защита мышц")
    lm3.metric("🥑 Жиры в день", f"{l_fats} г", "Гормональный баланс")
    lm4.metric("🌾 Углеводы в день", f"{l_carbs} г", "Энергия без срывов")
    lm5.metric("💧 Норма воды", f"{l_water} л", "Ускорение метаболизма")

    st.markdown("---")
    l_col1, l_col2 = st.columns([1.2, 1])

    cal_b = round(l_target_cal * 0.26)
    cal_l = round(l_target_cal * 0.34)
    cal_s = round(l_target_cal * 0.14)
    cal_d = l_target_cal - (cal_b + cal_l + cal_s)

    with l_col1:
        st.subheader(f"🥗 Ваше меню на день (~{l_target_cal} ккал)")
        st.info(
            f"**🍳 Завтрак (~{cal_b} ккал)**\n\n"
            f"Омлет из {max(2, round(2 * k_loss))} яиц и 2 белков со шпинатом и помидорами, "
            f"цельнозерновой хлеб ({round(40 * k_loss)} г), авокадо ({round(45 * k_loss)} г)."
        )
        st.info(
            f"**🍲 Обед (~{cal_l} ккал)**\n\n"
            f"Филе грудки индейки на гриле ({round(160 * k_loss)} г), "
            f"отварная гречка или киноа ({round(150 * k_loss)} г в готовом виде), салат из свежих овощей с оливковым маслом ({round(10 * k_loss)} г)."
        )
        st.info(
            f"**🍏 Перекус (~{cal_s} ккал)**\n\n"
            f"Греческий йогурт 2% ({round(200 * k_loss)} г) с ягодами ({round(80 * k_loss)} г) и миндалём ({max(5, round(10 * k_loss))} г)."
        )
        st.info(
            f"**🐟 Ужин (~{cal_d} ккал)**\n\n"
            f"Запечённая треска или лосось ({round(170 * k_loss)} г) с брокколи и цветной капустой на пару ({round(220 * k_loss)} г)."
        )

    with l_col2:
        st.subheader("📊 Распределение калорий по приёмам пищи")
        loss_df = pd.DataFrame({
            "Приём пищи": ["Завтрак", "Обед", "Перекус", "Ужин"],
            "Калории": [cal_b, cal_l, cal_s, cal_d]
        })
        fig_loss = px.bar(
            loss_df,
            x="Приём пищи",
            y="Калории",
            text="Калории",
            color="Приём пищи",
            title=f"Ваш план калорийности ({l_target_cal} ккал/день)",
            color_discrete_sequence=["#66BB6A", "#2E7D32", "#A5D6A7", "#388E3C"]
        )
        fig_loss.update_traces(textposition="outside")
        fig_loss.update_layout(showlegend=False, height=430, yaxis_range=[0, max(cal_l * 1.3, 400)])
        st.plotly_chart(fig_loss, use_container_width=True, key="loss_meals")

    st.markdown("---")
    l_extra1, l_extra2 = st.columns(2)

    with l_extra1:
        st.subheader("📉 Прогноз здорового снижения веса на 12 недель")
        daily_deficit = max(l_tdee - l_target_cal, 250)
        weekly_loss = (daily_deficit * 7) / 7700.0
        weeks = list(range(0, 13))
        projected_weights = [round(max(l_weight - weekly_loss * w, 45.0), 1) for w in weeks]

        prog_df = pd.DataFrame({
            "Неделя": [f"Нед. {w}" for w in weeks],
            "Ожидаемый вес (кг)": projected_weights
        })
        fig_prog = px.line(
            prog_df,
            x="Неделя",
            y="Ожидаемый вес (кг)",
            markers=True,
            text="Ожидаемый вес (кг)",
            title=f"Темп: ~{weekly_loss:.2f} кг в неделю (без потери мышц)"
        )
        fig_prog.update_traces(textposition="top center", line=dict(color="#2E7D32", width=3))
        fig_prog.update_layout(height=380, yaxis_range=[min(projected_weights) - 2, max(projected_weights) + 2])
        st.plotly_chart(fig_prog, use_container_width=True, key="loss_forecast")

    with l_extra2:
        st.subheader("🔄 Умные замены для снижения калорий без голода")
        swaps_df = pd.DataFrame({
            "Обычный продукт": [
                "Майонез 100 г (620 ккал)",
                "Сладкий латте с сиропом 300 мл (250 ккал)",
                "Свинина жирная 150 г (450 ккал)",
                "Белый батон 100 г (265 ккал)",
                "Картофель фри 150 г (430 ккал)"
            ],
            "Здоровая альтернатива": [
                "Греческий йогурт + горчица 100 г (110 ккал)",
                "Американо с молоком без сахара 300 мл (40 ккал)",
                "Филе бедра индейки без кожи 150 г (210 ккал)",
                "Цельнозерновой хлеб с отрубями 100 г (200 ккал)",
                "Запечённый картофель в специях 150 г (150 ккал)"
            ],
            "Экономия за порцию": [
                "-510 ккал",
                "-210 ккал",
                "-240 ккал",
                "-65 ккал",
                "-280 ккал"
            ]
        })
        st.dataframe(swaps_df, use_container_width=True, hide_index=True)
        st.success("💡 **Совет:** высокий объём овощей и 1.7 г белка на кг веса позволяют худеть комфортно без постоянного чувства голода.")

    st.markdown("---")
    st.subheader("🧠 3 ключевых фактора успешного жиросжигания без откатов")
    lp1, lp2, lp3 = st.columns(3)
    with lp1:
        st.info(
            "**🚶 Бытовая активность (NEAT)**\n\n"
            "Обычная ходьба (8 000–10 000 шагов в день) сжигает больше калорий за неделю, чем 2 изнурительные тренировки, "
            "и при этом не повышает аппетит."
        )
    with lp2:
        st.info(
            "**🥗 Объёмная пища и клетчатка**\n\n"
            "Овощи, зелень, ягоды и нежирный белок растягивают стенки желудка, отправляя в мозг сигнал о насыщении при минимуме калорий."
        )
    with lp3:
        st.info(
            "**⚖️ Почему вес встаёт (эффект плато)**\n\n"
            "Задержка воды из-за соли, стресса или недосыпа может маскировать потерю жира до 1–2 недель. Оценивайте прогресс по замерам талии и среднему весу за неделю."
        )
# ==============================================================================
# 2. ВКЛАДКА: РАЦИОН ДЛЯ НАБОРА МАССЫ (РАСШИРЕННЫЙ)
# ==============================================================================
with tab_gain:
    st.header("📈 Персональный рацион для набора мышечной массы")
    st.write(
        "Укажите ваши параметры — система рассчитает умеренный профицит калорий (+15% к норме расхода) "
        "для роста мышц с минимумом жира и покажет прогноз прогресса."
    )

    gc1, gc2, gc3 = st.columns(3)
    with gc1:
        g_weight = st.number_input("Ваш вес (кг):", min_value=35.0, max_value=220.0, value=70.0, step=0.5, key="gain_w")
        g_height = st.number_input("Ваш рост (см):", min_value=120, max_value=230, value=178, step=1, key="gain_h")
    with gc2:
        g_age = st.number_input("Ваш возраст (лет):", min_value=18, max_value=100, value=25, step=1, key="gain_a")
        g_gender = st.radio("Ваш пол:", ["Мужской", "Женский"], horizontal=True, key="gain_g")
    with gc3:
        g_activity = st.selectbox("Уровень активности:", [
            "Минимальный (сидячая работа)",
            "Лёгкий (1–3 тренировки в неделю)",
            "Средний (3–5 тренировок в неделю)",
            "Высокий (активный спорт каждый день)"
        ], index=2, key="gain_act")

    if g_gender == "Мужской":
        g_bmr = (10 * g_weight) + (6.25 * g_height) - (5 * g_age) + 5
    else:
        g_bmr = (10 * g_weight) + (6.25 * g_height) - (5 * g_age) - 161

    act_multipliers_g = {
        "Минимальный (сидячая работа)": 1.2,
        "Лёгкий (1–3 тренировки в неделю)": 1.375,
        "Средний (3–5 тренировок в неделю)": 1.55,
        "Высокий (активный спорт каждый день)": 1.725
    }
    g_tdee = g_bmr * act_multipliers_g[g_activity]
    g_target_cal = round(g_tdee * 1.15)

    g_protein = round(g_weight * 1.9)
    g_fats = round((g_target_cal * 0.25) / 9)
    g_carbs = round((g_target_cal - (g_protein * 4) - (g_fats * 9)) / 4)
    g_water = round(g_weight * 0.035, 1)

    k_gain = g_target_cal / 2750.0

    st.markdown("---")
    gm1, gm2, gm3, gm4, gm5 = st.columns(5)
    gm1.metric("🔥 Норма на набор", f"{g_target_cal} ккал", f"Профицит: +{g_target_cal - round(g_tdee)} ккал")
    gm2.metric("🥩 Белки в день", f"{g_protein} г", "Строительный материал")
    gm3.metric("🥑 Жиры в день", f"{g_fats} г", "Восстановление")
    gm4.metric("🌾 Углеводы в день", f"{g_carbs} г", "Энергия для роста")
    gm5.metric("💧 Норма воды", f"{g_water} л", "Транспорт нутриентов")

    st.markdown("---")
    g_col1, g_col2 = st.columns([1.2, 1])

    g_cal_b = round(g_target_cal * 0.25)
    g_cal_l = round(g_target_cal * 0.31)
    g_cal_s = round(g_target_cal * 0.17)
    g_cal_d = g_target_cal - (g_cal_b + g_cal_l + g_cal_s)

    with g_col1:
        st.subheader(f"🥩 Ваше меню на день (~{g_target_cal} ккал)")
        st.warning(
            f"**🥣 Завтрак (~{g_cal_b} ккал)**\n\n"
            f"Овсяная каша ({round(80 * k_gain)} г сухой крупы) на молоке с бананом ({round(120 * k_gain)} г) "
            f"и арахисовой пастой ({round(15 * k_gain)} г) + {max(2, round(3 * k_gain))} варёных яйца."
        )
        st.warning(
            f"**🍝 Обед (~{g_cal_l} ккал)**\n\n"
            f"Паста из твёрдых сортов пшеницы ({round(220 * k_gain)} г готовой) с говяжьим фаршем или курицей ({round(180 * k_gain)} г) в томатном соусе и овощами."
        )
        st.warning(
            f"**🥤 Полдник / После тренировки (~{g_cal_s} ккал)**\n\n"
            f"Творог 5% ({round(200 * k_gain)} г) с мёдом ({round(15 * k_gain)} г) и бананом ({round(100 * k_gain)} г)."
        )
        st.warning(
            f"**🍗 Ужин (~{g_cal_d} ккал)**\n\n"
            f"Запечённый лосось или бедро индейки ({round(200 * k_gain)} г) с бурым рисом ({round(180 * k_gain)} г готового) и овощным салатом."
        )

    with g_col2:
        st.subheader("📊 Соотношение ваших БЖУ в граммах")
        gain_df = pd.DataFrame({
            "Макронутриент": [f"Углеводы ({g_carbs} г)", f"Белки ({g_protein} г)", f"Жиры ({g_fats} г)"],
            "Граммы в день": [g_carbs, g_protein, g_fats]
        })
        fig_gain = px.pie(
            gain_df,
            values="Граммы в день",
            names="Макронутриент",
            hole=0.42,
            title=f"Баланс нутриентов ({g_target_cal} ккал/день)",
            color_discrete_sequence=["#FFA726", "#EF5350", "#42A5F5"]
        )
        fig_gain.update_traces(textinfo="label+percent", textposition="inside")
        fig_gain.update_layout(showlegend=False, height=430)
        st.plotly_chart(fig_gain, use_container_width=True, key="gain_pie")

    st.markdown("---")
    g_extra1, g_extra2 = st.columns(2)

    with g_extra1:
        st.subheader("📈 Прогноз качественного набора массы на 12 недель")
        daily_surplus = g_target_cal - g_tdee
        weekly_gain = (daily_surplus * 7) / 7700.0
        g_weeks = list(range(0, 13))
        g_proj_weights = [round(g_weight + weekly_gain * w, 1) for w in g_weeks]

        g_prog_df = pd.DataFrame({
            "Неделя": [f"Нед. {w}" for w in g_weeks],
            "Ожидаемый вес (кг)": g_proj_weights
        })
        fig_g_prog = px.line(
            g_prog_df,
            x="Неделя",
            y="Ожидаемый вес (кг)",
            markers=True,
            text="Ожидаемый вес (кг)",
            title=f"Плавный рост: ~+{weekly_gain:.2f} кг в неделю (минимум жира)"
        )
        fig_g_prog.update_traces(textposition="top center", line=dict(color="#EF6C00", width=3))
        fig_g_prog.update_layout(height=380, yaxis_range=[min(g_proj_weights) - 1.5, max(g_proj_weights) + 2])
        st.plotly_chart(fig_g_prog, use_container_width=True, key="gain_forecast")

    with g_extra2:
        st.subheader("⚡ Питание вокруг тренировки (тайминг)")
        timing_df = pd.DataFrame({
            "Этап": [
                "За 1.5–2 часа ДО тренировки",
                "Во время тренировки",
                "В течение 1–2 часов ПОСЛЕ",
                "Перед сном (за 1 час)"
            ],
            "Цель": [
                "Запас гликогена и защита от катаболизма",
                "Поддержание водно-солевого баланса",
                "Запуск синтеза мышечного белка",
                "Медленное питание мышц ночью"
            ],
            "Пример приёма": [
                "Гречка / рис + куриная грудка и овощи (~450 ккал)",
                "Чистая вода (500–700 мл)",
                "Творог / омлет / рыба + банан или крупа (~400 ккал)",
                "Творог 5% или натуральный греческий йогурт (~220 ккал)"
            ]
        })
        st.dataframe(timing_df, use_container_width=True, hide_index=True)
        st.info("💡 **Важно:** мышцы растут не во время тренировки, а во время восстановления и сна при достатке белка и калорий.")

    st.markdown("---")
    st.subheader("🏋️ Условия качественного роста мышц без лишнего жира")
    gp1, gp2, gp3 = st.columns(3)
    with gp1:
        st.warning(
            "**📈 Прогрессия нагрузок**\n\n"
            "Профицит калорий работает на мышцы только при регулярных силовых стимулах — постепенном увеличении рабочих весов или повторений."
        )
    with gp2:
        st.warning(
            "**😴 Сон 7.5–9 часов**\n\n"
            "До 70% суточного гормона роста вырабатывается в фазе глубокого сна. Недосып направляет лишние калории в жировую ткань вместо мышц."
        )
    with gp3:
        st.warning(
            "**🍚 Углеводы — защита белка**\n\n"
            "При достатке сложных углеводов организм использует для энергии гликоген, а не расщепляет ценные аминокислоты на топливо."
        )
# ==============================================================================
# 3. ВКЛАДКА: КАЛЬКУЛЯТОР БЕЛКА (РАСШИРЕННЫЙ)
# ==============================================================================
with tab_calc:
    st.header("🧮 Персональный калькулятор дневной нормы белка")
    st.write("Введите ваши параметры, чтобы узнать оптимальное количество белка в день с учётом роста, веса, возраста, активности и цели.")

    in_col1, in_col2 = st.columns(2)
    with in_col1:
        weight = st.number_input("Ваш текущий вес (кг):", min_value=30.0, max_value=220.0, value=70.0, step=0.5, key="calc_w")
        height = st.number_input("Ваш рост (см):", min_value=120, max_value=230, value=175, step=1, key="calc_h")
        age = st.number_input("Ваш возраст (лет):", min_value=14, max_value=100, value=28, step=1, key="calc_a")

    with in_col2:
        gender = st.radio("Пол:", ["Мужской", "Женский"], horizontal=True, key="calc_g")
        activity = st.selectbox("Уровень физической активности:", [
            "Минимальный (сидячий образ жизни, без тренировок)",
            "Лёгкий (фитнес / прогулки 1-3 раза в неделю)",
            "Средний (силовые или кардио 3-5 раз в неделю)",
            "Высокий (интенсивный спорт каждый день)"
        ], index=1, key="calc_act")
        goal = st.selectbox("Главная цель:", [
            "Поддержание здоровья и формы",
            "Похудение (сохранение мышц на дефиците)",
            "Набор мышечной массы"
        ], key="calc_goal")

    height_m = height / 100
    bmi = weight / (height_m ** 2)
    if bmi > 28:
        ideal_weight = 24 * (height_m ** 2)
        calc_weight = ideal_weight + 0.25 * (weight - ideal_weight)
    else:
        calc_weight = weight

    coeff = 1.2
    if "Лёгкий" in activity:
        coeff += 0.2
    elif "Средний" in activity:
        coeff += 0.35
    elif "Высокий" in activity:
        coeff += 0.5

    if "Похудение" in goal:
        coeff += 0.3
    elif "Набор" in goal:
        coeff += 0.4

    if gender == "Женский":
        coeff -= 0.1

    age_note = "В вашем возрасте усвоение белка находится на оптимальном уровне."
    if age >= 50:
        coeff *= 1.12
        age_note = "После 50 лет снижается чувствительность мышц к аминокислотам, поэтому норма увеличена на 12% для защиты от потери мышечной массы."
    elif age < 21:
        coeff *= 1.05
        age_note = "В молодом возрасте организм активно растёт и восстанавливается, поэтому заложен небольшой запас (+5%)."

    daily_protein = round(calc_weight * coeff)
    min_protein = round(daily_protein * 0.9)
    max_protein = round(daily_protein * 1.1)
    per_meal = round(daily_protein / 3.5)

    st.markdown("---")

    res1, res2, res3, res4 = st.columns(4)
    res1.metric("🎯 Ваша норма белка в день", f"{daily_protein} г", f"Диапазон: {min_protein}-{max_protein} г")
    res2.metric("🍽️ Оптимально за 1 приём", f"~{per_meal} г", "При 3-4 приёмах пищи")
    res3.metric("⚖️ Индекс массы тела (ИМТ)", f"{bmi:.1f}", "Учтён в формуле расчёта")
    res4.metric("🔥 Калорийность из белка", f"{daily_protein * 4} ккал", f"{round(coeff, 2)} г на 1 кг веса")

    st.info(f"💡 **Учёт возраста ({age} лет):** {age_note}")

    g_chart1, g_chart2 = st.columns(2)

    with g_chart1:
        comp_df = pd.DataFrame({
            "Уровень потребления": [
                "Минимум ВОЗ (чтобы не болеть)",
                "Средний рацион обычного человека",
                "ВАША ИНДИВИДУАЛЬНАЯ НОРМА"
            ],
            "Грамм белка в день": [round(calc_weight * 0.8), round(calc_weight * 1.0), daily_protein]
        })
        fig_comp = px.bar(
            comp_df,
            x="Уровень потребления",
            y="Грамм белка в день",
            text="Грамм белка в день",
            color="Уровень потребления",
            title="📊 Сравнение вашей нормы с базовыми показателями",
            color_discrete_sequence=["#B0BEC5", "#90CAF9", "#2E7D32"]
        )
        fig_comp.update_traces(textposition="outside")
        fig_comp.update_layout(showlegend=False, height=380, yaxis_range=[0, max(daily_protein * 1.3, 120)])
        st.plotly_chart(fig_comp, use_container_width=True, key="calc_comp")

    with g_chart2:
        sources_df = pd.DataFrame({
            "Продукт (на 100 г)": [
                "Чечевица / нут (сухие)",
                "Куриная грудка / индейка",
                "Тунец / горбуша",
                "Говядина постная",
                "Творог 5%",
                "Тофу плотный",
                "Яйца куриные (2 шт)"
            ],
            "Белок (г)": [24, 23, 21, 20, 18, 16, 13]
        })
        fig_sources = px.bar(
            sources_df,
            x="Белок (г)",
            y="Продукт (на 100 г)",
            orientation="h",
            text="Белок (г)",
            title="🥩 Топ продуктов для набора вашей нормы (на 100 г)",
            color="Белок (г)",
            color_continuous_scale="Tealgrn"
        )
        fig_sources.update_traces(textposition="outside")
        fig_sources.update_layout(
            showlegend=False,
            coloraxis_showscale=False,
            height=380,
            xaxis_range=[0, 30],
            yaxis=dict(autorange="reversed")
        )
        st.plotly_chart(fig_sources, use_container_width=True, key="calc_sources")

    st.markdown("---")
    st.subheader("⏱️ Как правильно распределять белок в течение дня?")

    dist_col1, dist_col2 = st.columns([1.1, 1])

    with dist_col1:
        p_b = round(daily_protein * 0.28)
        p_l = round(daily_protein * 0.34)
        p_s = round(daily_protein * 0.13)
        p_d = daily_protein - (p_b + p_l + p_s)

        meal_prot_df = pd.DataFrame({
            "Приём пищи": ["Завтрак (28%)", "Обед (34%)", "Перекус (13%)", "Ужин (25%)"],
            "Рекомендуемый белок (г)": [p_b, p_l, p_s, p_d]
        })
        fig_meal_prot = px.bar(
            meal_prot_df,
            x="Приём пищи",
            y="Рекомендуемый белок (г)",
            text="Рекомендуемый белок (г)",
            color="Приём пищи",
            title=f"Ваш идеальный график белка ({daily_protein} г за день)",
            color_discrete_sequence=["#4CAF50", "#2E7D32", "#81C784", "#388E3C"]
        )
        fig_meal_prot.update_traces(textposition="outside")
        fig_meal_prot.update_layout(showlegend=False, height=370, yaxis_range=[0, max(p_l * 1.35, 45)])
        st.plotly_chart(fig_meal_prot, use_container_width=True, key="calc_dist")

    with dist_col2:
        st.markdown(
            "* **Распределяйте белок равномерно.** Организм эффективнее всего использует белок для восстановления тканей, когда вы получаете по **25-40 г белка за каждый основной приём пищи** (завтрак, обед, ужин), а не съедаете всю норму за один раз вечером.\n"
            "* **Сочетайте животные и растительные источники.** Животный белок (мясо, рыба, яйца, молочные продукты) содержит полный набор незаменимых аминокислот, а растительный (бобовые, крупы, орехи, тофу) обогащает рацион клетчаткой и витаминами.\n"
            "* **Не забывайте о воде и овощах.** При увеличении доли белка в рационе важно пить достаточно чистой воды и добавлять свежие овощи или зелень к каждому приёму пищи для комфортного пищеварения.\n"
            "* **Регулярность важнее идеальных цифр.** Отклонение в пределах **+-10-15 г** от вашей дневной нормы абсолютно нормально - ориентируйтесь на средний показатель за неделю."
        )

    st.markdown("---")
    st.subheader("🧬 Важные факты об аминокислотах и популярные мифы")
    m1, m2 = st.columns(2)
    with m1:
        st.success(
            "**🔑 Незаменимые аминокислоты и лейцин**\n\n"
            "Из 20 аминокислот **9 являются незаменимыми** - организм не умеет синтезировать их сам и получает только с пищей. "
            "Главная из них для запуска восстановления мышц - **лейцин** (его много в яйцах, твороге, рыбе и птице)."
        )
    with m2:
        st.info(
            "**✅ Разбор мифа: «За один раз усваивается только 30 г белка»**\n\n"
            "На самом деле организм усваивает весь съеденный белок, просто переваривает большую порцию дольше. "
            "Однако деление на 3-4 приёма по 25-40 г эффективнее стимулирует обновление мышц в течение суток."
        )
# ==============================================================================
# ОБЩИЙ ПОДВАЛ САЙТА (ОТОБРАЖАЕТСЯ В КОНЦЕ ВСЕХ ВКЛАДОК)
# ==============================================================================
st.markdown("---")
st.subheader("📚 Полезные источники и проверенные сайты о здоровом питании")

link_col1, link_col2 = st.columns(2)

with link_col1:
    st.markdown(
        "* [Здоровое питание (Роспотребнадзор)](https://здоровое-питание.рф/) - официальный портал с рекомендациями диетологов, статьями и рецептами.\n"
        "* [Так здорово (Минздрав РФ)](https://takzdorovo.ru) - материалы о профилактике заболеваний, режиме дня и сбалансированном рационе.\n"
        "* [Всемирная организация здравоохранения (ВОЗ)](https://who.int) - базовые научные нормы потребления нутриентов, соли и сахара."
    )

with link_col2:
    st.markdown(
        "* [Гарвардская школа общественного здравоохранения](https://harvard.edu) - первоисточник концепции «Тарелки здорового питания».\n"
        "* [База данных продуктов USDA FoodData Central](https://usda.gov) - крупнейший мировой справочник точного содержания белков, жиров, углеводов и витаминов.\n"
        "* [PubMed (Национальная медицинская библиотека США)](https://nih.gov) - база научных исследований по спортивной физиологии, белковому обмену и метаболизму."
    )

st.caption("CalorieCraft - информационно-образовательный проект. Расчёты носят рекомендательный характер.")
