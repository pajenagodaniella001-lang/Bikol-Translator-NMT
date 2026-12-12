# English-to-Bikol Neural Machine Translation (Bato and Caramoran)

A low-resource Neural Machine Translation (NMT) project for translating English
sentences into the Bato and Caramoran varieties of Bikol.

## Project overview

This repository is based on the team's Google Colab notebook and documents the
workflow implemented there:

- **Base model:** `google/mt5-small`
- **Fine-tuning:** LoRA / PEFT
- **Translation directions:** English → Bato and English → Caramoran
- **API:** FastAPI (`POST /api/v1/translate`)
- **Web interface:** HTML, CSS, and JavaScript served by FastAPI
- **Feedback storage:** SQLite
- **Evaluation:** BLEU, chrF++, TER, and inference latency

## Repository structure

```text
Bikol_NMT_GitHub_Repository/
├── README.md
├── requirements.txt
├── .gitignore
├── notebooks/
│   └── Bikol_NMT_Phase2_Phase3_Phase4.ipynb
├── data/
│   └── README.md
├── models/
│   └── lora_adapter/
│       └── README.md
├── scripts/
│   └── clean_data.py
└── docs/
    └── REPOSITORY_NOTES.md
```

## Google Colab notebook

Open `notebooks/Bikol_NMT_Phase2_Phase3_Phase4.ipynb` in Google Colab.
The notebook contains the team's Phase 2 training, Phase 3 API/web application,
and Phase 4 evaluation workflow.

### Expected parallel-corpus columns

The source Excel/CSV dataset should contain these three columns:

| Column | Description |
|---|---|
| `English` | English source sentence |
| `Bato` | Bato translation |
| `Caramoran` | Caramoran translation |

The notebook's cleaning workflow trims whitespace, removes incomplete aligned
rows, and removes exact duplicate triples. Review the corpus source, collection
method, consent/permission, and dialect validation details before publication.

## Setup

Python environment and hardware requirements depend on the notebook runtime.
The Colab notebook installs its own dependencies in separate phase-specific
cells. For a local environment, start with:

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

The notebook uses Google Colab/Drive paths in some cells. Update those paths
before running the workflow outside Colab.

## Run the notebook

1. Open the notebook in Google Colab.
2. Upload the authorized English-Bato-Caramoran dataset when prompted.
3. Run Phase 2 to fine-tune and export the LoRA adapter.
4. Run Phase 3 and provide the exported adapter ZIP when prompted.
5. Run Phase 4 with the intended held-out test data and adapter.
6. Save the generated evaluation and latency outputs.

Do not claim training or evaluation results unless the corresponding cells have
completed successfully and the output files have been checked.

## API

The notebook defines a FastAPI application and the translation endpoint:

`POST /api/v1/translate`

Example request body:

```json
{
  "source_text": "Who is Kathryn Bernardo?",
  "source_lang": "eng_Latn",
  "target_lang": "bcl_Bato"
}
```

The exact response fields and runtime behavior are defined by the FastAPI code
inside the notebook. Start the API using the server cell in Phase 3.

## Evaluation

Phase 4 is designed to compare the baseline mT5 model and the fine-tuned
mT5 + LoRA model using:

- **BLEU**
- **chrF++**
- **TER**
- **Latency** (milliseconds), grouped by input token length

Include the generated evaluation matrix and latency CSV files in the repository
only after confirming that they correspond to the final model and held-out test
set. BLEU and chrF++ are generally interpreted as higher-is-better; TER as
lower-is-better.

## Model and dataset files

The uploaded LoRA adapter is included under `models/lora_adapter/`. It contains `adapter_config.json`, `adapter_model.safetensors`, tokenizer files, `training_log.csv`, and `test_metrics.csv`. The parallel-corpus source files are not included; add them only if you have permission to redistribute them:

- `data/cleaned_parallel_corpus.csv`
- `data/cleaned_parallel_corpus.json`
- `data/corpus_documentation.json`

Large model files and datasets may be better distributed through an approved
Hugging Face repository or Git LFS. Never commit access tokens, private data,
or credentials.

## Reproducibility notes

Record the dataset version, train/validation/test split, random seed, package
versions, GPU/CPU hardware, decoding parameters, and the date of evaluation.
Complete the corpus documentation with the real source and permission details.

## GitHub Reposotory:

https://github.com/pajenagodaniella001-lang/Bikol-Translator-NMT/tree/main/Bikol_NMT_GitHub_Repository

Model Adapter Release

https://github.com/pajenagodaniella001-lang/Bikol-Translator-NMT/releases/tag/v2.0.0



