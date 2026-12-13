# English-to-Bikol Neural Machine Translation (Bato and Caramoran)

An academic Neural Machine Translation (NMT) project that translates English sentences into two Bikol language varieties: **Bato** and **Caramoran**. The project uses a multilingual transformer model fine-tuned through Low-Rank Adaptation (LoRA) to support translation in a low-resource language setting.

## 1. Project Overview

This project aims to develop an English-to-Bikol translation system using a parameter-efficient fine-tuning approach.

**Project Information**

| Component | Description |
|---|---|
| Base Model | `google/mt5-small` |
| Fine-Tuning Method | LoRA / PEFT |
| Source Language | English |
| Target Languages | Bato and Caramoran |
| Training Environment | Google Colab |
| API Framework | FastAPI |
| Web Interface | HTML, CSS, and JavaScript |
| Feedback Database | SQLite |
| Evaluation Metrics | BLEU, chrF++, and TER |
| Performance Measurement | Inference latency (milliseconds) |

## 2. Project Objectives

The project aims to:

1. Develop an English-to-Bikol translation system for Bato and Caramoran.
2. Fine-tune the mT5-small model using LoRA for efficient model adaptation.
3. Implement a translation API and web-based interface.
4. Evaluate translation performance using BLEU, chrF++, and TER.
5. Document the development process to support reproducibility.

## 3. Repository Structure

The repository is organized as follows:

```text
Bikol_NMT_GitHub_Repository/
│
├── data/
│   └── README.md
│
├── docs/
│   └── REPOSITORY_NOTES.md
│
├── models/
│   └── lora_adapter/
│       └── README.md
│
├── notebooks/
│   └── Bikol_NMT_Phase2_Phase3_Phase4.ipynb
│
├── scripts/
│   └── clean_data.py
│
├── README.md
└── requirements.txt
```

## 4. Dataset Description

The project uses an English-Bikol parallel corpus containing three columns:

| Column | Description |
|---|---|
| `English` | Original English sentence |
| `Bato` | Corresponding Bato translation |
| `Caramoran` | Corresponding Caramoran translation |

The dataset cleaning process includes:

- Removing unnecessary whitespace.
- Standardizing text formatting.
- Removing incomplete translation records.
- Removing exact duplicate entries.
- Preserving the required language columns.

The cleaned dataset is used for model training, validation, and evaluation.

**Note:** The original parallel dataset is not included in this repository. Users must provide an authorized copy of the dataset before running the training workflow.

## 5. Technologies and Tools

The project uses the following technologies:

- **Python** – Main programming language.
- **Google Colab** – Model training and experimentation environment.
- **Hugging Face Transformers** – Loading and working with the mT5-small model.
- **PEFT / LoRA** – Parameter-efficient model fine-tuning.
- **PyTorch** – Deep learning framework.
- **FastAPI** – Backend API development.
- **SQLite** – Translation feedback storage.
- **Pandas** – Dataset processing.
- **SacreBLEU** – Translation evaluation metrics.

## 6. Installation and Setup

### Requirements

- Python environment or Google Colab.
- Access to the project repository.
- Authorized English-Bato-Caramoran dataset.
- Internet connection for downloading model dependencies.

### Clone the repository

```bash
git clone https://github.com/pajenagodaniella001-lang/Bikol-Translator-NMT.git

cd Bikol-Translator-NMT/Bikol_NMT_GitHub_Repository
```

### Create a virtual environment

For Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

For macOS or Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

**Note:** The Google Colab notebook contains phase-specific installation cells. Follow the notebook instructions when using Google Colab.

## 7. Data Cleaning

The repository includes `scripts/clean_data.py`, which prepares the parallel corpus before model training.

Example command:

```bash
python scripts/clean_data.py --input data/input_dataset.xlsx --output data/cleaned_parallel_corpus.csv
```

The script checks the required columns, cleans text values, removes incomplete rows and exact duplicates, and saves the cleaned dataset as a CSV file.

## 8. Model Training and Fine-Tuning

The training workflow is implemented in the Google Colab notebook:

`notebooks/Bikol_NMT_Phase2_Phase3_Phase4.ipynb`

To run the training process:

1. Open the notebook in Google Colab.
2. Upload the authorized parallel dataset.
3. Execute the Phase 2 setup and preprocessing cells.
4. Load the `google/mt5-small` base model.
5. Configure and apply LoRA fine-tuning.
6. Train the model using the training dataset.
7. Validate the model and save the resulting adapter.

The trained adapter is used by the translation application.

## 9. Model Adapter

The project includes a LoRA adapter release:

[Download Bikol NMT LoRA Adapter – v2.0.0](https://github.com/pajenagodaniella001-lang/Bikol-Translator-NMT/releases/tag/v2.0.0)

The adapter package contains model configuration and weight files required for loading the fine-tuned model.

Users should verify that the adapter is compatible with the base model and tokenizer configuration used in the notebook.

## 10. Translation API and Web Application

The project implements a FastAPI backend and a web-based translation interface.

**API Endpoint**

```http
POST /api/v1/translate
```

**Example Request**

```json
{
  "source_text": "Who is Kathryn Bernardo?",
  "source_lang": "eng_Latn",
  "target_lang": "bcl_Bato"
}
```

The API supports the following target language codes:

- `bcl_Bato`
- `bcl_Caramoran`

The response may include:

- Translation status
- Translated text
- Confidence estimate, when available
- Inference latency in milliseconds

The API and website are implemented in the Phase 3 section of the Google Colab notebook.

## 11. Model Evaluation

The Phase 4 evaluation compares the baseline mT5-small model with the fine-tuned mT5-small + LoRA model.

The evaluation uses:

| Metric | Purpose | Interpretation |
|---|---|---|
| BLEU | Measures word sequence overlap | Higher is better |
| chrF++ | Measures character-level similarity | Higher is better |
| TER | Measures translation edit distance | Lower is better |
| Latency | Measures translation processing time | Lower is generally better |

Evaluation results should be generated using the held-out test dataset and checked before being reported.

## 12. Reproducibility

To reproduce the experiments, users should:

1. Clone the repository.
2. Install the required dependencies.
3. Open the provided Google Colab notebook.
4. Prepare the authorized parallel dataset.
5. Run the preprocessing and training workflow.
6. Load the exported LoRA adapter.
7. Execute the translation API and web application.
8. Run the evaluation using the held-out test dataset.

For consistent results, document the dataset version, random seed, data split, model configuration, package versions, hardware environment, and evaluation settings.

## 13. Limitations

The project focuses on English-to-Bato and English-to-Caramoran translation using a limited parallel corpus. Its performance may be affected by vocabulary coverage, spelling variations, grammatical differences, and limited training examples.

Automatic evaluation metrics also cannot fully measure translation naturalness and contextual accuracy. Human evaluation by fluent speakers is recommended for further assessment.

## 14. Future Improvements

Future development may include:

- Expanding the parallel corpus.
- Improving vocabulary and dialect coverage.
- Conducting human translation evaluation.
- Improving translation accuracy and consistency.
- Supporting additional Bikol varieties.
- Optimizing inference speed and deployment.

## 15. Project Repository and Resources

**GitHub Repository:**

https://github.com/pajenagodaniella001-lang/Bikol-Translator-NMT/tree/main/Bikol_NMT_GitHub_Repository

**LoRA Adapter Release:**

https://github.com/pajenagodaniella001-lang/Bikol-Translator-NMT/releases/tag/v2.0.0
---

**Project:** English-to-Bikol Neural Machine Translation (Bato and Caramoran)

**Base Model:** mT5-small

**Fine-Tuning:** LoRA / PEFT

**Development Environment:** Google Colab





