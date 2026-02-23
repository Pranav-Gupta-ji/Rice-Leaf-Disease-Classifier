# 🌾 Rice Leaf Disease Classification

## 📌 Project Overview

This project focuses on **analyzing and classifying major rice leaf diseases** using data analysis and machine learning techniques. The goal is to help farmers and agricultural experts detect diseases early and take preventive measures to reduce crop loss.

The model classifies rice leaves into the following disease categories:

* **Bacterial Leaf Blight**
* **Brown Spot**
* **Leaf Smut**

---

## 🎯 Objectives

* Perform **data analysis** on rice leaf disease dataset.
* Visualize disease patterns and distributions.
* Build a **machine learning model** to classify rice leaf diseases.
* Evaluate model performance for real-world applicability.

---

## 🌱 Domain Background

### Major Rice Leaf Diseases

| Disease                   | Cause    | Key Symptoms                    | Impact             |
| ------------------------- | -------- | ------------------------------- | ------------------ |
| **Bacterial Leaf Blight** | Bacteria | Yellowing, water-soaked lesions | High yield loss    |
| **Brown Spot**            | Fungus   | Brown spots with gray center    | Medium–High impact |
| **Leaf Smut**             | Fungus   | Black raised lesions            | Low–Medium impact  |

---

## 📊 Dataset Description

The dataset contains features related to rice leaf conditions and disease labels.

### 🔹 Typical Features

* Leaf color indicators
* Spot size & shape
* Lesion distribution
* Environmental conditions (if included)

### 🎯 Target Variable

* Disease Type (BLB, Brown Spot, Leaf Smut)

---

## 🔎 Exploratory Data Analysis (EDA)

EDA was performed to understand patterns and relationships:

* Distribution of disease classes
* Correlation between features
* Visualization using bar charts and heatmaps

📌 **Insights:**

* Certain visual patterns strongly indicate specific diseases.
* Class imbalance may exist and requires handling.

---

## 🤖 Machine Learning Model

### 🔹 Steps Performed

1. Data preprocessing & cleaning
2. Feature selection / transformation
3. Train-test split
4. Model training
5. Performance evaluation

### 🔹 Algorithms Used

* Logistic Regression
* Decision Tree
* Random Forest *(if applicable)*

---

## 📈 Model Performance

Evaluation metrics used:

* Accuracy
* Precision
* Recall
* F1 Score
* Confusion Matrix

📌 The model demonstrates effective classification of rice leaf diseases, supporting early detection.

---

## 🛠️ Tech Stack

* **Programming Language:** Python
* **Libraries:**

  * Pandas
  * NumPy
  * Matplotlib / Seaborn
  * Scikit-learn

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Pranav-Gupta-ji/Rice-Leaf-Disease-Classifier.git
cd rice-leaf-disease-classification
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Notebook

```bash
jupyter notebook Rice_Leaf_Disease_Classification.ipynb
```

---

## 🚀 Usage

* Load the dataset.
* Run the notebook cells sequentially.
* View visualizations and model results.
* Use the trained model to classify new rice leaf data.

---

## 🌍 Real-World Applications

* Smart agriculture systems
* Mobile apps for farmers
* Automated crop monitoring
* Precision farming solutions

---

## 🔮 Future Improvements

* Use deep learning (CNN) for image-based detection.
* Deploy as a web or mobile application.
* Integrate real-time field data.
* Improve accuracy with larger datasets.

---

## 👤 Author

**Pranav Gupta**
Aspiring Data Scientist | Machine Learning Enthusiast

---

## 📜 License

This project is for educational and research purposes.

---
