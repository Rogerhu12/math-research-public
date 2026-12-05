# A periodized control reduction with one strictly slower branch

**Proved abstract operator statement; the geometric reduction is still open.** This note supplies the functional-analytic part of the early-window proposal following [R402](../results/R402-genuine-symmetric-three-cycle-on-the-guarded-negative-family.md) and [R404](../results/R404-three-fractional-fronts-on-their-own-genuine-orbit.md). It does not identify the complete linearized cap/waist matching operator with this model.

## Statement and exact normalization

Let $I$ be a bounded interval, let $\tau_j:I\to\mathbb R$, $0\le j\le J$, be smooth strictly monotone maps, and let $A_j(s)$ be smooth real $d\times d$ matrices. Only a fixed compact subinterval of $I$ will be used. Assume that $A_0$ is invertible there, that the image of that subinterval under $\tau_0$ contains an interval of length greater than one, and that
$$
 0<\left|\frac{\tau_0'(s)}{\tau_j'(s)}\right|\le r<1,\qquad j\ge1
$$
on the support of the control. All bounds below are on that compact support. Define the periodized pushforward
$$
 (\mathcal P_jq)(t)=\sum_{\tau_j(s)=t+n,\ n\in\mathbb Z}
             \frac{A_j(s)q(s)}{|\tau_j'(s)|},\qquad t\in\mathbb R/\mathbb Z.
$$
There are only finitely many contributing inverse branches on a period.

Choose $\eta\in C_c^\infty(\tau_0(I))$, nonnegative, for which $p(t)=\sum_n\eta(t+n)>0$ on the circle, and put
$$
 \chi(s)=\frac{\eta(\tau_0(s))}{p(\tau_0(s))},\qquad
 (Eg)(s)=\chi(s)|\tau_0'(s)|A_0(s)^{-1}g(\tau_0(s)).
$$
Then $\mathcal P_0E=I$ exactly. For the other branches write $T_j=\mathcal P_jE$ and $T=\sum_{j\ge1}T_j$. Each inverse branch has the form
$$
 w_{jn}(t)\,g(\sigma_{jn}(t)),\qquad
 \sigma_{jn}(t)=\tau_0(\tau_j^{-1}(t+n)),\qquad
 |\sigma_{jn}'|\le r .
$$
The weight is
$$
 w_{jn}(t)=
 \left.\chi\,\frac{|\tau_0'|}{|\tau_j'|}\,A_jA_0^{-1}\right|_{s=\tau_j^{-1}(t+n)}.
$$
At the ends of a branch's contributing interval the weight is flat. Relabeling $n$ at the period boundary gives a smooth periodic output.

For every sufficiently large integer $s$, $I+T:H^s(\mathbb S^1;\mathbb R^d)\to H^s(\mathbb S^1;\mathbb R^d)$ is Fredholm of index zero. This remains true after adding an operator $K$ compact on that space. Fixed order-zero Fourier multipliers with norm at most one, in particular either sign projection or the mean-zero Hilbert transform, can be placed before and/or after each $T_j$ without changing the conclusion. Constant real-linear conjugations and reflections also have norm one. The normalization and these placements have to be supplied by the actual geometric operator; their existence is not a consequence of the statement.

## Estimate and a finite Schur proof

There is a constant $C$ independent of $s$, and constants $C_s$, such that
$$
 \|Tg\|_{H^s}\le C r^{s-1/2}\|g\|_{H^s}+C_s\|g\|_{H^{s-1}}.                 \tag{1}
$$
Use the standard Fourier norm with weight $(1+4\pi^2n^2)^s$. Its top-derivative term has coefficient one; all remaining derivatives, with their grade-dependent constants, are absorbed into the second term. In the top derivative of a branch, the only term containing $g^{(s)}$ is $w(\sigma')^s(g^{(s)}\circ\sigma)$. Changing variables on that branch gives
$$
 \int |w|^2|\sigma'|^{2s}|g^{(s)}(\sigma(t))|^2dt
 \le \|w\|_\infty^2r^{2s-1}\|g^{(s)}\|_2^2.
$$
Its image is an interval of length less than one after cutting the target into unit periods, so the last integral is bounded by a single full-period norm. There are finitely many such branches; summing their $L^2$ bounds gives the first constant in (1). Every other term differentiates the weight or a lower derivative of $\sigma$, and contains at most $s-1$ derivatives of $g$. Smoothness on the compact branch and the positive lower bound of $|\sigma'|$ bound it by $C_s\|g\|_{H^{s-1}}$. The lower-order part of the $H^s$ norm has the same bound. Fixed multipliers of norm one preserve (1).

Choose $s_0$ so that $\theta=C r^{s_0-1/2}<1$. Let $P_N$ be projection onto frequencies $|n|\le N$, and let $Q_N=I-P_N$. For $s\ge s_0$,
$$
 \|Q_NTQ_N\|_{H^s\to H^s}\le C r^{s-1/2}
                 +\frac{C_s}{\sqrt{1+(2\pi N)^2}} .
$$
Also $\|Q_NKQ_N\|\to0$ for compact $K$: approximate the compact image of the unit ball by a finite net and use strong convergence $Q_N\to0$ on its span. Therefore $N$ can be chosen so that the high block
$$
 I+Q_N(T+K)Q_N
$$
has norm-convergent Neumann inverse. Eliminate this block in the equation $(I+T+K)g=f$. The only remaining block is a square linear map on the finite-dimensional space $P_NH^s$. A square finite matrix has equal kernel and cokernel dimensions. The invertible high block then proves closed range, finite kernel/cokernel and index zero of the complete operator. No invertibility of this finite Schur matrix has been assumed.

If all coefficients are smooth and $K$ has a fixed positive Sobolev gain at every grade, the same argument at every higher integer grade shows regularity of any solution obtained at $s_0$: choose the larger high-frequency cutoff at that grade, solve its high equation there, and identify this solution with the original one by uniqueness of the high inverse at the lower grade. The finitely many low Fourier components are already smooth. Smooth right sides therefore give smooth solutions. This is a fixed-operator regularity assertion, not a nonlinear inverse theorem.

## Parameters, symmetry and the actual outstanding hypotheses

On a parameter neighborhood with the same compact windows, the same finite number of branch pieces, a common $r<1$, and bounded required coefficient norms, the high inverse at a fixed baseline can be chosen uniformly. Any added compact remainder is assumed norm-continuous at that baseline, with the analogous continuity on the finitely many smooth columns and adjoint columns used below. The pullback part need only vary strongly on the baseline Sobolev space; translations are not being claimed norm-continuous there. Smooth dependence on a fixed finite Fourier input gives norm continuity of the high-to-finite and finite-to-high blocks, using the smooth adjoint of each localized branch for the former. The uniformly convergent high-block Neumann series then gives continuity of the finite Schur matrix. Consequently an already invertible finite bordering remains invertible on such a neighborhood. This observation does not select that bordering or bound the nonlinear image radius.

A reflection constraint may reduce the two formal wing equations to one independent real equation. Applying this note on that real subspace requires proving that the actual normalized operator preserves its real structure. For a normalized constraint such as $g(t)=\pm\overline{g(-t)}$, Fourier projections commute with it, so the same proof restricts to that subspace. One cannot discard a second equation before proving its exact reflection identity, including transport weights and phases.

For the intended application one still needs, on one actual R404-type member:

* the asserted single-sign parabolic return on the relevant open interval, a suitable Abel coordinate and the correct hard-arc constraints;
* the true conversion canonical relations and a nonzero central principal coefficient after both degenerate ends and the actual positive-cap projection;
* a strict slower-branch bound on a real common window, and a remainder compact in the same normalized physical spaces;
* the whole finite Schur/border equations, both scalar period rows, and a nonlinear neighborhood that actually reaches zero while retaining the geometric bounds.

A finite-list surjectivity assertion by itself does not kill the remaining cokernel. For example, let $h$ be smooth with nonzero coefficient at every Fourier mode, and let $X=\{f:\langle f,h\rangle=0\}$. Every finite Fourier projection of $X$ is onto: correct the scalar inner product using one mode outside that projection. Nevertheless $X$ is a proper closed subspace of codimension one. Thus the use of R397 at this stage must establish the needed assertion for the complete adjoint, not merely for finitely supported target vectors.

The estimate proved here makes the periodized functional obstruction finite-dimensional **under its full hypotheses**. It supplies neither those geometric hypotheses nor a zero of the original complete matching problem.
