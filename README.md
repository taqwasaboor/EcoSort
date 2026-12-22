# EcoSort

EcoSort is a waste classification project. The current work is focused on the software and AI pipeline using public image datasets; hardware integration is out of scope for this phase.

## Current AI work

- Person A: material classifier (class mapping and dataset preparation, training, and evaluation).
- Person B: brand classifier and software integration (confirm the exact split with the team).
- Current material data: TrashNet is present locally under `datasets/raw/`.

Before preparing the material dataset, agree whether the model uses four labels (`metal`, `plastic`, `glass`, `other`) or three (`metal`, `plastic`, `other`, with glass mapped to `other`). The AI plan and hardware guide specify different label sets.

## Python setup

Use Python 3.10–3.12. From the project root, create and activate a virtual environment, then install the dependencies:

```powershell
py -3.11 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r python\requirements.txt
```

The local environment and datasets are excluded from Git. Keep dataset names, source links, licences, and preparation scripts in the repository; store large image files and trained models outside GitHub.

To count images in the raw dataset, run from the `python` directory:

```powershell
..\venv\Scripts\python.exe count_image.py
```
