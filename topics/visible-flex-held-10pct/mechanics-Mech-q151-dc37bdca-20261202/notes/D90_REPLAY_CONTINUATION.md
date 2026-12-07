# D150/90°局部径向续算的输入复核

原页 3414 B，全文 SHA-256 `2013906326c5e2756e063eef30e955e74c280f8dae8a31db0e193577347705cc`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/D90_REPLAY_CONTINUATION.md)

[第 1–28 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/D90_REPLAY_CONTINUATION.md#L1-L28) · 2741 B · SHA-256 `e74971bbabdde41c054907e33572f20feefdbee865f07528ab8e3b3b00c76927`

```sh
python scripts/extend_controlled_d90.py --cache "$Q151_CACHE" --out "$Q151_OUT/D90-E192" --elements 192 --check-only
python scripts/extend_controlled_d90.py --cache "$Q151_CACHE" --out "$Q151_OUT/D90-E192" --elements 192
```

```sh
python scripts/extend_controlled_d90.py --cache "$Q151_CACHE" --out "$Q151_OUT/D90-E192" --elements 192 --previous-directory "$Q151_OUT/D150-controlled-trace"
python scripts/extend_controlled_d90.py --cache "$Q151_CACHE" --out "$Q151_OUT/D90-E384" --elements 384 --previous-directory "$Q151_OUT/D90-E192"
```

## 每一物理面的完整迹核对

[第 29–31 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/D90_REPLAY_CONTINUATION.md#L29-L31) · 673 B · SHA-256 `f5ba24a2c1e262aaaa847b52bee53770d3b160ebc753b724b27cdec0aaa87243`
