import streamlit as st

st.set_page_config(
    page_title="Q'w Grinding Advisor",
    page_icon="⚙️",
    layout="centered"
)

st.title("⚙️ Cylindrical Grinding Q'w Advisor")
st.write(
    "Enter your grinding conditions to calculate Q'w and check whether it is within a recommended range."
)

# ------------------------
# WORKPIECE
# ------------------------

st.header("1. Workpiece")

material = st.selectbox(
    "Material",
    [
        "4140 Steel",
        "52100 Bearing Steel",
        "D2 Tool Steel",
        "Stainless Steel",
        "Other"
    ]
)

hardness = st.number_input(
    "Hardness (HRC)",
    min_value=1,
    max_value=70,
    value=60
)

diameter = st.number_input(
    "Workpiece Diameter (mm)",
    min_value=1.0,
    value=50.0
)

# ------------------------
# WHEEL
# ------------------------

st.header("2. Grinding Wheel")

grit = st.selectbox(
    "Grit Size",
    [
        "Coarse (36-46)",
        "Medium (60-80)",
        "Fine (100+)"
    ]
)

grade = st.selectbox(
    "Wheel Grade",
    [
        "Soft",
        "Medium",
        "Hard"
    ]
)

structure = st.selectbox(
    "Wheel Structure",
    [
        "Open",
        "Medium",
        "Dense"
    ]
)

# ------------------------
# GRINDING PARAMETERS
# ------------------------

st.header("3. Grinding Parameters")

depth_of_cut = st.number_input(
    "Depth of Cut ae (mm)",
    min_value=0.001,
    value=0.050,
    format="%.3f"
)

workpiece_speed = st.number_input(
    "Workpiece Speed Vw (mm/s)",
    min_value=0.1,
    value=50.0
)

wheel_speed = st.number_input(
    "Wheel Speed Vs (m/s)",
    min_value=1.0,
    value=35.0
)

# ------------------------
# DRESSING
# ------------------------

st.header("4. Dressing")

dressing = st.selectbox(
    "Wheel Condition",
    [
        "Freshly Dressed",
        "Normally Dressed",
        "Needs Dressing"
    ]
)

# ------------------------
# COOLANT
# ------------------------

st.header("5. Coolant")

coolant = st.selectbox(
    "Coolant Condition",
    [
        "Excellent",
        "Average",
        "Poor"
    ]
)

# ------------------------
# CALCULATE
# ------------------------

if st.button("Calculate Q'w"):

    qw = depth_of_cut * workpiece_speed

    st.divider()

    st.subheader("Results")

    st.metric(
        "Calculated Q'w",
        f"{qw:.2f} mm³/mm·s"
    )

    # Risk Classification

    if qw < 0.5:

        st.info("🔵 TOO LOW")

        st.write(
            "This grinding condition is very conservative. "
            "Productivity is likely lower than necessary."
        )

        st.write(
            "**Suggested Change:** Increase workpiece speed first."
        )

    elif qw < 1.5:

        st.success("🟢 SAFE FINISH GRINDING")

        st.write(
            "This is a low-risk grinding condition with good surface finish potential."
        )

    elif qw <= 4.0:

        st.success("✅ IDEAL RANGE")

        st.write(
            "This Q'w value is generally considered a productive and safe operating range "
            "for conventional aluminum oxide cylindrical grinding."
        )

    elif qw <= 6.0:

        st.warning("🟡 AT RISK")

        st.write(
            "The grinding process may begin generating more heat and wheel wear."
        )

        st.write(
            "**Suggested Change:** Reduce workpiece speed slightly."
        )

    elif qw <= 8.0:

        st.warning("🟠 AGGRESSIVE")

        st.write(
            "Burning, loading, glazing, or excessive wheel wear may occur."
        )

        st.write(
            "**Suggested Change:** Lower workpiece speed or reduce depth of cut."
        )

    else:

        st.error("🔴 DANGEROUS")

        st.write(
            "This condition is likely beyond the practical range for most conventional "
            "aluminum oxide cylindrical grinding applications."
        )

        st.write(
            "**Suggested Change:** Reduce workpiece speed immediately. "
            "If necessary, also reduce depth of cut."
        )

    # Summary

    st.divider()

    st.subheader("Job Summary")

    st.write(f"**Material:** {material}")
    st.write(f"**Hardness:** {hardness} HRC")
    st.write(f"**Diameter:** {diameter} mm")
    st.write(f"**Grit:** {grit}")
    st.write(f"**Grade:** {grade}")
    st.write(f"**Structure:** {structure}")
    st.write(f"**Wheel Condition:** {dressing}")
    st.write(f"**Coolant:** {coolant}")
