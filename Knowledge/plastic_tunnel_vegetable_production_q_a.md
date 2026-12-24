# Part 1: Agricultural Context — Plastic-Tunnel Vegetable Production in Nepal

> **Data Caution Notice:** All CSV datasets referenced below are explicitly flagged as `SYNTHETIC` practice data. Per the project's data-handling guidelines, these figures serve as structural placeholders and must be replaced with verified primary field data before finalizing any empirical claims.

---

## 1. Which vegetables are grown in tunnels in the area?

* **Documented / Context Notes (`3.1 - Agricultural Context.md`):**
  * Tomatoes and potatoes are specifically noted as crops grown using plastic tunneling around Nepal.
* **Presentation Slides (`Smart Green House.pdf`):**
  * **Tomato** (main example / primary focus)
  * **Cucumber**
  * **Chilli**
  * **Capsicum**
  * Other high-value vegetables
* **Synthetic Dataset (`harvest_marketable_yield.csv`):**
  * Contains 72 synthetic harvest records exclusively for **tomato**.
* **Field Verification Needed:** Confirm the exact crops and varieties planted in the specific study location, as the slides emphasize not assuming every listed crop is grown everywhere.

---

## 2. What type of tunnel or structure is used?

* **Presentation Slides (`Smart Green House.pdf`):** The framework distinguishes five main protected-cultivation structure types:
  1. Low-cost plastic tunnel
  2. Rain shelter
  3. Plastic house
  4. Naturally ventilated greenhouse
  5. Higher-technology greenhouse
* **Context Notes (`3.1 - Agricultural Context.md` & `Existing Agricultural Practices.md`):**
  * Describe general plastic tunneling managed with manual sprayers/experience-based irrigation, manual opening/closing of coverings or sidewalls for airflow and humidity control, and manual crop observation. Some better-equipped setups incorporate drip irrigation, environmental sensors, and basic automated ventilation.
* **Synthetic Datasets:** Expose tunnel IDs (e.g., `T01`), but do not specify physical framing materials, height, or dimensions.
* **Field Verification Needed:** Record the exact structure type, dimensions, framing material (e.g., bamboo vs. metal), and covering material on each farm via `tunnel_farm_information.csv`.

---

## 3. In which months are these crops grown?

* **Presentation Slides (`Smart Green House.pdf`):**
  * No fixed calendar is established for the study site yet. Nepal-based sources document plastic-house tomato cultivation in the hills during the **rainy season** and **off-season** windows.
* **Synthetic Datasets (Placeholder Timelines):**
  * `irrigation_water_use.csv`: **2026-10-01 to 2026-11-23**
  * `harvest_marketable_yield.csv`: **2026-11-20 to 2026-12-25**
* **Field Verification Needed:** Confirm actual local planting dates, crop cycle durations, and harvest months with participating farmers.

---

## 4. Are tunnels used for protection, season extension, or off-season supply?

Based on both your markdown notes and the NAAMII slides, plastic tunnels serve **all three roles**:

* **Crop Protection:** Shielding crops from harsh weather conditions—direct rain, frost, and wind—as well as reducing some pest pressure.
* **Season Extension:** Moderating the growing environment so crops can be maintained longer than in open fields.
* **Off-Season Supply:** Enabling off-season planting when open-field conditions do not match crop requirements, allowing farmers to supply markets when open-field production is limited.

*Note:* The slides advise verifying which of these purposes is the primary driver for each specific local farmer rather than assuming all three apply equally everywhere.

---

## 5. What benefits do farmers report over open-field growing?

### Expected / Documented Benefits
* **Weather & Pest Moderation:** Reduced direct exposure to rain, frost, wind, and some pests.
* **Off-Season & Rainy-Season Production:** Ability to grow high-value vegetables (especially tomatoes) during periods when open-field supply is constrained.
* **Controlled Practices (Where Adopted):** Compatibility with drip irrigation, environmental sensors, digital weather forecasts, and basic automated ventilation to improve water/airflow management and support AI-assisted monitoring.

### Trade-offs, Risks, and Limitations to Measure
Both your notes (`3.1 - Agricultural Context.md`, `Existing Agricultural Practices.md`) and the slides emphasize that protected cultivation is **not automatically problem-free**:
* **Microclimate Swings:** Day/night temperature fluctuations (too hot during the day, too cold at night) and high humidity (increasing fungal disease risk and lowering quality).
* **Uneven Growth & Damage:** Plants may grow at different rates or experience wilting, yellowing, leaf damage, flower drop, fruit drop, or fruit cracking due to uneven conditions or water stress (over/underwatering).
* **Monitoring Burden:** Relying on manual inspection takes time and labor, risking late detection of pests or diseases.
* **Cost & Accessibility:** Higher upfront and recurring costs (structures, plastic replacement, irrigation, sensors/automation) can be prohibitive for small-scale farmers.

*Field Verification Needed:* Primary harvest, loss, and cost data must be collected and compared against open-field benchmarks (such as MoALD statistics or Nepal-based variety trials) to quantify actual farmer-reported benefits.

---

## Summary of Attached Synthetic Datasets

| File | Rows | Key Contents |
| :--- | :---: | :--- |
| `harvest_marketable_yield.csv` | 72 | Synthetic tomato harvest records |
| `irrigation_water_use.csv` | 232 | Drip (120), manual hose (96), watering can (16) |
| `plant_growth_measurements.csv` | 720 | Plant height, leaf, flower/fruit counts |
| `crop_symptom_observations.csv` | 360 | Observed symptoms (wilting, yellowing, etc.) |
| `monitoring_technology_use.csv` | 30 | Farm monitoring devices and practices |
| `crop_damage_losses.csv` | 36 | Pre-/post-harvest damage and rejection logs |