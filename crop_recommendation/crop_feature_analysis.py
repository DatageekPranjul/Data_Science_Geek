# Import the missing function
from sklearn.metrics import f1_score

# Exploratory data analysis (can be run in separate cells for output)
crops.isna().sum()
crops.describe()
crops["crop"].unique()

# Prepare features and target
X = crops[["N", "P", "K", "ph"]]  # Use correct column name 'ph'
y = crops["crop"]

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

features_dict = {}
for feature in ["N", "P", "K", "ph"]:
    log_reg = LogisticRegression(multi_class="multinomial", max_iter=1000)
    log_reg.fit(X_train[[feature]], y_train)

    y_pred = log_reg.predict(X_test[[feature]])
    feature_performance = f1_score(y_test, y_pred, average="weighted")

    features_dict[feature] = feature_performance

best_feature = max(features_dict, key=features_dict.get)

best_predictive_feature = {best_feature : features_dict[best_feature]}
print(best_predictive_feature)
