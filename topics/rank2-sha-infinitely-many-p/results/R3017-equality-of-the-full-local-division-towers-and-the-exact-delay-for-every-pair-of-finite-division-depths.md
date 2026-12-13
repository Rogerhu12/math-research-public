# R3017 — Equality of the full local division towers and the exact delay for every pair of finite division depths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-equality-of-the-full-local-division-towers-and-the-exact-delay-for-every-pair-of-finite-division-depths.md)。以下保留全部证明正文。

# Equality of the full local division towers and the exact delay for every pair of finite division depths

Retain $L_b=\mathbf Q_p(P_b)$, $n=p^{b-1}$, $sP_b=[\gamma]P_b$, $\gamma=1+p$, and the two local points $Q_{D,b}=f_D(P_b)$ from the [normal closure calculation](../notes/2026-12-13-the-universal-reference-normal-closure-its-surviving-center-and-the-exact-unramified-part-of-the-original-normal-closure.md). The split prime is sufficiently large on the same strong ray. Work now over $L_\infty=\bigcup_b L_b$. For fixed $b$ and independently varying $h\ge1$ put
$$
      E_{D,b,h}=L_\infty\big([\pi^h]^{-1}s^jQ_{D,b}:0\le j<n\big),
       \qquad E_{D,b,\infty}=\bigcup_{h\ge1} E_{D,b,h}.
$$
All roots differ by elements already in the base. Let $F=V/T$, $V=U_A/U_C$, and $d=\lambda_p-1$. Then for every $b$,
$$
  E_{A,b,\infty}=E_{C,b,\infty},
   \qquad \operatorname{Gal}(E_{C,b,\infty}/L_\infty)
                       \simeq\mathbf Z_p^{\,n}.                        \tag{1}
$$
The equality concerns the actual subfields of one fixed closure. The two filtrations are as follows. Let $a_{b,1},\ldots,a_{b,n}$ be the nonnegative integral Smith exponents of multiplication by $F(s/\gamma-1)$ on $\mathbf Z_p[s]/(s^n-1)$. For all $k,h\ge1$ one has
$$
 \begin{aligned}
   E_{A,b,h}&\subseteq E_{C,b,h},\\
   \log_p[E_{C,b,h}:E_{A,b,h}]&=\sum_j\min(h,a_{b,j}),\\
   E_{C,b,h}\subseteq E_{A,b,k}
           &\Longleftrightarrow k\ge h+\max_j a_{b,j}.                 \tag{2}
 \end{aligned}
$$
The exponents for arbitrarily large $b$ are determined already at one or two levels:

* If $d=0$ all exponents vanish.
* If the first genuine pure wild orbit has nonzero central value and $d>0$, at every $b\ge1$ the nonunit factors, padded by zero exponents or deleting excess zero exponents as needed, have list
$$
              \underbrace{b-1,\ldots,b-1}_{d-1},\qquad b-1+v_p F(\gamma^{-1}-1).
                                                                         \tag{3}
$$
* In either first-orbit case take the $d$ exponents of multiplication by $(\gamma(1+T))^p-1$ on $\mathbf Z_p[[T]]/(F)$, including zeros. At $b\ge2$ add $b-2$ to each of those $d$ exponents and pad by zeros or remove excess zeros to length $n$. This gives the complete list. The initial positive entries are exactly the positive entries at $b=2$ in (2).

In particular the common infinite field in (1) can coexist with an arbitrarily large delay in division depth as the original conductor grows.

## Saturation after adjoining the entire connected torsion

We check that adjoining $L_\infty$ does not reduce the reference rank even modulo any power of $\pi$. If $Q$ is an integral linear combination of the indicated reference orbit and $[\pi^h]W=Q$ for some $W$ over $L_\infty$, then the formal logarithm of $Q$ is in $\pi^h\mathcal L_b$ with $\mathcal L_b$ the original tame logarithm lattice. Indeed choose a topological generator $\tau$ of $\operatorname{Gal}(L_\infty/L_b)$. Its action on the connected torsion of all orders is multiplication by a unit $u\ne1$. The difference $\tau W-W$ belongs to that torsion. Multiplication by $u-1$ is onto on this divisible torsion group, so we can subtract a torsion point to make $W$ fixed by $\tau$. Its logarithm is unchanged. Projecting the logarithm at $L_b$ to the specified tame component proves the assertion.

By the [free logarithm basis](../notes/2026-12-13-two-integral-formal-maps-on-the-original-connected-division-tower-and-the-exact-local-quotient-for-the-entire-usual-primary.md), all the coefficients of the combination must then be divisible by $p^h$. Thus the $n$ Kummer characters of the reference over $L_\infty$, valued in $\mathcal F[\pi^h]$, are independent over $\mathbf Z/p^h$. Here their injection only uses the division equation: a trivial character fixes a root, which lies in $L_\infty$. By finite duality the joint Galois image is the whole product. Taking compatible roots in $h$ gives the asserted free $\mathbf Z_p$ group.

The exact equality of points $Q_{A,b}=F(s/\gamma-1)Q_{C,b}$ from the [integral formal identity](../notes/2026-12-13-global-integer-multiplication-maps-of-polylogarithmic-size-and-the-exact-wieferich-correction-to-the-original-ordinary-difference-equation.md) gives the indicated matrix on Kummer characters at every depth, with integral scalar endomorphisms. It is invertible over $\mathbf Q_p$. At every root $\xi^n=1$ we have $V(\gamma^{-1}\xi-1)\ne0$ by the [nonvanishing of every actual inverse point](../notes/2026-12-13-the-actual-ordinary-point-quotient-is-nonzero-at-every-inverse-weight-wild-character-by-a-holomorphic-rank-one-cm-point.md) and the [signed unary identity](../notes/2026-12-13-one-fixed-signed-hermite-sequence-approximates-the-genuine-inverse-heegner-point-quotient-at-arbitrarily-many-primes.md); none of these inputs is zero. This is where the inverse shift is essential. Smith reduction now diagonalizes the subgroup cut out at target depth $k$ into the factors $p^{(k-a_{b,j})_+}\mathbf Z_p$ in the free Galois group, while the reference subgroup at depth $h$ is $p^h\mathbf Z_p^n$. This proves (1) and (2).

## All Smith factors from the first two levels

Put $\mathcal B=\mathbf Z_p[[T]]/(F)$, free of rank $d$ by the [integral quotient description](../notes/2026-12-13-the-complete-module-of-tame-equivariant-formal-maps-over-the-prime-field-and-the-integral-ordinary-quotient.md). The finite module whose elementary divisors occur in (2) is also
$$
              \mathcal B/\big((\gamma(1+T))^n-1\big).
$$
Indeed the shifted relation between $s$ and $T$ identifies the two quotient presentations; the relation in $T$ is distinguished up to a leading unit, and $s/\gamma-1$ is topologically nilpotent in the finite group ring. Presenting by multiplication on $\mathcal B$ therefore preserves all positive exponents. The number of zero exponents is determined by the rank of the chosen presentation.

If $d>0$ and $\varphi(p^i)>d$, then $\Phi_{p^i}(\gamma(1+T))$ is $p$ times a unit in $\mathcal B$. To see this put $Z=\gamma(1+T)-1$. It is in the maximal ideal and $Z^d\in p\mathcal B$. The top term of the Eisenstein polynomial $\Phi_{p^i}(1+Z)$ is thus in $pZ\mathcal B$, and the remaining nonconstant terms are there as well. Its constant term is $p$. By the [two pure wild bounds](../notes/2026-12-13-two-forbidden-intervals-for-the-full-original-katz-lambda-from-the-first-two-pure-wild-orbits.md), $d<\varphi(p^2)$ always in the stated range, and $d<\varphi(p)$ when the first orbit is nonzero. Factoring the relation into the consecutive cyclotomic factors proves the two-level rule. In the one-level case the initial factor is just $\gamma(1+T)-1$ with cyclic cokernel $\mathbf Z_p/(F(\gamma^{-1}-1))$, proving (3).

This gives the exact comparison even when division depth is much greater than conductor depth. It does not determine whether $F(0)\ne0$ at infinitely many primes.
