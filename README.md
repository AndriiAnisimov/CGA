# 📦 Global E-Commerce Logistics & Customer Intelligence Analysis

## 🎯 Project Overview
This project provides a comprehensive, data-driven analysis of a global e-commerce supply chain. By utilizing a custom-built synthetic data engine, I’ve modeled a realistic business environment to identify logistics bottlenecks and calculate Customer Lifetime Value (CLV).

The core of this project demonstrates **Advanced SQL** capabilities, **Python** automation, and the ability to translate complex analytical findings into **strategic business insights** (OKRs/KPIs).

---

## 🚀 Business Problem & OKRs
The goal was to address two primary business challenges:
1.  **Logistics Fragility:** Delivery delays are eroding customer trust.
    *   *Target KPI:* Late Delivery Rate < 15% (Global).
2.  **Revenue Optimization:** Identify the "Top Tier" customer segment for targeted loyalty campaigns.
    *   *Target OKR:* Protect and grow the revenue of the top 5% percentile customers.

---

## 🛠 Tech Stack
*   **Language:** Python (Data Generation & Visualization)
*   **Database:** SQL (SQLite) for advanced data transformation.
*   **Libraries:** `Pandas`, `NumPy`, `Faker`, `Seaborn`, `Matplotlib`.
*   **Business Tools:** Google Spreadsheets (Final Reporting & Pivot Analysis), Looker-ready CSV exports.

---

## 🧬 Data Strategy: Synthetic Engine
To ensure data privacy and demonstrate the ability to model complex systems from scratch, I developed a **Synthetic Data Engine** using the `Faker` library.
*   **Customers:** 500 unique profiles across 4 global regions (EMEA, APAC, LATAM, NA).
*   **Orders:** 2,000 transactions with simulated logistics latency and varied order statuses.
*   **Logistics Logic:** Created a variance model between *Estimated Delivery Date* and *Actual Delivery Date* to calculate real-world delays.

---

## 🔍 Advanced SQL Implementation
I utilized complex SQL techniques to perform deep-dive analysis within the Jupyter environment:
*   **Multi-layered CTEs:** To clean and structure data before calculation.
*   **Window Functions:** Used `PERCENT_RANK()` and `PARTITION BY` to identify the top 5% of customers by revenue in each region.
*   **Conditional Logic:** Leveraged `CASE WHEN` statements to calculate regional KPI breach rates.

---

## 📊 Key Findings & Insights
### 1. Logistics Crisis in APAC
Our analysis shows an alarming **79.1% late delivery rate** in the APAC region. This significantly violates our 15% OKR threshold.
*   **Root Cause Investigation:** Data suggests a systemic failure in regional carrier performance rather than isolated warehouse delays.

### 2. High-Value Segment Protection (CLV)
We identified a specific list of "North Star" customers (e.g., Darrell Espinoza in NA) who drive a disproportionate amount of revenue.
*   **Recommendation:** Implement a "VIP Logistics Lane" with 0-day delay targets for the top 5% percentile rank.

---

## 📈 Visualizing the "So What?"
The project includes a **Looker-style dashboard** visualization highlighting the "at-risk" zones.
- **Red Line (OKR Target):** Visually defines which regions are failing our business standards.
- **Data Annotations:** Precision labels for non-technical stakeholders to grasp the gravity of the logistics situation instantly.

---

## 📑 Google Sheets Integration
Recognizing that the Operations team relies on accessible tools, I have structured the final outputs to be **Google Sheets native**.
*   **Export formats:** Optimized CSVs for `VLOOKUP`, `XLOOKUP`, and Pivot Table analysis.
*   **Conditional Logic:** Applied priority status tags (CRITICAL vs. STABLE) to ensure immediate actionability.

---

## 💡 Strategic Recommendations
1.  **Carrier Audit (EMEA/APAC):** Immediate re-negotiation of SLAs with regional carriers.
2.  **Loyalty Campaign:** Marketing should prioritize the identified top-tier customers with "Priority Shipping" offers.
3.  **Process Automation:** Integrate the SQL scripts into a Looker dashboard for real-time KPI monitoring.

---

**Author:** Andrii Anisimov  
**Let's Connect:** https://www.linkedin.com/in/andrii-anisimov-1187a686/