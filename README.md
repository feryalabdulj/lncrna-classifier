# lncRNA Classifier Prototype

A prototype machine learning web application for distinguishing between long non-coding RNA (lncRNA) and messenger RNA (mRNA) sequences using sequence-derived biological features.

---

## Project Overview

This project was developed as an exploratory bioinformatics and machine learning prototype to demonstrate:

- RNA sequence preprocessing
- Feature engineering from nucleotide sequences
- Classical machine learning workflows
- Neural network experimentation
- Flask web application deployment

The application allows users to input an RNA sequence through a web interface and receive a predicted classification:

- lncRNA
- mRNA

along with additional sequence statistics such as:

- sequence length
- GC content
- top dinucleotide frequencies

---

## Technologies Used

### Programming Language
- Python

### Machine Learning
- scikit-learn
- RandomForestClassifier
- TensorFlow / Keras

### Web Framework
- Flask

### Data Processing
- pandas
- NumPy

### Deployment
- Gunicorn
- Render

---

## Biological Features Used

The prototype extracts several sequence-derived features, including:

- Sequence length
- GC content percentage
- Dinucleotide frequencies
- AA count
- AT count

These features are then used for machine learning classification.

---

## Machine Learning Workflow

### Classical ML Pipeline
The project includes:

- dataset preprocessing
- train/test split
- Random Forest training
- prediction generation
- accuracy evaluation

### Neural Network Experiment
A small neural network prototype was also implemented using TensorFlow/Keras to explore deep learning approaches beyond classical ML methods.

---

## Web Application Features

The Flask web interface allows users to:

- paste RNA sequences
- run sequence analysis
- receive classification predictions
- visualize GC content
- inspect sequence statistics

The application is designed as a lightweight research prototype.

---

## Example Outputs

The application can produce predictions such as:

- Predicted class (lncRNA or mRNA)
- Sequence length
- GC percentage
- Top dinucleotide frequencies

---

## Project Structure

```text
lncrna_classifier/
│
├── app.py
├── build_dataset.py
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── lncrna_sequences.txt
│   ├── mrna_sequences.txt
│   ├── rna_features.csv
│   └── rna_model.pkl
│
├── templates/
│   └── index.html
│
└── venv/
---

## Installation

Clone the repository:

```bash
git clone https://github.com/feryalabdulj/lncrna-classifier.git
