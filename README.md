# Applied AI Project: Cross-Domain Sentiment Analysis

## 📌 Project Overview
This repository contains the complete codebase, datasets, generated evaluation visuals, and the final academic report for the Applied Artificial Intelligence Master's assignment on **Cross-Domain Generalization in Sentiment Analysis**.

The objective of this project is to train machine learning models on a combined corpus of product reviews from three disparate domains (Books, DVDs, and Kitchen Appliances) and test their ability to accurately classify sentiment in an entirely unseen target domain (Electronics). 

We compare traditional statistical approaches (TF-IDF + Naive Bayes, K-Means Clustering) against sequence-based deep learning architectures (SimpleRNN, LSTM) to demonstrate the unique challenges of domain adaptation when grammatical syntax is replaced by bag-of-words tokenization.

---

## 📂 Repository Structure

```text
masters_assignment/
│
├── processed_acl/                  # The original Multi-Domain Sentiment Dataset
│   ├── books/                      # positive.review, negative.review
│   ├── dvd/
│   ├── electronics/                # Used exclusively as the Blind Test Set
│   └── kitchen/
│
├── results/                        # Output folder containing generated visuals and data
│   ├── Cell output 25 [DW].csv     # Raw F1-Score / Accuracy data table
│   ├── class_distribution...png    # EDA: Positive vs Negative balance per domain
│   ├── confusion_mat.png           # Evaluation: 2x2 Heatmaps for all 4 models
│   ├── distribution.png            # EDA: Pie chart of domain proportions
│   ├── f1-score.png                # Evaluation: Final F1-score bar chart
│   ├── negative-positive_words.png # EDA: Top 15 most frequent vocabulary words
│   ├── review_lengths_distri...png # EDA: Word count variance across domains
│   └── ROC.png                     # Evaluation: ROC Curves and AUC metrics
│
├── report/                         # Final documentation
│   └── Final_AppliedAI_Report.docx # Comprehensive 3,000-word academic report
│
├── sentiment_analysis.ipynb        # The primary, fully-commented Jupyter Notebook
├── sentiment_analysis.py           # Python script equivalent of the notebook
├── requirements.txt                # Environment dependencies
└── README.md                       # This file
```

---

## 🛠️ Installation & Requirements

To replicate the findings or run the Jupyter Notebook locally, you must recreate the Python environment.

1.  **Python Version**: Recommended `Python 3.8+`
2.  **Install Dependencies**: Navigate to the root directory and run:
    ```bash
    pip install -r requirements.txt
    ```
    *Dependencies include: `numpy`, `pandas`, `scikit-learn`, `matplotlib`, `seaborn`, `tensorflow`.*

---

## 🚀 Usage Instructions

The core of the assignment is contained within `sentiment_analysis.ipynb`. You can run this file using any standard Jupyter environment (e.g., VS Code, JupyterLab, Google Colab, or Kaggle).

1.  **Open the Notebook:** Launch your Jupyter environment and open `sentiment_analysis.ipynb`.
2.  **Verify Data Path:** Ensure that the `processed_acl/` folder is located in the same root directory as the notebook. The script relies on the relative path `./processed_acl` to dynamically load the 4 domains.
3.  **Run All Cells:** Execute the notebook sequentially from top to bottom. The script is highly automated and will independently:
    *   Parse the custom `word:count` format.
    *   Generate all Exploratory Data Analysis (EDA) visuals.
    *   Reconstruct pseudo-sequences for the Deep Learning models.
    *   Execute hyperparameter tuning (`GridSearchCV`) for Naive Bayes.
    *   Train the Neural Networks with `EarlyStopping` and `ReduceLROnPlateau` callbacks.
    *   Print the final `Confusion Matrices` and `ROC Curves`.

---

## 📊 Summary of Findings

*   **Naive Bayes Dominates**: By heavily leveraging `TF-IDF` to mute noisy stop-words and using `GridSearchCV` to optimize the Laplace smoothing parameter (`alpha=0.1`), the traditional Naive Bayes model achieved a highly robust **F1-Score of 0.765**.
*   **Deep Learning Struggles**: The RNN and LSTM models underperformed the traditional baseline. Because the original dataset stripped out sentence syntax in favor of bag-of-words counting, the sequence models were forced to train on randomized "pseudo-sequences," neutralizing their inherent architectural advantages.
*   **K-Means Positive Bias**: The unsupervised K-Means model exhibited severe "Positive Bias", overwhelmingly defaulting to classifying the unseen Electronics terminology as positive, highlighting the absolute necessity of supervised labels in complex cross-domain tasks.

*For a highly detailed, 3,000-word breakdown of the theoretical methodology and ethical implications of these findings, please refer to the `Final_AppliedAI_Report.docx` file located in the `/report` directory.*
