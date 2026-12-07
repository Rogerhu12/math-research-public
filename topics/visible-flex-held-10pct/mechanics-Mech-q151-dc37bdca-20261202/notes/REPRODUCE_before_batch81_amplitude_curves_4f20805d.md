原页 2409 B，全文 SHA-256 `8447a5ae423fa0e8ce4e4c1257db50a9c98bdf904f0abe8e50313761fefd8095`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/REPRODUCE_before_batch81_amplitude_curves_4f20805d.md)

[第 1–2 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/REPRODUCE_before_batch81_amplitude_curves_4f20805d.md#L1-L2) · 203 B · SHA-256 `4b3cae4a363c9897091ae334ca846b664955662bb869a26efd4a2182cc952c8a`

### 11.93 第八十批，两次手持历程的逐角对照与薄壳定幅相位校正（4f20805d）

[第 3–17 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/REPRODUCE_before_batch81_amplitude_curves_4f20805d.md#L3-L17) · 2206 B · SHA-256 `b56ddc47583b841484df23194bade814ffdf86b399cd8858ebd48db8915a794f`

~~~sh
python scripts/plot_H020_fixed_sync_first_two_turns_4f20805d.py --plan parameters/H020_fixed_sync_first_two_turns_figure_4f20805d.json --archives "$Q151_ARCHIVES" --output /tmp/H020_fixed_sync_two_actual_turns.png
node scripts/contact_H080_M20_and_H040_two_finepad_fields_4f20805d.mjs parameters/contact_H080_M20_and_H040_two_finepad_fields_4f20805d.json "$Q151_ARCHIVES" /tmp/held-source-80.json
cmp /tmp/held-source-80.json results/contact_H080_M20_and_H040_two_finepad_fields_4f20805d.json
python scripts/receive_fold_a60_actual_F15_M9_complete_source_4f20805d.py --base . --out /tmp/fold-source-80.json
cmp /tmp/fold-source-80.json results/fold_actual_a60_original_F15_M9_complete_source_4f20805d.json
~~~
