# Part 2: Structured Investigation Guide — CSV Data Analysis Summary

> **Data Caution Notice:** Every row in the uploaded CSV datasets is explicitly flagged as **`SYNTHETIC`** practice data. Per the NAAMII project guidelines, these summaries serve as a structural template for your final report and must be replaced with verified primary field data before drawing real-world agronomic conclusions.

---

## Investigation 1 — Temperature and Humidity

* **Status:** **Data Missing (`tunnel_temperature_humidity.csv` was not uploaded).**
* **Required Fields:** Tunnel ID, date, time (morning, afternoon, evening), position (entrance, centre, sides), temperature ($^\circ\text{C}$), relative humidity ($\text{\%RH}$), and instrument used.
* **Statistical Tools to Apply Once Uploaded:**
  * Counts, Mean, Median
  * Minimum, Maximum, Range
  * Variance and Standard Deviation ($s$)
  * Grouped summaries (by tunnel, time of day, and position)
  * Line graphs showing changes over time
* **Data Caution:** Do not treat readings from different times of day or tunnel positions as directly equivalent. Pair internal readings with external weather data (e.g., NASA POWER).

---

## Investigation 2 — Variation in Crop Growth (`plant_growth_measurements.csv`)

* **Sample Overview:** 720 synthetic records across **240 tagged plants** in **12 tunnels (`T01`–`T12`)** and **3 rows (`R1`–`R3`)**.

### Overall Growth Summary Statistics

| Metric | Mean | Median | Min | Max | Range | Std. Deviation |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Plant Height (cm)** | 114.80 | 115.10 | 66.80 | 177.80 | 111.00 | 20.64 |
| **Flower Count** | 6.90 | 6.00 | 0 | 20 | 20 | 3.56 |
| **Fruit Count** | 4.79 | 4.00 | 0 | 18 | 18 | 3.85 |

### Variation by Tunnel & Row
* **Tunnel Height Means:** Range from **103.38 cm** (`T12`, SD = 18.01 cm) to **125.59 cm** (`T01`, SD = 22.49 cm).
* **Row Height Means:**
  * **R1:** 113.87 cm (SD = 20.07 cm)
  * **R2:** 115.45 cm (SD = 19.85 cm)
  * **R3:** 115.08 cm (SD = 22.12 cm)
* **Weak / Below-Average Growth Thresholds (Plant-Level Mean Height, $n = 240$):**
  * Median plant-level height: **114.48 cm** (Min: 83.37 cm, Max: 153.47 cm).
  * **Below 10th percentile (< 96.50 cm):** 23 plants.
  * **Below 25th percentile (< 103.43 cm):** 60 plants.

---

## Investigation 3 — Irrigation and Water Use (`irrigation_water_use.csv`)

* **Sample Overview:** 232 synthetic irrigation log entries recorded between **2026-10-01** and **2026-11-23**.

### Distribution by Irrigation Method

| Irrigation Method | Count (Rows) | Share (%) | Avg. Events / Week | Median Events / Week |
| :--- | :---: | :---: | :---: | :---: |
| **Drip Irrigation** | 120 | 51.7% | 3.0 | 3.0 |
| **Manual Hose** | 96 | 41.4% | 2.0 | 2.0 |
| **Watering Can** | 16 | 6.9% | 2.0 | 2.0 |
| **Total** | **232** | **100.0%** | — | — |

* **Data Caution:** Irrigation **frequency is not volume**. Confirm actual litres applied per event and per $\text{m}^2$ or plant before concluding which farm uses more water.

---

## Investigation 4 — Visible Crop Symptoms (`crop_symptom_observations.csv`)

* **Sample Overview:** 360 synthetic plant inspection rows.
* **Overall Symptom Incidence:** **138 of 360 rows (38.3%)** recorded a visible symptom (non-`none`).

### Most Frequent Recorded Symptoms
* **Fruit cracking:** 28 observations
* **Yellowing:** 28 observations
* **Leaf damage:** 27 observations
* **Wilting:** 23 observations
* **Positional Pattern Notes:**
  * `Fruit drop` appears concentrated at the **entrance** (13 observations vs. 4 at centre and 2 at sides).
  * `Flower drop` appears highest at the **sides** (8 observations).
* **Interpretation Caution:** A symptom count does **not** diagnose a disease. Expert inspection (e.g., municipal agriculture section or NARC Plant Pathology) and lab testing are required for confirmation.

---

## Investigation 5 — Production and Yield (`harvest_marketable_yield.csv`)

* **Sample Overview:** 72 synthetic harvest records exclusively for **tomato**, spanning **2026-11-20 to 2026-12-25**.
* **Data Caution:** To make fair comparisons across tunnels or against open-field benchmarks (such as MoALD statistics), normalize total kilograms to **yield per plant** or **yield per $\text{m}^2$** over the same crop cycle.

---

## Investigation 6 — Crop Damage and Losses (`crop_damage_losses.csv`)

* **Sample Overview:** 36 synthetic damage and rejection records.
* **Data Caution:** Keep **pre-harvest plant damage** strictly separated from **post-harvest handling losses**, and record marketable, rejected, and damaged quantities in separate columns.

---

## Investigation 7 — Monitoring and Technology (`monitoring_technology_use.csv`)

* **Sample Overview:** 30 synthetic records covering **6 farms**.

| Device / Tool | Owned (Farms) | Actively Used (Farms) | Used for Decisions (Farms) |
| :--- | :---: | :---: | :---: |
| **Thermometer** | 4 | 3 | 2 |
| **Humidity Meter** | 2 | 2 | 1 |
| **Soil-Moisture Sensor** | 0 | 0 | 0 |

* **Usage Frequency:** Recorded device checks are primarily `daily` or `weekly` (with one `rarely` entry for a weather app).
* **Data Caution:** Always distinguish between **owning** a device, **actively using** it, and **using its readings to make management decisions**.

---

## Investigation 8 — Production Costs

* **Status:** **Data Missing (`tunnel_production_costs.csv` was not uploaded).**
* **Next Steps:** Collect one-time establishment costs (construction, plastic covering, irrigation installation, sensors) separately from recurring seasonal costs (repairs, seeds, fertilizer, crop protection, labor).