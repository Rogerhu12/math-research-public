# R1940 — Simultaneous full-depth point rows and every even reference moment on one prime sequence

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-simultaneous-full-depth-point-rows-and-every-even-reference-moment-on-one-prime-sequence.md)。以下保留全部证明正文。

# Simultaneous full-depth point rows and every even reference moment on one prime sequence

Let $E:y^2=x^3+225$, $R:y^2=x^3-1800$ and $K=\mathbf Q(\sqrt{-3})$. Fix a finite set $\mathcal P$ of sufficiently large inert study primes. For each index $i\ge1$ and $p\in\mathcal P$ choose an integer $H_{i,p}\ge1$ and an arbitrary row
$$
                        w_{i,p}\in(\mathbf Z/p^{H_{i,p}})^2 .
$$
Then there is an infinite sequence of different inert rational primes $q_i$ with the following properties.

* At every study prime the exact depth is $v_p(q_i+1)=H_{i,p}$.
* The Kummer Frobenius coordinates of the two rational points $P=(-6,3)$ and $Q=(6,21)$ at $q_i$, in a marked invariant Tate basis, are exactly $w_{i,p}$ at that depth.
* For **every** nonempty even finite subset $S$ of this sequence, the complete original reference moment $M_R(S)$ is a unit at each $p\in\mathcal P$, at its actual common depth $\min_{q_i\in S}H_{i,p}$.

For each finite step the possible new primes contain a Chebotarev set of positive density. All markings can be changed together by nonzero units without changing the unit or valuation assertions. A further finite set of primes may be excluded at each step.

Here is one consequence with no depth loss. Given any
$$
                     n=\prod_{p\in\mathcal P}p^{h_p},
$$
one can take a single pair $q,r$ with these exact depths and with the point rows $(1,0),(0,1)$ at every study prime. The two original rational diagonal symbols in $C_q\otimes C_r$, reduced to its quotient of order $n$, then satisfy
$$
 \begin{split}
    &M_R(q,r)\in(\mathbf Z/n)^\times,\\
    &v_{p,h_p}(M_E(q,r))
          =\min\{h_p,\log_p|\Sha(E/\mathbf Q)[p^\infty]|\}
                      \qquad(p\in\mathcal P).                     \tag{1}
 \end{split}
$$
The logarithm on the right is infinity for an infinite primary. No hypothesis about any of these groups is used to choose the pair.

## 1. Full Kummer rows over an abelian torsion field

Let $\mathcal A/K$ be the compositum of all $p$-power torsion fields of $E$ and $R$ for $p\in\mathcal P$. It is abelian over $K$. One may add any fixed finite abelian extension in this paragraph. For each $p$, restriction
$$
     H^1(K,E[p])\longrightarrow H^1(\mathcal A,E[p])
$$
is injective. Indeed the abelian Galois group of $\mathcal A/K$ has a central element acting on $E[p]$ by a scalar different from one, whose difference from one is invertible. Its existence follows from the full residue CM inertia at $p$. Sah's lemma kills the inflation kernel, also for the profinite group by passage to finite quotients. The same argument applies to $R[p]$.

The restrictions of the two Kummer classes of $P,Q$ are linearly independent over $\mathcal O_K/p$, by their independence in $E(K)/p$. The finite exceptional index is fixed once for these points. Their joint image modulo $p$ is the whole of $(\mathcal O_K/p)^2$, since the conjugation action contains the residue scalar field. The image of the integral joint Kummer map on $G_{\mathcal A}$ is compact and hence a closed $\mathbf Z_p$-submodule of $(T_pE)^2$. Nakayama now gives the whole target. This is exactly the integral Kummer argument of [the horizontal pairing calculation](R1452-the-horizontal-weil-pairing-and-the-order-of-the-original-split-prime-symbol.md), with the larger abelian torsion field still covered by the same central-scalar argument.

At finitely many depths the images for different $p$ are independent. They form a subgroup of a product of finite abelian groups of pairwise coprime orders with surjective projections. Such a subgroup is the whole product, as one sees either by the primary decomposition or by Goursat's lemma. Thus all the displayed Kummer rows can be prescribed together.

## 2. Keeping all reference requirements independent

At stage $i$ perform the construction of [the infinite reference sequence](../notes/2026-12-11-one-infinite-sequence-with-every-even-reference-moment-primitive-and-arbitrary-selmer-rows.md) separately at each study prime, with the same rational primes already chosen. For $p\in\mathcal P$ let $z_p$ be the conjugation-invariant generator of the reference canonical line. Let $x_{j,p}$, $j<i$, be the individually normalized singular classes at the previous primes in that proof. These are independent over $k_p=\mathcal O_K/p$ along with $z_p$, by their distinct singular positions. The central-scalar restriction to $\mathcal A$ preserves their independence.

The joint image of these restricted reference classes is the full product of the copies of $R[p]$. To verify the scalar-submodule claim even over $\mathcal A$, the image is stable under the original finite residual Galois action, which is abelian of order prime to $p$. Semisimplicity and the endomorphism field $k_p$ imply that any proper image would give a nonzero $k_p$-linear relation. This would contradict restriction injectivity.

These reference coordinates are also independent of the integral point rows. First at a single $p$, every nonzero simple quotient of the finite Kummer target $(T_pE/p^H)^2$ is the residual module of $E$. Every simple quotient of the reference target is the residual module of $R$. These two $\mathbf F_p$-modules are nonisomorphic. They differ by $\chi_{-8}$, unramified at $p$ and nontrivial over $K$. A possible coefficient conjugation cannot identify them, since study inertia has the full residue scalar action. Therefore the two targets have no common nonzero quotient as Galois modules. Their joint surjective image is a direct product by Goursat's lemma. Now combine the study primes by primary decomposition. This proves independence at full point depth, rather than only modulo $p$.

Consequently at the next prime we can require simultaneously
$$
              \operatorname{loc}_{q_i}z_p\ne0,\qquad
              \operatorname{loc}_{q_i}x_{j,p}
                            =\operatorname{loc}_{q_i}z_p
                                      \quad(j<i,\ p\in\mathcal P) . \tag{2}
$$
All the point values remain free.

## 3. Exact rational depths

We explain why the torsion prescriptions can enforce the exact, possibly different, depths. Over $K$ the joint Tate image is a product of the local unit groups together with the old quadratic character relating $E$ and $R$. The needed part of this assertion follows directly from inertia. At a study prime $p$ both curves have good supersingular CM reduction, and the restriction of each lattice to $K_p$ is the unramified quadratic Lubin–Tate representation. Thus inertia acts through all of $\mathcal O_{K,p}^{\times}$, identically for the two curves after their fixed twist identification. At every different study prime $\ell$, those lattices are unramified at $p$. Hence the inertia at each $p$ provides its unit factor independently of the others.

For each $p$ choose the torsion action
$$
                  a_p=1+p^{H_{i,p}}b_p
                         \pmod {p^{H_{i,p}+1}},
                 \qquad \operatorname{Tr}(b_p)\not\equiv0\bmod p .
$$
Choose an element $a$ in the product of these inertia images and let the rational Frobenius action on the torsion fields be $ca$, where $c$ is one fixed complex conjugation. The determinant on $T_pE$ is $-\operatorname{N}(a_p)$, because the determinant of $c$ is $-1$. This forces
$$
             q_i+1\equiv
             -p^{H_{i,p}}\operatorname{Tr}(b_p)
                                      \pmod {p^{H_{i,p}+1}} .       \tag{3}
$$
The action over $K$ is trivial on the coefficient modules at the required depths. The element is inert in $K$ and in the reference quadratic twist, as in the reference construction.

Start with any lift $f$ of $ca$ to the finitely many fields in question, and multiply it by an element $g\in G_{\mathcal A}$. The values of rational invariant cohomology classes on $(fg)^2$, relative to those on $f^2$, are $(1+c)$ times the values on $g$ at each indicated depth. This follows from the cocycle identity since $a=1$ on those modules. The same formula applies to each invariant reference class modulo $p$. The map $1+c$ surjects onto the invariant line, because $p$ is odd. The full product surjectivity in Sections 1 and 2 therefore enforces the point rows and (2) without altering (3). Although $\mathcal A$ was used to prove independence, only finitely many coefficient and cocycle kernels are involved in this step. Chebotarev in their finite compositum provides the desired rational primes and markings. Excluding previous primes still leaves positive density.

As proved in the infinite reference theorem, (2) makes the off-diagonal local pairing matrix equal to $1$ below the diagonal and $-1$ above it. Every even principal submatrix is invertible, and the actual full Robert classes give unit reference moments on every even subset. This argument is applied simultaneously at all $p\in\mathcal P$, with no bound on the number of steps.

Finally [the exact point determinant formula](../notes/2026-12-11-the-full-primary-profile-on-one-block-and-the-exact-point-determinant-at-every-pair.md) proves (1). More generally the row $(0,p^{j_p})$ for the second prime gives truncated original valuation $a_p+2j_p$ whenever $0\le j_p<h_p$, with $a_p$ the full primary order valuation, while the reference remains a unit. Thus all the calibration data can be chosen at once. The construction does not assert that the original moment is nonzero on the resulting pairs, which is precisely the remaining arithmetic requirement.
