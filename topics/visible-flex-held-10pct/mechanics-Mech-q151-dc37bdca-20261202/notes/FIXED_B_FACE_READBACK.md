# 自然 B 双端固定的逐物理面复核

原页 5865 B，全文 SHA-256 `ed8fca0f450713fed575465446c0994d40ea2ec9bfbeb7bdd7d49ab629ab6118`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/FIXED_B_FACE_READBACK.md)

[第 1–37 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/FIXED_B_FACE_READBACK.md#L1-L37) · 3421 B · SHA-256 `443071800ee50c16b07b12e2a2c42ba5b5baa116cc60c4d34b5cdbdaa3c9d670`

```bash
mkdir -p "$Q151_OUT/fixed-b-faces"
while read -r q151_case q151_id q151_sha; do
  OPENBLAS_NUM_THREADS=1 python scripts/fixed_b_face_readback.py \
    --case "$q151_case" --cache "$Q151_CACHE" --artifact "$q151_id" \
    --archive-sha256 "$q151_sha" --out "$Q151_OUT/fixed-b-faces/$q151_case.json"
done <<'Q151_CASES'
H72E48 15542720801 bf869c707a63488b13d879b8ab689dcf2a9a23c8d631bbfaf1d132f58124cc32
H104E48 15542817719 b47790e2f9f69016d216762d3188c7f52973c8209983e618087bf16924b5a630
H104E96 15552026455 97e050637bfcdeadd68791380de401f00b0b1a041235fd81c36931b574c52abd
DK72 15586061227 0f53a56306ad3545e2713070da5addc79e294d82550b57dddbd22f86f7191375
DK104 15586061227 0f53a56306ad3545e2713070da5addc79e294d82550b57dddbd22f86f7191375
DE96 15589760480 cf5466da048e5f430953702e2b83327bb44bbbf82d3ca2e0e8a66332ab9936b5
Q151_CASES
python scripts/fixed_b_face_readback.py --compare-root "$Q151_OUT/fixed-b-faces" \
  --out "$Q151_OUT/fixed-b-faces/comparison.json"
```

## 球谐基的等值批处理

[第 38–54 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/FIXED_B_FACE_READBACK.md#L38-L54) · 1192 B · SHA-256 `f7807951408e0e44018b0461c4715216633d80e2d8b23261ecae03b5c79584f2`

```python
import numpy as np
from scipy.special import sph_harm_y, sph_harm_y_all

polar = np.linspace(.9, 1.3, 64)
m = np.arange(17)[:, None, None]
n = m + np.arange(104)[None, :, None]
original = sph_harm_y(n, m, polar, 0., diff_n=2)
table = sph_harm_y_all(120, 16, polar, 0., diff_n=2)
for a, b in zip(original, table):
    print(float(np.max(np.abs(a-b[n.squeeze(-1), m.squeeze(-1)]))))
```

## 逐面结果

[第 55–71 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/FIXED_B_FACE_READBACK.md#L55-L71) · 1252 B · SHA-256 `b0338838219726d7f413a24e2e0ebb8c5a177247bdb781b5f8dbc64ad3ac4f5a`
