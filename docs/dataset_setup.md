# Dataset and runtime setup

Use Kaggle with Internet enabled. Notebook 01 expects two T4 GPUs for parallel baseline and combined training. Attach the official TUT archive or extracted dataset using Add Input; configure DATA_ROOT / DATA_ARCHIVE if automatic detection needs help. The notebook obtains held-out DeepCrack data and checks splits. Read and respect the datasets' usage conditions.

- TUT: https://github.com/Karl1109/TUT
- DeepCrack: https://github.com/yhlleo/DeepCrack
- Original SCRWKV: https://github.com/zhxhzy/SCRWKV
- Pinned upstream commit: f3a1063f6043c769ef828c2ae95edf1029d76c40

Recorded split sizes: TUT train 987, validation 139, test 282; DeepCrack test 237. DeepCrack is evaluation only. Do not use target labels to train or select checkpoints.

Run cells in order. Notebook dependency cells are the authoritative installation instructions, including the MMCV compatibility adaptation. Do not replace them with an untested generic pip requirements list. Training uses 26 epochs, seed 42, 512-pixel inputs. Save the generated full output archive before the Kaggle session ends.

Notebook 01 intentionally includes BOTH baseline and combined training plus its initial evaluation. It is not a baseline-only script. Original files have been preserved; this publication copy has cell outputs cleared.
