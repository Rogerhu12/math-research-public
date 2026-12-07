# D150 自然 B 双夹片的坐标换算与复现

原页 3195 B，全文 SHA-256 `b444562b14908f1a832d21ab119a01cd7e5cc37c88d02e6ad8f023b32b743b45`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/D150_B_REPLAY_CONTINUATION.md)

[第 1–4 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/D150_B_REPLAY_CONTINUATION.md#L1-L4) · 487 B · SHA-256 `45f364db85afafbf079b48606fc7d35209c637ef4774d0af4e1d8076f7066f30`

## 小范围坐标核对

[第 5–15 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/D150_B_REPLAY_CONTINUATION.md#L5-L15) · 1258 B · SHA-256 `6353945896fc59936fca9a97f8ca8cbab04f1b328dda00a3cc1fd6a9f77f30e6`

```bash
python scripts/check_reference_d150_scale.py \
  --cache "$Q151_CACHE" --out "$Q151_OUT/d150_reference_scale_check.json"
```

## 实际 D150 固定端释放

[第 16–27 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/D150_B_REPLAY_CONTINUATION.md#L16-L27) · 1450 B · SHA-256 `e242378a19bdf2ed595251b349dca4c111f65db87176d3c91fe9cfc2984873f9`

```bash
for stage in K72 K104 K136 E96 E192; do
  python scripts/solve_reference_d150.py --cache "$Q151_CACHE" \
    --out "$Q151_OUT/D150-fixed-B" --stage "$stage"
done
```
