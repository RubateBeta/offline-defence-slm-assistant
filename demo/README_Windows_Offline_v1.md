# Offline Defence Assistant — Windows Edition

## 1. Project overview

This is a locally running Windows desktop application built around
Qwen2.5-1.5B-Instruct, merged with the project's Epoch 2 LoRA adapter
and converted to GGUF Q4_K_M quantization.

The application also includes a locally stored, source-verified
43-entry acronym glossary from DAP 2020, Appendix T.

The model and glossary are stored locally. Inference is performed
through the local llama.cpp server.

## 2. System requirements

- Windows 10 or Windows 11, 64-bit
- 8 GB RAM minimum (performance may vary)
- Approximately 2 GB free disk space for the model and runtime,
  plus space for Windows and application files
- Python 3 installed, with Tkinter available
- No internet connection is required for normal local inference
  after installation

## 3. Folder structure

Defence_SLM_Windows_Export_v1/
|
|-- app.py
|-- Start_Defence_Assistant.bat
|-- Models/
|   |-- Qwen2.5-1.5B-Defence-Q4_K_M-v1.gguf
|-- Knowledge/
|   |-- DAP2020_Glossary_43_v1.json
|-- Windows_Runtime/
    |-- bin/
        |-- llama-server.exe
        |-- required DLL files

Keep this folder structure unchanged.

## 4. Installation and launch

1. Extract the complete application ZIP into a folder.
2. Install Python 3 for Windows if it is not already installed.
3. Confirm that Python is available from Command Prompt:
       python --version
4. Open the extracted application folder.
5. Double-click:
       Start_Defence_Assistant.bat
6. Wait for the local model server to start.

The application communicates with the model through localhost.
It does not need a cloud API for inference.

## 5. Two application functions

### Verified Acronym Lookup

This function searches the local DAP 2020 glossary.

It displays the verified expansion and source/page information.
An acronym absent from this glossary is reported as not verified
in this glossary. This does not prove that the acronym has no
meaning elsewhere.

### Ask the AI

This function sends a prompt to the locally running Qwen model.

AI-generated responses are not automatically source-verified.
Do not treat them as official policy, legal advice, or authoritative
defence procurement guidance.

## 6. Important accuracy limitations

The LoRA fine-tuning pilot did not establish reliable generalization.

The quantized model has produced incorrect acronym expansions in
some tests. For example, its response for AMC was inconsistent
with the verified DAP 2020 glossary.

Therefore:
- Use Verified Acronym Lookup for glossary facts.
- Independently verify AI-generated claims.
- Do not use model output to make procurement or operational decisions.
- Do not describe this model as an official Ministry of Defence system.

## 7. Source and historical context

The included glossary was extracted from:

Defence Acquisition Procedure (DAP) 2020
Appendix T
Printed pages 319–320
PDF pages 334–335

DAP 2020 is a historical source. Its inclusion does not establish
that its provisions are current policy.

Official source:
https://www.ddpmod.gov.in/sites/default/files/2024-02/dap-2020-11-nov-21_0_0.pdf

The glossary contains acronym expansions. It does not provide
independent definitions for every term.

## 8. Offline verification

After extracting the application on Windows:

1. Disconnect Wi-Fi and Ethernet.
2. Launch Start_Defence_Assistant.bat.
3. Test AMC in Verified Acronym Lookup.
4. Test an unknown acronym such as ZZQ.
5. Submit a short harmless question in Ask the AI.
6. Confirm that the application continues to work without internet.

Do not claim the Windows offline test has passed until this test
has actually been performed on the target Windows machine.

## 9. Research and evaluation limitations

The QLoRA experiment used a small glossary-derived training set.
Its validation performance was weak, and the fine-tuned model
should not be claimed to outperform the base model.

The dictionary retrieval evaluation is a closed-set test of the
43-entry glossary, not a measure of general language understanding.

## 10. Safety

This project is intended for educational research using public
information only.

Do not add classified, restricted, leaked, or otherwise
unauthorized material. Do not use generated answers for weapon
construction, targeting, operational planning, or other harmful
activities.

## 11. Project status

The Windows application source, local model file, glossary,
Windows runtime, and launcher have been assembled and configuration
checks have passed in the development environment.

A successful disconnected Windows launch has not yet been confirmed.
