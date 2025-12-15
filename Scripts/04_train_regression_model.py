import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression

# 读取特征数据
df = pd.read_csv("2024_hourly_demand_features.csv")

# 定义 X 和 y
X = df[["hour", "weekday", "is_weekend", "month"]]
y = df["trip_count"]

# 训练 / 测试集划分
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# 预处理 + 模型
categorical_features = ["hour", "weekday", "month"]
numeric_features = ["is_weekend"]

preprocess = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), categorical_features),
        ("num", "passthrough", numeric_features),
    ]
)

model = Pipeline(steps=[
    ("prep", preprocess),
    ("reg", LinearRegression())
])

# 训练模型
model.fit(X_train, y_train)

# 生成预测值
y_pred = model.predict(X_test)

# 保存 Actual vs Predicted 数据
output = X_test.copy()
output["actual_trip_count"] = y_test.values
output["predicted_trip_count"] = y_pred

output.to_csv("2024_model_predictions.csv", index=False)

print("Model trained.")
print("Prediction file saved as 2024_model_predictions.csv")
