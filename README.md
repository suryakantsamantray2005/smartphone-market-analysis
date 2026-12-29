# Smartphone Market Analysis: Exploring Pricing Patterns and Specification Trends

An end-to-end exploratory data analysis (EDA) of **829 web-scraped smartphone listings** from Smartprix, examining how hardware specifications, connectivity features, and brand positioning relate to retail pricing in India (INR).

---

## 1. Background & Problem Statement

Online smartphone catalogs list hundreds of overlapping models spanning budget handsets, mid-range devices, and premium flagships across dozens of brands. Retail listings often emphasize headline specifications—such as camera megapixels, battery capacity, RAM, or composite specs scores—which can make it seem like higher numbers always mean a more expensive or better phone.

In practice, devices with similar specification sheets can be priced very differently across brands, while phones in the same price bracket frequently involve hardware trade-offs. Without structured analysis across listings, it is difficult to tell which specifications actually scale with price and which ones do not.

---

## 2. Project Aim & Analytical Objectives

This project analyzes pricing patterns, specification distributions, and brand-level variations across smartphone listings using Python, Pandas, descriptive statistics, Spearman rank correlation, and data visualization. Because the dataset is observational and cross-sectional, all findings describe **statistical associations**, not causal effects or price predictions.

1. **Examine Market Distributions:** Analyze distributions, central tendencies (median/IQR), skewness, missingness, and outliers across retail prices and hardware specifications.
2. **Establish Data-Driven Price Tiers:** Segment listings into four equal-sized price quartiles (`Budget`, `Lower-Mid`, `Upper-Mid`, `Premium`) based on the observed price distribution.
3. **Evaluate Specification-to-Price Associations:** Measure the direction and strength of monotonic relationships between hardware specs and retail price using Spearman rank correlation and log-scaled comparisons.
4. **Compare Brand & OS Positioning:** Compare price ranges, median pricing, processor ecosystems, and typical hardware profiles across the top brands and operating systems.
5. **Analyze Feature Adoption & Trade-Offs:** Track how connectivity features (5G, NFC, eSIM, IR blaster) and hardware specs change across price tiers.

---

## 3. Research Questions

- **Price Distribution & Segmentation:** How are smartphone listing prices distributed, and what typical hardware profiles characterize each price quartile?
- **Specification-to-Price Relationships:** Which technical specifications (RAM, storage, processor clock speed, pixel density, battery capacity, charging wattage, camera megapixels) show the strongest and weakest associations with price?
- **Brand & Ecosystem Positioning:** How do major brands, processor families, and operating systems (Android vs. iOS) differ in median price and price spread?
- **Feature Adoption Across Tiers:** At which price tiers do features like 5G, NFC, eSIM, and IR blasters become common—and which features plateau or decline in premium segments?

---

## 4. Dataset Overview

The dataset was collected from Smartprix smartphone listings via web scraping and processed through HTML extraction, cleaning, standardization, deduplication, and feature engineering.

| Attribute | Description |
| :--- | :--- |
| **Source** | Smartprix (web-scraped listings) |
| **Total Listings** | 829 smartphone models |
| **Brands Represented** | 33 brands |
| **Total Features** | 44 cleaned & engineered features (45 including `price_tier`) |
| **Currency** | Indian Rupees (INR / ₹) |
| **Nature of Data** | Cross-sectional snapshot of retail listings |

*Note: Findings apply strictly to the 829 collected listings and should not be interpreted as total market sales or market share.*

---

## 5. Methodology

1. **Web Scraping & Extraction:** Collected smartphone listing pages from Smartprix using Selenium and BeautifulSoup and parsed raw specification text into structured columns.
2. **Data Cleaning & Standardization:** Resolved inconsistent text casing, units, malformed records, corrupted PPI values (`< 100`), duplicate listings, and unstructured spec strings using Python and Pandas.
3. **Feature Engineering:** Extracted and derived analytical fields including `charging_watt`, `total_cameras`, `total_pixel`, `refresh_rate_hz_group`, and quartile-based `price_tier`.
4. **Univariate Analysis:** Inspected distributions, skewness, missing values, and IQR-based outliers using histograms, box plots, and summary statistics—verifying extreme observations (such as foldables and ultra-budget models) before deciding to retain them.
5. **Bivariate & Multivariate Analysis:**
   - Used **Spearman rank correlation** (suited for heavily right-skewed prices and non-linear monotonic trends) and log-scaled scatter/box plots to evaluate spec-to-price relationships.
   - Built a **connectivity adoption heatmap** across the four price quartiles.
   - Generated a **full Spearman correlation matrix** to check multicollinearity among numeric specs and **grouped median summary tables** across price tiers and the top 15 brands.

---

## 6. Key Findings

### Price Distribution & Tiers
- **Heavily right-skewed pricing:** Median price is **₹28,890** vs. a mean of **₹42,912** (skewness **3.54**, range **₹5,999 – ₹4,49,900**). About **73%** of listings fall between ₹10,000 and ₹50,000, with 85 high-price outliers above ₹85,562 (premium flagships and foldables).
- **Price Quartiles:** Budget (`≤ ₹18,790`), Lower-Mid (`₹18,791 – ₹28,890`), Upper-Mid (`₹28,891 – ₹45,499`), and Premium (`> ₹45,499`).

### What Scales Strongly with Price
- **Performance & Memory lead:** Apart from Smartprix's composite `specs_score` (**ρ = 0.94**, which is constructed from specs), retail price correlates most strongly with **processor clock speed (0.85)**, **RAM (0.84)**, **internal storage (0.83)**, and **pixel density / PPI (0.72)**.
- **Stepwise storage pricing:** Median price roughly doubles with each major storage tier—₹13,499 (64 GB) → ₹24,590 (128 GB) → ₹44,999 (256 GB) → ₹91,999 (512 GB).
- **Multicollinearity:** RAM, storage, and clock speed are strongly correlated with each other (**0.72 – 0.81**), so their individual price effects overlap.

### What Does *Not* Scale with Price
- **Battery capacity has almost no link with price (ρ = −0.07):** Median battery capacity is **6,000 mAh** across the first three price tiers and drops to **5,000 mAh** in Premium. Filtering to Android-only listings yields **ρ = 0.02**, confirming this is not solely an iPhone effect.
- **Headline camera megapixels are weak indicators:** Primary rear camera MP has only a weak association with price (**0.38**), whereas front camera MP shows a moderate link (**0.64**). Display size (**0.15**) and refresh rate (**0.34**) also show weak correlations.
- **Expandable storage disappears in premium phones:** Listings with *no* memory card slot have a median price of **₹49,999**, compared to **₹21,999** (hybrid) and **₹15,999** (dedicated).

### Connectivity Adoption Across Price Tiers
- **5G is now mainstream:** Present in **81.9%** of all listings, jumping from **40.4%** in Budget to **90.3%** in Lower-Mid and **98–99%** in Upper-Mid and Premium.
- **NFC & eSIM separate Premium phones:** NFC rises steadily from **3.8%** (Budget) to **89.4%** (Premium). eSIM stays at **≤ 7.2%** below Premium before jumping to **52.7%** in Premium (and **~94%** of Apple listings).
- **IR blaster peaks in mid-range:** Adoption rises from **14.4%** (Budget) to **42.5%** (Upper-Mid), then drops to **35.7%** in Premium.

### Brand, Processor & OS Positioning
- **Catalog concentration:** Samsung (**16.6%**), Realme (**12.5%**), and Oppo (**9.9%**) lead in listing count; the top 10 brands account for **79.4%** of all listings.
- **Ecosystem pricing:** Android makes up **96.3%** of listings (median **₹27,999**) vs. iOS at **3.7%** (31 Apple listings, median **₹1,40,900**). Among the top 15 brands, Apple and Google sit at the top in median price, while Lava sits at the bottom (**₹12,999**).
- **Processors:** MediaTek (**46.6%**) and Snapdragon (**31.5%**) power **78.1%** of listings with known chips, spanning wide price ranges.

---

## 7. Tools & Technologies

- **Python** – Data scraping, cleaning, and analysis
- **Pandas & NumPy** – Data manipulation, feature engineering, and statistical summaries
- **Matplotlib & Seaborn** – Data visualization (histograms, box plots, scatter plots, heatmaps)
- **Selenium & BeautifulSoup** – Web scraping and HTML parsing
- **Google Colab / Jupyter Notebook** – Interactive analysis and documentation

---

## 8. Scope & Limitations

### Out of Scope
- Machine learning price prediction, recommendation systems, or deployment.
- Causal inference (proving that any single component *causes* a price increase).
- Longitudinal price tracking, discounts, or real-world performance benchmarks (camera image processing, thermals, durability, user reviews).

### Key Limitations
- **Listings ≠ Sales:** A brand with more listings may simply release more RAM/storage variants rather than sell more units.
- **Correlation ≠ Causation:** Features like eSIM or NFC are strongly associated with higher prices because they are bundled into flagship tiers, not because they independently drive the price jump.
- **Source Missingness:** Several fields have missing values from the source catalog—notably, **93 listings lack charging wattage (including all 31 Apple listings)**, and **239 listings lack memory card slot information**.

---

## 9. Project Status

**Completed (EDA Phase).** Data collection, HTML extraction, cleaning, feature engineering, and univariate/bivariate/multivariate exploratory data analysis are complete.