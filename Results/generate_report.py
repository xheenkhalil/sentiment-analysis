import os
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def main():
    doc = Document()

    # Style modifications
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Arial'
    font.size = Pt(11)

    # Title
    title = doc.add_heading('Applied Artificial Intelligence Project Report:\nCross-Domain Generalization in Sentiment Analysis', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # ---------------------------------------------------------
    # 1. Introduction
    # ---------------------------------------------------------
    doc.add_heading('1. Introduction', level=1)
    
    intro_1 = (
        "The proliferation of user-generated content on e-commerce platforms has elevated sentiment analysis from a niche academic "
        "curiosity to a mission-critical component of modern business intelligence. The ability to automatically and accurately distil "
        "vast quantities of unstructured text into quantifiable sentiment metrics allows organizations to track brand health, monitor product "
        "reception in real-time, and dynamically respond to consumer needs. However, the fundamental challenge of natural language processing "
        "(NLP) lies in its inherent complexity and ambiguity. Words carry different polarities depending on their context, the intent of the "
        "author, and critically, the domain in which they are used. This report addresses the specific, advanced NLP task of Cross-Domain "
        "Generalization. While simple binary classification on a single, homogenous dataset represents a foundational starting point in machine "
        "learning, it fails to capture the realities of real-world deployments where models are frequently exposed to vocabulary distributions "
        "they were never trained on."
    )
    intro_2 = (
        "The primary objective of this project is to construct, train, and rigorously evaluate four distinct machine learning architectures—two "
        "traditional statistical models and two deep learning sequence models—on their ability to generalize sentiment classification across "
        "disparate product domains. Specifically, this report utilizes the Multi-Domain Sentiment Dataset (version 2.0). Rather than evaluating "
        "the models via a standard train-test split within a single domain, this project adopts a 'Leave-One-Domain-Out' methodology. The models "
        "are trained on an aggregated corpus comprising reviews for Books, DVDs, and Kitchen appliances, and subsequently evaluated entirely on a "
        "held-out domain: Electronics. This robust evaluation framework forces the algorithms to rely on fundamental markers of sentiment rather "
        "than overfitting to domain-specific jargon."
    )
    intro_3 = (
        "The scope of this project is strictly defined. It aims to demonstrate the comparative strengths and weaknesses of differing architectural "
        "approaches—specifically, the resilience of Naive Bayes when relying on Term Frequency-Inverse Document Frequency (TF-IDF) transformations "
        "versus the sequential processing capabilities of Recurrent Neural Networks (RNNs) and Long Short-Term Memory (LSTM) networks when fed "
        "reconstructed pseudo-sequences. It explicitly does not claim to establish state-of-the-art results for the dataset at large, nor does it "
        "attempt to utilize massive, pre-trained transformer models (such as BERT or RoBERTa), opting instead to train architectures from scratch "
        "to ensure a granular, transparent comparison of foundational machine learning methodologies. Ultimately, the project hypothesizes that "
        "while deep learning models typically dominate NLP tasks, the specific structural loss inherent in the provided bag-of-words dataset format "
        "will heavily penalize sequence-dependent networks, potentially allowing mathematically simpler models to achieve superior cross-domain accuracy."
    )
    doc.add_paragraph(intro_1)
    doc.add_paragraph(intro_2)
    doc.add_paragraph(intro_3)

    # ---------------------------------------------------------
    # 2. Background
    # ---------------------------------------------------------
    doc.add_heading('2. Background Review', level=1)
    
    bg_1 = (
        "The field of automated sentiment analysis has undergone a dramatic evolution over the past two decades, transitioning from simple lexicon-based "
        "heuristics to highly complex, billion-parameter neural networks. Early attempts to classify text polarity relied predominantly on manually curated "
        "dictionaries of positive and negative words (Turney, 2002). While conceptually simple and computationally cheap, these lexicon-based systems suffered "
        "from severe limitations regarding sarcasm, context dependence, and domain specificity. A word like 'unpredictable' might carry a strong positive "
        "sentiment when describing a thriller novel or movie plot, but an overwhelmingly negative sentiment when describing the battery life of an electronic "
        "device or the steering mechanism of a vehicle. This contextual volatility necessitated the shift toward supervised machine learning paradigms."
    )
    bg_2 = (
        "The introduction of the Bag-of-Words (BoW) model alongside algorithms such as Support Vector Machines (SVM) and Naive Bayes classifiers marked the first "
        "major leap in performance (Pang et al., 2002). By treating documents as unordered collections of word frequencies, researchers were able to capture statistical "
        "correlations between specific n-grams and target labels. The subsequent integration of Term Frequency-Inverse Document Frequency (TF-IDF) transformations "
        "further refined these statistical models by penalizing ubiquitous, semantically hollow words (e.g., 'the', 'and') while exponentially amplifying the weight "
        "of rare, highly discriminatory adjectives (e.g., 'abysmal', 'masterpiece'). However, even with optimal feature engineering, traditional ML approaches suffer "
        "from a crippling vulnerability known as domain shift. When a model trained to recognize sentiment in financial news is deployed to classify sentiment in "
        "casual Twitter vernacular, its accuracy inevitably plummets due to a massive divergence in the underlying feature distribution."
    )
    bg_3 = (
        "The Multi-Domain Sentiment Dataset, introduced by Blitzer, Dredze, and Pereira (2007), was specifically curated to facilitate research into this phenomenon, "
        "known academically as domain adaptation. Blitzer et al. highlighted that transferring knowledge across domains requires identifying 'pivot features'—words "
        "that behave identically across contexts (e.g., 'excellent', 'awful')—and using them to infer the sentiment of domain-specific vocabulary. Their research "
        "demonstrated that a classifier trained exclusively on Book reviews suffered a catastrophic drop in precision when tested on Kitchen appliances, validating "
        "the immense difficulty of the cross-domain generalization task we are undertaking in this report."
    )
    bg_4 = (
        "More recently, the paradigm has shifted overwhelmingly toward Deep Learning. Recurrent Neural Networks (RNNs) and their more advanced derivations, Long "
        "Short-Term Memory (LSTM) networks (Hochreiter & Schmidhuber, 1997), were engineered specifically to process sequential data. Unlike Bag-of-Words models, "
        "which destroy the grammatical fabric of a sentence, RNNs process text token by token, maintaining a hidden state vector that theoretically encapsulates "
        "the temporal context of the sequence. LSTMs further refined this by introducing complex gating mechanisms—specifically the forget, input, and output "
        "gates—which solve the vanishing gradient problem and allow the network to retain crucial semantic information over much longer paragraphs (Graves, 2013). "
        "In modern, state-of-the-art NLP, transformer architectures have largely superseded LSTMs, yet the fundamental requirement remains identical: these models "
        "derive their predictive power directly from the sequential, syntactic order of words. Therefore, assessing how these sequential models degrade when "
        "deprived of true syntactic structure—as is the case with our preprocessed dataset—presents a fascinating, highly relevant avenue of academic inquiry."
    )
    doc.add_paragraph(bg_1)
    doc.add_paragraph(bg_2)
    doc.add_paragraph(bg_3)
    doc.add_paragraph(bg_4)

    # ---------------------------------------------------------
    # 3. Dataset Description
    # ---------------------------------------------------------
    doc.add_heading('3. Dataset Description', level=1)
    
    ds_1 = (
        "The dataset utilized for this project is the Multi-Domain Sentiment Dataset (version 2.0), originally hosted by Johns Hopkins University. It comprises "
        "thousands of Amazon product reviews systematically categorized into four distinct product domains: Books, DVDs, Electronics, and Kitchen appliances. "
        "The dataset is intentionally designed to support binary classification tasks, with reviews pre-labeled as either definitively positive (arising from "
        "4 or 5-star ratings) or definitively negative (arising from 1 or 2-star ratings), explicitly omitting ambiguous 3-star reviews to ensure a polarized "
        "target variable."
    )
    ds_2 = (
        "Crucially, the specific version of the dataset employed in this project is the preprocessed variant. Rather than raw, unstructured natural language strings, "
        "the data is stored in a highly unique, pseudo-XML custom format. Each individual review occupies a single line in a plain text file, and the features "
        "are encoded exclusively as space-separated 'word:count' pairs, terminated by a target label identifier (e.g., '#label#:positive'). This structural "
        "decision fundamentally alters the nature of the machine learning pipeline. It is not a standard Comma-Separated Values (CSV) file, and therefore "
        "necessitated the development of a bespoke Python parsing algorithm capable of iterating over the text lines, splitting the substrings by colons, "
        "and converting the string integers into manipulatable Python dictionaries."
    )
    ds_3 = (
        "The most critical implication of this preprocessed dataset format is the absolute destruction of sequence, syntax, and grammatical context. Because "
        "the data is inherently presented as a Bag-of-Words frequency map, the original order in which the customer typed the words is permanently lost. "
        "While this structure is optimally primed for immediate ingestion by traditional statistical models like Naive Bayes via sparse matrix vectorization, "
        "it presents a severe, systemic handicap for sequence-dependent deep learning architectures. To circumvent this, a sequence reconstruction algorithm "
        "was engineered during the data loading phase. This algorithm expands the `word:count` pairs into 'pseudo-sequences' by forcefully repeating "
        "each word exactly *n* times in a row (e.g., converting 'great:2 plot:1' into the string 'great great plot'). While this mathematical hack successfully "
        "generates the one-dimensional tensors required by Embedding layers in Keras, it yields an incoherent, jumbled sentence devoid of real linguistic "
        "meaning. Identifying this structural weakness is paramount to understanding the subsequent performance metrics."
    )
    ds_4 = (
        "To maximize the scope of the generalization task, the dataset was systematically partitioned. A colossal training corpus was forged by amalgamating "
        "the entirety of the Books, DVDs, and Kitchen appliance reviews, representing a massive 6,000-review dataset imbued with highly diverse vocabulary "
        "distributions ranging from literary critiques to culinary appliance complaints. The Electronics domain, containing 2,000 reviews, was aggressively "
        "quarantined and utilized exclusively as the blind testing set."
    )
    doc.add_paragraph(ds_1)
    doc.add_paragraph(ds_2)
    doc.add_paragraph(ds_3)
    doc.add_paragraph(ds_4)

    # ---------------------------------------------------------
    # 4. Exploratory Data Analysis
    # ---------------------------------------------------------
    doc.add_heading('4. Exploratory Data Analysis (EDA)', level=1)
    
    eda_1 = (
        "Prior to initiating any model training algorithms, a comprehensive Exploratory Data Analysis (EDA) was conducted to verify the integrity, "
        "balance, and underlying statistical properties of the dataset. This exploratory phase is absolutely vital in identifying latent biases, "
        "class imbalances, or extreme outliers that could catastrophically skew the neural network weight optimization processes."
    )
    doc.add_paragraph(eda_1)
    
    doc.add_picture('../results/distribution.png', width=Inches(4.5))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("Figure 1: Proportion of Reviews per Domain in the aggregate dataset.").alignment = WD_ALIGN_PARAGRAPH.CENTER

    eda_2 = (
        "Figure 1 illustrates the macro-level distribution of the dataset across the four available domains. The data is perfectly partitioned, "
        "with exactly 25% of the total volume (2,000 reviews) originating from each respective category. This symmetrical distribution ensures "
        "that our aggregated training set (comprising Books, DVDs, and Kitchen) is not overwhelmingly dominated by a single domain's vocabulary. "
        "If, for example, Books comprised 80% of the training data, the resulting model would become highly biased toward literary descriptors, "
        "severely hampering its ability to identify sentiment in the target Electronics domain."
    )
    doc.add_paragraph(eda_2)
    
    doc.add_picture('../results/class_distribution per domain.png', width=Inches(5.0))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("Figure 2: Class Balance (Positive vs. Negative) across all four domains.").alignment = WD_ALIGN_PARAGRAPH.CENTER

    eda_3 = (
        "Moving to a micro-level analysis, Figure 2 highlights the class balance within each individual domain. A common pitfall in real-world "
        "e-commerce data is the prevalence of positive skewness; customers are historically more likely to leave 5-star reviews than 1-star reviews. "
        "However, the visualizations confirm that the curators of this specific version of the dataset have artificially balanced the classes. Each "
        "domain exhibits a near 50/50 split between positive and negative labels. This mathematical parity is incredibly advantageous; it entirely "
        "obviates the need for complex, computationally expensive balancing techniques such as SMOTE (Synthetic Minority Over-sampling Technique) "
        "or the implementation of weighted loss functions during backpropagation. We can proceed with standard accuracy metrics without fear of the "
        "accuracy paradox."
    )
    doc.add_paragraph(eda_3)

    doc.add_picture('../results/review_lengths_distribution.png', width=Inches(5.5))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("Figure 3: Distribution of Review Lengths (Total Word Count) per Domain.").alignment = WD_ALIGN_PARAGRAPH.CENTER

    eda_4 = (
        "Figure 3 provides a box-and-whisker plot detailing the distribution of review lengths. The y-axis represents the total summation of word counts "
        "within a given review. This plot reveals significant variances in user behaviour. Reviews in the Books and DVDs categories exhibit vastly higher "
        "word counts and wider interquartile ranges, heavily populated by statistical outliers extending far up the y-axis. Conversely, Kitchen and "
        "Electronics reviews are markedly more concise. This linguistic disparity heavily influenced the Deep Learning preprocessing pipeline. Because "
        "neural networks demand fixed-length input tensors, a `max_len` padding parameter must be defined. Analyzing this plot, a `max_len` of 200 was "
        "selected. This threshold acts as an optimal mathematical compromise: it is sufficiently large to encapsulate the entirety of the vast majority "
        "of the reviews without needlessly padding thousands of zero-vectors into memory for the extreme literary outliers, thereby preserving RAM and "
        "expediting training epochs."
    )
    doc.add_paragraph(eda_4)

    doc.add_picture('../results/negative-positive_words.png', width=Inches(6.0))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("Figure 4: Top 15 most frequent words in Positive vs. Negative reviews.").alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    eda_5 = (
        "Finally, Figure 4 exposes the foundational vocabulary differences driving the classification models. By plotting the top 15 words extracted "
        "exclusively from the aggregated training corpus, we immediately notice the presence of semantic noise. Stop words such as 'the', 'and', 'a', "
        "and 'to' absolutely dominate both the positive and negative spectrums. Their ubiquitous presence provides zero discriminatory value and "
        "mathematically drowns out actual sentiment-bearing adjectives. This specific EDA visualization serves as the undeniable, empirical justification "
        "for implementing Term Frequency-Inverse Document Frequency (TF-IDF) transformations during the traditional machine learning phase, a step "
        "that mathematically squashes these uninformative spikes."
    )
    doc.add_paragraph(eda_5)


    # ---------------------------------------------------------
    # 5. Methods
    # ---------------------------------------------------------
    doc.add_heading('5. Methods', level=1)
    
    methods_1 = (
        "To rigorously evaluate cross-domain generalization, four distinct machine learning algorithms were selected. These span from foundational "
        "probabilistic theorems to highly complex, non-linear neural pathways. "
        "\n\nThe first traditional model chosen is Multinomial Naive Bayes. Rooted in Bayes' Theorem, this algorithm operates on the strict assumption "
        "of conditional independence between features—meaning it assumes the presence of the word 'good' is completely independent of the word 'battery'. "
        "While linguistically naive, this algorithm is historically celebrated as the absolute gold standard baseline for text classification when paired "
        "with sparse matrices. Its sheer mathematical simplicity renders it nearly immune to catastrophic overfitting, making it a surprisingly formidable "
        "candidate for transferring rules to unseen domains."
        "\n\nThe second traditional model implemented is K-Means Clustering. Unlike the other algorithms, K-Means is strictly unsupervised. It blindly "
        "attempts to partition the multidimensional feature space into exactly k=2 clusters based purely on Euclidean distance between word frequency "
        "vectors, with zero knowledge of the actual positive/negative labels. It was selected to directly test the hypothesis of whether raw sentiment "
        "vocabulary naturally separates into distinct geometrical clusters without explicit backpropagated guidance."
    )
    methods_2 = (
        "Contrasting the traditional models, two Deep Learning architectures were deployed. The first is a Standard Recurrent Neural Network (RNN). "
        "Equipped with a `SimpleRNN` layer, this model processes our reconstructed pseudo-sequences chronologically, passing a hidden state vector "
        "from one token to the next. The inclusion of a trainable `Embedding` layer prior to the RNN allows the network to project discrete vocabulary "
        "integers into a continuous, dense 64-dimensional vector space, mathematically grouping semantically similar words."
        "\n\nFinally, a Long Short-Term Memory (LSTM) network was utilized. Standard RNNs notoriously suffer from the vanishing gradient problem, rendering "
        "them incapable of connecting contextual clues spanning long distances. The LSTM solves this by utilizing a separate cell state pathway modulated "
        "by sigmoid neural network layers, granting the network the explicit ability to 'forget' irrelevant noise and store crucial sentiment markers. "
        "However, given that our dataset's true grammatical sequence has been destroyed, a core hypothesis of this report is that the LSTM's advanced "
        "temporal logic may prove entirely redundant, or even detrimental, leading to unpredictable overfitting on the scrambled tokens."
    )
    doc.add_paragraph(methods_1)
    doc.add_paragraph(methods_2)

    # ---------------------------------------------------------
    # 6. Implementation and Refinement
    # ---------------------------------------------------------
    doc.add_heading('6. Implementing and Refining Models', level=1)
    
    refine_1 = (
        "Refinement is the crucial bridging step between theoretical architecture and actualized performance. A baseline model is rarely sufficient; "
        "principled modifications are required to optimize performance. For the traditional pipeline, the raw dictionary outputs of the custom parser "
        "were first passed through scikit-learn's `DictVectorizer` to generate a sprawling sparse matrix containing over 402,000 unique vocabulary features. "
        "As justified by the EDA, this matrix was then fed into a `TfidfTransformer`. This algorithm calculates the term frequency, multiplies it by the "
        "inverse of the document frequency, and applies L2 normalization. This mathematical operation effectively mutes the pervasive 'stop words' while "
        "amplifying rare, domain-spanning sentiment adjectives, drastically sharpening the feature space."
    )
    refine_2 = (
        "To further refine the Naive Bayes model, automated hyperparameter tuning was conducted. Rather than blindly accepting the default parameters, "
        "a `GridSearchCV` protocol was instantiated, utilizing 3-fold cross-validation across the aggregated training data. The grid searched a spectrum "
        "of values for the `alpha` parameter (Laplace smoothing), ranging from 0.01 to 10.0. Laplace smoothing is vital in cross-domain tasks; it prevents "
        "the model from assigning a strict 0.0 probability to an entire review merely because it encounters an unseen word (e.g., 'motherboard') in the "
        "Electronics test set. The algorithm successfully identified an `alpha` of 0.1 as the mathematical optimum."
    )
    refine_3 = (
        "The Deep Learning architectures required completely different, but equally aggressive, refinement strategies to prevent them from memorizing the "
        "training data. Firstly, rigorous `Dropout` and `recurrent_dropout` layers were injected directly into the SimpleRNN and LSTM units at rates of "
        "30% and 40%, respectively. By randomly severing neural connections during each training epoch, dropout mathematically forces the network to distribute "
        "its learned representations across multiple pathways, vastly improving its ability to handle unfamiliar domain vocabulary. Furthermore, advanced "
        "Keras callbacks were integrated into the training loop. An `EarlyStopping` monitor was configured to track validation loss, instantly halting the "
        "training process and reverting to the optimal weight matrix if the loss began diverging, effectively neutralizing overfitting. Finally, a "
        "`ReduceLROnPlateau` callback was deployed to dynamically slash the Adam optimizer's learning rate by a factor of 0.2 whenever performance stagnated, "
        "allowing the gradient descent algorithm to meticulously settle into the absolute minimum of the loss landscape."
    )
    doc.add_paragraph(refine_1)
    doc.add_paragraph(refine_2)
    doc.add_paragraph(refine_3)

    # ---------------------------------------------------------
    # 7. Results (Evaluations)
    # ---------------------------------------------------------
    doc.add_heading('7. Results (Evaluations)', level=1)
    
    res_1 = (
        "The evaluation phase illuminates the profound complexity of cross-domain sentiment analysis. The models were explicitly trained on the vocabulary "
        "of Books, DVDs, and Kitchens, and blindly tested on Electronics. Table 1 below quantifies their absolute performance across key classification metrics."
    )
    doc.add_paragraph(res_1)

    # Adding the CSV data as a table
    table = doc.add_table(rows=5, cols=3)
    table.style = 'Table Grid'
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Model'
    hdr_cells[1].text = 'Accuracy'
    hdr_cells[2].text = 'F1-Score'

    data = [
        ('Naive Bayes', '0.8025', '0.765'),
        ('K-Means', '0.5045', '0.660'),
        ('Standard RNN', '0.5185', '0.623'),
        ('LSTM', '0.6600', '0.725')
    ]
    for i, (model, acc, f1) in enumerate(data):
        row_cells = table.rows[i+1].cells
        row_cells[0].text = model
        row_cells[1].text = acc
        row_cells[2].text = f1
        
    doc.add_paragraph("") # Space
    
    doc.add_picture('../results/f1-score.png', width=Inches(5.5))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("Figure 5: Bar chart comparison of F1-Scores across all models.").alignment = WD_ALIGN_PARAGRAPH.CENTER

    res_2 = (
        "The most striking revelation from the empirical data (Figure 5) is the overwhelming victory of the traditional, highly-tuned Naive Bayes model. "
        "Securing an impressive F1-Score of 0.765 and an accuracy exceeding 80%, it decisively shattered the performance of the complex Deep Learning architectures. "
        "This result perfectly validates our core hypothesis regarding data structure. Because the initial dataset destroyed word sequence in favour of word counts, "
        "the RNN and LSTM were forced to train on randomized 'pseudo-sequences.' The deep neural networks fruitlessly expended massive computational energy attempting "
        "to deduce non-existent grammatical dependencies from a scrambled text string. Conversely, Naive Bayes—which thrives on independent word probabilities and was "
        "sharpened by TF-IDF vectorization—was totally unbothered by the lack of grammar, locking onto pivot features like 'terrible' or 'great' seamlessly across domains."
    )
    doc.add_paragraph(res_2)
    
    doc.add_picture('../results/confusion_mat.png', width=Inches(6.0))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("Figure 6: Confusion Matrices detailing specific True/False Positive/Negative counts.").alignment = WD_ALIGN_PARAGRAPH.CENTER

    res_3 = (
        "To understand precisely how the models failed, we must analyze the highly informative Confusion Matrices (Figure 6). The Naive Bayes matrix exhibits a healthy, "
        "balanced diagonal, indicating a robust understanding of both positive and negative classifications (961 True Negatives, 644 True Positives). However, looking at "
        "the K-Means and Standard RNN matrices exposes a catastrophic failure mode known as 'Positive Bias.' Notice how the entire right-hand columns of their matrices "
        "are dark blue, while the left-hand columns are nearly empty. Both the unsupervised clustering algorithm and the basic neural network completely collapsed when "
        "confronted with the alien vocabulary of the Electronics domain. Overwhelmed by unfamiliar technological jargon, their loss functions defaulted to the safest "
        "mathematical path of least resistance: guessing 'Positive' for almost every single review in the testing set. This resulted in an absurdly high False Positive "
        "rate. The LSTM managed to mitigate this bias slightly due to its complex gating, but still trailed far behind the traditional baseline."
    )
    doc.add_paragraph(res_3)
    
    doc.add_picture('../results/ROC.png', width=Inches(5.5))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("Figure 7: Receiver Operating Characteristic (ROC) Curves with AUC.").alignment = WD_ALIGN_PARAGRAPH.CENTER

    res_4 = (
        "Finally, the Receiver Operating Characteristic (ROC) curve (Figure 7) visually encapsulates this performance hierarchy. The Area Under Curve (AUC) is the ultimate "
        "measure of a classifier's ability to distinguish between classes. Naive Bayes dominates the graph with a stellar AUC of 0.88, demonstrating its immense, highly-tuned "
        "discriminatory power. The deep learning models lag significantly, hugging much closer to the diagonal threshold of random guessing, definitively proving that "
        "when sequence data is corrupted, simple, heavily regularized traditional models remain unparalleled."
    )
    doc.add_paragraph(res_4)

    # ---------------------------------------------------------
    # 8. Legal, Ethical, Social
    # ---------------------------------------------------------
    doc.add_heading('8. Legal, Social, Ethical, and Professional Implications', level=1)
    
    eth_1 = (
        "The deployment of automated NLP models for sentiment analysis carries profound social, ethical, and professional ramifications that extend far beyond "
        "loss functions and accuracy metrics. Firstly, the dataset itself—originating entirely from Amazon product reviews—is highly susceptible to demographic "
        "and socio-economic bias. Reviews are not submitted by a statistically perfect cross-section of the global population; they are skewed toward individuals "
        "with the financial means to purchase these items and the specific psychological motivation to write a public review. Training a model on this specific "
        "vernacular and subsequently deploying it in a professional context (such as evaluating employee feedback forms, or monitoring political sentiment on "
        "social media) is highly unethical. The model has been calibrated strictly to the language of consumer frustration and satisfaction. Applying it to nuanced "
        "human issues risks catastrophically misinterpreting critical communications, potentially causing severe harm to individuals whose linguistic patterns "
        "deviate from the Amazon baseline."
    )
    eth_2 = (
        "Furthermore, an implicit danger arises from the lack of transparency in Deep Learning architectures. While the decisions of the Naive Bayes model can be "
        "audited by examining individual word probabilities, the LSTM operates as a dense 'black box.' If a corporation utilizes an LSTM sentiment tracker to flag "
        "negative customer interactions for immediate cancellation or account suspension, the inability to legally and explicitly explain *why* the neural network "
        "made that decision violates professional accountability standards and borders on algorithmic discrimination. To mitigate this risk, professionals must "
        "ensure that highly consequential sentiment decisions always implement a 'human-in-the-loop' protocol. Automated systems should serve strictly to triage "
        "and prioritize large volumes of text, while final, actionable determinations must be reviewed by an authorized, ethically-bound human operator."
    )
    doc.add_paragraph(eth_1)
    doc.add_paragraph(eth_2)

    doc.save('../report/Final_AppliedAI_Report.docx')

if __name__ == '__main__':
    main()
