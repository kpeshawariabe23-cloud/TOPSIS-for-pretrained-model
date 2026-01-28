# Evaluation of Pre-trained Text Classification Models using TOPSIS

**Roll Number:** 102303497  
**Topic:** Text Classification (Roll Numbers ending with 2 or 7)

## Overview
This project applies the **TOPSIS** (Technique for Order of Preference by Similarity to Ideal Solution) decision-making method to select the best pre-trained model for text classification tasks. We evaluate 5 popular transformer-based models based on performance and efficiency metrics.

## Models Evaluated
1.  **RoBERTa-Large**: Known for state-of-the-art accuracy but computationally expensive.
2.  **BERT-Base**: The standard baseline for NLP tasks.
3.  **DistilBERT**: A lighter, faster, and cheaper version of BERT.
4.  **XLNet**: Generalized autoregressive pretraining method.
5.  **Albert-Base**: A Lite BERT for self-supervised learning of language representations.

## Evaluation Criteria
The models are ranked based on the following criteria:

| Criterion | Description | Impact | Weight |
| :--- | :--- | :--- | :--- |
| **Accuracy** | Model prediction accuracy | Use Higher (+ve) | 0.35 |
| **F1-Score** | Harmonic mean of precision and recall | Use Higher (+ve) | 0.35 |
| **Inference Time** | Time taken for prediction (ms) | Use Lower (-ve) | 0.15 |
| **Model Size** | Storage size of the model (MB) | Use Lower (-ve) | 0.15 |

## Results
The TOPSIS method calculated the relative closeness to the ideal solution for each model. The results are sorted by Rank (1 is best).

| Model | Accuracy | F1-Score | Inference Time (ms) | Model Size (MB) | TOPSIS Score | Rank |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **DistilBERT** | 0.932 | 0.930 | 15 | 250 | **0.8688** | 1 |
| **Albert-Base** | 0.925 | 0.910 | 25 | 45 | 0.8595 | 2 |
| **BERT-Base** | 0.940 | 0.941 | 30 | 420 | 0.6880 | 3 |
| **RoBERTa-Large** | 0.953 | 0.954 | 45 | 1300 | 0.1934 | 4 |
| **XLNet** | 0.945 | 0.942 | 60 | 1200 | 0.0775 | 5 |

**Analysis:**
- **DistilBERT** emerged as the best choice, offering an excellent balance between high performance (~93% accuracy) and very low inference latency/size.
- **RoBERTa-Large**, despite having the highest accuracy, was penalized for its large size and slower inference time.

## Visualization
![TOPSIS Score Comparison](topsis_graph.png)

## Files Included
- `assignment.py`: Source code to perform the TOPSIS analysis.
- `result.csv`: CSV file containing the detailed metrics and scores.
- `topsis_graph.png`: Bar chart visualization of the scores.
- `README.md`: This report.
