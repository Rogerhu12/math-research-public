# 原生续算、局部加密和不可变图表的复现

原页 10452 B，全文 SHA-256 `358d1b96d91aed86b9c37913f94d0b1461e61f89261ff9f6d7338033d32cf6d8`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/AMPLITUDE_NATIVE_CONTINUATION_REPRO_c813950b.md)

[第 1–4 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/AMPLITUDE_NATIVE_CONTINUATION_REPRO_c813950b.md#L1-L4) · 360 B · SHA-256 `3caabdd1d4e999fcef52bb4bd5a3e35c2d3990e12065f14dd8fde9ba6302e817`

## 1. 已保存的父场与唯一后继

[第 5–17 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/AMPLITUDE_NATIVE_CONTINUATION_REPRO_c813950b.md#L5-L17) · 1929 B · SHA-256 `5d1c989b5cb6634a1de86f4bc04aa0b34f0722b1fd837b32e7006d46e2980e37`

## 2. 共同积分网格上的局部空间加密

[第 18–46 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/AMPLITUDE_NATIVE_CONTINUATION_REPRO_c813950b.md#L18-L46) · 2952 B · SHA-256 `4bf9239e20d3570c256b354cebd01f1295aee71c57951572b379d93485c4c93a`

```bash
Q151_TASK=topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
Q151_SOURCE=2a093644f4ee7405dd53f76e1345aa0a66ceddf7
Q151_WORK=/tmp/q151-local16-reproduce
Q151_DONOR="$Q151_TASK/results/amplitude_c813950b/runs/46938303361/H150-h060-P-F24-L12x16-S32-a30-native-recovery/oneoff_native_cap_parameters_c813950b_parameters.json"
mkdir -p "$Q151_WORK/frozen" "$Q151_WORK/out" "$Q151_WORK/states" "$Q151_WORK/work"
git archive "$Q151_SOURCE" "$Q151_TASK/scripts" "$Q151_TASK/parameters" "$Q151_TASK/requirements.txt" "$Q151_DONOR" topics/visible-flex-held-10pct/scripts | tar -x -C "$Q151_WORK/frozen"
Q151_FROZEN="$Q151_WORK/frozen/$Q151_TASK"
gh api repos/Rogerhu12/math-research-public/actions/artifacts/15666035590/zip > "$Q151_WORK/source.zip"
printf '%s  %s\n' 1a03daf4f1ea7ef16d7045da2db2ad96a6d7ba9228967d15960e0871461f4fe1 "$Q151_WORK/source.zip" | sha256sum --check
python -m pip install -r "$Q151_FROZEN/requirements.txt"
python "$Q151_FROZEN/scripts/recover_inputs.py" --cache "$Q151_WORK/cache" --archived-basis
python "$Q151_FROZEN/scripts/run_meridian_local16_c813950b.py" \
  --parameters "$Q151_FROZEN/parameters/amplitude_meridian_local16_c813950b.json" \
  --artifact "$Q151_WORK/source.zip" --cache "$Q151_WORK/cache" \
  --out "$Q151_WORK/out" --states "$Q151_WORK/states" --work "$Q151_WORK/work" \
  --local-run-id local-q151-local16-reproduce --frozen-commit "$Q151_SOURCE"
```

## 3. 折叠截面的真实恢复与临界点门

[第 47–64 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/AMPLITUDE_NATIVE_CONTINUATION_REPRO_c813950b.md#L47-L64) · 2014 B · SHA-256 `43635f40a96c2f475ca288bffec70d7315fe61cd898c7e1384abcd955a6bb7e6`

```bash
python "$Q151_FROZEN/scripts/run_radial_fold_c813950b.py" \
  --alpha "$Q151_ALPHA" --level "$Q151_LEVEL" \
  --cache "$Q151_CACHE" --states "$Q151_STATES" --out "$Q151_OUT" \
  --resume "$Q151_RECOVERED" --restart-section-sha256 "$Q151_PARENT_SHA" \
  --restart-manifest "$Q151_TERMINAL_MANIFEST" --native-jacobian --minutes 270
```

## 4. 方位续段、封包与图表

[第 65–83 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/AMPLITUDE_NATIVE_CONTINUATION_REPRO_c813950b.md#L65-L83) · 3197 B · SHA-256 `8c9b582b2ccd63e96ff41ee3ecd20a616783b238c9a4c3c01332e533c5419d5c`

```bash
python scripts/amplitude_curve_snapshot_c813950b.py \
  --request parameters/amplitude_curve_snapshot_20261202T2355Z_c813950b.json \
  --out /tmp/q151-frozen-curves
```
