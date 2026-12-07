# 0.8 mm 固定间距、两端同步：罚刚度核对后的真实续算起点

原页 4136 B，全文 SHA-256 `12f84f2b1c0c7733dc0d4a50584e9a59a3d9aedadfadc7a029f2c1ff1281a1f9`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/contact_H080_sync_penalty256_readback_4f20805d.md)

[第 1–4 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/contact_H080_sync_penalty256_readback_4f20805d.md#L1-L4) · 264 B · SHA-256 `87ea252a0a7fce40a95fd6e5237d28b187aa3b9cdff49f9337dec2ae02730171`

## 来源与物理控制

[第 5–10 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/contact_H080_sync_penalty256_readback_4f20805d.md#L5-L10) · 945 B · SHA-256 `d104804ff3d31a5a974a40c0867dafd2e75527ce51946d116c9e2b5911526ff2`

## 实际读回与验收范围

[第 11–33 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/contact_H080_sync_penalty256_readback_4f20805d.md#L11-L33) · 2009 B · SHA-256 `1dbf1251136e316899bb0f8fbe2309ac4267a36ff3a1e66e65f2f28c3129027c`

## 复现与下一步

[第 34–42 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/contact_H080_sync_penalty256_readback_4f20805d.md#L34-L42) · 918 B · SHA-256 `601332184ca8489d7bdb667b4f89357732e902d1153af2b3148689f12567e388`

```sh
OPENBLAS_NUM_THREADS=1 python scripts/contact_H080_sync_penalty256_terminal_4f20805d.py --registry parameters/contact_H080_fixed_sync_return310_M12_penalty256_actual_parent_4f20805d.json --registry-sha256 38d74b2e5f23eb7b03d7b8e167c91be2b4f6e3d6f2a71e5f0358e724f29cc53b --archive-dir /path/to/artifact-zips --out /path/to/readback
```
