# Fixed finite support-cloud diameter sources

The selected physical word is h0=3/16, eps=.001, positive width=.024, 49 layers, continuation Q=192, center nq=8192, eta=1.2e-7, with the exact half-turn construction from symmetric-initial-support-source.json. Its cloud is held fixed under any later movie refinement.

Run python3 restore_sources.py --selected /path/to/scratch, then python3 /path/to/scratch/quarter_screw_selected_symmetric_diameter.py. For the four original unaveraged inputs, use --raw and quarter_screw_finite_seed_diameter.py instead. The literal restoration verifies the six retained source packages and both certificate-module Git identities. It runs no numerical calculations.

Original runtime versions: Python3.12, NumPy2.2.6, SciPy1.15.3, python-flint0.8.0; set OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=OMP_NUM_THREADS=1. The interval reference uses 112-bit Arb, 32768 quarter steps and 8192 full-circle nodes. The integer cloud cover uses scale2^26 and checks all finite centers. R1545 records the original two runs, complete output hashes and artifact identities. Reproduce the selected word with the same small source files; do not replace its center count or smoothing scale during refinement.

The historical small source packages are inputs to the original physical generator. The current certificate treats its binary64 center/log-weight output as the exact constants of a finite convex support body. No claim of a validated finite-width Cauchy continuation is made. Relative seam error, nonconvex graph graft, entire normal tube, whole common metric and fixed-input refinement remain separate.

Scientific output arrays and logs are not committed. The original two scientific budgets were not rerun for registration. The source paths needed by the restorer remain ordinary retained files on main.
