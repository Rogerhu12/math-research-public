# R2650. Full position test of the five projected initial changes

**Test of the projected design.** Take designs 8 through 12 of R2602, full set of 38 clocks, part 1, array SHA-256 e139b3f83c35e5eff612991709d94018da2f525166afae2d136287266bfd6b70. These are changes of the initial **position**. Use a single vector $w$ per trial, including the zero control for comparison. The five projected designs give a particularly clear failure at $.972$ and $1/3$. For design 12 at the former clock, the eight-test price is below $2\cdot10^{-13}$ while the full penalized linear price exceeds $1.99\cdot10^{-10}$. Even after one correction to the quadratic term, the independently measured actual RMS is above $1.26\cdot10^{-9}$. At $1/3$ this last RMS exceeds $2.78\cdot10^{-9}$. Thus even restoring the quadratic response once does not make this projected design reliable.

At each clock use the R2590 negative constrained response $T$, moving derivative $J$ and initial derivative $J_0$. Include the waist row and the same $4\cdot10^{-14}$ ridge. Form
$$
 a=r-J_0 w,\quad v=Ta,\quad
 h=T\big(Q(v)-Q_0(w)\big).
$$
Here $Q,Q_0$ denote the Gram of the differential of a displacement in the old whitened coordinates, with the relevant moving and initial bases. Compare the projected prediction with the full objective for $a+Jv$. Then form the physical positive position $X_t+v+h$ and recompute its relative Gram using the actual induced metric of $X_0+w$. Evaluate at seven radial probes and angular offset .403 on the independent grid. The three higher parts and six lower parts use R2622's two spatial resolutions and the same design. Control $-1$ uses zero initial change, with the same moving response, and has no stored projected prediction.

The table gives time, design index, projected price, complete penalized linear price, held peak and held RMS. The archives include every positive clock, the actual moving and initial coefficients and the intermediate linear and quadratic diagnostic values. There is no full-time inference.

```
0.972 -1 - 8.570735314506548e-12 7.87738714013762e-11 8.57030195581761e-12
0.972 8 3.774451667170928e-12 7.341792273615362e-12 1.0835341654161001e-10 7.335176817247015e-12
0.972 9 3.4471443805327073e-12 2.114254469115966e-11 2.959640364911259e-10 2.1024995015357636e-11
0.972 10 1.7148695988252378e-12 2.9411872787552205e-11 2.5484219893765907e-10 2.6769844281411228e-11
0.972 11 8.113533977092326e-13 6.600175730103349e-11 2.3401871760267072e-9 1.277422366564323e-10
0.972 12 1.9671076610543635e-13 1.9997273635830363e-10 4.524474058540889e-8 1.264516910315483e-9
0.3333333333333333 -1 - 2.134722573747366e-11 1.3417137276489255e-10 2.1364442662273255e-11
0.3333333333333333 8 1.2799524728727835e-11 2.1411326801795874e-11 1.3821093919209728e-10 1.989771417026244e-11
0.3333333333333333 9 9.100481437922869e-12 4.335808809606436e-11 4.907504441295373e-10 4.256305461470731e-11
0.3333333333333333 10 3.0659032576099937e-12 2.2315538593410852e-10 2.7579000352118745e-9 2.2311778604019325e-10
0.3333333333333333 11 7.259218375337444e-13 9.225542860754097e-10 1.4389480452529347e-8 9.234929405353803e-10
0.3333333333333333 12 1.1522737421702547e-13 2.7818838543716627e-9 6.189802051766803e-8 2.784866573931408e-9
```

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/f35f9d1541e1d6419d549760d242b42c872eefa9/.github/workflows/larger-6b811939-physical-prices-of-five-common-initial-embeddings.yml) · [Public run 48958922286](https://github.com/Rogerhu12/math-research-public/actions/runs/48958922286). Part, NPZ SHA-256, artifact and ZIP SHA-256 follow.

```
0 b40c3090703f6c0a8b62fed50b614151d229da7f4a4ada646919798831b561e9 16611575737 17040bbacfe4fa23ce9384bacf80178e62d4b563bde067a87bd2a4ba6b2d32ca
1 c398fe5fe84f79147669248c63e00fac7ed0edf6659bbb676c492c3aa8681428 16611116359 f4ca51565a8110b3b713c6bef3d373028208ac68b555ac9bfab892f77d92fc38
2 d1999e8e7d584c5369b286cb17dd181483e9e28b5b8a74c69212c43712439e88 16610743770 2cc75ae9eb3e1612b529ec1b990b4ab6dd2f0b61bc307e3d2134b1276c7bbca4
3 d5a29618fa3a4045520ee33f04e1ce8bab6fc8701a51b59629e2f58e16292bb6 16611756850 cdc8dda2925260614a2de18a3589a09c8db685dc850889c6dd371c82c9d84593
4 8e4d32c4a32582ef5d53cfe20988c6d2a1ac591e7f4d9e8dcd50b0bd6365192c 16611149714 646150cbb26ec236832ff431384378bde5301fcf65d846f9126de5e3a8a0c81d
5 068106572b099ebad4684aa369902f3dd03f6f12dfd2e7267353cbf85def24bb 16611254310 9073ce1c96830942b8217e4bf9122f11f59f73ab5c655face7d6fc2bd29745d1
6 ace5ce1481fcd84c2a41f550a0d89bfdef76f3fe2f0b9f6d0d45811773a8c4bd 16612195753 7a12fe7a4faa7335c22bdc18619a6cb3990103224895c6338f36121c1665bf32
7 9cfc427809423914619682b2adf57575429627fe4f82727ce0271fdcb23ccbe2 16611449208 301e6f52ec2a5f03b4de959bbdb49a2e45537223bec584f143431d2cd4f58fa1
8 1b9d71001c64499604ded8aec2d6b0c82c00637314be2f3b3f37515fc31f1d6b 16612054358 f6318d8d30895ed40ca018441aca4a3c64ed8c7680d92e23a077e04f5f0aca49
```
