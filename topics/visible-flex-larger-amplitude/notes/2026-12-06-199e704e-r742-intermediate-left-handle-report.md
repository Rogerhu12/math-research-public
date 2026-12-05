# R742 intermediate left-handle sweep

The [original 36,194-byte report](https://github.com/Rogerhu12/math-research-public/blob/8aed8547012f692f227316ff7ea470af24fbb17f/topics/visible-flex-larger-amplitude/notes/r742-actual-two-jet-46143141044-1.json) has Git blob `03db7718d25602b56381457d8c7d0995e32305ac` and SHA-256 `3cc479b15a534f452958aa610e5f69801cb5bddbbe68f42947feb13f12bc0e03`. Run 46143141044/1, job 140973302848 completed all 13 designs at (32,128,16), (64,256,24), (128,512,32). The science step succeeded. The subsequent publisher failed on the missing notes directory. The original stdout log had SHA-256 `7d5ce553e549ece84b3fc8e0c1f76437db67d4b8d6ff6ab2182d158cca9555eb`.

For scientific replay use a separate checkout of source commit `8b19d1313f7f7531aedc6e01bcfdb51ae0ad38da`, NumPy 2.2.6 and the original repository-root command below. Use fresh scratch paths `WORK` and `SUMMARY`.

```sh
export GITHUB_REPOSITORY=Rogerhu12/math-research-public GITHUB_RUN_ID=46143141044 GITHUB_RUN_ATTEMPT=1
export R742_RULES_COMMIT=8b19d1313f7f7531aedc6e01bcfdb51ae0ad38da GITHUB_SHA=c6487109da3d44eb997e72acd3326f36bfa1da4f
python -u topics/visible-flex-larger-amplitude/scripts/resume_20261126/measure_r742_tilted_shoulders.py --work "$WORK" --summary "$SUMMARY"
```

All three source SHA-256 values were rechecked against actual Git bytes at that commit. Every parameter is in those sources. The original unuploaded raw stream was 718679200 bytes, SHA-256 `1e557505cbe385163ad4fe33deeddb21bcab3007e5b1b615d3266cfed2a12d65`. The R742 left-handle launch note keeps the selected left handle .14, both angles, peak values and original return status. The final eight-design right-handle run 46145500268 and its complete report remain available. Its producer imports the earlier Python routines and recomputes the fields. It does not read the retired JSON.
