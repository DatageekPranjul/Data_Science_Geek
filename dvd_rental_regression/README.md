# DVD Rental Duration Prediction

A regression project for estimating how many days a customer will keep a DVD, to support inventory planning. The supplied Python script is included exactly as provided.

![dvd_image](dvd_image.jpg)

## Dataset

Put `rental_info.csv` in this directory before running the script. It should include the rental dates, return dates, price and movie metadata, special features, and the rating indicator columns described in the project brief.

The script derives rental duration in days and indicators for the `Deleted Scenes` and `Behind the Scenes` features, selects features using Lasso, tunes a Random Forest with randomized cross-validation, and reports the test-set mean squared error (MSE). The project target is an MSE of 3 or less; whether that target is achieved depends on the provided dataset.

## Run

```bash
python -m pip install -r requirements.txt
python dvd_rental_regression.py
```

Place the supplied DVD image at `dvd_image.jpg` to display it here. The dataset and image are not bundled in this commit.
