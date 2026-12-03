import streamlit as st
import pandas as pd
import sqlite3
import re
import plotly.express as px
import unicodedata
from datetime import date, timedelta
st.set_page_config(
page_title="食事栄養管理アプリ",
page_icon="🥗",
layout="wide"
)

st.title("🥗 食事・栄養管理アプリ")

st.write(
"食べたものを文章で入力するだけで、"
"栄養素を自動計算します。"
)
st.write("登録できる食品は次の通りです。白米（g）、鶏むね肉(g)、卵(個)、納豆(パック)、牛乳(ml)、鮭(g)、豚ロース(g)、豆腐(g)、バナナ(本)、食パン(枚)、ブロッコリー(g)、ヨーグルト(g)、トースト(枚)、目玉焼き(個)、牛丼(人前)、カレーライス(人前)、オムライス(人前)、親子丼(人前)、生姜焼き(人前)、から揚げ(人前)、ハンバーグ(人前)、チャーハン(人前)、鶏むね肉の照り焼き(人前)、サラダチキン(g)、カット野菜(g)、チンジャオロース(g)、白身フライ(切)、オクラ(g)、春巻き(本)")
st.divider()
food_data = {

"白米": {
    "unit": "g",
    "protein": 2.5,
    "fat": 0.3,
    "carbs": 37.1,
    "calories": 156
},

"鶏むね肉": {
    "unit": "g",
    "protein": 23.3,
    "fat": 1.9,
    "carbs": 0,
    "calories": 116
},

"卵": {
    "unit": "個",
    "protein": 6.1,
    "fat": 5.1,
    "carbs": 0.2,
    "calories": 71
},

"納豆": {
    "unit": "パック",
    "protein": 8.3,
    "fat": 5.0,
    "carbs": 6.1,
    "calories": 95
},

"牛乳": {
    "unit": "ml",
    "protein": 3.3,
    "fat": 3.8,
    "carbs": 4.8,
    "calories": 61
},

"鮭": {
    "unit": "g",
    "protein": 22.3,
    "fat": 4.1,
    "carbs": 0.1,
    "calories": 124
},

"豚ロース": {
    "unit": "g",
    "protein": 22.7,
    "fat": 5.6,
    "carbs": 0.3,
    "calories": 140
},

"豆腐": {
    "unit": "g",
    "protein": 7.0,
    "fat": 4.9,
    "carbs": 1.5,
    "calories": 73
},

"バナナ": {
    "unit": "本",
    "protein": 1.1,
    "fat": 0.2,
    "carbs": 22.5,
    "calories": 93
},

"食パン": {
    "unit": "枚",
    "protein": 5.3,
    "fat": 2.5,
    "carbs": 27.8,
    "calories": 149
},

"ブロッコリー": {
    "unit": "g",
    "protein": 5.4,
    "fat": 0.6,
    "carbs": 6.6,
    "calories": 37
},

"ヨーグルト": {
    "unit": "g",
    "protein": 3.6,
    "fat": 3.0,
    "carbs": 4.9,
    "calories": 56
},

"トースト": {
    "unit": "枚",
    "protein": 5.3,
    "fat": 2.5,
    "carbs": 27.8,
    "calories": 149
},

"目玉焼き": {
    "unit": "個",
    "protein": 6.5,
    "fat": 7.0,
    "carbs": 0.2,
    "calories": 94
},

"牛丼": {
    "unit": "人前",
    "protein": 20.0,
    "fat": 20.0,
    "carbs": 100.0,
    "calories": 650
},

"カレーライス": {
    "unit": "人前",
    "protein": 15.0,
    "fat": 20.0,
    "carbs": 110.0,
    "calories": 700
},

"オムライス": {
    "unit": "人前",
    "protein": 20.0,
    "fat": 25.0,
    "carbs": 90.0,
    "calories": 650
},

"親子丼": {
    "unit": "人前",
    "protein": 25.0,
    "fat": 18.0,
    "carbs": 95.0,
    "calories": 650
},

"生姜焼き": {
    "unit": "人前",
    "protein": 25.0,
    "fat": 20.0,
    "carbs": 15.0,
    "calories": 350
},

"唐揚げ": {
    "unit": "個",
    "protein": 5.0,
    "fat": 4.5,
    "carbs": 3.5,
    "calories": 75
},

"ハンバーグ": {
    "unit": "人前",
    "protein": 25.0,
    "fat": 25.0,
    "carbs": 15.0,
    "calories": 400
},

"ラーメン": {
    "unit": "人前",
    "protein": 20.0,
    "fat": 15.0,
    "carbs": 75.0,
    "calories": 500
},

"チャーハン": {
    "unit": "人前",
    "protein": 12.0,
    "fat": 18.0,
    "carbs": 80.0,
    "calories": 550
},

"鶏むね肉の照り焼き": {
    "unit": "人前",
    "protein": 35.0,
    "fat": 10.0,
    "carbs": 12.0,
    "calories": 280
},
"サラダチキン": {
    "unit": "g",
    "protein": 24.1,
    "fat": 1.2,
    "carbs": 0.2,
    "calories": 113
},
"カット野菜": {
    "unit": "g",
    "protein": 1.2,
    "fat": 0.2,
    "carbs": 4.5,
    "calories": 20
},
"チンジャオロース": {
    "unit": "g",
    "protein": 8.0,
    "fat": 10.0,
    "carbs": 6.0,
    "calories": 150
},

"白身フライ": {
    "unit": "切",
    "protein": 10.0,
    "fat": 9.0,
    "carbs": 12.0,
    "calories": 170
},

"オクラ": {
    "unit": "g",
    "protein": 2.1,
    "fat": 0.2,
    "carbs": 6.6,
    "calories": 26
},

"春巻き": {
    "unit": "本",
    "protein": 4.0,
    "fat": 8.0,
    "carbs": 13.0,
    "calories": 140
},
}
DB_NAME = "meal_history.db"

def get_connection():

    return sqlite3.connect(DB_NAME)

def create_database():

    conn = get_connection()

    conn.execute("""
       CREATE TABLE IF NOT EXISTS meals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        meal_date TEXT,
        meal_type TEXT,
        food_name TEXT,
        amount TEXT,
        calories REAL,
        protein REAL,
        fat REAL,
        carbs REAL
    )
""")

    conn.commit()
    conn.close()

create_database()
def calculate_nutrition(name, amount):

    data = food_data[name]

    ratio = amount

# g・ml単位の場合は100で割る
    if data["unit"] in ["g", "ml"]:
       ratio = amount / 100

    return {

    "食品名": name,

    "摂取量": f"{amount:g}{data['unit']}",

    "タンパク質": data["protein"] * ratio,

    "脂質": data["fat"] * ratio,

    "炭水化物": data["carbs"] * ratio,

    "カロリー": data["calories"] * ratio

}
def analyze_food(text):
    text = unicodedata.normalize("NFKC", text)
    results = []

    # 長い食品名から検索する
    names = sorted(
        food_data.keys(),
        key=len,
        reverse=True
    )

    for name in names:

        pattern = (
            re.escape(name)
            + r"\s*(\d+(?:\.\d+)?)?\s*"
            + r"(g|ｇ|ml|個|つ|枚|本|パック|人前)?"
        )

        matches = list(re.finditer(pattern, text))

        for match in matches:

            # 数量が省略されていたら1単位
            amount_text = match.group(1)
            unit_text = match.group(2)

            amount = (
                float(amount_text)
                if amount_text
                else 1.0
            )

            expected_unit = food_data[name]["unit"]

            # 入力された単位が登録単位と違う場合は除外
            if unit_text:

                unit_alias = {
   
                    "g": "g",
                    "ml": "ml",
                    "個": "個",
                    "つ": "個",
                    "枚": "枚",
                    "本": "本",
                    "パック": "パック",
                    "人前": "人前"
                }

                

                unit_text = unit_alias.get(
                    unit_text,
                    unit_text
                )

                if unit_text != expected_unit:
                    continue

            # すでに認識した食品と重複しないようにする
            start = match.start()
            end = match.end()

            if any(
                start < r["end"] and end > r["start"]
                for r in results
            ):
                continue

            nutrition = calculate_nutrition(
                name,
                amount
            )

            nutrition["start"] = start
            nutrition["end"] = end

            results.append(nutrition)

    return results
def save_meals(meals, selected_date, meal_type):

    conn = get_connection()

    for meal in meals:

        conn.execute("""
            INSERT INTO meals (
            meal_date,
            meal_type,
            food_name,
            amount,
            calories,
            protein,
            fat,
            carbs
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        str(selected_date),
        meal_type,
        meal["食品名"],
        meal["摂取量"],
        meal["カロリー"],
        meal["タンパク質"],
        meal["脂質"],
        meal["炭水化物"]
    ))

    conn.commit()
    conn.close()
def load_meals():

    conn = get_connection()

    df = pd.read_sql_query(
    "SELECT * FROM meals ORDER BY meal_date DESC",
    conn
    )

    conn.close()

    return df
menu = st.sidebar.radio(
"メニュー",
[
"食事を記録する",
"食事履歴",
"栄養素の比較"
]
)
if menu == "食事を記録する":

   st.header("🍚 食事を記録する")

selected_date = st.date_input(
    "食事をした日付",
    value=date.today()
)

meal_type = st.selectbox(
    "食事の種類",
    ["朝食", "昼食", "夕食", "間食"]
)

food_text = st.text_area(
    "食べたものを入力してください",
    placeholder=
    "例：トースト2枚と目玉焼き、牛乳200ml",
    height=120
)

st.caption(
    "登録済みの食品・料理名を含めて入力してください。"
)

if st.button("栄養素を計算する"):

    if not food_text.strip():

        st.warning("食事内容を入力してください。")

    else:

        results = analyze_food(food_text)

        if results:

            st.session_state["results"] = results

            st.session_state["selected_date"] = selected_date

            st.session_state["meal_type"] = meal_type

            st.success("食品を認識しました！")

        else:

            st.error(
                "食品を認識できませんでした。"
                "登録されている食品名を使ってください。"
            )

if "results" in st.session_state:

    st.subheader("📋 分析結果")

    result_df = pd.DataFrame(
        st.session_state["results"]
    )

    display_df = result_df[
        [
            "食品名",
            "摂取量",
            "タンパク質",
            "脂質",
            "炭水化物",
            "カロリー"
        ]
    ]

    st.dataframe(
        display_df.round(1),
        use_container_width=True
    )

    st.subheader("栄養素の合計")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "タンパク質",
        f"{result_df['タンパク質'].sum():.1f}g"
    )

    col2.metric(
        "脂質",
        f"{result_df['脂質'].sum():.1f}g"
    )

    col3.metric(
        "炭水化物",
        f"{result_df['炭水化物'].sum():.1f}g"
    )

    col4.metric(
        "カロリー",
        f"{result_df['カロリー'].sum():.0f}kcal"
    )

    st.caption(
        "※登録された食品データに基づく概算値です。"
    )

    if st.button("この内容を保存する"):

        save_meals(
            st.session_state["results"],
            st.session_state["selected_date"],
            st.session_state["meal_type"]
        )

        del st.session_state["results"]

        st.success("食事履歴に保存しました！")

        st.rerun()
elif menu == "栄養素の比較":

    st.header("📈 栄養素の比較")

    df = load_meals()

    if df.empty:

        st.info("比較できる食事履歴がありません。")

    else:

        daily = df.groupby("meal_date").agg({
            "calories": "sum",
            "protein": "sum",
            "fat": "sum",
            "carbs": "sum"
    }).reset_index()

    daily["meal_date"] = pd.to_datetime(
        daily["meal_date"]
    )

    daily = daily.sort_values("meal_date")

    st.subheader("比較期間")

    min_date = daily["meal_date"].min().date()

    max_date = daily["meal_date"].max().date()

    start_date = st.date_input(
        "開始日",
        value=max(
            min_date,
            max_date - timedelta(days=6)
        ),
        min_value=min_date,
        max_value=max_date
    )

    end_date = st.date_input(
        "終了日",
        value=max_date,
        min_value=min_date,
        max_value=max_date
    )

    if start_date > end_date:

        st.error("日付の設定を確認してください。")

    else:

        filtered = daily[
            (daily["meal_date"].dt.date >= start_date)
            &
            (daily["meal_date"].dt.date <= end_date)
        ].copy()

        if not filtered.empty:

            nutrient = st.selectbox(
                "比較する栄養素",
                [
                    "カロリー",
                    "タンパク質",
                    "脂質",
                    "炭水化物"
                ]
            )

            column_map = {

                "カロリー": "calories",

                "タンパク質": "protein",

                "脂質": "fat",

                "炭水化物": "carbs"

            }

            unit_map = {

                "カロリー": "kcal",

                "タンパク質": "g",

                "脂質": "g",

                "炭水化物": "g"

            }

            column = column_map[nutrient]

            fig = px.line(
                filtered,
                x="meal_date",
                y=column,
                markers=True,
                title=f"日ごとの{nutrient}摂取量"
            )

            fig.update_layout(
                xaxis_title="日付",
                yaxis_title=unit_map[nutrient]
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.subheader("日ごとの栄養素一覧")

            display_df = filtered.rename(
                columns={

                    "meal_date": "日付",

                    "calories": "カロリー(kcal)",

                    "protein": "タンパク質(g)",

                    "fat": "脂質(g)",

                    "carbs": "炭水化物(g)"

                }
            )

            st.dataframe(
                display_df.round(1),
                use_container_width=True
            )

            st.subheader("期間中の1日平均")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "カロリー",
                f"{filtered['calories'].mean():.0f}kcal"
            )

            col2.metric(
                "タンパク質",
                f"{filtered['protein'].mean():.1f}g"
            )

            col3.metric(
                "脂質",
                f"{filtered['fat'].mean():.1f}g"
            )

            col4.metric(
                "炭水化物",
                f"{filtered['carbs'].mean():.1f}g"
            )

st.divider()

st.caption(
"食事・栄養管理アプリ | 栄養素は登録データに基づく推定値です。"
)