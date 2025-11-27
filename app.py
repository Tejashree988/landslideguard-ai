import streamlit as st

# ----------------- Streamlit page config -----------------

st.set_page_config(
    page_title="LandslideGuard AI",
    page_icon="🛑",
    layout="centered"
)

st.title("🛑 LandslideGuard AI – IoT Alert Explainer")

st.write(
    "Paste an alert message from your IoT landslide system.\n\n"
    "**This version uses fast rule-based logic (no API, no model download)** "
    "and provides instant explanations and recommended actions."
)

# ----------------- UI Input -----------------

alert_text = st.text_area(
    "Alert message:",
    placeholder="Example: ALERT: SLOPE_3 | moisture=82% | vibration=HIGH | risk=CRITICAL",
    height=120
)

# ----------------- Explain Button Logic -----------------

if st.button("Explain Alert"):
    if not alert_text.strip():
        st.warning("Please enter an alert message.")
    else:
        text = alert_text.upper()
        lines = []

        # ----------- Extract Slope -----------
        if "SLOPE_" in text:
            parts = text.split()
            slope = [p for p in parts if "SLOPE_" in p]
            if slope:
                lines.append(f"Alert is for **{slope[0]}**, check that specific location first.")
        else:
            lines.append("Alert location is not clearly specified (no SLOPE_x found).")

        # ----------- Moisture -----------
        if "MOISTURE" in text:
            if "MOISTURE=" in text:
                # Try to extract numeric value
                try:
                    value = text.split("MOISTURE=")[1].split("%")[0]
                    lines.append(f"Moisture level appears to be **{value}%**, soil may be saturated.")
                except:
                    lines.append("Moisture sensor shows elevated values, possible soil saturation.")
            else:
                lines.append("Moisture sensor is mentioned → possible soil saturation.")

        # ----------- Vibration -----------
        if "VIBRATION" in text:
            if "HIGH" in text:
                lines.append("High vibration detected → possible active ground movement.")
            else:
                lines.append("Vibration detected → potential ground instability.")

        # ----------- Risk -----------
        if "CRITICAL" in text:
            lines.append("**Risk Level: CRITICAL** → extremely unsafe conditions.")
            lines.append("**Action:** Stop all vehicle movement near this slope.")
            lines.append("**Action:** Activate emergency alerts for drivers & authorities.")
        elif "HIGH" in text:
            lines.append("**Risk Level: HIGH** → slope is unstable.")
            lines.append("**Action:** Restrict vehicle speed and monitor continuously.")
        elif "MEDIUM" in text:
            lines.append("**Risk Level: MEDIUM** → caution advised.")
            lines.append("**Action:** Monitor sensors closely and warn drivers.")
        elif "LOW" in text:
            lines.append("**Risk Level: LOW** → currently safe but monitor moisture/vibration.")
        else:
            lines.append("Risk level not clearly indicated in alert message.")

        # Default fallback
        if not lines:
            lines.append("Unable to interpret alert. Check sensor values manually.")

        # ----------- Output as nice bullet list -----------
        st.subheader("Explanation & Recommended Actions")

        bullet_text = "\n".join(f"- {line}" for line in lines)
        st.markdown(bullet_text)
