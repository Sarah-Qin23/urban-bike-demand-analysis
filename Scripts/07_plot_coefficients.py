import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression

# 读取数据
df = pd.read_csv("2024_hourly_demand_features.csv")

X = df[["hour", "weekday", "is_weekend", "month"]]
y = df["trip_count"]

categorical_features = ["hour", "weekday", "month"]
numeric_features = ["is_weekend"]

# 预处理 + 标准化 + 回归
preprocess = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), categorical_features),
        ("num", "passthrough", numeric_features),
    ]
)

model = Pipeline(steps=[
    ("prep", preprocess),
    ("scaler", StandardScaler(with_mean=False)),  # 适配稀疏矩阵
    ("reg", LinearRegression())
])

model.fit(X, y)

# 提取系数和特征名
ohe = model.named_steps["prep"].named_transformers_["cat"]
cat_names = ohe.get_feature_names_out(categorical_features)
feature_names = np.concatenate([cat_names, numeric_features])

coefficients = model.named_steps["reg"].coef_

coef_df = pd.DataFrame({
    "feature": feature_names,
    "coefficient": coefficients
}).sort_values("coefficient")

# 只画影响最大的前后若干个，避免图太乱
N = 14
plot_df = pd.concat([coef_df.head(N//2), coef_df.tail(N//2)])

# 画横向条形图
plt.figure()
plt.barh(plot_df["feature"], plot_df["coefficient"])
plt.xlabel("Standardized Coefficient")
plt.title("Figure 2: Standardized Coefficients of Key Drivers")

plt.show()
