# R2682. Positive common denominators on the two hard physical intervals

**Two changed time laws on the actual R2642 sphere.** Only the clock interpolation of the interior Cartesian controls changes. On independent probes of the complete physical metric the maxima in ppb are as follows, rounded up. The denominator is shared by every spatial point, Fourier coefficient and world component in an interval.

Interval|Polynomial|First fit|Second fit|Third fit|Maximum RMS, third fit
---:|---:|---:|---:|---:|---:
8|124.095495|1.520706|1.492215|1.169560|.196526
13|24.765492|3.442872|3.149430|3.101405|.523063

The third fit improves the peak but increases the worst RMS compared with the second fit on both intervals. These are shifted samples. In particular the peak reduction on interval 8 by a factor above 100 is measured on this common audit. This does not assert a comparable reduction in a continuous upper bound.

Take exactly the degree-sixteen pieces in R2642, R2654 and R2662. Write $P$ for the R2151 motion, $L$ for the secant of endpoint corrections and $C_j$ for the Cartesian corrections above this secant. In particular $C_0=C_h=0$, $h=16$. Let $\ell_j$ be the polynomial cardinal functions on $u_j=(1-\cos(j\pi/h))/2$. Put
$$
 D(u)=\sum_j w_j\ell_j(u),\qquad N(u)=\sum_j w_j\ell_j(u) C_j,\qquad
 Y(t)=P(t)+L(u)+N(u)/D(u),\quad u=(t-a)/(b-a).
$$
Take the third fitted weights and keep all other R2642 pieces. The following checks show $D>0$ on the entire closed interval. Thus every one of the seventeen old node positions is retained exactly. This gives an actual continuous path in spatial $C^2$ with the same B initial surface, seam conditions, pole equations and endpoint amplitudes. The reach along this path needs a separate estimate.

**Derivation of the weights.** At a fitting clock let $U=N_{\rm old}/D_{\rm old}$ and $r,J$ be the whitened three-component physical error and its linearization at $P+L+U$. For proposed weights $w$ the first variation including the old error is
$$
 \frac{\sum_j w_j\ell_j\,\{r+J(C_j-U)\}}{\sum_j w_j\ell_j}.
$$
Assemble the Gram matrices of the numerator columns. Use $2h$ shifted cosine rows at half indices and sample every third row and angle of the three-probe spatial rule. Fit by SLSQP with mean weight one and lower constraint .002 at $32h+1$ cosine nodes, starting at all ones. Minimize the means of powers $1,2,5$ of the normalized squared residuals over time, raised to reciprocal powers, with $10^{-13}|w|^2$ added. Update the linearization between the three fits. In the last step multiply the spatial columns also by $(1+\min(1000,|r|^2/(\operatorname{mean}|r|^2+10^{-30})))^{.55}$. For the audit recompute the nonlinear Gram of the positions with seven probes and shift .321, at all interpolation clocks and $(i+.551)/36$, $0\le i<36$. The final maxima occur near $.37859028$ and $.63012809$.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/98082f486843bea55f2673fa60cf77439eaa9848/.github/workflows/larger-6b811939-physical-rational-correction-at-fixed-time-controls.yml) · [Public run 48965206020](https://github.com/Rogerhu12/math-research-public/actions/runs/48965206020) parts 0 and 1. Each row gives part, SHA-256 of coupled-state.npz containing the weights and actual fields, artifact ID, zip SHA-256.

```
0 58def9fda819eb4b014a0c478c83968b1d1b964acb4878874d6cfcbc0e444933 16612748267 3c705fe7e91f0a3ae3874df3017add3cb53cf5c6948f2d241092769889d20d75
1 4e894ba0c85af822038c4549e6898817aa7ffca7681305f7205f8ebc3aca1140 16612818171 a3a4862f34e4c60a344c63bd5ff7cb4aa40688b10c296d0fdebc4c42eb7b2a46
```

**Strict positivity.** Evaluate the exact binary64 weights with a 320-bit ball cosine transform, now on the ideal nodes of the formula for $D$. Bound the resulting polynomial on $256h+1$ cosine nodes by $l,r$, checking the rounded endpoints by balls. Apply the constant-denominator R2558 inequality to $D-(r+l)/2$. Its absolute value on the entire interval is at most $(r-l)/(2\cos(\pi/512))$. For all three fits on each interval the common bounds are $.00196<D<4.21$. The last fit on interval 8 is the tightest lower check there, above $.00196039$. No quality of the fitted roots or optimizer is used for this claim.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/808e38215f4d0da6777d7f7a4e24b18fd297afc5/.github/workflows/larger-6b811939-verified-positive-rational-position-grids-on-both-high-intervals.yml) · [Public run 48966373874](https://github.com/Rogerhu12/math-research-public/actions/runs/48966373874) parts 0 and 1. Rows give interval, SHA-256 of coupled-report.json containing all six phase data sets for that interval, artifact ID, zip SHA-256.

```
8 3c762fee7364df76f56c7b961da435b78a20509a14a1c6dff4115310fed8933a 16613393495 af7850327ed5a7f905c0d6bcd5aef1876b0370cc324743440766f4383982d129
13 f5d1d9978272c1e96af97527055dca2a4879e784fc1a9f3178f753144730e743 16613995229 33812ef2583ab92bc52305ca08e66de9667ee60b013b26694bbadc1ac1a48f00
```
