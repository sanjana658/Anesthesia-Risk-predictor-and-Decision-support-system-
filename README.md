ANESTHESIA RISK PREDICTOR AND DECISION MAKING ASSISTANT

This project is a Machine Learning-based system designed to assist in anesthesia-related decision-making before and after surgery.

It analyzes patient data such as age, BMI, surgery duration, and other clinical factors to:
- Predict anesthesia risk (Low / High)
- Identify risk factors
- Provide precautionary recommendations
- Support safer surgical planning
To build a decision-support tool that helps improve patient safety by predicting anesthesia risk using machine learning techniques.

The dataset includes the following attributes:

- Age
- Gender
- BMI
- Surgery Type
- Surgery Duration
- Anesthesia Type
- Pain Level
- Outcome (Target Variable)
- Removed irrelevant text columns (PreoperativeNotes, PostoperativeNotes, Complications)
- Converted SurgeryDuration from string ("167 min") → numeric (167)
- Handled missing values
- Encoded categorical variables:
  - Gender
  - Surgery Type
  - Anesthesia Type

Models tested:
- Logistic Regression
- Decision Tree
- K-Nearest Neighbors (KNN)
- Random Forest  (Selected)
Although KNN showed a higher AUC score, Random Forest was selected because:

- More stable and robust
- Handles noise better
- Works well with mixed features
- Less sensitive to scaling
- Provides feature importance
- Better suited for real-world healthcare applications

