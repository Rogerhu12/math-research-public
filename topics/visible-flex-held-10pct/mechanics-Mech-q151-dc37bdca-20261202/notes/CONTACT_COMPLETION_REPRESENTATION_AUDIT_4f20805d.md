# 接触完整往返功与追加相位表示的实际核对

原页 6434 B，全文 SHA-256 `3d92fd234fa7a404a07278df847413b1f682adf7a60302f4e7b2529afd45edf4`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/CONTACT_COMPLETION_REPRESENTATION_AUDIT_4f20805d.md)

[第 1–2 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/CONTACT_COMPLETION_REPRESENTATION_AUDIT_4f20805d.md#L1-L2) · 61 B · SHA-256 `bc554085236947e9dd0038a7ab92108654ef2bc6b58df2d1cd598acecaae44c2`

## 固定指距、自由下端完整往返的功核对

[第 3–6 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/CONTACT_COMPLETION_REPRESENTATION_AUDIT_4f20805d.md#L3-L6) · 450 B · SHA-256 `594215641f7fd9f3be10026842ce0aaa9f868f2e4b6505fed8c5bdec0f9f1755`

### 实际计算

[第 7–16 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/CONTACT_COMPLETION_REPRESENTATION_AUDIT_4f20805d.md#L7-L16) · 1750 B · SHA-256 `fe33d811b3ffb02f4ad8553d66de8ef5269af855e898bfc80076f9bf5d0c2c41`

### 下一项必要检查

[第 17–27 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/CONTACT_COMPLETION_REPRESENTATION_AUDIT_4f20805d.md#L17-L27) · 1074 B · SHA-256 `e7249fadf64ee79dcd2b9f57269412c8e2704d362b0b161afccd37adb8bce3e1`

```bash
python scripts/contact_cycle_work_audit_4f20805d.py \
  --out results/contact_fixed_free_work_audit_4f20805d.json
```

## 共同网格相位表示检查的实际结果

[第 28–56 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/CONTACT_COMPLETION_REPRESENTATION_AUDIT_4f20805d.md#L28-L56) · 3099 B · SHA-256 `0626d626271165e831fe79efea3d391d49132dc658f47166a971e2d2235e5326`

```bash
python scripts/contact_phase_nested_audit_4f20805d.py \
  --cache /path/to/verified-cache --grid-dir /path/to/private-grid \
  --nr 8 --nt 64 \
  --expect-code-sha256 34a05484e4fce4dd3fa4fca9799f11ccf38760ec1068ab480609140d1e2f257f \
  --expect-parameter-sha256 fab03392eb06c215f6f008ec77cdcf079ec139c5befd5571acdd9eca8e39ab95 \
  --out results/contact_phase_nested_common_n8_t64_4f20805d.json
```
