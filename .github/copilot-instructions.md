# Copilot Instructions for AI Agents

## Project Overview
This is a simple machine learning project for health risk prediction using XGBoost. The main workflow is defined in `train_model.py`, which loads a CSV dataset, trains a classifier, evaluates accuracy, and saves the model as `model.pkl`.

## Key Files
- `train_model.py`: Main script for training and saving the model.
- `HRS_Dataset_Updated (1).csv`: Input dataset (must be present in the root directory).
- `model.pkl`: Output file for the trained model.
- `requirements.txt`: Lists required Python packages.
- `app.py`: Likely used for serving or using the trained model (see file for details).
- `procfile`: Used for deployment (e.g., Heroku); defines the startup command.

## Developer Workflows
- **Training the Model:**
  - Run `python train_model.py` from the root directory.
  - Ensure all dependencies in `requirements.txt` are installed (use `pip install -r requirements.txt`).
- **Dataset:**
  - The CSV file must have columns: `age`, `gender`, `systolic`, `diastolic`, `cholesterol`, `diabetes`, `hypertension`, `risk`.
- **Model Output:**
  - The trained model is saved as `model.pkl` for later use.

## Conventions & Patterns
- All data loading and model training logic is in `train_model.py`.
- Uses XGBoost and scikit-learn for modeling and evaluation.
- Model is serialized with `pickle`.
- No custom configuration files; all paths and parameters are hardcoded in scripts.
- Deployment likely uses `procfile` and `app.py` (see those files for integration details).

## External Dependencies
- Python packages: pandas, numpy, xgboost, scikit-learn, pickle (see `requirements.txt`).
- No database or external service integration detected.

## Example Workflow
```sh
pip install -r requirements.txt
python train_model.py
```

## Guidance for AI Agents
- Focus on automating model training, evaluation, and deployment workflows.
- When adding new features, follow the pattern in `train_model.py` for data handling and model persistence.
- Reference `requirements.txt` for dependency management.
- If modifying deployment, check `procfile` and `app.py` for conventions.

---
If any section is unclear or missing, please provide feedback to improve these instructions.
