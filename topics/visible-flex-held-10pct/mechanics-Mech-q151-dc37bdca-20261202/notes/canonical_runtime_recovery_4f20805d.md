# 原方位历程的原生网格恢复

原页 4576 B，全文 SHA-256 `cf5e80849e9de3b996896b02853b087681dd8d7bd4b525c5813fea08ead1a2a1`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/canonical_runtime_recovery_4f20805d.md)

[第 1–4 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/canonical_runtime_recovery_4f20805d.md#L1-L4) · 555 B · SHA-256 `b3224c562609ed093af644a4baad7bd29378cd4b2150f89b044436fa41f3d405`

## 实际失败及保存的数据

[第 5–12 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/canonical_runtime_recovery_4f20805d.md#L5-L12) · 1656 B · SHA-256 `a9ac095db51e18e802a13ab9abe1d13bbc244ac695abf14e099a7507fd9d5859`

## 恢复方式与物理范围

[第 13–20 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/canonical_runtime_recovery_4f20805d.md#L13-L20) · 1566 B · SHA-256 `bc7566d3453b804060cd9efad4fcdf607cdb8dae63a008a115717df871c41928`

## 重现只读核验

[第 21–34 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/canonical_runtime_recovery_4f20805d.md#L21-L34) · 799 B · SHA-256 `88f63e3bf62ae8f895489a2d43ae458e3b80457024d1f45128964fc784f4b93d`

```bash
python scripts/read_canonical_runtime_recovery_4f20805d.py \
  --plan parameters/amplitude_H060_restored_grid_cached_history_step5_4f20805d.json \
  --manifest results/runs/47309669649/extension-1-H060-cached-canonical-F5-actual-prefix-resume-step5/run.json \
  --failed-archive /absolute/path/to/failed-runtime.zip \
  --observed-grid /absolute/path/to/ritzgrid6_48_128_0.05000_2.npz \
  --out /absolute/path/to/canonical_runtime_recovery_4f20805d.json
```
