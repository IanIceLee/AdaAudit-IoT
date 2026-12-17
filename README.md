# AdaAudit-IoT

Research materials for **AdaAudit-IoT: Adaptive Offloading, Online Recalibration, and Unbiased Risk Auditing for Visual Inspection Streams in the Industrial Internet of Things**.

**Repository author:** [Yanbing Li](https://github.com/IanIceLee)

How can an inspection line upload fewer frames and still estimate the cost of mistakes across an entire batch? This repository provides the image partitions, experiment settings, aggregate measurements and Python scripts used to examine that question.

## Quick start

Run the following commands from the repository root with Python 3.9 or newer. Both scripts use only the standard library and run offline on a CPU.

```sh
python3 scripts/verify.py
python3 scripts/analyze.py
```

The first command verifies checksums, image assignments, group separation, throughput and energy calculations. The second prints comparisons from recorded results. Neither command downloads images, trains models or writes files.

| Experiment | Comparison | Result |
|---|---|---|
| Continuous degradation, 30% upload probability | ORD-DTR vs. Static-Unc | Largest post-drift AUROC gain of 0.2158 on BSData with ResNet-18 and ViT-B/16 |
| Seven-stage factory replay | Adaptive vs. fixed 30% upload probability | 56.41% to 61.78% fewer uploads across three datasets |
| Same replay, adaptive policy | Largest absolute mean IPCW-2S bias | 0.0066 across three datasets |
| Dual-device replay, 20 Mbps, 1,000 frames | All original images vs. selective JPEG224 | Backpressure drops of 748 and 0 frames |
| Projected 20 Mbps access-point capacity | Fixed 30% JPEG224 vs. adaptive JPEG224 | 19 and 48 cameras at 30 FPS per camera |

The network replay measures drops. The capacity model estimates camera counts from average traffic and available bandwidth. The two comparisons use different baselines.

## Repository guide

| Location | Contents |
|---|---|
| [splits](splits/) | Per-image group and split assignments for VisA, KSDD2 and BSData, plus the Magnetic Tile external evaluation manifest |
| [configs](configs/) | Partition counts, replay schedules, model parameters reported in the paper and platform assumptions |
| [results](results/) | CSV exports of aggregate measurements, paired comparisons and capacity projections |
| [scripts](scripts/) | Integrity checks and analysis of saved measurements |
| [Dataset guide](docs/DATASETS.md) | Provenance, directory layout and optional image checks |
| [Analysis guide](docs/ANALYSIS.md) | Column definitions, experimental conditions and calculation details |

## Scope and citation

The scripts reproduce comparisons from aggregate results. The release excludes original images, model weights, individual run traces and the core algorithm implementations used in ongoing research. End-to-end retraining and streaming execution require additional code.

Use [CITATION.cff](CITATION.cff) to cite these materials. Cite the paper separately for the method. Please cite the relevant dataset publications when using their data. Original providers set the terms for each dataset. See [LICENSE](LICENSE) for the repository license.

For questions about a result, please identify the CSV, dataset, model pair and row in your [issue](https://github.com/IanIceLee/AdaAudit-IoT/issues).
