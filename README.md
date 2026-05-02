# AI+Bioinformatics: Longevity-Related Gene Screening
This project uses machine learning (Random Forest) to screen genes associated with longevity from simulated gene expression data.

## Project Overview
- **Objective**: Identify genes with the highest predictive importance for distinguishing between longevity and normal groups.
- **Tech Stack**: Python, NumPy, Pandas, Scikit-learn
- **Model**: Random Forest Classifier
- **Dataset**: Simulated gene expression profiles (100 samples, 50 genes)

## How to Run
```bash
# Install dependencies
pip install numpy pandas scikit-learn

# Run the script
python longevity_gene_screening.py
Results
The top 10 genes with the highest importance scores for predicting longevity are:
表格
Gene	Importance Score
Gene_33	0.158621
Gene_18	0.127559
Gene_12	0.125324
Gene_40	0.124208
Gene_5	0.090804
Gene_25	0.084053
Gene_47	0.064703
Gene_36	0.017014
Gene_22	0.014409
Gene_43	0.011839
Model prediction accuracy: 1.0
Applications
This project demonstrates the application of AI in aging research, a key area of bioinformatics. The methodology can be extended to real-world genomic datasets for identifying potential longevity biomarkers and therapeutic targets.