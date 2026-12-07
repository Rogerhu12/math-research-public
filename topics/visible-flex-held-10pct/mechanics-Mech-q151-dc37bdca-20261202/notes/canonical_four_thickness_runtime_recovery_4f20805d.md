# 四厚真实方位历史的准备阶段恢复

原页 3115 B，全文 SHA-256 `7651666df74639a895e80fb655830d23c9be8bde1c1ceb624cea0a9d8d84d98c`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/canonical_four_thickness_runtime_recovery_4f20805d.md)

[第 1–6 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/canonical_four_thickness_runtime_recovery_4f20805d.md#L1-L6) · 963 B · SHA-256 `e423106294f8a104ca4cf1d53267f961d810da77970dee9e8862ae58ffbf7192`

## 本次改动

[第 7–14 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/canonical_four_thickness_runtime_recovery_4f20805d.md#L7-L14) · 1476 B · SHA-256 `217eee94a25a6326a6724d357b8f1467394b65acefbf49fc5e91049f218309d3`

## 复现

[第 15–24 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/canonical_four_thickness_runtime_recovery_4f20805d.md#L15-L24) · 676 B · SHA-256 `260955bb499c325c8e0ddfff2ee511c00a647b3d2555b8be291b6a22ac7116a8`

```sh
python scripts/receive_canonical_four_history_preparations_4f20805d.py --base . --inputs parameters/receive_canonical_four_history_preparations_4f20805d.json --out /tmp/q151-four-preparations.json
cmp /tmp/q151-four-preparations.json results/canonical_four_history_preparation_stops_4f20805d.json
```
