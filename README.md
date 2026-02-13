# Nutrition Health Risk Analysis

This project analyzes personal nutritional data to identify health risks. Using logged food data from **MyFitnessPal**, the system calculates a health risk score based on daily dietary habits and adherence to nutritional targets.

This project identifies nutritional gaps and health risks by analyzing daily dietary intake against WHO/RDA guidelines

It creates a distribution of calories, macros, and vitamins/minerals to establish a health risk profile using a custom mathematical threshold.

## Tech Stack
* **Languages:** Python, SQL
* **Libraries:** Pandas, Matplotlib
* **Data Source:** MyFitnessPal (Personal Export)

---

## Nutritional Targets & Methodology
I use a daily target of **2,000 calories** with a specific macro-split of **30/45/25**:

* **Protein:** 30% of total calories
* **Carbohydrates:** 45% of total calories
* **Fat:** 25% of total calories
* **Vitamin C:** 200mg daily target

### Health Risk Thresholds
The project uses a custom equation to calculate an adherence score:
* **Excellent:** > 90
* **Moderate:** 70 - 89
* **High Risk / Low Adherence:** < 70

> [!NOTE]
> While some days may have missing logs, the dataset maintains a **90%+ logging consistency** for accurate long-term analysis.

---

## How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/jshptai/Nutrition-Health-Risk.git](https://github.com/jshptai/Nutrition-Health-Risk.git)

2. **Navigate to the folder:**
	cd nutrition-health-risk

3. **Run the analysis:**
   python main.py

   

