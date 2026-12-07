# H150/45°受控支路的实际前代

原页 2517 B，全文 SHA-256 `aab125d1b25e3954cf8fb055c27775f37f0268cd74f223d145196869f50a684e`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/H150_45_REPLAY.md)

[第 1–26 行](https://github.com/Rogerhu12/math-research-public/blob/126b712ccf66a2039b35d30443f4646ac4bcd40a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/H150_45_REPLAY.md#L1-L26) · 2517 B · SHA-256 `aab125d1b25e3954cf8fb055c27775f37f0268cd74f223d145196869f50a684e`

```sh
python scripts/make_h150_45_request.py --coarse-receipt "$READBACK/H15045-K80/run.json" --fine-receipt "$READBACK/H15045-K96/run.json" --comparison results/h150_45_replay/comparison.json --out parameters/run_request_h150_45.json
python scripts/continue_h150_45.py --cache "$Q151_CACHE" --out "$Q151_OUT/H150-45-K112" --K 112 --request parameters/run_request_h150_45.json --check-only
python scripts/continue_h150_45.py --cache "$Q151_CACHE" --out "$Q151_OUT/H150-45-K112" --K 112 --request parameters/run_request_h150_45.json
```

```sh
python scripts/prepare_local_h150_45.py --cache "$Q151_CACHE" --coarse-polish "$Q151_OUT/held-polish-K80" --fine-polish "$Q151_OUT/held-polish-K96" --out "$Q151_OUT/H150-45-local-baseline"
python scripts/continue_h150_45.py --cache "$Q151_CACHE" --out "$Q151_OUT/H150-45-K112" --K 112 --previous-directory "$Q151_OUT/H150-45-local-baseline"
```

```sh
python scripts/continue_h150_45.py --cache "$Q151_CACHE" --out "$Q151_OUT/H150-45-K128" --K 128 --previous-directory "$Q151_OUT/H150-45-K112"
```
