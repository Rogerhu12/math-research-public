# R3368. Pricing the wider Cartesian band over all 393 knots

The new **whole-motion price is below $T=1.199955137$ ppb** in the fixed initial metric. Keep $P$ and add the affine band $V$ of R3352 on intervals 9–31. Keep the length multiplier equal to one throughout this band. Outside, use R3328 separately with zero squared-scale increments at knots 0, 9, 32 and 392. Thus the two prices can be combined by a maximum. Both endpoint witnesses persist. The reach bound $>.330655>D_0/10$ survives scaling by R3320.

## Reusing the unchanged comparisons

For the 369 exterior intervals start with R3344. Each incident cell gives an interval of provisional scale increments at a knot for the target comparison. Require every disk estimate to pass and maximize overlap among the shoulder intervals. Increase the target until at most 620 combinations of shoulder strip and time interval fail. At target $1.19999$ this leaves 550 combinations. Apply R3184 on these pairs with sign-specific stopping comparisons. The [exterior verification](https://github.com/Rogerhu12/math-research-public/actions/runs/49139314805) takes the better bound for each sign before computing final dyadic scales by exact arithmetic. No conclusion depends on the quality of the provisional scales.

For the remaining 23 intervals verify R3352 with both charts of R3236. Reuse original bounds only on intervals 13–25, where both incident fields agree exactly. [Run 49139314878](https://github.com/Rogerhu12/math-research-public/actions/runs/49139314878) covers 13 shoulder and 5 disk strips. [Run 49140068018](https://github.com/Rogerhu12/math-research-public/actions/runs/49140068018) checks those file digests and fills the rest of the 800 and 497 strips, each with 72 sectors.

## A shorter time expansion

At spatial interpolation nodes write the coframe in $T_i(1-2u)$ for $0\le i\le6$ on each interval. Let $h_i$ bound the absolute value of each entry of coefficient $i$ by the Fourier row sum plus its arithmetic allowance. Compute the time transform of the 7 native weight vectors with Arb. At $i=1$ add half the difference of the left and right corrections, counting both the Fourier and Cartesian terms. Higher modes receive no correction.

Use 8 time Lobatto nodes, reproducing degree 6 and dropping mode 7. For $8\le j\le12$, $T_j$ aliases to $T_{14-j}$. Only the sum frequencies in $T_iT_j$ can contribute to the omitted part of the Gram. Each ordered pair contributes to its sum frequency at most $3h_i h_j$ in operator norm before whitening, from half the product of two Frobenius norms. Thus an error allowance at spatial nodes in ppb is
$$
 6.00001\cdot10^9\|W\|_{\rm op}^2
 \sum_{1\le i,j\le6,\ i+j>6} h_i h_j .
$$
Spatial projection commutes with time projection. Apply the full product norm to this allowance and retain R3196 for the spatial error uniformly in time. For the angular interpolation defect extend the truncated coframe Fourier mass before forming products. The degree-six time secant and the radial degree-$d$ secant cost at most
$$
 [\sec(3\pi/7)\sec(24\pi/104)]^2<40
$$
after squaring, since $d\le24$ and the radial order is $2d+4$. This fits the R3148 allowance.

For each length-129 harmonic dot product use $1.6\cdot10^{-14}$ times the coefficient mass. Apply R3348 to the tensor and the operator norm of $W$. Compute the Gram difference by symmetrizing $(Y-X)^T(Y+X)$ for the computed moving and reference frames. Charge $2.5\cdot10^{-15}\|Y-X\|_F(\|Y\|_F+\|X\|_F)$ before congruence for the sums, dots and symmetrization. The fixed R3148 comparison is $1.17$ ppb. Retain actual upper estimates at every stop.

On the 23 intervals the upper bounds are $1.176453$ for the shoulder and $.952608$ for the disk. The former comes from strip 0 on interval 21. On the exterior the unscaled upper bound is $1.366424$. With the 54 nonzero numerators in the second exterior solution, all of absolute value at most $5997638$ over denominator $2^{55}$, this becomes $1.199955136072$. The squared-scale increments are affine between knots. The scale changes on the exterior suffice for the stated $T$.

## A further strict refinement

Write $A$ for balanced R3344 and $B$ for the new motion. Write each as $\sqrt{1+q_i}(P+U_i)$ and interpolate **both** $q_i$ and $U_i$ affinely with a common parameter $s$. The geometry proof applies at every $s$. Here $|q_i|<6\cdot10^{-9}$ and only the eight additional fields contribute to $d(U_B-U_A)$. For any initial unit direction and $0<s<1$ the remainder in interpolating signed Gram errors is at most
$$
 s(1-s)\{(1+6\cdot10^{-9})2942^2/10^9+12\cdot10^{-9}\cdot 16\}
 <.00866s(1-s).
$$
This is R3328, using the unscaled errors bounded by $8$ ppb from the scaled prices. Since $E(A)>1.36595682$ by the knot 27 witness of R3352 and $E(B)<T$, the actual price drops by more than $.15734s$ ppb for $0<s\le1$ and by more than $.166001$ ppb for the full step.

One can also retain the terminal choice of R3348. On the last interval interpolate the new scale increment and zero field toward the R3348 terminal scale increment and vector by $b=u^{2^{26}}$, with $u$ the affine interval coordinate and $d=1-u$. The corresponding interpolation allowance is at most $.002b(1-b)$ using $1017$ in place of $2942$, $6.001\cdot10^{-9}$ in place of $12\cdot10^{-9}$ and $150010$ for the unscaled difference by R3348. Thus for $T>1.16$ the whole price is below
$$
 T+\max_{0\le d\le1} e^{-2^{26}d}\max(0,150000d-.52)<T+10^{-20}.
$$
The terminal price remains below $.628306$ ppb with both displacement bounds of R3348. All upper bounds remain above the solver tolerance.

The SHA-256 digests for the two reductions are

* [Exterior](https://github.com/Rogerhu12/math-research-public/actions/runs/49139314805/artifacts/16687756392) `outside-393.json`, second solution `paths[1].qnum` — `7aa8f948ae38482cea826da590b146cfd58483449561281f47f20db9e649858d`.
* [Band](https://github.com/Rogerhu12/math-research-public/actions/runs/49140068018/artifacts/16686899416) `signed-band-393.json`, unscaled — `511d1bd9a85c61a582a344cc7be6f9105132be545da3397a2c5b91ff8f9e19de`.
