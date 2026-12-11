# R1842 — Two inert logarithms and one linear harmonic polynomial on both study-prime lattices

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-two-inert-logarithms-and-one-linear-harmonic-polynomial-on-both-study-prime-lattices.md)。以下保留全部证明正文。

# Two inert logarithms and one linear harmonic polynomial on both study-prime lattices

Use $E:y^2=x^3+225$, $N=24300$, the fixed marked map $\phi$ and all sufficiently large primes $p\equiv2\bmod3$. Choose **distinct** primes $q,r$ away from $pN$, both $-1\bmod p$ and $2\bmod3$. In particular $a_q=a_r=0$ exactly. At any marked supersingular vertex $x$ use the two lattices of [the companion calculation](../notes/2026-12-11-the-companion-inert-lattice-and-the-integral-of-the-whole-weighted-theta-series.md)
$$
      L_0=(\mathbf Z+2\mathcal R_x)^0,\qquad
      L=L_0\cap\operatorname{rad}(\mathcal R_x\otimes\mathbf Z_p),
      \qquad Q_0=\operatorname{Nrd},\qquad Q=\operatorname{Nrd}/p
$$
with the indicated forms on $L_0,L$ respectively. We exhibit a single integral **linear** polynomial on $L_0$ whose restriction to $L$ is the ramified odd logarithm test. It gives a weight-$5/2$ theta family. Under
$$
                     d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)
                             \ \ge 3
$$
the two lifted families have coefficients satisfying
$$
 \boxed{\quad
        a_n^0\in p^{1+\lfloor v_p(n)/2\rfloor}\mathcal O,\qquad
        a_n\in p^{1+\lceil v_p(n)/2\rceil}\mathcal O .
       \quad}                                                       \tag{1}
$$
Thus any failure proves that the entire usual $\Sha(E/\mathbf Q)[p^\infty]$ is zero. The sum at the two auxiliary primes is over every pair of lines at every old point. No split-off condition on a class group is imposed.

## The intrinsic product of the two relative logarithms

Take any imaginary quadratic $F$ with $2,3,5$ split, $p$ ramified or inert, and $q,r$ inert. Write $\Gamma_c=\operatorname{Pic}(\mathcal O_c)$ for a conductor $c$ prime to $pNqr$. Use compatible points $Y[cqr]$ on $E$ and conductor kernels $I_q,I_r$ at $q,r$. They form the product kernel over $\Gamma_c$ by the order exact sequence, since the only units are $\pm1$. Choose nonzero additive functionals $\lambda_i:I_i\to\mathbf F_p$. Define
$$
       D_{q,r}(c)=
           \sum_{h\in\Gamma_c}\ \sum_{\sigma\in I_q,\ \tau\in I_r}
            \lambda_q(\sigma)\lambda_r(\tau)\,
                     \sigma\tau\widetilde hY[cqr]\quad\bmod p .      \tag{2}
$$
This is independent of the lifts $\widetilde h$ separately for every $h$. Indeed the norm over either kernel kills the point up to irrelevant cusp torsion. Thus changing either logarithm by a constant, even separately at each old point, has no effect.

We claim $D_{q,r}(c)=0$ under $d\ge3$. For each $i=q,r$ use a fresh compensating split prime $s_i$ as in Section 4 of [the two vanishing moments](../notes/2026-12-11-two-vanishing-moments-for-every-ring-class-character-of-order-p-without-tame-acyclicity.md), so that $\lambda_i$ extends to a character of $\Gamma_{is_i}$ and $a_{s_i}-2$ is a unit modulo $p$. The primes are distinct and disjoint from the previous data. Pull both characters to the common conductor $cqrs_qs_r$. Their mixed moment is zero by that result. For $p$ inert the very same argument applies at these conductors. Indeed the change of local conditions in Section 3 of the companion calculation works also for the second row. Every field in the argument splits at the principal prime $(p)$ of $F$, so there is no additional singular localization at $p$ for any derivative. The other local comparisons, opposite signs, positive dimension test and power-residue choices are unchanged. All character fields used here have conductors prime to $p$.

Group first by $I_q\times I_r$. Each of the two characters on a fiber depends just on its own coordinate up to a constant. Both constants may be removed by the two zero norms. We thus obtain (2) with $c$ enlarged by $s_qs_r$. To remove these primes choose the lifts at the enlarged conductor by extending a lift above each old $h$ by its entire product of the two new conductor kernels. The new traces act by $a_{s_i}-\Phi_{s_i}-\Phi_{s_i}^{-1}$ at the old level. Translating the input point in (2) has no effect by reindexing $h$ and changing lifts, so these operators act by their unit augmentations. Restriction on point classes is injective by the absence of $E[p]$ over abelian extensions of $F$ as in the two-moment argument. This proves the claim, including when neither functional individually extends at the original conductor.

## The two local readings

Use the coordinates of [the horizontal calculation](../notes/2026-12-10-the-even-horizontal-logarithm-as-a-harmonic-ternary-theta-weight-and-its-full-affine-line-of-values.md) and the companion calculation. In the unramified crystalline basis and associated horizontal Hodge parameter $z$, write
$$
          w^*=\begin{pmatrix}a&D\\pC&-a\end{pmatrix},
                 \qquad \log_E\phi=p c_0+h_1 z+\cdots .
$$
The logarithm is relative to the unique prime-to-$p$ torsion lift of the residual image. Use
$$
                     J_x(w)=2c_0 a+h_1 C .                          \tag{3}
$$
This is linear and integral at $p$ on $L_0$, hence harmonic for either form. We will only need its reduction. The same formulas apply on transported local vectors after prime-to-$p$ isogenies, clearing any denominator by homogeneity.

* If $w\in L_0$ and $B=Q_0(w)$ is a unit at $p$, the type on the Hodge line gives $\lambda^2=-B$ and $\lambda\equiv a\bmod p$. The lift is unramified, $z=pC/(\lambda+a)\bmod p^2$, and hence
$$
              \overline J_x(w)=2\lambda\ \overline{\log_E\phi/p}.   \tag{4}
$$
* If $v\in L$ and $B=Q(v)$ is a unit at $p$, one has $a=pA$, $\lambda^2=-pB$ and $z=(\lambda-pA)/D$ through the required precision. Since $-DC\equiv B\bmod p$, one obtains
$$
              \overline J_x(v)=h_1 C
                 =-B\ \overline{(\log_E\phi)_{\rm odd}/\lambda}.    \tag{5}
$$
Here odd means projection by $(1-\iota)/2$, with $\iota$ the ramified involution over the unramified base. Only the first-order logarithm in $\lambda$ is used. In both formulas the element whose eigenvalue is read is the specified vector, with no rescaling to a primitive order generator.

Both readings factor through points modulo $p$. The point fields at $p$ are unramified over the completion of $F$ since $p$ does not divide the conductors. Reduction of $E$ there has no geometric $p$-torsion. On removing the torsion lift, the logarithm is integral in the maximal ideal in these extensions of absolute ramification at most two. After taking the odd projection in (5) division by $\lambda$ is integral over the unramified base. These operations are additive and multiplication of a point by $p$ gives zero after reduction in (4) or (5).

## The global linear theta sums

For $i=q,r$ use the local logarithm rule (3) of [the intrinsic single logarithm](../notes/2026-12-11-an-intrinsic-inert-logarithm-and-the-whole-harmonic-theta-series-for-the-original-primary.md) at $A_i=w\bmod i$ or $v\bmod i$, denoting the weights on the $i$-torsion lines by $w_i(A_i,L_i)$. They are zero unless $A_i^2$ is a nonzero nonsquare and otherwise use one choice of square root per shell and a fixed surjective logarithm. For the pair of lines let $g$ be the quotient by their direct sum and $y$ the marked target. Use the weight
$$
          \mathcal J_x(u)=
             \sum_{L_q,L_r} w_q(A_q,L_q)w_r(A_r,L_r)
                                      \overline J_y(gug^{-1}).      \tag{6}
$$
The two line identifications are at the same old source. The independent actions of the two conductor kernels give precisely this product indexing, since the isogenies have relatively prime degrees.

For $(L_0,Q_0)$ retain $Q_0(w)\equiv B_0\bmod4N$ with $-B_0$ split and a unit at all level primes, and fix the action $\rho\bmod N$ of $(1+w)/2$ on the marking. For $(L,Q)$ take the corresponding conditions with $-pB_0$ and $(1+v)/2$. These are the marking conventions of the companion calculation. Take compatible integral algebraic lifts of (3) on $L_0$ and restrict them to $L$, choosing the necessary precision by approximation in the rational linear space. Choose integral lifts of the two line weights, zero on the omitted shells. Use a tilde for the resulting lift of (6). With each of the indicated congruence choices form
$$
      \Theta^0=\sum_{x,\ w\in L_0}\widetilde{\mathcal J}_x(w)X^{Q_0(w)},
          \qquad
      \Theta=\sum_{x,\ v\in L}\widetilde{\mathcal J}_x(v)X^{Q(v)} .    \tag{7}
$$
The conditions are understood in the sums. Subdivision by the residue classes at $4Nqr$ gives linear combinations of harmonic theta components of weight $3/2+1=5/2$ by Poisson summation.

First consider indices prime to $p$. In either case write the discriminant as $\Delta_F m^2$ with $\Delta_F$ fundamental. The lifting bijections of the two cited calculations give a whole class orbit for each conductor $c\mid m$ at each allowed type. There is one chosen type in the ramified calculation and both in the inert calculation. For each such orbit the vector is the transport of the same element $m\sqrt{\Delta_F}$, so the eigenvalue in (4) or (5) is constant and both line logarithms give the same respective functionals throughout the orbit. Thus the full contributions are (4) or (5) applied to (2), including the displayed scalars. They vanish modulo $p$ if $d\ge3$. In the inert case there is no forced cancellation between the two types from the Fricke symmetry. Fricke with negation of the transported element preserves the marking root. Each logarithm weight changes sign up to an irrelevant constant, and both $\lambda$ and the logarithm of the image change sign. The products in (4) therefore agree.

To include all indices use the exact exchanges
$$
                    U_p\Theta^0=\Theta,\qquad
                    U_p\Theta=p\Theta^0 .                            \tag{8}
$$
Indeed $p\mid Q_0(w)$ iff $w\in L$ and $p\mid Q(v)$ iff $v=pw$ with $w\in L_0$. The first identification leaves (3) unchanged, and the second multiplies it by $p$. Relabel the norm residue by division by $p$ in both steps. In the second step the old root is $(1-p)/2+p\rho'$ in terms of the new root, and both lifted matrix weights at $A_i$ are read at $pA_i$. These are allowed relabelings of the choices as in Section 4 of the companion calculation. Iteration of (8) and the unit-index vanishing give (1).

This supplies a linear test with the two local conductor logarithms and the actual full orbit coefficients. It does not prove nonvanishing of these coefficients for infinitely many $p$.