# R2918. A forced change at the finest terminal midpoint and seven whole-surface lower witnesses

**Actual terminal interval.** Fix the R2698 initial surface, its induced metric $g'$ and $I=[.972,1]$. Keep $P(t)$ from R2151 and add the secant of the two endpoint displacements, then the interior fields in the table's degree $h$ using the cosine cardinal functions of R2694. On meshes 0 and 1 take the two FixedLate arrays with angular counts 62 and 69 respectively. Subsample their arrays at stride $4/h$ and $8/h$. Each endpoint displacement includes the three B layers and its fitted increment. Row F instead uses the actual R2754 and R2786 endpoints and the CommonInner part 0 midpoint field with $(1229,768,92)$ on top of $(434,284,83)$. These are all **strict lower bounds** in ppb on the true maxima, obtained on the shoulder. All coordinate literals denote binary64 numbers.

Mesh|$h$|Time|Radius|Angle|Lower bound
---|---:|---:|---:|---:|---:
0|1|.986|$2^{-40}$|1.3254770576565045|2507.18744
0|2|.9940647777777778|$2^{-40}$|1.3621493454415994|259.60763
0|4|.9808425555555556|.0006209969752375179|1.3621493454415994|3.471223
1|1|.986|$2^{-40}$|1.3245230205837515|2504.96439
1|2|.9940647777777778|$2^{-40}$|1.3606017320055037|264.18729
1|4|.9909536666666667|$2^{-40}$|1.3355461527016104|3.495967
1|8|.9886203333333333|.002779735008822766|1.162185353884043|.55384724
F|2|.986|1.4698468338967117|1.5471177179748028|.03605297

**Proof.** Use the radial quintics and exact R2151 repairs as in R2726. At the indicated interior point evaluate the two tangent columns in 640-bit ball arithmetic, including the physical radial scaling. Write the three independent entries of $g'$ as $a,b,c$ and of the Gram difference as $e,f,k$. Put $p=ac-b^2,\ m=ec-2fb+ka$. The absolute larger-in-modulus root of the generalized eigenvalue equation is
$$
 (|m|+\sqrt{m^2-4p(ek-f^2)})/(2p).
$$
The directed enclosures in ppb differ by less than $10^{-10}$ from the program's printed values, all strictly above the last column.

In particular no change of reference tensor alone repairs row F. On its extremal line let $s$ be the signed relative change. Comparing the two squared lengths as in R2633 requires at least $|s|/(2+s)>.01802648$ ppb even against an arbitrary common metric. With $g'$ fixed the moving tangent on that $g'$-unit line must change by more than $1.3026\cdot10^{-11}$ in norm of the vector difference, by the reverse triangle inequality and the length range $\sqrt{1\pm10^{-11}}$. This obstruction applies only to the listed positions. Lower bounds at successive degrees do not by themselves prove a decreasing maximum.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/a71ac220fc88e7e0bce57d7437ba666e7a280a99/.github/workflows/larger-6b811939-true-prices-for-the-changed-interior-arc-and-midpoint.yml) · [Public run 48994538077](https://github.com/Rogerhu12/math-research-public/actions/runs/48994538077) pins the inputs from [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/7ac5903a342c514d1a695d545c57dceb0fd961b0/.github/workflows/larger-6b811939-fourth-eighth-and-sixteenth-degree-physical-refinements-of-the-terminal-common-initial-slab.yml) · [Public run 48986320968](https://github.com/Rogerhu12/math-research-public/actions/runs/48986320968) and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/c35503a348e99ba80238a0eeebbee30eb557546b/.github/workflows/larger-6b811939-full-common-metric-inside-the-final-arc-of-the-two-certified-physical-spheres.yml) · [Public run 48986485516](https://github.com/Rogerhu12/math-research-public/actions/runs/48986485516). Use the shoulder records of VERIFIED_HIT and the first NEW_MIDPOINT. Output SHA-256 `e48f32c1d1c16d872430da1f86d8d5d25413b8c311cc5cefb888963b7e575e8e`.
