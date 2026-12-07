# H150 h=0.6 mm F90 固定场路径的源跨度读场

原页 4922 B，全文 SHA-256 `6d6687d5684e305a00a8b8fa06c5a93033bccf4f02085b67816601a53509f400`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/F90_source_span_path_4f20805d.md)

[第 1–41 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/F90_source_span_path_4f20805d.md#L1-L41) · 4922 B · SHA-256 `6d6687d5684e305a00a8b8fa06c5a93033bccf4f02085b67816601a53509f400`

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
reader=scripts/amplitude_feasible_source_spans_4f20805d.py
python "$reader" --self-test
python "$reader" --levels G3-n128,G5-n128 --archive "$archive" --cache "$cache_dir" --grid-dir "$grid_dir" --work "$checkpoint_dir"
python "$reader" --levels G3-n256,G5-n256 --archive "$archive" --cache "$cache_dir" --grid-dir "$grid_dir" --work "$checkpoint_dir"
python "$reader" --compare G3-n128 G3-n256 --work "$checkpoint_dir"
python "$reader" --compare G5-n128 G5-n256 --work "$checkpoint_dir"
```

```bash
python "$reader" --levels G3-n128,G5-n128 --cache "$cache_dir" --grid-dir "$grid_dir" --work "$checkpoint_dir" \
  --resume-artifact-id "$resume_id" --resume-archive-sha256 "$resume_sha"
```
