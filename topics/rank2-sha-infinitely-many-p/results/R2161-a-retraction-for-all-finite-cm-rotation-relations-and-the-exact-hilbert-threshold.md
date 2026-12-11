# R2161 — A retraction for all finite CM rotation relations and the exact Hilbert threshold

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-retraction-for-all-finite-cm-rotation-relations-and-the-exact-hilbert-threshold.md)。以下保留全部证明正文。

# A retraction for all finite CM rotation relations and the exact Hilbert threshold

For the old degree $d=90$ and the Eisenstein lattice $\Lambda$ of $K=\mathbf Q(\sqrt{-3})$, no nonzero $\mu_6$-invariant old theta section $C$ can be written
$$
              C(z)=\sum_i\big(S_i(a_i z)-S_i(b_i z)\big)             \tag{1}
$$
with finitely many terms, $a_i,b_i\in K^\times$, and ordinary theta sections $S_i$ of **arbitrary positive degrees** on lattices commensurable with $\Lambda$, in the same holomorphic Gaussian convention. We allow arbitrary coefficients in the sections, arbitrary values $S_i(0)$, and finite characteristics. The statement applies to the marked degree-90 section of the original ordinary logarithm. No auxiliary prime has to avoid the denominators of the proposed identity. More generally the proof works for even $d$ with no split prime factor.

The obstruction has a finite formula using only compressions, and persists for uniformly convergent sums in a nonarchimedean norm specified below. In contrast, after taking the complex Hilbert completion there is an exact dichotomy: one or two independent prime rotations still cannot give $C$ as a sum of differences of Hilbert vectors, whereas any three suffice. We prove this and compute the minimum squared norm of the inputs.

## Reduction and projections

Write $A$ for the area of a fundamental parallelogram of $\Lambda$, and use the Gaussian weight $e^{-\pi d |z|^2/A}$ on squared absolute values. A section in this convention is fixed by the unitary translations
$$
 (t_v f)(z)=e^{-\pi d(\bar v z+|v|^2/2)/A} f(z+v)
$$
on a period sublattice after clearing finite characteristics. Their product is $t_{v+w}$ times $e^{\pm\pi i d B(v,w)}$ for the oriented area pairing $B$ normalized by $A$. The old space $V$ is fixed by all $t_v$ for $v\in\Lambda$, with trivial multipliers in this convention. All finite levels for this weight can be taken as the spaces fixed by $M\Lambda$ for rational integers $M>0$. Use normalized area averages on common period lattices for the inner product. The means are independent of the common lattice, and the $t_v$ for $v\in K\Lambda$ and the rotations $R_g f(z)=f(gz)$ for $g\in K^1=\{g:g\bar g=1\}$ are unitary on the union. Here $K\Lambda$ denotes the rational span of the CM lattice. Denote orthogonal projection onto $V$ by $P$.

To reduce (1), first group terms according to their final Gaussian weights (the coefficient of $\pi|z|^2/A$). Distinct weights separate. In fact translate a fixed $z$ by successive multiples of a common nonzero period and compare growth after dividing by the Gaussian growth of the largest weight. The absolute value of that group at $z$ must vanish, and descent gives the assertion. Keep the weights $D$ in the norm class of $d$, since both terms on each edge have weight ratio in $N K^\times$. For each such weight choose $c_D\in K^\times$ with $N c_D=d/D$, taking $c_d=1$, and substitute $c_D z$ in its identity. Add the identities. The two arguments formerly on each edge now differ by a rotation in $K^1$, with both resulting sections at weight $d$ on commensurable lattices. Thus (1) would put $C$ in the space of finite sums of rotation differences. Averaging over $\mu_6$ commutes with all rotations and fixes $C$, so work throughout on the invariant subspace when testing this possibility.

For every split rational prime $\ell$ choose $g_\ell=\rho_\ell/\bar\rho_\ell$, $N\rho_\ell=\ell$. They freely generate $K^1$ modulo $\mu_6$ by unique factorization. With $R_\ell=R_{g_\ell}$ put
$$
          B_\ell=P R_\ell|_V,\qquad B_\ell^*=P R_\ell^{-1}|_V.
$$
We will use
$$
              B_\ell^* B_\ell=B_\ell B_\ell^*=\ell^{-1}I,
        \qquad \text{all these operators commute}.                 \tag{2}
$$

Here are the projection details. For $L=g^{-1}\Lambda$ let $P_L=R_g P R_g^{-1}$. Projection to a lattice on which the translations commute is the average of its translations modulo any sufficiently small common sublattice fixing the input. Indeed a finite-index sublattice acts trivially on that orbit, so this is the finite-group orthogonal projector. For $g=g_\ell^{\pm1}$ the index of $\Lambda\cap L$ in $L$ is $\ell$. On projecting $t_v f$ for $f\in V$ back to $V$, we get zero unless $dB(v,\Lambda)$ is integral, by the translation commutator. For $v\in L$ this is precisely $v\in L\cap\Lambda$ since $B$ is unimodular and $\ell\nmid d$. Averaging gives $P P_L|_V=\ell^{-1}I$. Both orientations give the first part of (2).

For the other part and the requisite boundary calculation, let $\mathcal S$ be a finite set of split primes and $g_{\mathbf n}=\prod_{\ell\in\mathcal S} g_\ell^{n_\ell}$ for $\mathbf n\in\mathbf Z^{\mathcal S}$. Write
$$
 H_f(\mathbf n)=P R_{g_{\mathbf n}} f\in V
$$
for any input fixed by $M\Lambda$. For $h_\ell=v_\ell M$ one has
$$
 \begin{array}{ll}
 H_f(\mathbf n)= B_\ell H_f(\mathbf n-\mathbf e_\ell)
                          & (n_\ell>h_\ell),\\
 H_f(\mathbf n)= B_\ell^* H_f(\mathbf n+\mathbf e_\ell)
                          & (n_\ell<-h_\ell).                       \tag{3}
 \end{array}
$$
Indeed set $g=g_\ell^{\operatorname{sign}(n_\ell)}$, $L=g^{-1}\Lambda$, $L'=g_{\mathbf n}^{-1} M\Lambda$. We have
$$
                   L=(L\cap\Lambda)+(L\cap L').
$$
Check this locally. Away from $\ell$, $L=\Lambda$ locally. In the two split coordinates at $\ell$, after exchanging them if necessary, $L$ has exponents $-1,1$ and $L'$ has exponents $h_\ell-|n_\ell|,h_\ell+|n_\ell|$. The first intersection supplies the second coordinate and the second supplies the first. For $v=a+b$ from these two intersections, $t_v=t_a t_b$ because $d$ is even and $B$ is integral on $L$. Hence $P t_v R_{g_{\mathbf n}} f=P R_{g_{\mathbf n}} f$. Average this equality over $L$ to insert $P_L$ before the rotated input, which proves (3). Apply (3) at $M=1$ in either order to two distinct prime factors to conclude (2).

## A finite retraction with controlled denominators

On $V$-valued sequences let $U_\ell H(\mathbf n)=H(\mathbf n-\mathbf e_\ell)$. Define
$$
 \begin{split}
 D_{\mathcal S}H&=\prod_{\ell\in\mathcal S}
          (1-B_\ell U_\ell)(1-B_\ell^* U_\ell^{-1})H,\\
 \Pi_{\mathcal S} f
   &=\prod_{\ell\in\mathcal S}(1-\ell^{-1})^{-1}
                     \sum_{\mathbf n}(D_{\mathcal S}H_f)(\mathbf n).
                                                                    \tag{4}
 \end{split}
$$
The sum is finite, supported on $|n_\ell|\le h_\ell$. In fact on a positive tail apply the backward difference first, and on a negative tail apply the forward difference first. They commute by (2). At $M=1$ only the origin remains and its value before normalization is $\prod(1-\ell^{-1})f$, by (2)–(3). Thus $\Pi_{\mathcal S}$ restricts to the identity on $V$. Translating $\mathbf n$ leaves the sum unchanged, giving invariance under the subgroup generated by $\mathcal S$. Adding a prime not dividing $M$ leaves its value unchanged, by doing that one coordinate first with $h_\ell=0$. Consequently there is a single compatible retraction $\Pi$ on all finite levels, by including every split divisor of the level. It is invariant under all the prime rotations. On the $\mu_6$-invariant subspace it is invariant under $K^1$. Applying it to the reduced identity proves the impossibility of (1).

Here is a precise finite-precision version. Use any nonarchimedean absolute value over $p$ on a field of definition for the compressed vectors and operators, an extension to a larger field if necessary, and any fixed maximum norm on coordinates of $V$. For fixed finite $\mathcal S$ put
$$
 A_{\mathcal S,p}=
 \prod_{\ell\in\mathcal S}
 |1-\ell^{-1}|_p^{-1}\max(1,\|B_\ell\|_p)\max(1,\|B_\ell^*\|_p).
$$
If $E$ is the difference of $C$ and a finite sum of differences by rotations in the subgroup generated by $\mathcal S$ on $\mu_6$-invariant inputs, and $M\Lambda$ fixes $E$, then
$$
     \|C\|_p\le A_{\mathcal S,p}
          \max_{|n_\ell|\le v_\ell M+1}\|H_E(\mathbf n)\|_p.         \tag{5}
$$
Indeed $\Pi_{\mathcal S} E=C$. Expand (4) and use the ultrametric triangle inequality, with the extra one in the bounds accounting for the shifts. The constant is independent of the level and of the number of terms. Thus even errors tending uniformly to zero on only these growing boxes are impossible at fixed $\mathcal S$. No bound for varying sets of primes is implicit in (5).

## The sharp threshold in the complex Hilbert space

Let $r=|\mathcal S|\ge1$ and let $\mathscr H$ be the complex Hilbert completion of the invariant union for the area norm. In this section only, allow unknowns $Y_\ell$ in the entire completion. Then
$$
        C=\sum_{\ell\in\mathcal S}(1-R_\ell)Y_\ell
                    \quad\Longleftrightarrow\quad r\ge3.             \tag{6}
$$
Moreover choose a common orthonormal eigenbasis of (2) on $V^{\mu_6}$, let $b_{\ell,j}$ be the eigenvalue of $B_\ell$ there, and write $C=\sum_j c_j e_j$. Set
$$
 w_C(\mathbf z)=\sum_j |c_j|^2
              \prod_{\ell\in\mathcal S}
              \frac{1-|b_{\ell,j}|^2}{|1-b_{\ell,j}\bar z_\ell|^2},
          \qquad \mathbf z\in(S^1)^r .
$$
With normalized Haar measure $d\mathbf z$, the infimum of $\sum_\ell\|Y_\ell\|^2$ is
$$
             \int_{(S^1)^r}
            \frac{w_C(\mathbf z)}
                 {\sum_\ell|1-z_\ell|^2}\,d\mathbf z .                \tag{7}
$$
Use $+\infty$ for the empty set.

In fact $|b_{\ell,j}|=\ell^{-1/2}$ by (2). Equation (3) with $M=1$ identifies the correlations of $C$ under rotations with the moments of $w_C$, by the elementary Fourier expansion of the Poisson kernel. More explicitly the map taking $R_{g_{\mathbf n}}C$ to $\mathbf z^{\mathbf n}$ is an isometry on their span by the Gram matrices, with complex inner product linear in the first variable. It extends to their closed span with target $L^2(w_C\,d\mathbf z)$ since $w_C$ is positive continuous and bounded away from zero. Orthogonal projection to this closed span commutes with every $R_\ell$ and decreases the sum of squared norms. Thus we only need to solve $\sum_\ell (1-z_\ell)y_\ell=1$ there. Pointwise Cauchy–Schwarz gives (7), attained for
$$
                     y_\ell=\frac{1-\bar z_\ell}{\sum_k|1-z_k|^2}
$$
when the integral is finite. Near the identity the denominator is comparable to squared Euclidean distance in angle coordinates. The integral is finite precisely for $r>2$. This proves (6) and (7).

The Hilbert solution therefore has an unavoidable change of topology. Even in its range of existence it gives no convergence assertion for the original $p$-adic logarithmic functional. The finite retraction also explains why allowing sources of arbitrary higher degrees and nonzero masses in a finite scaling identity does not by itself transfer an ordinary anchor prime to infinitely many primes.
