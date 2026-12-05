# Run 48 intermediate solver reports, stages 00 through 09

The original complete R772 coherent-shear search ran on 2026-11-28. At source `d3fd713d07a4c77533703243e9450c5469d7488a`, Python 3.12.14 PID 2552 returned exit 0 at 18:01:11 UTC. The official job had seven successful steps. The runner published its complete reports by committing them directly to Git in the original return `02b191fbadc41e351b18e82df7a2e1eea31f22e1`. The Actions artifact listing is empty. The original physical data include twelve stages and two terminal families. Their original launch and terminal interpretation, status receipt, and stages 10 and 11 stay in this topic. [Official run and job](https://github.com/Rogerhu12/math-research-public/actions/runs/46172365283/job/141063407269) · [Complete original result tree](https://github.com/Rogerhu12/math-research-public/tree/02b191fbadc41e351b18e82df7a2e1eea31f22e1/topics/visible-flex-larger-amplitude/notes)

The ten intermediate files below contain derived fits and diagnostic observations. The return document records them under `scientific_documents`, with their original filenames, byte counts, and SHA256 identities. The historical return contains the same ten Git blobs at the same paths. The original source uses the independent twelve inputs listed under `scientific_inputs`; all twelve still match those complete Git hashes in the audited tree `237bd73d3a6c195d67941311f5b3fab253c31f56`. The original observations remain available byte-for-byte at the historical return. Clock timings in a fresh computation can vary. [Original run receipt](https://github.com/Rogerhu12/math-research-public/blob/02b191fbadc41e351b18e82df7a2e1eea31f22e1/topics/visible-flex-larger-amplitude/notes/run48-coherent-shear-46172365283-1.json) · [Direct source and parameter delivery](https://github.com/Rogerhu12/math-research-public/blob/d3fd713d07a4c77533703243e9450c5469d7488a/topics/visible-flex-larger-amplitude/computations/run48-complete-coherent-shear-source-and-launch-delivery.json)

The path for each row is `topics/visible-flex-larger-amplitude/notes/run48-coherent-shear-46172365283-1-stage-NN-return.json`. Total payload is **145151 bytes**.

|NN|Bytes|Git blob|SHA256|
|---|---:|---|---|
|00|13189|`c0f77b18179f6663af698151667bc049be250e8e`|`e32694a106de3c9532cd4561ca0cf08a2fe6476f7233dbd3e53aeaa8a0f24a22`|
|01|13212|`7f7e5d256a8d06abd277af0a10f057ec16eefaa0`|`fe2fd0aa822a009b9b92d246724a73d29eb7bad07223362c72ff97db7edc7691`|
|02|13236|`23d43eba45e25baf2f42c41eb996f0f19cf0a6db`|`1d6821b569135b6713f0e7158b7f1c2257cc9a9742adba1709db590b7dba8659`|
|03|13137|`fa48b8ad52a9e0cd4e78543d82d4a916854e110c`|`e27767e1bb94f811235bfc0c6651c6490d12087a989cecd2c2a9e1defbb1dbcf`|
|04|13227|`09bfffb96b0e8cc0d757f607c02fd942a1116e83`|`84b559e6815df62b08f99acbe442be1bda3344ba31ede77dc5b88611dac299b2`|
|05|13222|`ca0735b16f4adc33ed2d0f4898fc1e78180bcb1b`|`35fedfba7481499e749d48cb4c1c036b6450d96286ff0d31beb2d46f0d9db4d7`|
|06|15376|`f29cfd26c1b6753a169347f40f5a341925f699f4`|`f88a7a994e744e0268e90580d12d27210369a17a30936ac8975860f59a750dae`|
|07|15234|`72a755c5994e3fcd98b05b13290760d1bfee15c7`|`42aa48a18d9dd56ab550d1f8a0eeec4a0d95e31c4d0ab0e0d52d4f1c49f5051e`|
|08|17701|`eb5514185bb0416bde3950d0c18ccf26a2ec4f0b`|`2c607d20a625ce1c9978e19ad195c3230d5d852e609677cb36bee99dae5c5f3d`|
|09|17617|`a8bb3b6e8e80ff972eb7b61f29443d3da97678c2`|`6fb463532d71760410ab72bf970ed4f548fc1ccfa4e96ad4c89cc191ae59cdaa`|

## Reproduce the numerical observations

Use a clean checkout of the source commit, Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. From that checkout root, run the original scientific command with these relative paths. The program writes each `stage-NN-return.json` in the output directory. The original complete request fixes the six initial points, every optimization and independent checking grid, all iteration counts, quadrature orders, sources, and time fields. [Complete parameters](https://github.com/Rogerhu12/math-research-public/blob/d3fd713d07a4c77533703243e9450c5469d7488a/topics/visible-flex-larger-amplitude/computations/bent-coherent-shear-phase-design-v1.json) · [Original request](https://github.com/Rogerhu12/math-research-public/blob/d3fd713d07a4c77533703243e9450c5469d7488a/topics/visible-flex-larger-amplitude/computations/run48-coherent-shear-request.json)

```bash
topic=topics/visible-flex-larger-amplitude
export PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -u "$topic/scripts/resume_20261128/bent_coherent_shear_phase.py" \
  --params "$topic/computations/bent-coherent-shear-phase-design-v1.json" \
  --geometry-source "$topic/scripts/resume_20261126/r772_coherent_developing_tube.py" \
  --export-source "$topic/scripts/resume_20261128/closed_body_mesh_r772_terminal.py" \
  --out /tmp/run48-coherent-shear-reconstruction
```

For exact historical bytes use the original Git return. For example, the following command restores stage 00 to a separate output file. Replace 00 with the desired row and verify the whole SHA256 above.

```bash
git show 02b191fbadc41e351b18e82df7a2e1eea31f22e1:topics/visible-flex-larger-amplitude/notes/run48-coherent-shear-46172365283-1-stage-00-return.json > /tmp/run48-stage-00.json
sha256sum /tmp/run48-stage-00.json
```
