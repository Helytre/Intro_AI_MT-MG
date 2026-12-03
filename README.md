# Intro_AI_MT-MG
Project of the course introduction to machine learning

## Chosen models

    - Random Forest :
        https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html
    - Support Vector Machines (SVM) :
        https://scikit-learn.org/stable/api/sklearn.svm.html
    - Gradient Boosting :
        https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.GradientBoostingClassifier.html

## Launch the project

### 1. Requirements

- Python 3.11+ (developed with Python 3.14)
- Jupyter (or VS Code with the Jupyter extension)

Install the dependencies:

```bash
pip install pandas scikit-learn matplotlib jupyter
```

### 2. Get the dataset

The dataset is too large for GitHub, so you have to download it yourself:

1. Download it from Kaggle: https://www.kaggle.com/datasets/devansodariya/road-accident-united-kingdom-uk-dataset
2. Put the CSV file in the `Dataset/` folder under the name `UK_Accident.csv` (the default name of the file).

### 3. Clean the dataset

The models are trained on a cleaned version of the dataset (`Dataset/Clean_UK_Accident.csv`), which has to be generated once. You can run `prepwork.ipynb`, which explores the raw data and then cleans it.

### 4. Train and compare the models

All notebooks must be run **from the project root** (they use relative paths to `Dataset/` and import the `Dependency` and `Models` packages).

| Notebook | Purpose |
|---|---|
| `main.ipynb` | Trains Categorical Naive Bayes, Random Forest, Hist Gradient Boosting and SVM on the cleaned data, then plots accuracy and F1 score of each model |
| `main_one_hot.ipynb` | Same models with one-hot encoded features, compared with and without dimensionality reduction (PCA, ICA, Factor Analysis) |
| `tuning.ipynb` | Hyperparameter search (GridSearchCV / HalvingGridSearchCV) for each model |
| `tuning_one_hot.ipynb` | Same hyperparameter search on the one-hot encoded data (optionally with PCA) |

Each model cell in the `main` notebooks is wrapped in an `if(True):` block: set it to `False` to skip a model.
In the tuning notebooks, choose which models to tune with the flags in the first cell (`NaiveBayes`, `Forest`, `HistGB`, `SVM`, and `PCA_execute` for the one-hot version). Grid searches can take a long time, especially for the SVM.

