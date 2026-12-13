# Reproducing the original mode-two linear search

The stored best configuration and run manifest stay beside this note. This legacy finite linear search changed the metric from evaluation to evaluation. Its trace cannot certify a fixed-metric refinement.

From the repository root with the source tree of the two topics present, use a disposable worktree to regenerate the trace, its temporary input and the manifest. The original manifest contains absolute paths from the initial checkout.

```bash
t=topics/visible-flex-larger-amplitude
node "$t/computations/numerical-m2-tail-nelder.mjs" \
  topics/visible-flexible-closed-surface \
  "$t/computations/numerical-m2-tail-opt-port16.json" \
  "$t/notes/numerical-m2-tail-gate-nelder.json" 64 7 180
```

The generator uses the physical mode-two gate with seven controls, 64 steps and 180 iterations. The archived trace has SHA-256 `68bd6d237ba8b65ef36e5e51ea2e4b986bb55008de2599ec580efc6312cd4114`. For byte-exact legacy references independent of numerical runtime, use

```bash
git show b596b0709277efeddfb3907ef900af40f32ead7f:topics/visible-flex-larger-amplitude/notes/numerical-m2-tail-gate-nelder.json > /tmp/numerical-m2-tail-gate-nelder.json
```
