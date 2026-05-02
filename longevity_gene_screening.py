import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 1. 生成模拟基因表达数据
np.random.seed(42)
n_samples = 100
n_genes = 50

X = np.random.randn(n_samples, n_genes)
y = np.random.randint(0, 2, size=n_samples)

# 加入长寿基因信号
for i in [5, 12, 18, 25, 33, 40, 47]:
    X[y==1, i] += 2.0

gene_names = [f"Gene_{i}" for i in range(n_genes)]
df = pd.DataFrame(X, columns=gene_names)
df["Longevity_Label"] = y

# 2. 训练AI模型
X_train, X_test, y_train, y_test = train_test_split(
    df.drop("Longevity_Label", axis=1), df["Longevity_Label"], test_size=0.2
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 3. 计算基因重要性
importance = model.feature_importances_
gene_importance = pd.DataFrame({
    "Gene": gene_names,
    "Importance_Score": importance
}).sort_values("Importance_Score", ascending=False)

top_genes = gene_importance.head(10)

# 4. 输出结果
print("===== AI筛选 Top10 长寿相关基因 =====")
print(top_genes)
print("\n模型预测准确率：", round(accuracy_score(y_test, model.predict(X_test)), 3))