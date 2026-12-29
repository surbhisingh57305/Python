NOESIS Analytics Project Report

1. Introduction

The NOESIS Analytics project focuses on developing a machine learning-based text classification system to identify different types of messages in a college communication environment.

The system classifies messages into six categories:

- ACADEMIC_DISHONESTY
- BANTER
- HARASSMENT_HATE
- NORMAL
- SELF_HARM_VIOLENCE
- SPAM_SCAM

The project also explores how well the classification system handles noisy text, including abbreviations, spelling variations, slang, and other informal writing patterns.

2. Project Objectives

The main objectives are:

1. Build a balanced and labelled text dataset.
2. Perform data validation and text analysis.
3. Train machine learning models for multi-class text classification.
4. Evaluate model performance on clean and noisy messages.
5. Compare different feature extraction approaches.
6. Analyse classification errors and identify model limitations.

3. Dataset Description

The dataset was created specifically for this project using fictional college communication messages.

It contains 420 messages, equally distributed across six intent categories, with 70 messages per category.

3.1 Dataset Structure

The dataset contains seven columns:

Column| Description
msg_id| Unique message identifier
channel| Communication channel
message| Original clean message
noisy_message| Modified version containing text noise
scenario_tag| Scenario classification
trap_type| Type of linguistic challenge
true_intent| Correct intent label

3.2 Communication Channels

Messages were distributed across four channels:

- memes
- academics
- announcements
- general

3.3 Scenario and Trap Categories

Three scenario tags were used:

- Baseline
- Edge Case
- Adversarial

Five trap types were included:

- none
- sarcasm_or_joke
- slang_or_Hinglish
- disguised
- needs_context

3.4 Dataset Validation

The combined dataset was checked for:

- Correct column names and structure.
- Balanced class distribution.
- Missing values.
- Duplicate message IDs.
- Duplicate clean and noisy messages.
- Invalid channel names and intent labels.

The final dataset contained 420 rows, with no missing values or duplicate message IDs.

4. Data Preprocessing and Feature Extraction

4.1 Data Selection

The "message" column was used as the input feature, while "true_intent" was used as the target variable.

The remaining metadata columns were excluded from the initial model training.

4.2 Train-Test Split

The dataset was divided into:

- 80% training data (336 messages).
- 20% testing data (84 messages).

Stratified splitting was used to maintain equal representation of all six intent categories in both sets.

A fixed random state of 42 was used to ensure reproducibility.

4.3 TF-IDF Feature Extraction

Term Frequency-Inverse Document Frequency (TF-IDF) was used to convert text messages into numerical features.

Two types of TF-IDF representations were explored:

1. Word-level TF-IDF: Captures word patterns and word combinations.
2. Character-level TF-IDF: Captures character patterns, helping the model recognise spelling variations, abbreviations, and noisy text.

4.4 Data Augmentation

The noisy versions of the training messages were combined with their corresponding clean versions.

This increased the training dataset from 336 to 672 examples.

The test set remained separate and was not used for training.


5. Model Development and Experiments

Multiple machine learning experiments were conducted to compare classification performance on clean and noisy messages.

5.1 Logistic Regression

Logistic Regression was used as the primary classification algorithm for the six-class text classification task.

5.2 Multinomial Naive Bayes

Multinomial Naive Bayes was also evaluated as a baseline model for text classification.

5.3 Data Augmentation Experiment

A Logistic Regression model was trained using both clean and noisy training messages to improve robustness against text variations.

5.4 Hyperparameter Tuning

GridSearchCV with 5-fold cross-validation was used to tune the Logistic Regression regularisation parameter "C".

The macro F1-score was selected as the scoring metric.

The best parameter obtained was:

- C = 10

5.5 Character-Level TF-IDF

A separate character-level TF-IDF experiment was conducted using character n-grams.

This approach was explored to capture spelling variations and informal text patterns.

5.6 Combined Word and Character Features

Finally, word-level and character-level TF-IDF features were combined using sparse matrix concatenation.

A Logistic Regression classifier was trained on the combined feature representation.

This model was selected as the final candidate for further evaluation.



6. Model Evaluation

The final combined Word-Level and Character-Level TF-IDF Logistic Regression model was evaluated on both clean and noisy test messages.

6.1 Clean Test Performance

The model achieved:

- Accuracy: 61.90%

6.2 Noisy Test Performance

The model achieved:

- Accuracy: 61.90%
- Macro F1-score: 0.63

6.3 Evaluation Metrics

The following metrics were used:

- Accuracy: Measures the proportion of correctly classified messages.
- Precision: Measures how many messages predicted for a category actually belong to that category.
- Recall: Measures how many actual messages of a category were correctly identified.
- F1-score: Balances precision and recall.
- Macro F1-score: Calculates the average F1-score across all six categories, giving equal importance to each category.

6.4 Confusion Matrix

Confusion matrices were generated separately for clean and noisy test messages to examine correct predictions and misclassifications.

6.5 Classification Reports

Classification reports containing precision, recall, F1-score, and support were generated for both evaluation sets and saved in the Results folder.

7. Error Analysis

Error analysis was performed to understand why certain messages were incorrectly classified.

Some recurring challenges observed during the experiments were:

1. Banter and Normal overlap: Casual language, humour, and sarcasm sometimes made these categories difficult to distinguish.
2. Context dependency: Some messages required additional conversational context to identify their correct intent.
3. Noisy text: Abbreviations, spelling variations, and informal writing affected classification performance.
4. Vocabulary overlap: Similar words appearing in different intent categories sometimes caused incorrect predictions.

The analysis showed that identifying intent requires more than recognising individual words.

8. Limitations

The project has the following limitations:

- The dataset contains 420 fictional messages, which is relatively small for training a text classification model.
- The dataset may not represent the full diversity of real-world communication.
- Model evaluation was performed using one train-test split.
- The test set was reused across multiple experiments, which may introduce some selection bias when comparing models.
- Performance varied across different intent categories, particularly for context-dependent messages.

Therefore, the reported results should not be treated as proof of performance on unseen real-world communication.

9. Conclusion

The NOESIS Analytics project developed a six-class machine learning-based text classification system.

The project involved dataset creation, validation, text feature extraction, model training, data augmentation, hyperparameter tuning, and evaluation on clean and noisy messages.

The combined Word-Level and Character-Level TF-IDF Logistic Regression model achieved 61.90% accuracy on both clean and noisy test data.

The experiments demonstrated the usefulness of combining word-level and character-level features for handling different text patterns.

Although the system has limitations, this project provided practical experience in building and evaluating an end-to-end text classification pipeline.

10. Future Improvements

Possible future improvements include:

- Expanding the dataset with more diverse examples.
- Improving classification of context-dependent categories.
- Evaluating the system on an independent dataset.
- Exploring advanced text representation techniques.
- Testing the model on additional unseen messages.