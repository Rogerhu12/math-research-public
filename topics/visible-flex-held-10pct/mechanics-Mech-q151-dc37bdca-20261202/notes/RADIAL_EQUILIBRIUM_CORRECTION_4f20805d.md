# 径向积分的真实驻点修正与独立检查

原页 5329 B，全文 SHA-256 `9e549a5ae41aee91c47de2c4540b804adef78ff33a775f1c2642d72e0cd7d145`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/RADIAL_EQUILIBRIUM_CORRECTION_4f20805d.md)

[第 1–4 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/RADIAL_EQUILIBRIUM_CORRECTION_4f20805d.md#L1-L4) · 147 B · SHA-256 `6b06e4afb9f690df1c9c937a8dd8d9eff543370d358c8057f5e760d17ee54f32`

## 已实际执行的均匀积分修正

[第 5–32 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/RADIAL_EQUILIBRIUM_CORRECTION_4f20805d.md#L5-L32) · 2098 B · SHA-256 `82c08c660313ad09471d3c463e34170f0cca2de0d11b8bb6a7b7dfb3eab570e2`

```bash
python scripts/amplitude_radial_equilibrium_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT" --uniform-pilot --case full90 --max-steps 14
python scripts/amplitude_radial_refine_4f20805d.py --postprocess "$Q151_OUT/radial_equilibrium.json" --out "$Q151_OUT/fine_denominator.json"
```

## 源肩分片的下一组必要纠正

[第 33–38 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/RADIAL_EQUILIBRIUM_CORRECTION_4f20805d.md#L33-L38) · 826 B · SHA-256 `b93c787c92185f96ce5338ad09320e550605e09c9f6b86a241a795cacd9d674e`

## 90°满幅点的源分片纠正已完成

[第 39–57 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/RADIAL_EQUILIBRIUM_CORRECTION_4f20805d.md#L39-L57) · 2258 B · SHA-256 `7e8f38043f3410b52cecc608d114f1639b32afcf5021e879aa6e620734832d5c`
