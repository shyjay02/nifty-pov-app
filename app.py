import streamlit as st
import pandas as pd
import numpy as np

def calculate_cpr(high, low, close):
    pivot = (high + low + close) / 3
    bc = (high + low) / 2
    tc = pivot - (bc - pivot)
    width = abs(tc - bc)
    if width < 25:
        width_cat = "Narrow"
    elif width > 45:
        width_cat = "Wide"
    else:
        width_cat = "Medium"
    return pivot, tc, bc, width, width_cat

def camarilla_levels(high, low, close):
    h4 = close + (high - low) * 1.1 / 2
    h5 = close + (high - low) * 1.1
    l4 = close - (high - low) * 1.1 / 2
    l5 = close - (high - low) * 1.1
    return h4, h5, l4, l5

def close_position(close, high, low):
    thresh_high = low + 0.85 * (high - low)
    thresh_low = low + 0.15 * (high - low)
    if close >= thresh_high:
        return "High Close"
    elif close <= thresh_low:
        return "Low Close"
    else:
        return "Mid Close"

def cpr_vs_pdh_pdl(pivot, pdh, pdl):
    if pdl <= pivot <= pdh:
        return "CPR Inside Previous Day Range"
    elif pivot > pdh:
        return "CPR Above PDH"
    else:
        return "CPR Below PDL"

def generate_pov(close_pos, cpr_relation, width_cat, candle_pattern, pred_range):
    close_text = {
        "High Close": "Market closed in the upper quadrant, indicating sustained buying pressure.",
        "Mid Close": "Market closed in the middle zone, reflecting balanced flows.",
        "Low Close": "Market closed in the lower quadrant, showing persistent selling pressure."
    }[close_pos]

    cpr_text = {
        "CPR Inside Previous Day Range": "The CPR lies within the prior day’s range, suggesting a controlled session.",
        "CPR Above PDH": "The CPR is above PDH, indicating a bullish breakout bias.",
        "CPR Below PDL": "The CPR is below PDL, signalling a bearish breakdown risk."
    }[cpr_relation]

    width_text = {
        "Narrow": "A narrow CPR indicates high trend potential.",
        "Medium": "A medium CPR width suggests balanced volatility.",
        "Wide": "A wide CPR signals controlled, range-bound behaviour."
    }[width_cat]

    if cpr_relation == "CPR Above PDH":
        bias = "Strong Bullish"
    elif cpr_relation == "CPR Below PDL":
        bias = "Strong Bearish"
    elif close_pos == "High Close":
        bias = "Moderately Bullish"
    elif close_pos == "Low Close":
        bias = "Moderately Bearish"
    else:
        bias = "Neutral/Sideways"

    return (
        f"Advanced POV: {close_text} {cpr_text} {width_text} "
        f"Candle pattern: {candle_pattern}. Predicted range: {pred_range}. "
        f"Overall intraday outlook: **{bias}**."
    )

st.title("📈 NIFTY OHLC Auto Analysis – POV Generator")

open_price = st.number_input("Open", format="%.2f")
high_price = st.number_input("High", format="%.2f")
low_price = st.number_input("Low", format="%.2f")
close_price = st.number_input("Close", format="%.2f")

pdh = st.number_input("Previous Day High (PDH)", format="%.2f")
pdl = st.number_input("Previous Day Low (PDL)", format="%.2f")

candle_pattern = st.text_input("Candlestick Pattern")
pred_range = st.text_input("Predicted Range")

if st.button("Generate POV"):
    pivot, tc, bc, width, width_cat = calculate_cpr(high_price, low_price, close_price)
    h4, h5, l4, l5 = camarilla_levels(high_price, low_price, close_price)
    close_pos = close_position(close_price, high_price, low_price)
    cpr_rel = cpr_vs_pdh_pdl(pivot, pdh, pdl)
    pov = generate_pov(close_pos, cpr_rel, width_cat, candle_pattern, pred_range)

    st.subheader("CPR Levels")
    st.write(f"Pivot: {pivot:.2f}, TC: {tc:.2f}, BC: {bc:.2f}, Width: {width:.2f} ({width_cat})")

    st.subheader("Camarilla Levels")
    st.write(f"H4: {h4:.2f}, H5: {h5:.2f}, L4: {l4:.2f}, L5: {l5:.2f}")

    st.subheader("Close Position")
    st.write(close_pos)

    st.subheader("CPR Relation to PDH/PDL")
    st.write(cpr_rel)

    st.subheader("Institutional POV")
    st.write(pov)
