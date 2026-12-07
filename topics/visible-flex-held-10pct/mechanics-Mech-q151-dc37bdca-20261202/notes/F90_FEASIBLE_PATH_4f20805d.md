# 0.6 mm、90°的连续可行减幅路径：实际读回及限制

原页 4791 B，全文 SHA-256 `d85cc3130da92a0a1433369bea00be119088cccfd8159deb7429eb2c815989c4`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/F90_FEASIBLE_PATH_4f20805d.md)

[第 1–4 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/F90_FEASIBLE_PATH_4f20805d.md#L1-L4) · 508 B · SHA-256 `74fb18d8dee3eb588aa2fc2403a8fac9cdec3622a39b035a236f614662f9e9e1`

## 实际结果

[第 5–16 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/F90_FEASIBLE_PATH_4f20805d.md#L5-L16) · 887 B · SHA-256 `9dcfb5e7c869ed7a1054f26861b5d0c603efaa0f84dcf0ae668d8857afa954ec`

## 哪些门通过、哪些没有

[第 17–24 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/F90_FEASIBLE_PATH_4f20805d.md#L17-L24) · 1065 B · SHA-256 `ecf7f047e9d6567368bb01d4a2d3abb2917c59e6d571b09e1c6a1dd6c3d6f570`

## 固定场的厚度重加权

[第 25–30 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/F90_FEASIBLE_PATH_4f20805d.md#L25-L30) · 777 B · SHA-256 `ca81bd0854e8c026e8184985dbaa12ad32443884612907c5b67b09e4c4209d28`

## 来源与复现

[第 31–44 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/F90_FEASIBLE_PATH_4f20805d.md#L31-L44) · 1554 B · SHA-256 `8697bf8b6f2342d70b7034577748d6e8c337f06450cd8236493ee1464a7f88b4`

```bash
python scripts/amplitude_feasible_path_4f20805d.py \
  --archive "$Q151_H060_ARCHIVE" --cache "$Q151_CACHE" \
  --grid-dir "$Q151_GRID" --out "$Q151_OUT/f90" \
  --levels '48,128,0;96,256,0' --t-intervals 16
```
