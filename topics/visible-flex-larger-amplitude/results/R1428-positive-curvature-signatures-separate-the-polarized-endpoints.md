# R1428. Positive-curvature signatures separate the R1425 endpoints

**Conclusion.** The two labelled closed embeddings $F_+,F_-$ of [R1425](R1425-a-thick-exact-isometric-polarized-endpoint-pair.md) cannot be joined by a path of immersions inducing their exact common metric and continuous in the strong spatial $C^2$ topology. This remains true after applying arbitrary Euclidean rigid motions to the endpoints. R1425's exact endpoint metric, diameter, reach and marked separation remain valid; that endpoint pair is excluded as an input for an exact isometric movie.

## 1. Two material points with incompatible signatures

In a meridian chart from south to north put $p=r_s,\ w=z_s,\ p_s=-w\kappa,\ w_s=p\kappa$. Use piece 4 (zero-based) of the six shoulder Taylor pieces in R1425, and its whole interval $70/140\leq v\leq71/140$ at material angle $q=0$. The unscaled transferred variables satisfy
$$
 B_s=wT,\qquad f_s=3pT,\qquad 3f=rT+8pB/w.
$$
The endpoint coefficient in this chart is $a=\pm b\mu$, with the exact R1425 value $b=.20299755139146575$. Reflecting this chart into the global frame changes both oriented mean curvatures by the same sign.

The actual cylindrical meridian and angle derivatives are
$$
 U=(p-3aB_s,0,w+af_s),\qquad V=(0,r,0).
$$
Write $U=(u,0,v_0)$, $E=u^2+v_0^2$, $G=r^2$, $N_0=(-v_0,0,u)$. The unit normal is $N_0/\sqrt E$; the mixed second-form entry vanishes by reflection. Its unnormalized diagonal entries are
$$
 L=N_0\cdot(-w\kappa-3aB_{ss},0,p\kappa+af_{ss}),\qquad
 J=N_0\cdot(-r+24aB,0,-9af).
$$
Here the derivatives used by the kernel follow directly from the same Jacobi equations:
$$
 B_{ss}={8\kappa wB-9pB_s+3\kappa pf+3wf_s\over r},
 \qquad f_{ss}={3pB_{ss}\over w}-{3\kappa B_s\over w^2}.
$$
Consequently
$$
 K={LJ\over E^2G},\qquad H={GL+EJ\over2EG\sqrt E}.
$$

The exact integer interval kernel uses 112-bit directed arithmetic, the degree-six shooting enclosure, all 140 subdivisions of **each** of the six pieces, the original six decimal parameters, and the whole root brackets
$$
 [1.34903842,1.34903858],\qquad[3.10438,3.10440].
$$
It captures the specified cell without terminating the remainder of the shooting budget. It proves the following outward enclosures throughout that cell.

| Endpoint coefficient | Gaussian curvature $K$ | Oriented mean curvature $H$ |
| --- | --- | --- |
| $+b\mu$ | $[2.2651,2.5340]$ | $[-1.6971,-1.5632]$ |
| $-b\mu$ | $[2.2221,2.5803]$ | $[1.6568,1.8061]$ |

The intervals for the same intrinsic $K$ need not coincide: they are independently propagated enclosing intervals for two algebraically isometric immersions. Both strict signs are certified with integer endpoints.

At the labelled northern pole, the rational regular-coordinate formula in R1425 shows that the perturbation begins in horizontal degree four and vertical degree three. Thus the two endpoints have the **same full two-jet** at the pole, with $K=1$ and the same nonzero oriented mean curvature.

## 2. Obstruction for any endpoint rigid motions

Fix an orientation of the material sphere. At a material point with fixed $K>0$, the second fundamental form along an exact isometric immersion path is definite, and its sign cannot change continuously. Equivalently, $H$ is continuous and $H^2\geq K>0$. Gauss' equation determines the same $K$ from the common metric. For $C^2$ immersions this can also be read in its weak intrinsic form: smooth local approximations give the curvature distribution from $g$ and its first derivatives, while the continuous extrinsic determinant supplies its continuous representative.

Under an ambient orthogonal map $Q$, the shape form measured using this fixed material orientation is multiplied by $\det Q$; a translation does not change it. Therefore a proper relative rigid motion leaves the opposite shoulder signs incompatible. An improper relative rigid motion repairs that shoulder comparison but reverses the already equal, definite pole signs. No single relative rigid motion can satisfy both requirements. This proves the conclusion.

The statement only concerns the **exact fixed metric** and its strong-$C^2$ immersion space. A mere $C^0$ bound on metric coefficients, including a 1ppm bound without additional convergence control, does not itself control Gaussian curvature at the chosen point. No such approximate impossibility is asserted here. A verified strong-$C^2$ convergent sequence to an exact joining path would contradict the conclusion.

## 3. Reproduction and independent completion

Use [the sign kernel](../computations/reverse_6b811939/c3_polarized_sign_certificate.js) with the unchanged R1425 files `c3_polarized_transfer_certificate.js` and `threefold_interval_v2.js` in the same directory:

```sh
node c3_polarized_sign_certificate.js
```

The root independently executed the entire original six-piece, 140-steps-per-piece, 112-bit budget. It returned
$K_+=[2.26517132496635,2.533898378988743]$,
$H_+=[-1.6970623769653026,-1.5632481146427983]$,
$K_-=[2.222123479551364,2.580206636547428]$, and
$H_-=[1.6568840206871849,1.8060640814240279]$.
The compact 286-byte JSON before the newline has SHA256
`1d5f2619bab00e261644bb6e3b6c8539ba178721ffb45be58a058523a5b70a78`.
The decimal displays are a receipt; the exact interval comparisons are in the source. No numerical output is a reproduction input.

All completed R1425 search and movie failures keep their original budgets and source responsibilities. Further work uses different complete mother surfaces whose positive-curvature signatures first pass this necessary test; this result neither excludes those other inputs nor supplies their joining path.

## 4. General signature test for a polarized pair

Let S be an oriented C² immersion and A a C² infinitesimal bending, so in each material chart dA=Ω×dS. Here Ω is C¹. For a fixed real b put F±=S±bA, and orient both endpoints by the same material chart. Their exact common metric is I(S)+b²I(A). The matrices I±b[Ω]× are invertible, hence both endpoints are immersions.

Put n=N_S, w=Ω·n and
$$
J=\sqrt{(1+b^2|\Omega|^2)(1+b^2w^2)},\qquad
\lambda=\sqrt{\frac{1+b^2|\Omega|^2}{1+b^2w^2}}>0.
$$
The oriented normals are
$$
N_\pm=\frac{n\pm b\,\Omega\times n+b^2w\Omega}{J}.
$$
Equality of the mixed derivatives of A gives Ω_i×S_j=Ω_j×S_i. Taking an orthonormal tangent frame at a point shows that each Ω_i is tangent: its normal component must vanish. Consequently L_ij=n·(Ω_i×S_j) is symmetric and Ω_i×S_j=L_ij n.

Use the convention II=-N·d²F, consistent across all three surfaces. The cofactor identity
$$
\operatorname{cof}(I\pm b[\Omega]_\times)
 =I\pm b[\Omega]_\times+b^2\Omega\Omega^T
$$
and det(I±b[Ω]×)=1+b²|Ω|² give, by direct differentiation,
$$
II_\pm=\lambda II_S\mp b\lambda^{-1}L,\qquad
\frac{II_++II_-}{2}=\lambda II_S.
$$
These are identities of bilinear forms on the same material tangent space, not averaged principal curvatures in different metrics.

At any material point where the common endpoint Gaussian curvature is positive, II+ and II− are definite and have equal positive determinants in a common material basis. Their definite signs agree if and only if K_S>0. To prove the nontrivial direction, suppose their signs are opposite and write II+=P, II−=-Q after a common sign reversal, where P,Q are positive definite and detP=detQ. Whiten P. The positive eigenvalues of P^(-1/2)QP^(-1/2) are r and 1/r, so
$$
\det(P-Q)=\det P\,(1-r)(1-1/r)\le0.
$$
The mean-form identity therefore gives detII_S≤0. Conversely equal definite signs make their average definite, forcing K_S>0. This proves the equivalence.

Thus every region of a mother surface with K_S≤0 that becomes positive-K in both polarized endpoints has the opposite-sign obstruction. If a second endpoint-positive point has K_S>0, the two tests together exclude every exact common-metric strong-C² joining path even after arbitrary relative endpoint Euclidean motions. In particular changing the frequency, profile or amplitude is not enough to evade this gate unless the resulting actual positive-K signatures change accordingly. Passing the gate supplies only a necessary condition; it does not supply a flexible movie.

This deduction is algebraic and uses the already established signature-continuity argument. It requires no replacement or reduction of the original R1428 integer budget. The particular R1425 word remains excluded by its independently completed strict cell certificate.
