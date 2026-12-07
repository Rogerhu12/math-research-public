# Reproduction of the H.6 fixed-hand 5° native phase frame

原页 2852 B，全文 SHA-256 `eb304f3f505ccba7cd1b769b7a8d8485e1919a7a031b4e66f152b6537d2b31a7`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/contact_H060_phase_cpu_reproduction_4f20805d.md)

[第 1–16 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/contact_H060_phase_cpu_reproduction_4f20805d.md#L1-L16) · 2852 B · SHA-256 `eb304f3f505ccba7cd1b769b7a8d8485e1919a7a031b4e66f152b6537d2b31a7`

```sh
python scripts/contact_H060_phase_cpu_normalization_replay_4f20805d.py \
  --cache "$Q151_VERIFIED_INPUT_DIR" --grid-dir "$Q151_CHECK_DIR/native" \
  --work "$Q151_CHECK_DIR/columns" --frame results/runs/47332887695/extension-1-contact-H060-fixed-natural-5-and-10-plus-independent30-direct-phase/output/phase_frame.json \
  --out "$Q151_CHECK_DIR/replay.json"
```
