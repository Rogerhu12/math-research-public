# A thinner physical correction restores the wide canal curvature while both harmonic material coordinates stay positive

Three new widths were tested on the true circles of the previously returned wide support at pole height $1.43$. The measured peak of the larger correction was $3.5162$ in the preceding run. Narrower physical corrections brought it to $3.33345$, $3.28808$ and $3.27487$. On the latter two worlds the ordered ball search at design radius $.30049$ returned both signed penetrations below $1.7\times10^{-16}$. The generating radii of curvature, directed ball contacts and outer radius remain finite measurements. At the larger rolling-center radius $.3058$ the same two worlds showed small inward penetrations.

The selected physical world used relative width $.0017$. Two positive material coordinate fits on this image reduced the independent ring-RMS Gram error from $32.5761$ to $12.0429$. The full annulus still has a large metric defect. Its independently sampled ring-RMS clock has Gaussian curvature between $-159.88$ and $199.55$, far beyond the available thick-surface budget. The sampled clock is retained as a comparison and has not been selected as a new target.

[Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47336471235) · [job 145053007022](https://github.com/Rogerhu12/math-research-public/actions/runs/47336471235/job/145053007022) · [artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47336471235/artifacts/15840033796) · [parent repair](../notes/2026-12-04-47334734161-the-two-supported-wide-rim-accelerations-and-the-first-spatial-boundary-energy-steps.md) · [boundary-response principle](../results/R938-the-boundary-dirichlet-form-of-a-registered-world-annulus-tests-all-rotational-material-clocks-and-gives-a-physical-shape-direction.md).

## The physical width and the two radii

At each original circle label $q$, the actual normal direction was evaluated as $N(q)\sqrt{1-v^2}+B(q)v$, where $B(q)=C'(q)\times N(q)/|C'(q)|$. The sign of $v$ points into the free annulus. For each physical width the run visited 56 rim-side and scale combinations and 144 angles at each retained scale. Those additional locations entered the contact search together with the original space chart, sampled polar disk, lower rim and all their horizontal reflections.

| Relative core width | Resolved canal curvature | Ordinary space-grid curvature | Inward penetration at $.286$ | At $.30049$ | At $.3058$ |
|---|---:|---:|---:|---:|---:|
| 0.006 | 3.33345 | 3.33040 | 1.66533e-16 | 1.09384e-8 | 0.0000367560 |
| 0.0017 | 3.28808 | 3.28722 | 1.66533e-16 | 1.66533e-16 | 0.00000927880 |
| 0.00045 | 3.27487 | 3.27464 | 1.66533e-16 | 1.66533e-16 | 0.00000213926 |

Outward penetrations stayed below $2.3\times10^{-16}$ on all three meshes at every listed radius. The fixed poles at $\pm1.43$ give the necessary radius $.286$. Radius $.30049$ comes from the stronger design envelope and lies within the original protected shoulder's $.3005$ tube. On the chosen world the reported minima at $.30049$ were self contacts. This observation does not give positive clearance for all distinct nearby points. The $.3058$ inward witness had chord $.2380581$ and penetration $9.2788\times10^{-6}$. The working origin-radius maximum for each physical width was $1.476524$. The selected score used the smaller of the curvature and origin-radius headrooms, then debited sampled design-radius penetration. The last two widths attained the same score at the displayed accuracy, and the first of them was retained.

## The two material maps

Both maps use quintic radial splines with the first and last three control rows fixed and even Fourier frequencies. The normalized radial coordinate maximizes neither curvature headroom nor a pointwise metric objective. It minimizes a regularized scalar Dirichlet energy subject to positive radial derivative. With that radius fixed, the angular lift minimizes the corresponding angular energy subject to positive angular derivative at fixed new radius. Exact binary spline coefficients were reevaluated as rationals. Arb trigonometric bounds on 384 intervals and the complete radial derivative polygons certify that both derivatives are strictly above $.015$ everywhere. Displayed lower estimates were $.1454336$ and $.1447397$. The radial solve used 37 distinct support rows and the angular solve used 15. Their scalar objectives were $20.20871\to7.39081$ and $28.59568\to13.52242$. The terminal objective numbers include the positive $4\times10^{-7}$ ridge in the scaled coefficient norm. The maximum independent residual in the two successive scalar inverses was $1.76\times10^{-13}$.

| Material coordinates on the same image | Ring-RMS Gram error | Frozen preceding clock error | Largest phase error | Curvature on this grid | Gaussian curvature of its RMS clock |
|---|---:|---:|---:|---:|---:|
| new-width | 32.5761 | 32.5761 | 56819.3 | 3.27255 | -120.676 to 64.6280 |
| positive-harmonic-radius | 23.5912 | 196.061 | 32338.5 | 3.28782 | -381.979 to 340.249 |
| two-positive-harmonic-coordinates | 12.0429 | 186.739 | 737.489 | 3.28782 | -159.881 to 199.554 |

These rows use 57 radial stations and 112 angles, displaced from the working angles. On the separate 40-by-84 mesh the three ring errors were $39.3304$, $28.4472$ and $12.6356$. All three material charts returned the same hard-rim six differences on 380 extra angles. The position residuals were $1.02\times10^{-11}$ and $3.23\times10^{-11}$ and the radial acceleration residuals $1.92\times10^{-5}$ and $.001981$. The final chart gave maximum origin radius $1.476929$ and signed flow minima $.157473$ and $.416544$.

The clock diagnostic uses the actual world derivatives $A=\langle|X_s|^2\rangle$ and $G=\langle|X_u|^2\rangle$. Its calculation of $G''$ uses the whole-circle identity $2\langle|X_{su}|^2-X_{uu}\cdot X_{ss}\rangle$. Both displayed curvature extrema can change with radial and angular refinement. Their numerical size rules this profile out as a credible input for the next solve. The current calculations do not certify one-part-per-million isometry, the full continuous tube, or the exact join to the original smooth shoulder.

## Returned arrays

| Contents | Bytes | SHA-256 |
|---|---:|---|
| Full ZIP 15840033796 | 6006895 | `9dd8e1b15f7b7cb94944f8d58ca5684695a7a4bfac81a94a8d179875e9891722` |
| Complete summary | 60069 | `04fa15488c0330284657152ed4b992102ba65a5c19a2a428b6bac6491f5f0400` |
| wide-material-six-sections-0-1.npz | 902683 | `151617cac628077567fe2eb49484b10995ea3db3af3eadb18b1feb321150e563` |
| wide-physical-canal-0.npz | 513367 | `9cdfa58225803f9bda4a529c483bc1f764ce717afac6bffb467cd4ba76ca3da8` |
| wide-physical-canal-1.npz | 510164 | `bb2be8be46cc9743b3fe98a851a842bcc5f570cab2fb29ba725b46a802b5a504` |
| wide-physical-canal-2.npz | 508197 | `1fe5a997ce71d08fadae745506d33fe5819e8ef667c75e99cd4dfec0d76a1964` |
| wide-thin-physical-and-hard-coordinate-controls.npz | 354233 | `9c37633d73ce07a777cafe9eedaac0618dbe5bc38d663285695b89718a8fcd06` |
| wide-registered-harmonic-radius.npz | 1724 | `706a8df54dd691a12c3c583050dc1e2580810d269411e72bdea2756dce7f68d6` |
| wide-two-registered-harmonic-material-fields.npz | 3391 | `111cedecd4a31196da483b7301803e7600c27fc9e456e74ca344106cb9c6d1b8` |
| wide-harmonic-material-new-width-1.npz | 906324 | `b3e6999e975561d93f4a7d4fd00bc77ee1eabd1546b6bb5ed1b22e6562c65a3e` |
| wide-harmonic-material-positive-harmonic-radius-1.npz | 905479 | `f44cffe63450ab1ad97692fbdf030755f2f46ae05de915dc0b185622c1b947d8` |
| wide-harmonic-material-two-positive-harmonic-coordinates-1.npz | 911612 | `6f8b6d40a2f3eb3d8f9bdd2cd31523ed71e1131d8ab61b1fb5c414c0d6ed83ab` |

The official scientific process took 18240225465 ns inside 18804540092 ns externally. It computed three new physical widths, one new radial fit and one new angular fit. The preceding eleven boundary-response worlds and twelve energy matrices were reused through their returned records. Source blobs `2485f15186af9e999d75227a5917f56aa823edbf`, `f7bf6ff19e8c1144f96da53aa247f9cd4f69e590`, `903c851c3a860b8fa9457ef2d470ab085d205788`. Workflow commit `c5751e38c0e750dee39d6058ecae132d0f475239`, configuration SHA-256 `522b31d0ba0bf6968e20a09ae0fd0b4c2fb2cc77dd8b0f1ef2270c747ec7ba5a`.
