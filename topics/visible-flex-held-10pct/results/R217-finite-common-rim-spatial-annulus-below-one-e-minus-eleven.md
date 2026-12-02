# R217. The actual finite common-rim annulus reaches a physical Gram error below 10⁻¹¹

On the fixed keep metric c9ab1417, hence on the same annular part of R212's target 8cbc474e, there is an explicit finite Cartesian C² representative on the complete closed material annulus

$$
0.25613343472436617\le r\le R,\qquad R=0.295_{\rm binary64},\quad \theta\in\mathbb R/2\pi\mathbb Z.
$$

The lower endpoint denotes the actual binary64 radial knot with that round-trip decimal spelling. The outer position, transverse derivative and second transverse derivative are the same complete **finite** laboratory Fourier jet as the R211 cap 2c46e522 and shoulder f0c62bd8. All higher terminal Fourier coefficients are exactly zero. The physical relative operator error is at most **7.448788968803358×10⁻¹²** with 44 radial spans, and at most **7.055103509544402×10⁻¹²** after bisecting the first 43 spans. The terminal span stays fixed so the same exact-shoulder Hermite correction applies. Both bounds cover all material angles and radii.

| Lab degrees in horizontal/vertical coordinates | Radial spans | Physical measurement |
|---|---:|---:|
| 175/176 | 44 | One point is at least 2.7596161152206455×10⁻¹¹ |
| 387/388 | 44 | Entire annulus at most 7.448788968803358×10⁻¹² |
| 387/388 | 87 | Entire annulus at most 7.055103509544402×10⁻¹² |

The narrow and wide fields come from the same spatial trajectory. The nonoverlapping first two bounds establish a strict decrease of the true uniform error after angular refinement. The refined radial grid also passes the same threshold. The two radial upper bounds alone do not order the two actual suprema. This construction covers width 0.0388665652756338. Its continuation into the complete fixed-cuff cap remains a separate question.

## Finite spatial construction

On the actual R211 finite outer curve C take the oriented orthonormal frame from the supplied material derivative V and the laboratory tangent. The source second jets give the scalar normal curvature data $n=\langle C_{\theta\theta},\nu\rangle/R$, $m=\langle V_\theta,\nu\rangle$. For $x=\log(r/R)$, $E=1+w^2$, $q=rw w_r/E$, write $f=\log(-n)$, $v=m/n$. In the **finite material angle** use the R208/R210 Gauss–Codazzi right sides

$$
f_x=vf_\theta+v_\theta+(v^2+q e^{-2f})/E,\qquad
v_x=vv_\theta-qe^{-2f}f_\theta+(q-1)v-v(v^2+qe^{-2f})/E.
$$

Using $L=(m^2+q)/(n\sqrt E)$, advance the spatial variables by $(e_1)_x=L\nu, (e_2)_x=m\nu, \nu_x=-Le_1-me_2, X_x=r\sqrt E e_1$. Generate the candidate words with 144 even Fourier harmonics, 896 physical angles and the original radial profile. Separate the ODE steps at the original window endpoints. At each radial node the generated transverse jets are $X_r=\sqrt E e_1$ and $X_{rr}=qX_r/r+(m^2+q)\nu/(rn)$. Project the Cartesian displacements in the fixed laboratory frame, then read them at the declared material nodes. At the outermost knot restore the original shared jet exactly from the terminal shoulder words and the signed chart derivative $r_s$. The actual representative is the finite Fourier function with quintic Hermite interpolation of those words, including the terminal lift. No estimate on the error of the ODE solver is required for its metric certificate. This numerical initial-value problem uses the R211 finite curve and its truncated transverse fields. The exact arclength-normalized analytic curve in R208/R210/R215 has a different definition.

## Physical verification

For every radial span and original metric atom form the complete signed Laurent polynomials for $X_r\cdot X_r-E$, $X_r\cdot X_\theta$ and $X_\theta\cdot X_\theta-r^2$. Bound their radial Bernstein controls and signed angular sums on 512 boxes per quadrant. Enclose both eigenvalues after division by the actual physical $E,r\sqrt E,r^2$. The 44-span field uses 46 complete metric atoms and the 87-span field uses 89. The physical terminal correction inherited from the actual finite common rim is checked using equality of all its lower-frequency words, zero padding, the chart factor and the final unchanged span width. At the material point $r=0.28208333333333324$ interpreted as the exact decimal rational, $\theta=27123\pi/13600$, independent rational Hermite evaluation and interval trigonometry bound the predecessor by $[2.7596161152206455,2.7596161152206460]\times10^{-11}$.

Run `scripts/resume_980f70e5/replay_spatial_gauss_annulus.py` with the R211 finite `--arc`, `--shoulder`, `--proof`, and the same original keep `--field` and `--geometry`. The generated trajectory hash is 384e8abd2a9ace8141d0fd54066ff3f89e84f368fd094ba34682ac28ef022026. The three finite annular arrays hash to 500a4778b3ceeb0c1ccea57da19e4673880d3aa875a87616037e80f42db2cd09, 9557a7700eccc9f2ac17f50ae17adab66c431e63cdcd5af0e9327a80d587cd8a and 397b6e777504b0355ba92d3c264f9830317893f97a6b83dfb0f7da48ba5b6924. All solver parameters are explicit in the replay source; there are no fitted parameters to copy from an intermediate state.

## Source and generated output identities

- [cauchy_band_spectrum.py](../scripts/resume_980f70e5/cauchy_band_spectrum.py): SHA256 `6c1fc216774a12b55386e7cd22b814d1a048889ecfbf81c4e043025f4efa5296`.
- [realize_gauss_annulus.py](../scripts/resume_980f70e5/realize_gauss_annulus.py): SHA256 `6ba4aae68a7e7fd5632390497871f16c5df13b41648f24893566c7e0186a48b9`.
- [replay_spatial_gauss_annulus.py](../scripts/resume_980f70e5/replay_spatial_gauss_annulus.py): SHA256 `70599469110077e0ef8938f8c0e7e90cea456ff2547a06c484b31b525d609943`.
- [wide_rim_cauchy.py](../scripts/resume_980f70e5/wide_rim_cauchy.py): SHA256 `2f10a78be30573d4dafa8bafac470560a2bec5607b7f82cd3e4952b0655d0d43`.

Generated verification outputs are regenerated by the replay source and kept outside the repository:

- `annular-44.json`: SHA256 `4df30c8edce6caa603a04b6496338bb7565f87706452c66de0cc6b6317b4b6d9`.
- `annular-87.json`: SHA256 `591a9892f194b0f729efcec4b9db00eb7d92c1dda4731416e8f7cceaf910bc3e`.
- `flow.json`: SHA256 `6da194cb5e93d50fa3095af2671babbffe95313cb5d59a037d3a3ca6e152f35e`.
- `narrow-point.json`: SHA256 `1c652ddf46f941d11bd0071340ded081511ab4bf7131246e74e4f975bacaf830`.
