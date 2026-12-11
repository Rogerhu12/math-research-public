# Covering the possible registrations of three upper marks

[R1757](../results/R1757-two-pairs-of-crossings-for-the-whole-three-arm-platform-family.md) gives the theorem, projection and crossing estimates, ranges, numerical safeguards and interpretation of the parameter cover. The first two tests below are recorded to distinguish the earlier budgets and gaps. Only the last test is used for the parameter certificate. All jobs used the Ubuntu runner, compiled the literal `four.cpp` by `g++ -std=c++17 -O3 -o four four.cpp` and ran `./four | tee four.txt`. The preliminary sources are included in the indicated immutable workflow commits, between the `ASTRA_LITERAL` markers in the shell step. The final source is also stored as a [separate C++ file](../scripts/r1757-intermediate-ray.cpp). The hashes below include the closing newline written by the shell here document.

## Initial two-sided search

The [first source](https://github.com/Rogerhu12/math-research-public/blob/60fdd5bddc3a5040d067fec4aa7706e9e8e01beb/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) used $Q$ at $(1.745,.288)$, $19$ trial radii from $.254$ through $.290$ by $.002$, and a spacing of $.005$ for $x,y$, keeping the weaker $3.97$ separation test. The two exits from the lower inner balls could start at different points. The [native run 48705557743, job 149715696711](https://github.com/Rogerhu12/math-research-public/actions/runs/48705557743/job/149715696711) found only one retained grid point without an exclusion, $(x,y,\rho)=(.725,.510,.290)$, where the two outer endpoints failed the cost test. This was a discrete search for possible bounds without rounding certification.

## Box calculation with two pairs of crossings

The [second source](https://github.com/Rogerhu12/math-research-public/blob/763dc963ffe724b245b7f317b0a6a4548253426b/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) introduced the $4\rho$ threshold, the current $Q$ mark, interval exclusions, and guarded cost calculations. It used $.03,.03,.003$ starting widths with the prescribed overlaps. The [native run 48706029841, job 149717346336](https://github.com/Rogerhu12/math-research-public/actions/runs/48706029841/job/149717346336) started with $5040$ boxes, of which $13$ required further splitting. At depth seven, $102389$ descendant boxes remained without acceptable outer exits. A narrow part of the high-radius range required a different test.

## Middle paths with independent exits

The [final native run 48706643482, job 149719380662](https://github.com/Rogerhu12/math-research-public/actions/runs/48706643482/job/149719380662) uses a different initial cover and a longer range of exterior candidates. It permits independent additional crossings for each side of an intermediate polygonal path. Included are these five counts in order after the depth number. They give void boxes, proofs using two pairs, splitting after the exterior tests, splitting after the interior tests, and proofs with a middle path.

```
bounds 0 9579 1415 8 0 14
bounds 1 50 1 3 0 10
bounds 2 21 0 0 0 3
bounds 3 0 0 0 0 0
bounds 4 0 0 0 0 0
```

The initialized gap extrema remain unchanged because there were no failures at the final depth. There is no numerical continuation assumption linking nearby samples.

## SHA-256

| Run | Source stream | Output stream |
|---|---|---|
| 48705557743 | `4c168876e8b07c79c8f1181de4a4c86b2fa86c017162bc6b5ab3fea04edd8e35` | `3de48eb2930649aa90b0d97ed97641f65e347def0be6c86cd061a0f996ddcb82` |
| 48706029841 | `3758016ebe439c11b585c34b6cf8728dac0f60b695db6290ee948bfd6d29df9e` | `a8f9deb740cc5543ded3e1cfd6ac80ec2a07fef9338423744b7195af0774c04d` |
| 48706643482 | `7e7fb844ed201b4976570540fa237c66ef63b673c1b18e9efc8697f5d2a4cc09` | `2c4f8a195ac98f0f922e133165b316b0b772c2bec83955d89f979e1bc4477bb0` |
