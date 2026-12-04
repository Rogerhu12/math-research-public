# Reproduction of the H.6 fixed-hand 5° native phase frame

The first 5° equilibrium was saved by run 47332887695 at source `41efc92933b47cf12bf45d03b5dd6f4d1c659aa6`. Its permitted space has 4,125 coordinates. The original frame manifest is `results/runs/47332887695/extension-1-contact-H060-fixed-natural-5-and-10-plus-independent30-direct-phase/output/phase_frame.json`, SHA-256 `cfea9327e2be1e17469113c0afb59e6561769d59c91ed80a48c5643f519349c0`. The source artifact is 15852694374, ZIP SHA-256 `998ba43823ef1858a1263f800405597b831cc86988a723d7a4a740fbf5c330d6`. The runtime metadata in that artifact records an AMD EPYC 7763 and NumPy dispatch through AVX2. Its independent 48×128 material-capture hook did not provide the native 16×128 grid used here.

Using the four archived geometry inputs and the signed frozen model, a second x86 machine regenerated the natural grid with AVX2 NumPy and OpenBLAS 0.3.30 selecting the Haswell kernels. The q, u, side, integration weight and natural six-jet arrays all matched their signed SHA-256 values. Each of the twelve directly sampled material-phase vectors went through the same two Gram–Schmidt passes against the same old and previously appended columns. All twelve triangular coefficient arrays matched the signed owner byte for byte. The largest measured peak resident memory among 13 short worker processes was 200484 KiB. Their measured stage times sum to 82.06 s. This reproduces the native representation on two CPU families. The equilibrium, Hessian, independent quadratures and history retain their existing source records.

From the engineering directory, run the following with a fresh temporary folder and the four verified geometry inputs. The original grid constructor fills an empty grid directory. The numerical dispatch applies only to child processes.

```sh
python scripts/contact_H060_phase_cpu_normalization_replay_4f20805d.py \
  --cache "$Q151_VERIFIED_INPUT_DIR" --grid-dir "$Q151_CHECK_DIR/native" \
  --work "$Q151_CHECK_DIR/columns" --frame results/runs/47332887695/extension-1-contact-H060-fixed-natural-5-and-10-plus-independent30-direct-phase/output/phase_frame.json \
  --out "$Q151_CHECK_DIR/replay.json"
```

The fallback continuation entry `scripts/contact_H060_phase_history_avx2_source_replay_4f20805d.py` uses the registered original history plan, accepts the signed original or the same fallback producer when restoring a partial history, and retains all source, coefficient, control, state, gradient and spectrum identity checks. After exact native frame validation it archives each native array, each normalized enrichment, its triangular coefficients and the control observables in `captured_native/`. Local testing covered native representation and the command interface. Actual history execution remains tracked separately by its workflow run and case.
