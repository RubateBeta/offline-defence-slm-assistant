# Model Card — Offline Defence Assistant v1

## Model identity
- Base model: Qwen2.5-1.5B-Instruct
- Base model revision: 989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Fine-tuning: Project Epoch 2 LoRA adapter, merged into base weights
- Quantization: GGUF Q4_K_M
- Inference runtime: llama.cpp Windows CPU runtime
- Intended platform: Windows 10/11, 64-bit

## Intended use
Educational experimentation with public defence procurement terminology
and local, offline language-model inference.

## Knowledge source
A 43-entry acronym glossary extracted from DAP 2020, Appendix T,
printed pages 319–320 (PDF pages 334–335).

The glossary provides acronym expansions and source references.
It does not provide independent definitions for every term.

## Training details
- Training glossary acronyms: 34
- Validation acronyms: 9
- LoRA rank: 8
- LoRA alpha: 16
- LoRA dropout: 0.05
- Epochs: 2
- Learning rate: 0.0002
- Trainable parameters: 9,232,384
- Training used three prompt variations per training acronym.

## Evaluation limitations
The fine-tuned model achieved 1/9 exact matches on the held-out
validation acronyms, compared with 0/9 for the base model.
This is a very small validation set and does not establish
general improvement.

The model has produced incorrect acronym expansions, including
an incorrect AMC expansion in some tests.

The separate closed-set glossary retrieval system achieved
110/110 on its synthetic and known-entry evaluation. This is
not a general language-model accuracy score.

## Known limitations
- May hallucinate acronym expansions and policy details.
- May produce unsupported summaries or explanations.
- DAP 2020 is historical and may not reflect current policy.
- No claim of production readiness or official endorsement.
- No independent large-scale factuality evaluation has been completed.

## Safety and exclusions
The project is intended for public-information educational research.
Do not add classified, restricted, leaked, or unauthorized material.
Do not rely on generated output for operational or procurement decisions.

## Offline status
The model and runtime have been assembled for local Windows inference.
A disconnected Windows execution test is still required before
claiming that offline deployment has been fully verified.
