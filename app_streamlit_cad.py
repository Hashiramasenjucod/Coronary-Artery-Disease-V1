import streamlit as st
import json, os

BASE_DIR = os.path.dirname(__file__)
with open(os.path.join(BASE_DIR, "valid_icd10_cad.json")) as f:
    VALID = json.load(f)
with open(os.path.join(BASE_DIR, "cad_mb.json")) as f:
    MB = json.load(f)

st.title("Basket Checker — CAD MB (Flexible Inputs)")

with st.form("basket_form"):
    icd = st.text_input("Submitted ICD-10 code (free text)").strip().upper()
    med = st.text_input("Requested medicine code (free text)").strip().upper()
    qty = st.number_input("Requested quantity", min_value=0, value=1)
    loaded = st.checkbox("Is CAD MB already loaded?")
    submit_basket = st.form_submit_button("Check basket")

if submit_basket:
    valid_ic = icd in [c.upper() for c in VALID["valid_icd10"]]
    med_codes = [m["code"].upper() for m in MB["medicines"]]
    med_in_mb = med in med_codes
    max_qtys = {m["code"].upper(): m["max_qty"] for m in MB["medicines"]}
    qty_ok = med in max_qtys and qty <= max_qtys[med]

    if valid_ic and med_in_mb and qty_ok:
        if not loaded:
            st.success("Action: trigger_creation — ICD valid, med in basket, qty OK.")
        else:
            st.success("Action: proceed_to_authorization — Basket loaded; ready for authorization.")
    else:
        reasons = []
        if not valid_ic:
            reasons.append("ICD10 not in valid list")
        if not med_in_mb:
            reasons.append("Requested med not in MB")
        elif not qty_ok:
            reasons.append("Requested qty exceeds max allowed")
        st.error("Action: manual_intervention — " + "; ".join(reasons))
