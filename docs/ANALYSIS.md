# Reading the results

All tables use decimal fractions for rates unless the header gives a unit. Empty cells indicate unavailable fields. The CSV files retain the precision of the source aggregates. Display rounding takes place after each calculation.

## Replay settings

The pair identifier combines the dataset, edge model and cloud model. MNV3 denotes MobileNetV3-Small, ConvNeXt denotes ConvNeXt-Base and ViTB16 denotes ViT-B/16. The primary study uses three datasets and four model pairs. Each stage replays the blind audit set under its named condition.

[Replay settings](../configs/replay.json) list the schedule in time order. Seed ranges include both endpoints. Main comparisons use 30 seeds and stress sweeps use 20. Unless varied, the human review budget is 5%, cloud feedback arrives after one frame and human feedback after 15 frames. [Parameters](../configs/parameters.json) follow the paper's hyperparameter table.

## Error ranking and calibration

- `recalibration.csv` and `regimes.csv` cover the four-stage streams at a fixed 30% upload probability. The target is edge prediction error. Clean refers to the initial stage. Post-drift pools the three degraded stages. AUROC and AUPRC measure ranking, and ECE measures calibration error.
- `paired_tests.csv` contains paired differences, standard deviations, confidence limits and two-sided p-values. The analysis compares the mean AUROC gain against the difference of the two aggregate AUROCs.
- `ablation.csv` follows Table 3. V0 uses static uncertainty. V1 feeds the distance into the score. V2 uses only human feedback. V3 disables drift-dependent step changes. V4 removes residual shrinkage. Full uses ORD-DTR. V1 and V4 come from separate ablation runs.

## Uploads and risk

In `offloading.csv`, compare policies within one pair and schedule. The rate of uploads is `mean_s1_upload_rate`. The fraction of all frames selected for human review is `mean_s2_human_rate`. The field `zero_support_fraction` counts the fraction assigned zero upload probability. `online_dual_gated` identifies ORD-DTR and `ada_audit_bounded` identifies the adaptive policy.

The upload reduction is one minus the ratio of the adaptive mean upload rate to the observed mean for `fixed_p1_030`. The nominal 0.30 is a sampling probability. Realized rates vary between samples.

The reference risk averages the loss across all input frames, with costs of 1 for a false alarm and 5 for a missed defect. Bias is the mean estimate minus the reference risk. RMSE is the root mean squared error. The `cv_2stage_*` fields use the selected labels before feedback masking. The `ipcw_cv_*` fields account for feedback visibility under simulated missingness at random. The analysis takes the maximum absolute signed mean bias across the three adaptive seven-stage rows. The deterministic comparator uses a proxy propensity when support is lost. Only for this comparator do `naive_est_*` fields describe the unweighted reviewed sample mean.

In `stress.csv`, packet loss and budget sweeps use seven stages. Delay sweeps use four. The `asymp_*` fields summarize simultaneous coverage over monitored times, final coverage and mean final width.

## Hardware and network

| CSV | Measurement scope |
|---|---|
| `desktop_quantization.csv` | Desktop QDQ-INT8 comparison. Fields ending in hybrid use the hybrid score. |
| `jetson_power.csv` | Four 100-iteration timing blocks. The deadline field measures the share above 33.33 ms. The local ConvNeXt and five-pass MobileNetV3 blocks use a synthetic input. The latter retains the original task identifier mc_dropout_5x and times five forward passes in evaluation mode. Neither block supplies labeled risk scores. |
| `jetson_engines.csv` | Separate TensorRT runs. Latency percentiles time engine inference. FPS and energy cover the entire run. Clean AUROC and ECE use 500 clean frames per engine. The INT8 run also processes 1,500 degraded frames. |
| `network.csv` | Four 1,000-frame runs. The 20 Mbps condition includes jitter and packet loss. Divide backpressure drops by input frames. JPEG224 uses selective transmission. |
| `capacity.csv` | Model projections for a shared access point and GPU. The assumptions appear in [platform.json](../configs/platform.json). |

For Table 4, the INT8 throughput and energy come from the power benchmark, while engine latency and clean AUROC come from the separate TensorRT evaluation. The FP32 risk reference is the clean VisA MNV3 static-uncertainty row of `regimes.csv`. Timing boundaries differ between the two benchmarks. Within a run, divide iterations by elapsed seconds for FPS and multiply mean watts by 1,000 divided by FPS for millijoules per iteration.

For capacity, divide 80% of 20 Mbps by the recorded per-camera bitrate and round down. For GPU capacity, divide measured images per second by the mean uploads per camera per second and round down. The journal comparison uses the fixed 30% and adaptive JPEG224 rows. Camera counts are projections. The two-device network runs measured traffic and backpressure directly.
