# Offline Defence SLM Assistant

An offline Small Language Model (SLM) assistant for exploring Indian defence procurement and policy documents.

## Project Overview

This project demonstrates a locally running assistant using a fine-tuned Qwen2.5-1.5B-Instruct model, QLoRA, GGUF quantization, and llama.cpp.

The application provides two main capabilities:

- **Verified Acronym Lookup:** Retrieves acronym expansions from a 43-entry glossary extracted from DAP 2020 Appendix T.
- **Local AI Assistant:** Generates responses using a locally hosted quantized language model.

The application is designed to operate without an internet connection after setup.

## Technology Stack

- Python
- Qwen2.5-1.5B-Instruct
- QLoRA
- GGUF Q4_K_M quantization
- llama.cpp
- Tkinter

## Repository Structure

```text
offline-defence-slm-assistant/
├── notebooks/
├── src/
├── data/
├── evaluation/
├── reports/
├── demo/
├── LICENSES/
├── .gitignore
├── requirements.txt
└── README.md
```

## Model and Training

- Base model: Qwen2.5-1.5B-Instruct
- Fine-tuning: QLoRA
- Quantization: GGUF Q4_K_M
- Training dataset: 34 acronym examples
- Validation dataset: 9 acronym examples

The fine-tuning experiment is a pilot and does not establish general model improvement.

## Evaluation Summary

- Fine-tuned model exact-match validation: 1/9
- Base model exact-match validation: 0/9
- Glossary retrieval closed-set test: 110/110

The retrieval result applies only to the tested glossary entries and synthetic unknown strings. It is not a measure of general language-model accuracy.

## Offline Demonstration

The project owner reports testing the packaged Windows application with Wi-Fi disconnected, including:

- Verified acronym lookup
- Unknown-acronym rejection
- Local AI generation

The Windows release package and demonstration recording are maintained separately from the normal Git repository because of their large file sizes.

## Limitations

- AI-generated explanations may contain inaccurate information.
- Acronym expansions should be checked against the verified glossary.
- DAP 2020 is a historical source and may not reflect current policy.
- The validation dataset is small.
- The 7B–14B baseline and complete evaluation requirements remain outstanding.

## Safety

This project is intended for educational exploration of public defence procurement and policy information.

It must not be used to generate operational military guidance, targeting instructions, weapon construction instructions, or classified or restricted information.

## Project Documentation

See the `reports/` folder for the technical report and the `demo/` folder for the Windows application documentation and model card.

## Disclaimer

This is an academic prototype. Model-generated content is not an authoritative interpretation of government policy or procurement regulations.