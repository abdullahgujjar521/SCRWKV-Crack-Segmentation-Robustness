# SCRWKV illumination robustness: TUT and DeepCrack

University group project at FAST-NUCES Islamabad, AI & DS. Group members: Muhammad Abdullah (23i-2641), Taha Khan (23i-2647), and Rehan Ahmad (23i-2551). Primary implementation and experiments: Muhammad Abdullah. See docs/contributions.md for provenance.

We evaluate a budget-limited adaptation of SCRWKV on TUT and investigate combined-corruption versus lighting-only training augmentation. DeepCrack is used only for cross-dataset testing. This is not an exact full-paper reproduction or a compressed architecture.

## Run order

1. Follow [dataset setup](docs/dataset_setup.md), then run [baseline and combined training](notebooks/01_tut_baseline_combined_training.ipynb) in Kaggle with two T4 GPUs.
2. Preserve its full output ZIP. Follow [ablation setup](docs/lighting_ablation.md), attach that archive plus TUT, and run [lighting-only ablation](notebooks/02_lighting_only_ablation.ipynb) with one T4.
3. Download and preserve generated artifacts. Recorded outputs are in results/; the original executed follow-up notebook is in evidence/.

Dependency installation and compatibility adaptations are contained in notebook cells. No training was rerun during repository organization. Weights and datasets are not bundled; supply the artifacts named above. Do not assume an unverified best.pt is the correct model. Publish weights separately only with their model identity/configuration verified and appropriate permissions.

## Recorded F1 results

| Test condition | Baseline | Combined | Lighting-only |
| --- | ---: | ---: | ---: |
| TUT clean | 0.8201 | 0.8347 | 0.8332 |
| DeepCrack unseen | 0.7471 | 0.7730 | 0.7854 |
| TUT low light | 0.4354 | 0.7739 | 0.7898 |
| TUT shadow | 0.5090 | 0.7558 | 0.7760 |
| TUT noise | 0.8083 | 0.8228 | 0.8159 |

All models have 2,038,309 parameters. Training uses 26 epochs, seed 42 and 512-pixel inputs. Best checkpoints are selected using clean TUT validation mIoU. See results/results.csv for full metrics and report/SCRWKV_IEEE_Report.pdf for methodology, failure examples, references and limitations.

## Limitations

One seed; exploratory follow-up after inspecting earlier test results; augmentation-frequency confound; fewer epochs than the assigned paper; pure-PyTorch WKV adaptation without verified original-kernel gradient equivalence. These results do not establish statistical significance or superiority to the paper's published benchmark.

## Attribution

Original SCRWKV implementation: https://github.com/zhxhzy/SCRWKV (commit f3a1063f6043c769ef828c2ae95edf1029d76c40). Dataset sources and bibliography are in docs/dataset_setup.md and report/references.bib. Review [contribution responsibilities](docs/contributions.md). Respect upstream code licenses and dataset terms.
