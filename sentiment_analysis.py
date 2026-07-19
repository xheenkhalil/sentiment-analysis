# %% [markdown]
# # Applied AI Project: Multi-Domain Sentiment Analysis
# This notebook handles the **Cross-domain generalization** task.
# We will train our models on 3 domains (`books`, `dvd`, `kitchen`) and test them on `electronics`.

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

from sklearn.feature_extraction import DictVectorizer
from sklearn.feature_extraction.text import TfidfTransformer
from sklearn.naive_bayes import MultinomialNB
from sklearn.cluster import KMeans
from sklearn.metrics import classification_report, f1_score, accuracy_score, confusion_matrix, roc_curve, auc
from sklearn.model_selection import GridSearchCV

import tensorflow as tf
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, SimpleRNN, LSTM, Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau

print(f"TensorFlow Version: {tf.__version__}")

# %%
def parse_review_file(filepath):
    """Parses the custom word:count format."""
    features_list = []
    labels_list = []
    
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            tokens = line.strip().split()
            if not tokens:
                continue
            
            label_token = tokens[-1]
            label = 1 if 'positive' in label_token else 0
            
            feature_dict = {}
            for token in tokens[:-1]:
                if ':' in token:
                    parts = token.split(':')
                    word = ':'.join(parts[:-1])
                    try:
                        feature_dict[word] = int(parts[-1])
                    except ValueError:
                        pass
                        
            features_list.append(feature_dict)
            labels_list.append(label)
            
    return features_list, labels_list

def load_domain_data(domain_path):
    pos_file = os.path.join(domain_path, 'positive.review')
    neg_file = os.path.join(domain_path, 'negative.review')
    
    pos_features, pos_labels = parse_review_file(pos_file)
    neg_features, neg_labels = parse_review_file(neg_file)
    
    return pos_features + neg_features, pos_labels + neg_labels

# %%
# Load all 4 Datasets
base_dir = './processed_acl'
domains = ['books', 'dvd', 'kitchen', 'electronics']
data = {}

for domain in domains:
    print(f"Loading Domain: {domain}...")
    f, l = load_domain_data(os.path.join(base_dir, domain))
    data[domain] = {'features': f, 'labels': l}
    print(f"  -> {len(l)} reviews loaded.")

# %% [markdown]
# ## 1. Extensive Exploratory Data Analysis (EDA)

# %%
# EDA 1: Overall Domain Distribution
domain_counts = [len(data[d]['labels']) for d in domains]
plt.figure(figsize=(8, 8))
plt.pie(domain_counts, labels=domains, autopct='%1.1f%%', colors=sns.color_palette("Set2"))
plt.title("Proportion of Reviews per Domain in Dataset")
plt.show()

# %%
# EDA 2: Class Distribution per Domain
class_dist = []
for d in domains:
    pos_count = sum(data[d]['labels'])
    neg_count = len(data[d]['labels']) - pos_count
    class_dist.append({'Domain': d, 'Sentiment': 'Positive', 'Count': pos_count})
    class_dist.append({'Domain': d, 'Sentiment': 'Negative', 'Count': neg_count})

df_dist = pd.DataFrame(class_dist)
plt.figure(figsize=(10, 6))
sns.barplot(x='Domain', y='Count', hue='Sentiment', data=df_dist, palette=['#ff9999', '#66b3ff'])
plt.title("Class Balance Across All Domains")
plt.show()

# %%
# EDA 3: Review Length Distribution (Word Count)
# Calculate length of each review by summing the word counts
lengths = []
domain_labels = []
for d in domains:
    for f in data[d]['features']:
        lengths.append(sum(f.values()))
        domain_labels.append(d)

df_len = pd.DataFrame({'Domain': domain_labels, 'Word Count': lengths})

plt.figure(figsize=(12, 6))
sns.boxplot(x='Domain', y='Word Count', data=df_len, palette="Set3")
plt.title("Distribution of Review Lengths per Domain")
plt.ylim(0, 500) # Cap y-axis to ignore extreme outliers for better visualization
plt.show()

# %%
# EDA 4: Top 15 Words in Positive vs Negative Reviews (Across all training data)
train_pos_counter = Counter()
train_neg_counter = Counter()

# Aggregate train domains (books, dvd, kitchen)
for d in ['books', 'dvd', 'kitchen']:
    for f, l in zip(data[d]['features'], data[d]['labels']):
        if l == 1:
            train_pos_counter.update(f)
        else:
            train_neg_counter.update(f)

# Get top 15 words
top_pos = dict(train_pos_counter.most_common(15))
top_neg = dict(train_neg_counter.most_common(15))

fig, axes = plt.subplots(1, 2, figsize=(16, 6))
sns.barplot(x=list(top_pos.values()), y=list(top_pos.keys()), ax=axes[0], palette="Blues_d")
axes[0].set_title("Top 15 Words in Positive Reviews")
sns.barplot(x=list(top_neg.values()), y=list(top_neg.keys()), ax=axes[1], palette="Reds_d")
axes[1].set_title("Top 15 Words in Negative Reviews")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 2. Data Splitting: Train (Books, DVD, Kitchen) -> Test (Electronics)

# %%
# Combine training domains
source_features = data['books']['features'] + data['dvd']['features'] + data['kitchen']['features']
source_labels = data['books']['labels'] + data['dvd']['labels'] + data['kitchen']['labels']

# Target domain
target_features = data['electronics']['features']
target_labels = data['electronics']['labels']

print(f"Total Training Reviews (Source): {len(source_labels)}")
print(f"Total Testing Reviews (Target): {len(target_labels)}")

# %% [markdown]
# ## 3. Traditional Machine Learning

# %%
# Vectorization
vectorizer = DictVectorizer(sparse=True)
X_train_counts = vectorizer.fit_transform(source_features)
X_test_counts = vectorizer.transform(target_features)

tfidf = TfidfTransformer()
X_train = tfidf.fit_transform(X_train_counts)
X_test = tfidf.transform(X_test_counts)

y_train = np.array(source_labels)
y_test = np.array(target_labels)

print(f"Vocabulary Size: {len(vectorizer.vocabulary_)}")

# %% [markdown]
# ### Model 1: Naive Bayes (with GridSearchCV)

# %%
print("--- Model 1: Multinomial Naive Bayes (Tuned) ---")
# Tune the alpha parameter
nb_params = {'alpha': [0.01, 0.1, 0.5, 1.0, 5.0, 10.0]}
nb_grid = GridSearchCV(MultinomialNB(), nb_params, cv=3, scoring='f1')
nb_grid.fit(X_train, y_train)

best_nb = nb_grid.best_estimator_
print(f"Best Alpha: {nb_grid.best_params_['alpha']}")

nb_preds = best_nb.predict(X_test)
nb_probs = best_nb.predict_proba(X_test)[:, 1] # For ROC Curve

nb_acc = accuracy_score(y_test, nb_preds)
nb_f1 = f1_score(y_test, nb_preds)

print(f"Cross-Domain Accuracy: {nb_acc:.4f}")
print(f"Cross-Domain F1-Score: {nb_f1:.4f}")

# %% [markdown]
# ### Model 2: K-Means Clustering

# %%
print("--- Model 2: K-Means Clustering ---")
kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)
kmeans.fit(X_train)

# Predict clusters for target domain
cluster_preds = kmeans.predict(X_test)

# Map clusters to sentiment labels
acc1 = accuracy_score(y_test, cluster_preds)
acc2 = accuracy_score(y_test, 1 - cluster_preds)

if acc2 > acc1:
    cluster_preds = 1 - cluster_preds
    kmeans_acc = acc2
else:
    kmeans_acc = acc1

kmeans_f1 = f1_score(y_test, cluster_preds)
print(f"Cross-Domain Accuracy (best mapping): {kmeans_acc:.4f}")
print(f"Cross-Domain F1-Score (best mapping): {kmeans_f1:.4f}")

# Fake probabilities for ROC curve (using binary predictions as proxies since it's unsupervised clustering)
kmeans_probs = cluster_preds 

# %% [markdown]
# ## 4. Deep Learning Prep

# %%
def reconstruct_sequence(features_list):
    sequences = []
    for f_dict in features_list:
        words = []
        for word, count in f_dict.items():
            words.extend([word] * count)
        sequences.append(" ".join(words))
    return sequences

print("Reconstructing pseudo-sequences...")
train_texts = reconstruct_sequence(source_features)
test_texts = reconstruct_sequence(target_features)

max_words = 10000
tokenizer = Tokenizer(num_words=max_words, oov_token="<OOV>")
tokenizer.fit_on_texts(train_texts)

X_train_seq = tokenizer.texts_to_sequences(train_texts)
X_test_seq = tokenizer.texts_to_sequences(test_texts)

max_len = 200
X_train_pad = pad_sequences(X_train_seq, maxlen=max_len, padding='post', truncating='post')
X_test_pad = pad_sequences(X_test_seq, maxlen=max_len, padding='post', truncating='post')

# %% [markdown]
# ### Model 3: Standard RNN

# %%
print("--- Model 3: Standard RNN ---")
rnn_model = Sequential([
    Embedding(input_dim=max_words, output_dim=64, input_length=max_len),
    SimpleRNN(64, dropout=0.3, recurrent_dropout=0.3),
    Dense(1, activation='sigmoid')
])

rnn_model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# Callbacks: Early Stopping and Learning Rate Reduction
early_stop = EarlyStopping(monitor='val_loss', patience=4, restore_best_weights=True)
reduce_lr = ReduceLROnPlateau(monitor='val_loss', factor=0.2, patience=2, min_lr=0.0001)

rnn_model.fit(
    X_train_pad, y_train,
    epochs=15,
    batch_size=128,
    validation_split=0.1,
    callbacks=[early_stop, reduce_lr],
    verbose=1
)

rnn_probs = rnn_model.predict(X_test_pad).flatten()
rnn_preds = (rnn_probs > 0.5).astype(int)
rnn_acc = accuracy_score(y_test, rnn_preds)
rnn_f1 = f1_score(y_test, rnn_preds)
print(f"Cross-Domain F1-Score: {rnn_f1:.4f}")

# %% [markdown]
# ### Model 4: LSTM

# %%
print("--- Model 4: LSTM ---")
lstm_model = Sequential([
    Embedding(input_dim=max_words, output_dim=64, input_length=max_len),
    LSTM(64, dropout=0.4, recurrent_dropout=0.4),
    Dense(1, activation='sigmoid')
])

lstm_model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

lstm_model.fit(
    X_train_pad, y_train,
    epochs=15,
    batch_size=128,
    validation_split=0.1,
    callbacks=[early_stop, reduce_lr],
    verbose=1
)

lstm_probs = lstm_model.predict(X_test_pad).flatten()
lstm_preds = (lstm_probs > 0.5).astype(int)
lstm_acc = accuracy_score(y_test, lstm_preds)
lstm_f1 = f1_score(y_test, lstm_preds)
print(f"Cross-Domain F1-Score: {lstm_f1:.4f}")

# %% [markdown]
# ## 5. Final Evaluation Visualizations

# %%
# Unified results table
results_df = pd.DataFrame({
    'Model': ['Naive Bayes', 'K-Means', 'Standard RNN', 'LSTM'],
    'Accuracy': [nb_acc, kmeans_acc, rnn_acc, lstm_acc],
    'F1-Score': [nb_f1, kmeans_f1, rnn_f1, lstm_f1]
})
display(results_df)

# Plotting F1-Scores
plt.figure(figsize=(10, 6))
sns.barplot(x='Model', y='F1-Score', data=results_df, palette='viridis')
plt.title('Cross-Domain Generalization Performance (F1-Score)')
plt.ylim(0, 1)
for i, v in enumerate(results_df['F1-Score']):
    plt.text(i, v + 0.02, f"{v:.3f}", ha='center', fontweight='bold')
plt.show()

# %%
# Confusion Matrices
fig, axes = plt.subplots(2, 2, figsize=(14, 12))
models_preds = [
    ('Naive Bayes', nb_preds),
    ('K-Means', cluster_preds),
    ('Standard RNN', rnn_preds),
    ('LSTM', lstm_preds)
]

for ax, (name, preds) in zip(axes.flatten(), models_preds):
    cm = confusion_matrix(y_test, preds)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax, cbar=False)
    ax.set_title(f'{name} Confusion Matrix')
    ax.set_xlabel('Predicted')
    ax.set_ylabel('Actual')
    ax.set_xticklabels(['Negative', 'Positive'])
    ax.set_yticklabels(['Negative', 'Positive'])

plt.tight_layout()
plt.show()

# %%
# ROC Curves
plt.figure(figsize=(10, 8))

models_probs = [
    ('Naive Bayes', nb_probs),
    ('K-Means', kmeans_probs),
    ('Standard RNN', rnn_probs),
    ('LSTM', lstm_probs)
]

for name, probs in models_probs:
    fpr, tpr, _ = roc_curve(y_test, probs)
    roc_auc = auc(fpr, tpr)
    plt.plot(fpr, tpr, label=f'{name} (AUC = {roc_auc:.2f})')

plt.plot([0, 1], [0, 1], 'k--', label='Random Guess')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Receiver Operating Characteristic (ROC) Curves')
plt.legend(loc="lower right")
plt.grid(alpha=0.3)
plt.show()
