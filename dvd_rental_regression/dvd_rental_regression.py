import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from sklearn.linear_model import Lasso
from sklearn.tree import DecisionTreeRegressor
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import RandomizedSearchCV

rental_info = pd.read_csv("rental_info.csv")
rental_info["rental_date"] = pd.to_datetime(rental_info["rental_date"])
rental_info["return_date"] = pd.to_datetime(rental_info["return_date"])

rental_info["rental_length"] = rental_info["return_date"] - rental_info["rental_date"]
rental_info["rental_length_days"] = rental_info["rental_length"].dt.days

rental_info["deleted_scenes"] =  np.where(rental_info["special_features"].str.contains("Deleted Scenes"), 1,0)
rental_info["behind_the_scenes"] =  np.where(rental_info["special_features"].str.contains("Behind the Scenes"), 1,0)

# FIX: Remove 'special_features' (object dtype) and 'rental_length' (timedelta64 dtype) from features
feature_columns = ["amount", "release_year", "rental_rate",
       "length", "replacement_cost", "NC-17", "PG",
       "PG-13", "R", "amount_2", "length_2", "rental_rate_2", "deleted_scenes", "behind_the_scenes"]

X = rental_info[feature_columns]
y = rental_info["rental_length_days"]

X_train,X_test,y_train,y_test = train_test_split(X, y, test_size=0.2, random_state=9)

lasso = Lasso(alpha =0.005, random_state=9)
lasso.fit(X_train, y_train)

lasso_coef = lasso.coef_
selected_features = X.columns[lasso_coef > 0]

X_train_selected = X_train[selected_features]
X_test_selected = X_test[selected_features]

tree_model = DecisionTreeRegressor(random_state=9)
tree_model.fit(X_train_selected, y_train)
rf_param_grid = {'n_estimators' : [50, 100, 150, 200],
                'max_depth' : [10, 20, 30, None],
                'min_samples_split' : [2,5,10]
}

rf = RandomForestRegressor(random_state=9)
rf_cv = RandomizedSearchCV(estimator=rf, param_distributions=rf_param_grid, n_iter=10, cv=5, random_state=9, scoring="neg_mean_squared_error")

rf_cv.fit(X_train_selected, y_train)

best_model = rf_cv.best_estimator_

y_pred = best_model.predict(X_test_selected)

best_mse = mean_squared_error(y_test, y_pred)
print(f"best_mse: {best_mse}")
# Import any additional modules and start coding below
