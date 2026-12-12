# R3006. Whole-time reach for the rational B motion and its polynomial homotopy

For every continuous $\lambda:[0,1]\to[0,1]$ set
$$
 Y(t)=(1-\lambda(t))Y_{16}(t)+\lambda(t)Y_R(t)
$$
on the fixed B input of R2874. Then **at every real time** $Y(t)$ is a closed embedded sphere of reach $>.3307>.1D_0$. All 27 poses and the five R2862 meshes on B are unchanged. The motion is continuous into spatial $C^2$, $D_0<3.306938$, $\delta_{\rm mat}>.66289>.2D_0$, and $\delta_{\rm E}>.06459$. In particular both last levels in the R2874 chain have full geometric control and their true all-time all-direction errors in ppb satisfy
$$
 350>M(Y_{16})>125.586>16.2>M(Y_R).
$$
The final tolerance $.01$ ppb and a joint space-time refinement to it remain open.

**Proof.** R2742 gives the common embeddings, endpoint bounds and reduction to the two principal curvature signs. R2998 leaves precisely the interiors of pieces 12 and 14. On these intervals the two positions coincide and use all seven original interior fields. Apply R2778 with R2850 global conversion at $k=3.02378$. Both signs pass every one of 965 shoulder and 634 disk cells on each interval. The retained and discarded masses are below 6.826 and $4\cdot10^{-51}$. The following are strict lower bounds after the interpolation and arithmetic charges.

Piece|Time degree|Shoulder singular value|Disk singular value|Shoulder margin|Disk margin
---:|---:|---:|---:|---:|---:
12|30|.20926|.81764|.00001218|.37787
14|28|.21387|.81764|.00000608|.27843

Thus the same focal reduction covers the two missing interiors, completing the interval. The error assertions use R2874 only at the two indicated levels.

On the **other** input of R2970, the R2998 reach conclusion for $X_{16},X_R$ now holds throughout $[0,1]$ outside just the five open cutoff supports listed there. This includes the version with the R2994 arc.

[Run 48975627174 source](https://github.com/Rogerhu12/math-research-public/commit/173cbf71b8ca269e2e447345044929ef9bdd141c) and [Run 48975752595 source](https://github.com/Rogerhu12/math-research-public/commit/51a33783abe877d19bdf7b3d4b54af25fc2904ee) parts 18–19 of each, with the pinned R2586 fields. Report SHA-256 in order

```
85eb99b49015f349536cf48843a7e0a5f458b9b0ea4759acff7aeff51ffc630a
3eb208c6761c95faf4a55484d50f50a2322b38de7eadd9db00dc108a6f8221f6
217952e6d9bc889ded0e33c724ff4e470d985d49e430d54d36c0d7800615936f
f1e6c976845146103c8b72e9939a9bb7f1e8213c9a658199a8ef83e4605f817b
```
