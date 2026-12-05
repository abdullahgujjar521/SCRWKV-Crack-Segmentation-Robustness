# Lighting-only follow-up

Run notebooks/02_lighting_only_ablation.ipynb after notebook 01. Attach the SAME official TUT data and the full previous TUT_cross_seed42_ep26_FINAL.zip output as Kaggle inputs. A loose best.pt file alone is insufficient: the notebook expects both baseline and improved checkpoints plus supporting source/configuration artifacts.

Use one T4 GPU, enable Internet, then run cells in order. PREVIOUS_RUN_ZIP or PREVIOUS_RUN_ROOT can be set explicitly. The notebook reuses the two earlier checkpoints unchanged, trains only the lighting-only model from scratch, and reevaluates all three models. It saves weights and a final archive.

Combined policy: apply a random corruption with probability 0.6, equally choosing low light, shadow, noise or blur. Lighting-only: probability 0.6, equally choosing low light or shadow. Architecture stays unchanged at 2,038,309 parameters. This is a training-policy ablation, not model compression. Per-transform frequencies differ between policies; document that confound.

This notebook also contains final evaluation code because it is part of the reproducible run. Abdullah's later folder publishes the already recorded outputs and report; it does not imply a separate unperformed evaluation experiment.
