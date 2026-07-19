# Project Execution Plan: Multi-Domain Sentiment Analysis

This document outlines a detailed, step-by-step approach to achieving the highest possible grade on the Jupyter Notebook coding portion of your Applied AI assignment. 

Based on the assignment brief, we will use the **Multi-Domain Sentiment Dataset (version 2.0)**. We will focus on a high-scoring task: **Cross-domain generalization** (training on one domain like `books` and testing on another like `electronics`).

---

## 1. Data Parsing & Preprocessing (The Custom Parser)

The preprocessed data uses a custom format where each line is a review, and features are `word:count` pairs ending with a `#label#:positive/negative`. This requires a custom parser to load into a usable format.

**Step-by-Step Implementation:**
1. **Create a Parser Function**: Write a Python function that reads line by line.
2. **Extract Features**: Split each line by spaces. Extract the `#label#` (target variable).
3. **Create Dictionary**: Convert the `word:count` pairs into a Python dictionary (`{'word1': 2, 'word2': 1}`).
4. **Vectorization**: Use `sklearn.feature_extraction.DictVectorizer` to convert these dictionaries into sparse matrices for Traditional ML models.
5. **Sequence Reconstruction (For Deep Learning)**: Since the preprocessed dataset loses original word order, you must reconstruct a "pseudo-sequence" (e.g., repeating a word based on its count: `['good', 'good', 'book']`) so it can be fed into Embedding layers for the RNN/LSTM models. *Make sure to acknowledge this loss of sequence order in your final report as a limitation of using the preprocessed dataset.*

## 2. Exploratory Data Analysis (EDA)

Strong submissions require thorough EDA with visible plots in the notebook.

**Step-by-Step Implementation:**
1. **Class Distribution Plot**: Plot a seaborn bar chart to verify if the positive and negative classes are balanced in your chosen domains.
2. **Top Features Analysis**: Identify and plot the top 20 most frequent words in positive vs. negative reviews using a horizontal bar chart.
3. **Cross-Domain Overlap**: Compare the top vocabulary between the source domain (e.g., Books) and the target domain (e.g., Electronics). Visualizing this overlap will provide a great theoretical basis for why Cross-Domain Generalization is challenging (perfect for the report!).

## 3. Traditional Machine Learning Models

The assignment requires two traditional models.

**Model 1: Naive Bayes (MultinomialNB)**
*   **Why**: It is the gold standard baseline for bag-of-words text classification. 
*   **Refinement**: Implement `TfidfTransformer` on top of your word counts. Use `GridSearchCV` to tune the Laplace smoothing parameter (`alpha`).

**Model 2: K-Means Clustering (or Logistic Regression)**
*   **Why**: The brief suggests clustering. You can use K-Means (k=2) as an unsupervised approach to see if the reviews naturally separate into positive/negative clusters. Evaluate using Adjusted Rand Index or mapping clusters to majority labels.
*   **Alternative**: If clustering performs too poorly, switch to Logistic Regression and refine it using L2 regularization (`C` parameter tuning) and class weighting.

## 4. Deep Learning Models

The assignment requires two deep learning models. We will build these using PyTorch or TensorFlow/Keras.

**Model 3: Standard RNN**
*   **Architecture**: Embedding Layer -> SimpleRNN Layer -> Dense (Sigmoid/Softmax).
*   **Refinement**: Experiment with different hidden layer sizes (e.g., 32 vs 64). 

**Model 4: LSTM (Long Short-Term Memory)**
*   **Architecture**: Embedding Layer -> LSTM Layer -> Dense.
*   **Refinement**: Implement **Dropout** (e.g., 0.3 or 0.5) to prevent overfitting. Add **Early Stopping** based on validation loss to show principled model improvement.
*   *Note*: Compare the LSTM's performance against the RNN. Because the word order is scrambled (pseudo-sequences), the LSTM might not outperform traditional models like Naive Bayes. This is an excellent finding to discuss in your evaluation section!

## 5. Model Evaluation and Comparison

The final step is to rigorously evaluate the models.

**Step-by-Step Implementation:**
1. **Metrics**: Evaluate all 4 models using at least two metrics: **F1-Score** and **Accuracy** (ROC-AUC is also a great addition).
2. **Cross-Domain Testing**: 
    *   Evaluate models on the *same* domain test set (e.g., Train Books -> Test Books).
    *   Evaluate models on a *different* domain test set (e.g., Train Books -> Test Electronics).
3. **Unified Results Table**: Create a Pandas DataFrame summarizing the F1-scores of all 4 models across both testing scenarios. Print this cleanly in the notebook.
4. **Final Visualization**: Plot a grouped bar chart showing the performance drop from "Same Domain" to "Cross Domain" for all 4 models. This will serve as your "one high-quality visualization to compare the performances" requested in the brief.

---

## Recommended Notebook Structure (Cell by Cell)

*   **Cell 1**: Imports (numpy, pandas, sklearn, tensorflow/pytorch, matplotlib).
*   **Cell 2-4**: Custom Data Parsing Functions.
*   **Cell 5**: Load Dataset 1 (Source Domain) & Dataset 2 (Target Domain).
*   **Cell 6-8**: EDA (Class distribution plots, Word frequency plots).
*   **Cell 9-10**: Feature extraction (DictVectorizer, TF-IDF).
*   **Cell 11-13**: Traditional Model 1 (Naive Bayes) + Tuning + Evaluation.
*   **Cell 14-16**: Traditional Model 2 (Clustering/LogReg) + Tuning + Evaluation.
*   **Cell 17-18**: Deep Learning Data Prep (Tokenization, Padding pseudo-sequences).
*   **Cell 19-21**: Deep Learning Model 1 (RNN) + Training History Plot + Evaluation.
*   **Cell 22-24**: Deep Learning Model 2 (LSTM) + Early Stopping + Evaluation.
*   **Cell 25-26**: Consolidated Results Table and Final Comparison Bar Chart.
