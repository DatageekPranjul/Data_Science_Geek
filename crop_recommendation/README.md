# Sowing Success: How Machine Learning Helps Farmers Select the Best Crops

![Farmer in a field](farmer_in_a_field.jpg)

This project uses soil measurements to predict the crop best suited to a field and evaluates which individual soil feature has the strongest predictive performance.

The dataset, `soil_measures.csv`, is expected to contain:

- `N`: nitrogen content ratio
- `P`: phosphorous content ratio
- `K`: potassium content ratio
- `ph`: soil pH value
- `crop`: target crop category

Each row represents soil measurements from a field and its optimal crop. The analysis trains a separate multinomial logistic regression model for each soil feature, scores predictions with weighted F1, and reports the best-performing feature.

## Run notes

The supplied code is preserved as provided in `crop_feature_analysis.py`. It expects a previously loaded DataFrame named `crops` and the following imports/definitions to be available in the execution environment: `train_test_split`, `LogisticRegression`, and the imports included in the script. Load `soil_measures.csv` into `crops` before running these cells. The dataset and the referenced image are not included in this commit; place `soil_measures.csv` and `farmer_in_a_field.jpg` in this directory when available.

Install the dependencies with:

```bash
python -m pip install -r requirements.txt
```
