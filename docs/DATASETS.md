# Image assignments

Each CSV in [splits](../splits/) preserves the recorded image order. The columns are the relative file name (`image`), the unit kept together during partitioning (`group_id`) and the assigned role (`split`). The source files supply labels. File names are case-sensitive.

| Source | Backbone training | Probe training | Validation | Blind audit | External only |
|---|---:|---:|---:|---:|---:|
| [VisA, Zou et al.](https://doi.org/10.1007/978-3-031-20056-4_23) | 3,785 | 2,161 | 1,625 | 3,250 | — |
| [KolektorSDD2, Božič et al.](https://doi.org/10.1016/j.compind.2021.103459) | 1,233 | 640 | 460 | 1,004 | — |
| [BSData, Schlagenhauf and Landwehr](https://doi.org/10.1016/j.dib.2021.107643) | 440 | 222 | 169 | 273 | — |
| [Magnetic Tile, Huang et al.](https://doi.org/10.1007/s00371-018-1588-5) | — | — | — | — | 1,344 |

Obtain each collection from its original provider under the applicable terms. The split names are `D_backbone_train`, `D_probe_train`, `D_val`, `D_audit_test` and `OOD`, in table order. Both KSDD2 architecture pairs share one partition. Magnetic Tile is used only for the cross-domain case study.

## Optional file check

Arrange the collections below a common root. Match the file names in the manifests. The expected directory prefixes are

```text
raw/
  VisA/
  KolektorSDD2/
  BSData_files/data/
  SurfaceDefect/Magnetic-Tile-Defect/
```

From the repository root, run `python3 scripts/verify.py --raw raw` to check that all 16,606 paths exist. This check does not validate image content. The standard check needs only the CSV files and [partition metadata](../configs/partitions.json).
