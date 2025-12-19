import streamlit as st
import pandas as pd
import numpy as np



df = pd.read_csv('sustainable_waste_management_dataset_2024.csv')

st.write(df)



import streamlit as st
import pandas as pd


df = pd.read_csv("sustainable_waste_management_dataset_2024.csv")

st.title("ปริมาณขยะรวมแยกตามพื้นที่ (ปี 2024)")


area_summary = df.groupby("area", as_index=False)["waste_kg"].sum()


st.vega_lite_chart(
    area_summary,
    {
        "mark": {
            "type": "bar",
            "cornerRadiusTopLeft": 6,
            "cornerRadiusTopRight": 6
        },
        "encoding": {
            "x": {
                "field": "area",
                "type": "nominal",
                "title": "พื้นที่",
                "axis": {"labelAngle": -30}
            },
            "y": {
                "field": "waste_kg",
                "type": "quantitative",
                "<h1>title": "ปริมาณขยะรวม (กิโลกรัม)</h1>"
            },
            "color": {
                "field": "area",
                "type": "nominal",
                "legend": None
            },
            "tooltip": [
                {"field": "area", "type": "nominal", "title": "พื้นที่"},
                {"field": "waste_kg", "type": "quantitative", "title": "ขยะ (กก.)"}
            ]
        }
    },
    use_container_width=True
)

st.markdown("<h1>ปริมาณขยะรีไซเคิลแยกตามพื้นที่</h1>", unsafe_allow_html=True)


df = pd.read_csv("sustainable_waste_management_dataset_2024.csv")


recycle_summary = (
    df.groupby("area", as_index=False)["recycled_kg"]
      .sum()
)


st.vega_lite_chart(
    recycle_summary,
    {
        "mark": {
            "type": "bar",
            "cornerRadiusTopLeft": 6,
            "cornerRadiusTopRight": 6
        },
        "encoding": {
            "x": {
                "field": "area",
                "type": "nominal",
                "title": "พื้นที่",
                "axis": {
                    "labelAngle": -30,
                    "labelFontSize": 14,
                    "titleFontSize": 16
                }
            },
            "y": {
                "field": "recycled_kg",
                "type": "quantitative",
                "title": "ปริมาณขยะรีไซเคิล (กิโลกรัม)",
                "axis": {
                    "labelFontSize": 14,
                    "titleFontSize": 16
                }
            },
            "tooltip": [
                {"field": "area", "type": "nominal", "title": "พื้นที่"},
                {
                    "field": "recycled_kg",
                    "type": "quantitative",
                    "title": "รีไซเคิล (กก.)",
                    "format": ",.0f"
                }
            ],
            "color": {
                "field": "area",
                "type": "nominal",
                "legend": None
            }
        },
        "config": {
            "view": {"stroke": "transparent"}
        }
    },
    use_container_width=True
)



