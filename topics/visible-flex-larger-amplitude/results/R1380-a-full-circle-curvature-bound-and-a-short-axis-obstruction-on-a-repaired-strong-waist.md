# R1380. A full-circle curvature bound and a short-axis obstruction on a repaired strong waist

Status: proved for the stated regular Gauss–Codazzi continuation.

Give the second strictly convex planar curve of [R1304](R1304-two-closed-material-equators-with-twenty-percent-chord-reserve.md) the actual perimeter $2\pi r_0$, where $r_0=R_*(0)$ comes from the signed R1330 material packet. In its arclength angle $q$ its curvature is
$$
 n_0(q)=\frac{1/2+(32768/12870)\cos^{16}q}{r_0}.
$$
Prescribe it as a planar geodesic waist. Keep the packet meridian speed $A(v)$. With $t=v-.005$, $w=.004$, define $P(t)=0$ for $t\le0$, $P=t^3/(3w)$ on $[0,w]$, and $P=(t-w/2)^2+w^2/12$ for $t\ge w$. Set $T=r_0+2.55P+v^4$. Let $H=10x^3-15x^4+6x^5$, where $x$ is $(v-.039)/.036$ clipped to $[0,1]$. The prescribed radius is $r=(1-H)T+HR_*$; from $v=.075$ it equals the original true R1324 reference, including that reference's polar replacement. Our conclusions need the strip only through $v=.045$.

For every continuation satisfying the hypotheses below, the full circumference has $\|\mathrm{II}\|_{\rm op}<3.58$ through $v=.039$. If it extends to $v=.045$, its absolute meridian normal curvature at $q=\pi/2$ exceeds $7.72$. Its initial curve already forces any containing surface to have $D\ge2r_0>1.71$, by the convex perimeter formula. The prescribed waist and this short return therefore exclude a closed extension of this regularity with reach at least $D/10$. This test uses the characteristic domain of the actual low-curvature angular sector; [R1379](R1379-the-stored-radial-target-excludes-tenth-reach-at-a-convex-geodesic-waist.md) concerns a different test on the angular mean.

## Hypotheses at the parabolic waist

Write $ds=A\,dv$, $K=-k^2$, and take the normal making the initial angular second form $n=n_0>0$. We use a $C^2$ immersion with continuous second form, piecewise $C^1$ second form on the open strip of negative $K$ (including the one-sided limits needed at the finitely many metric breaks), and $m/k\to0$ uniformly as $s\downarrow0$, where $m$ is its mixed entry in the unit meridian and angular directions. These conditions hold if the second form is $C^1$ at the waist and piecewise regular on the strip. In fact, the planar geodesic with strictly positive curvature gives $m(0,q)=0$. Then $K(0)=0$ and $n_0>0$ give $\ell(0,q)=0$. The second Codazzi equation gives $m_s(0,q)=0$; the prescribed $r=r_0+v^4$ gives $k$ a strictly positive linear leading term in $s$. The hypotheses are conditional on continuation. None of the estimates asserts its existence up to the gate.

## Characteristic and curvature comparison

Take $n=\mathrm{II}_{qq}/r^2$, $m=\mathrm{II}_{sq}/r$ and $\ell=\mathrm{II}_{ss}$. On $s>0$ Gauss and Codazzi give
$$
 \ell n=m^2-k^2,\quad
 n_s=m_q/r+(r_s/r)(\ell-n),\quad m_s=\ell_q/r-2(r_s/r)m .
$$
Use $U=(1+m/k)/n$, $V=(1-m/k)/n$, both initially $1/n_0$. With $h=r_s/r$ their two transport equations are
$$
 U_s+\frac{kV}{r}U_q=\frac{k_s}{2k}(V-U)+hV(1+k^2U^2),\quad
 V_s-\frac{kU}{r}V_q=\frac{k_s}{2k}(U-V)+hU(1+k^2V^2).
$$
They follow by differentiating $(m\pm k)/n$ and using Gauss. [R794](R794-complete-weakly-hyperbolic-incoming-collars-and-restored-panels.md) previously used Riemann variables and characteristic travel on a different weakly hyperbolic roll. The present bounds use the prescribed full curvature function of R1304 and the specific radial input above.

Let $B=\sup k^2$ on the strip in use and $I=\int(-k_s/(2k))_+ds$. The verifier checks $h\ge0$. Until $U,V$ leave the positive rectangle, their common maximum $M$ has upper growth bounded by $(h+(-k_s/(2k))_+)M(1+BM^2)$, and the lower growth of their minimum is bounded below by $-(-k_s/(2k))_+M$. This follows at angular extrema from the two equations, with the two one-sided Dini inequalities at a switch of the maximizing component. Begin at $s=\epsilon>0$ and pass to the continuous initial data at zero. The singular positive part of $k_s/k$ is dissipative for these comparisons. For $J=\int h\,ds+I$ and $M_0=2r_0$ the scalar separable upper bound, followed by $e^{2J}\le(1-2J)^{-1}$, gives
$$
 M^2\le \frac{M_0^2}{1-2J(1+BM_0^2)}.
$$
If the right side is less than $M_*^2$, the minimum stays above $d=d_0-M_* I$, with $d_0=r_0/(1/2+32768/12870)$. Both denominators and $d$ are strictly positive in the verification. Continuity thus closes the comparison for as long as the prescribed regular continuation exists: $n=2/(U+V)$ cannot reach zero while this rectangle holds.

The trace of the shape operator is $2(1-k^2UV)/(U+V)$ and decreases in both positive variables. Its determinant is $-k^2$. Consequently $d\le U,V\le M_*$ implies $\|\mathrm{II}\|_{\rm op}\le\max\{1/d,k^2M_*\}$ (the two endpoint traces give eigenvalues $1/d,-k^2d$ and $1/M_*,-k^2M_*$).

## Two real radial endpoints

The [cold rational verifier](../computations/r1330_waist_characteristics.py) authenticates the 03eed material packet through the R1379 reader. On its local polynomials use $N=r_{vv}A-r_vA_v$ and $k^2=N/(rA^3)$. It bounds the adverse integral by quadrature of interval suprema
$$
 I=\frac14\int\left(\frac{r_v}{r}+3\frac{A_v}{A}-\frac{r_{vvv}A-r_v A_{vv}}{N}\right)_+dv.
$$
At zero it factors $N=4v^2(3A-vA_v)$ and checks $k^2$ increases, avoiding division by zero. It also uses $\int h\,ds=\log(r/r_0)\le r/r_0-1$. The gate uses its true first three piecewise polynomial derivatives.

Through $.039$, 640 boxes give $B<1.84308$, $I<.001451$ and $\int h\,ds<.003047$. They give $M^2<3.134$, $d>.27939$ using $M_*=1.8$, and the whole-circle upper bound $3.58$. Through $.045$, 1152 boxes give $B<4.527$, $I<.001451$, $\int h\,ds<.004345$ and $M^2<3.542$. Use $M_*=2.15$, $k<2.2$. Both characteristics have speed in the $v$ coordinate bounded by $A k M_*/r_0$. Thus all backward dependence at $(.045,\pi/2)$ lies in an initial interval of halfwidth $\theta<.446$. Within this domain the lower comparison for the two variables still holds, since its two boundary speeds dominate the two characteristic speeds. Its initial lower bound is
$$
 \frac{r_0}{1/2+(32768/12870)\theta^{16}},
$$
because $|\cos q|\le\theta$ in that interval. After subtracting $M_*I$, both terminal variables exceed $1.7148$. At the actual endpoint $k^2>4.5056$. Since $|\ell|=2k^2UV/(U+V)$, the verifier obtains $|\ell|>7.72$. All comparisons use rational intervals; the printed decimals display conservative short versions. The argument provides a full-circle curvature bound on the core and excludes this explicit rapid return on a regular branch. It does not give a quantitative lower bound on the first-form error of an approximate movie.

## Actual native evaluation

The complete Python Fraction kernel ran successfully on the authenticated 03eed packet on 2026-12-07. Its 640-box core output gives curvature upper bound 3.5791517291147574. The 1152-box continuation gives characteristic halfwidth 0.4453358409278534, terminal $-K>4.505685393873656$, both cone variables greater than 1.7148861141466656, and $|\ell|>7.726737316667382$. The complete stdout SHA-256 is f5e66ef240c665379662b5fc5f3f6947770157c9e7d045a626c2da50cc229b24. The source SHA-256 is 467224a2b986a1881db0bf8d6c0be220480d27b6c791d06be1c47e450b87f476. The raw packet and its public restoration are the R1379/R1377 authenticated input; run python r1330_waist_characteristics.py material.packet. An earlier output-copy attempt met a full workspace volume; the complete computation was then run to a runtime directory with exit code zero, and its complete log was read. No unfinished public replay is recorded as complete.

## Completed public replay

The complete public run [47774036825](https://github.com/Rogerhu12/math-research-public/actions/runs/47774036825), job 146476924686, finished successfully on 2026-12-07 at 07:43:44 UTC. Its actual pull read 2053e197796f13cb5bbc1bcc86ffe5efb0244c4f; all three README differences were empty. Python 3.12.16 restored the authenticated complete 03eed input from the R1377 artifact and ran this entire kernel, followed by the R1381 kernel. The core, cone and terminal bounds agree with the native values above.

The resulting artifact is 16038963885, 1723900 bytes, ZIP SHA-256 76c6bf90521de619aa1f20ac1dde5eca779ba4796f533e33df8af2b56d483296. The complete scientific log and upload receipt were read. A separate native download later verified that archive hash and extracted its contents; generated packet/mesh data are kept outside Git. This completes the independent replay of this input exclusion, not a closed-surface construction.

