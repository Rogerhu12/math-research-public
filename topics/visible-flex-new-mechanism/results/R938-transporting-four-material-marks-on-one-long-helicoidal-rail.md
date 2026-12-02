# Transporting a local mark along a straight rail of a constant-torsion ribbon

This is a conditional construction for the visible-flex problem. A sufficiently long straight rail in a smooth, closed, intrinsically circle-symmetric carrier converts a material rotation into a genuine change of the unmarked image. The construction preserves a single material metric after marking and accommodates reflections in the congruence test. The existence of a closed carrier with the stated quantitative margins is a separate requirement.

## Hypotheses

Let $M$ be a connected compact surface without boundary, $G:M\to\mathbb R^3$ a smooth embedding, $S=G(M)$, and $g=G^*e$. Let $\rho_t$ be a smooth circle action by isometries of $g$, parameterized with period $L$. Set $D_0=\operatorname{diam}S$. Suppose the following conditions hold.

1. The carrier has $\operatorname{reach}(S)>0.1D_0$.
2. For some $0<H<L$ there is a strict material margin $\delta_{\mathrm{mat}}(G,G\circ\rho_H)>0.3D_0$, with material displacement minimized over all Euclidean isometries. A sufficient condition is a pair of labeled chords whose length difference after shift $H$ is greater than $0.6D_0$.
3. A material orbit strip has coordinates $(s,u)\in(\mathbb R/L\mathbb Z)\times(-h,h)$ in which $\rho_t(s,u)=(s+t,u)$ and $G(s,u)=\gamma(s)+uB(s)$. Here $\gamma$ is unit speed with a positively oriented smooth periodic frame $(T,N,B)$ satisfying
   $
   T'=\kappa N,\qquad N'=-\kappa T+\tau B,\qquad B'=-\tau N ,
   $
   for a constant $\tau\ne0$. There is a single interval $I$ in the lifted $s$ coordinate of length greater than $H$ on which $\kappa=0$.

Then there exist a $C^2$ metric-inducing embedding $F_0$, the one fixed metric $g'=F_0^*e$, and a family $F_t$ continuous in $C^2$ for $0\le t\le H$. Each $F_t$ is an embedding of $g'$, the strict reach and endpoint material margins persist with respect to $D_*=\max_t\operatorname{diam}F_t(M)$, and the two endpoint images have positive Euclidean Hausdorff distance after optimal alignment. Linear rescaling of time gives the interval $[0,1]$.

## The moving patch stays on one actual screw surface

Fix $s_0\in I$. On $I$, the tangent is constant $T_0$, $\gamma(s)=\gamma(s_0)+(s-s_0)T_0$, and $B'=\tau T_0\times B$. Let $A_t$ be rotation through $\tau t$ about the line $\gamma(s_0)+\mathbb R T_0$, followed by translation by $tT_0$. Whenever the entire interval $[s,s+t]$ is in $I$,
$
G(s+t,u)=A_tG(s,u).
$
Write $I=(a,b)$ after shrinking slightly while retaining $b-a>H$. Take a small material disk $U$ with $\overline U\subset (a,b-H)\times(-h,h)$. For every $t\in[0,H]$, the whole closure $\rho_t(\overline U)$ stays in the same rail strip, including a neighborhood of its boundary. If a finite set of labels supplies the chord certificate, $U$ can be chosen disjoint from those labels.

## Four Euclidean-recognizable marked points

The rail strip is locally a helicoid, with Gaussian curvature $-\tau^2/(1+\tau^2u^2)^2<0$. Therefore $G(U)$ does not lie in an affine plane and contains four affinely independent points $G(p_1),\dots,G(p_4)$. Choose pairwise disjoint smaller neighborhoods of the $p_j$, compactly contained in $U$. At each $p_j$, write the surface as a smooth graph $h_j(y)$ over its tangent plane, with $y=0$ at $p_j$. Select four distinct numbers $0<\alpha_1<\alpha_2<\alpha_3<\alpha_4<1$. Replace the graph height in this chart by
$
h_j(y)+\varepsilon_j\chi_j(y)|y|^{2+\alpha_j},
$
where each $\varepsilon_j\ne0$ is as small as necessary, and $\chi_j$ is smooth, compactly supported in the chart, and identically one near the origin. Let $Z$ be the resulting map on $U$. It agrees with $G$ on an open collar of $\partial U$; all four point positions stay fixed.

At $p_j$ the graph is $C^{2,\alpha_j}$. For $y=re_1$ in orthonormal tangent coordinates, the added term changes the $11$ entry of the Hessian by $\varepsilon_j(2+\alpha_j)(1+\alpha_j)r^{\alpha_j}$ relative to its value at zero. The smooth original graph contributes $O(r)$, so this nonzero term cannot be canceled. Thus the graph is not locally $C^{2,\beta}$ for any $\beta>\alpha_j$ up to $1$. Everywhere else it is smooth. This is a property of the embedded set near the point: a local $C^{2,\beta}$ surface chart, projected onto its tangent plane, would supply a $C^{2,\beta}$ graph by the inverse function theorem. Every Euclidean isometry preserves the regularity threshold, including an orientation-reversing one. Each of the four marked points is individually identifiable on the entire modified surface because the original carrier is smooth everywhere.

## The common metric and the quantitative margins

Define on the fixed material manifold
$
F_t(p)=
\begin{cases}
 A_t Z(p), &p\in U,\\
 G(\rho_t p), &p\in M\setminus U .
\end{cases}
$
On the open collar the two expressions agree, with their derivatives, by the screw identity. They define a $C^2$ map on $M$ and a continuous family in the $C^2$ topology. On $U$, its induced metric equals $Z^*e$. Outside the modified subdisks its induced metric is $g$. These data agree on an open set and give a single $g'$ throughout the family. In particular the argument does not need $\rho_t$ to preserve the modified metric. The construction yields $C^2$ surfaces and a $C^1$ induced metric, as permitted for a $C^2$ embedding. It asserts no prescribed higher regularity of $g'$.

As $\max_j|\varepsilon_j|\to0$, the maps $F_t$ are uniformly close in $C^2$ to $G\circ\rho_t$. The latter range over a compact family of embeddings, so all $F_t$ are embeddings for sufficiently small nonzero coefficients. Equivalently $F_t\circ\rho_{-t}\to G$ uniformly in $C^2$. Diameters converge to $D_0$ uniformly. If the uniform position error is $\eta$, minimization over $O(3)$ and translations can decrease the aligned endpoint material displacement by at most $2\eta$, by the triangle inequality. When a finite chord witness was kept outside $U$, the witness chords retain their original lengths at the endpoints.

For completeness, reach is lower semicontinuous here. For embeddings converging in $C^2$ to $G$, use the two-point reach formula for closed $C^2$ submanifolds,
$
\operatorname{reach}(S)=
\inf_{p\ne q}\frac{|G(q)-G(p)|^2}
 {2\,\operatorname{dist}(G(q)-G(p),T_{G(p)}S)}.
$
For a sequence of candidate pairs, pass to convergent material points by compactness. Distinct limits give the original two-point inequality. At a common limit use uniform second-order Taylor expansion in a fixed coordinate chart, and pass to a limiting unit tangent direction. The limiting inferior of the quotients is at least $1/\|\mathrm{II}_G\|_{\mathrm{op},\infty}$, with the usual infinity convention for zero curvature. This radius is at least $\operatorname{reach}(S)$, by the same formula along curves approaching the diagonal. This argument applies uniformly after reparameterizing by $\rho_{-t}$. The strict initial reach and material margins therefore persist with $D_*$.

## The endpoint images are noncongruent

Suppose an ambient isometry $A$ carried $F_0(M)$ to $F_H(M)$. Each uniquely recognizable mark would have to match its own counterpart. Its initial position is $G(p_j)$ and its final position is $A_HG(p_j)$. Four affinely independent matched points force $A=A_H$ among all affine isometries.

Remove the marked open patch $A_HZ(U)$ from the two purportedly equal images $A_HF_0(M)$ and $F_H(M)$. Embeddedness ensures the remaining sets coincide with the original complementary parts of the two images. Restore the unmarked open patch $A_HG(U)=G(\rho_H U)$ on both sides. This gives $A_HS=S$. But every iteration of $A_H$ advances the coordinate in direction $T_0$ by $H>0$, and no nonempty bounded set can be invariant under it. This contradiction proves noncongruence. For compact sets, a sequence of Euclidean alignments with Hausdorff errors tending to zero has a convergent subsequence: its orthogonal factors lie in compact $O(3)$ and its translations are bounded. Hence the optimized endpoint Hausdorff distance is strictly positive.

No currently sampled torus is used as a premise of this proof. A closed fixed-$g$ circle-symmetric carrier satisfying all three hypotheses, with a regular return across the transverse direction, remains to be constructed. The positive reach formula used above is Federer's Theorem 4.18 in *Curvature measures* (1959), [published original, p. 449, Theorem 4.18](https://www.ams.org/tran/1959-093-03/S0002-9947-1959-0110078-1/S0002-9947-1959-0110078-1.pdf#page=32).


## Any constant-curvature corridor and a shorter material phase

The third hypothesis may instead require $\kappa=k$ constant on one interval $I$ longer than the selected phase $H$. No quarter-period assumption on $H$ is needed. On this interval
$$
\Omega=\tau T+kB,\qquad \Omega'=\tau kN-k\tau N=0 .
$$
The ambient Euclidean Killing field
$$
V(x)=\Omega\times(x-\gamma(s_0))+T(s_0)
$$
satisfies $V(\gamma(s))=T(s)$: both sides have derivative $kN$ and agree at $s_0$. Also $\Omega\times B=-\tau N=B'$. Its ambient flow $A_t$ therefore gives
$$
A_t\{\gamma(s)+uB(s)\}=\gamma(s+t)+uB(s+t)
$$
for every $[s,s+t]\subset I$. The translation per unit time along $\Omega/|\Omega|$ is $\tau/\sqrt{\tau^2+k^2}\ne0$.

Choose the same $U\Subset(a,b-H)\times(-h,h)$. The binormal ribbon still has negative Gaussian curvature $-\tau^2/(1+\tau^2u^2)^2$, so it contains four affinely independent point positions. Every marking, same-metric, embedding, reach and noncongruence step above applies, replacing the final bounded-set contradiction by the nonzero advance $H\tau/\sqrt{\tau^2+k^2}$. The strict material inequality must hold at this actual $H$; a measurement at another phase cannot be substituted.

The [BM corridor continuation](../scripts/torsion_bm_helix_corridor_continuation.py) supplies a concrete input test from the preceding thicker core. It does not supply the still missing complete circle-symmetric carrier.
