# TITANIC SURVIVAL PREDICTION
## Machine Learning Mini Project

### 1. Project Description
Titanic Survival Prediction is a Machine Learning classification project. The main purpose of this project is to predict whether a passenger survived or not based on different passenger features.

The model uses passenger information such as age, gender, passenger class, ticket fare, number of siblings, parents and children, and embarkation location.

### 2. Dataset Information
- Dataset Name: Titanic Dataset
- Total Original Records: 891
- Original Features: 15
- Target Column: survived
- 0 = Not Survived
- 1 = Survived

### 3. Technologies and Libraries Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook / Google Colab

### 4. Data Preprocessing
The following preprocessing steps were performed:

1. Loaded the Titanic dataset.
2. Inspected the dataset using head(), info(), shape(), and describe().
3. Removed unnecessary and redundant columns.
4. Checked duplicate records and handled duplicate rows.
5. Handled missing values in Age and Embarked columns.
6. Applied Label Encoding to categorical columns.
7. Separated input features (X) and target variable (y).
8. Split the dataset into training and testing sets.

### 5. Machine Learning Algorithms
I implemented and compared five Machine Learning classification algorithms:

1. Logistic Regression
2. K-Nearest Neighbors (KNN)
3. Naive Bayes
4. Support Vector Machine (SVM)
5. Decision Tree

### 6. Best Performing Model
After comparing the performance of all five algorithms, Support Vector Machine (SVM) achieved the best accuracy.

- Best Model: Support Vector Machine (SVM)
- Accuracy: 83%

SVM performed better than the other tested models in terms of accuracy.

### 7. Project Objective
The objective of this project is to understand the complete Machine Learning workflow, including data preprocessing, feature selection, model training, testing, and performance evaluation.

### 8. Conclusion
This project helped me understand how Machine Learning classification algorithms work on real-world datasets.

By implementing and comparing five different algorithms, I found that SVM achieved the highest accuracy of 83% among the tested models.

### 9. Future Improvements
- Improve model accuracy through hyperparameter tuning.
- Perform feature selection and optimization.
- Build a user-friendly web interface for survival prediction.
- Compare additional Machine Learning algorithms.

---
Developed as a Machine Learning Mini Project.