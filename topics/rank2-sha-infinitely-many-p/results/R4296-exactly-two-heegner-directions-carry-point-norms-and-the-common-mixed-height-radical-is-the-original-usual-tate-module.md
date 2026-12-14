# R4296 — Exactly two Heegner directions carry point norms and the common mixed height radical is the original usual Tate module

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-exactly-two-heegner-directions-carry-point-norms-and-the-common-mixed-height-radical-is-the-original-usual-tate-module.md)。以下保留全部证明正文。

# Exactly two Heegner directions carry point norms and the common mixed height radical is the original usual Tate module

Let $E$ be $389\mathrm a1$, with equation $y^2+y=x^3+x^2-2x$. Its rational group has rank two, with independent points $(0,0)$ and $(1,0)$, and its functional equation has sign $+1$. See [Cremona's certified generator tables](https://www.wstein.org/Tables/cremona/INDEX.html) and [Ribet–Stein, Chapter 26](https://www.wstein.org/books/ribet-stein/marked_up/2011-10-06-ch6.pdf). Write $W=E(\mathbf Q)\otimes\mathbf Z_p$.

There is a fixed finite menu of pairs $(M,H)$ of imaginary quadratic fields and a positive-density set of large ordinary primes $p$ splitting in the entire menu with the following property. For every such $p$ at least one pair works. In particular, one fixed pair works at a set of positive upper density. Write $L=MH$, let $\epsilon_1,\epsilon_2$ be the two quadratic characters, and write $\mathcal L$ for the compositum of the anticyclotomic $\mathbf Z_p$-extensions of $M,H$. Over $L$ its Galois group is $\mathbf Z_p^2$. Let $b_1,b_2$ be the corresponding primitive quotient characters. For primitive $(x,y)\in\mathbf Z_p^2$, let $D_n(x,y)$ be the layer of degree $p^n$ over $L$ cut out by $x b_1+y b_2$ modulo $p^n$.

* Precisely the two coordinate directions have a nonzero universal point norm at the bottom. On the $M$-axis there is an actual compatible point line in the $\epsilon_2$-component. On the $H$-axis there is one in the $\epsilon_1$-component. These points come from genus projections on the **same** modular curve of level $389$.
* Write $W_L=E(L)\otimes\mathbf Z_p$, of rank four. For all $xy\ne0$ and all $n$, put $r=\max(v_p(x),v_p(y))$. A constant $C$ depending on $E,M,H,p$ suffices in
$$
 p^n W_L\ \subset\ \operatorname{Tr}_{D_n(x,y)/L}\big(E(D_n(x,y))\otimes\mathbf Z_p\big)
 \ \subset\ p^{\max(0,n-r-C)}W_L.                                      \tag{1}
$$
There is genuine growth near each exceptional direction. For instance, if $x$ is a unit and $v_p(y)=r$, the trace contains $p^{\max(0,n-r)}$ times the indicated primitive $\epsilon_2$-point. The analogous assertion holds with the axes exchanged.
* In the entire rational ordinary Selmer group over $L$, each noncoordinate height has the same radical $U$. This is a subspace of the original $\operatorname{Sel}(E/\mathbf Q,V_pE)$. Its natural map to $V_p\Sha(E/\mathbf Q)$ is an isomorphism. Here $V_p\Sha$ denotes the rational Tate module of the entire usual primary. Each element of $U$ has a lift in the ordinary Selmer complex to the actual two-variable coefficient quotient $\mathbf Q_p[[X,Y]]/(X^2,Y^2)$, including its mixed coefficient. The union over the noncoordinate directions does not reveal a further first-height obstruction on this subspace.

## A mixed-moment construction over the same Heegner tower

Choose seventeen distinct imaginary quadratic fields $M$ of negative fundamental discriminant $d_M$ prime to $6\cdot389$, split at $389$, with $L'(E^{\epsilon_M},1)\ne0$. This is the fixed-local-conditions derivative theorem of [Bump–Friedberg–Hoffstein](https://wstein.org/papers/bib/bump-friedberg-hoffstein-nonvanishing.pdf). For each such $M$ use, in this order, $f=f_E$ and $g=f_{E^{\epsilon_M}}$ in [Tinghao Huang, *Averaging quadratically twisted modular L-values and their derivatives*, published Theorem 1](https://doi.org/10.1515/forum-2025-0475). They are distinct forms of weights two and levels $389$ and $389d_M^2$, prime to six. Their original signs are $+$ and $-$, as required by the published theorem. It gives a nonzero main term of order $X\log X$ on positive fundamental discriminants $D=8d$, with $d$ squarefree and prime to both levels and to $2$. Hence infinitely many such $D$ satisfy
$$
 L(E^{\chi_D},1)L'(E^{\epsilon_M\chi_D},1)\ne0,\qquad
 \chi_D(389)=1 .                                                         \tag{2}
$$
The final condition is one of the signs in the summation. No unrestricted product-moment assertion with incompatible root numbers is needed. Fix seventeen distinct such $D$ for each center. Take $H$ cut out by $\epsilon_M\chi_D$. It is imaginary, $389$ splits in both $H$ and $M$, and $\epsilon_1\epsilon_2=\chi_D$. The three nontrivial twists have analytic ranks $1,1,0$. Gross–Zagier and Kolyvagin give the same algebraic ranks and finite usual primary groups on these three twists. Choose generators up to fixed finite indices $T_1,T_2$ in the two rank-one twist groups. We use their images on $E$ under the twist isomorphisms.

Over $M$ the quadratic character cutting out $L/M$ is the restriction of $\chi_D$. Over $H$ it is the restriction of $\epsilon_M$. Both are ring class characters: the pullback by ideal norm of each rational quadratic idèle character is trivial on the rational idèles inside the quadratic field, so it factors through a ring class group of sufficiently divisible conductor. Their conductors are prime to $389$, also directly from unramifiedness there. At their primitive ring class conductors the two Rankin series factor respectively as
$$
 L(E^{\epsilon_2},s)L(E^{\epsilon_1\epsilon_2},s),
 \qquad
 L(E^{\epsilon_1},s)L(E^{\epsilon_1\epsilon_2},s).
$$
The derivatives are nonzero by (2) and the choice of $M$. The genus projections of the actual Heegner points on $X_0(389)$ are nontorsion by [Cai–Chen–Liu, Theorem 1.1 and Section 2](https://arxiv.org/abs/1601.04415). The stated hypothesis there allows all split primes in the level and a character conductor prime to the level. Over $M$ the projected point lies in the sum of the $\epsilon_2$ and $\epsilon_1\epsilon_2$ point spaces over $L$. The latter has rank zero, so it spans exactly the $T_2$ line. Over $H$ it spans precisely $T_1$. This use of the original modular curve avoids imposing a split condition at every bad prime of the varying twisted curve.

Choose large ordinary $p$ split in all the indicated fields, the real quadratic twists, and $E[2]$. Completely split primes in these finitely many number fields have positive density. The supersingular primes of this non-CM curve have density zero by Serre's open-image theorem and Chebotarev. Full rational two-torsion in the reduction excludes $a_p=1$, and Hasse then excludes $a_p\equiv1\bmod p$ for large $p$. Remove the finite primes dividing the fixed old conductors, fixed point indices, class numbers, class groups at the fixed initial ring class conductors, and local exceptions. The usual split ordinary stabilization of the Heegner traces at conductors $c p^k$ produces compatible completed points. In detail, in the two-term trace recursion use $\alpha^{-k}(P_k-\alpha^{-1}P_{k-1})$ with $\alpha$ the unit root, and take the fixed genus character on the prime-to-$p$ torsion factor of the ring class tower. The two Frobenius terms in the first trace both act by $1$ because $p$ splits completely in $L$. The bottom scalar, apart from indices prime to $p$, is $(1-\alpha^{-1})^2$, a unit by nonanomalous reduction. This is the split recurrence of [Castella–Grossi–Lee–Skinner, Remark 4.1.3, formula (4.3)](https://web.math.ucsb.edu/~castella/Eisenstein.pdf). Equivalently one can trace to $L$ times the torsion-free layers and project the finite genus character there. Its order two and the fixed indices are units. One constant unit adjustment gives trace exactly a fixed primitive $T_2$, respectively $T_1$, at every depth.

In particular, these universal norms really live over the fixed field $L$. The first has zero trace from $L$ to $M$, and the second has zero trace from $L$ to $H$. Neither assertion supplies a nonzero rational point norm on $E/\mathbf Q$.

## Integral heights on all slopes

For the fixed center and leaf let $\lambda_1,\lambda_2$ be their anticyclotomic height functionals on $W$ with source $T_1,T_2$, respectively. First choose a center with $\lambda_1\ne0$. Among its seventeen leaves choose one for which $\lambda_2$ is nonzero on the line $\ker(\lambda_1|W_{\mathbf Q_p})$. Both choices follow from the [seventeen-point interpolation determinant](../notes/2026-12-14-seventeen-fixed-rank-one-twists-detect-every-marked-strict-line-by-an-actual-global-anticyclotomic-bockstein.md) and the [ordinary-cone comparison on all point columns](../notes/2026-12-14-crossed-heegner-point-traces-detect-the-actual-dihedral-invariant-torsor-in-the-kernel-of-its-own-height.md). The geometric determinant lemma applies to any elliptic curve. The two independent rational points specify the two independent extension classes of the split torus. The source twist points have independent projections since they belong to distinct quadratic characters. For each fixed $p$ the algebraic lifts lie in a common number field. The arbitrary $\mathbf C_p$-hyperplane only enters the local bound on an evaluation determinant of algebraic functions at these algebraic lifts. These arguments require neither CM nor a finiteness assertion on $E/\mathbf Q$. One may also start with any of the fixed centers whose row is already known to be nonzero.

The two infinite dihedral towers have intersection over the biquadratic base of $p$-power degree one. Indeed an intersection of their procyclic extensions would inherit the two distinct conjugation characters of $\operatorname{Gal}(L/\mathbf Q)$, and an element changing only one sign forces this common cyclic quotient to be killed by two. The degree-two base changes preserve primitiveness. For the integral symmetric ordinary height $h_{b,L}$ use the primitive homomorphism $b=x b_1+y b_2$. Pullback to $L$ multiplies the two old normalized heights by fixed nonzero factors from degree two and the coordinate choices; include these factors in the rows. For the two negative point vectors and the two rational ones in $W$, equivariance under $\operatorname{Gal}(L/\mathbf Q)$ gives exactly the cross block
$$
 B(x,y)=\operatorname{diag}(x,y)
 \begin{pmatrix}\lambda_1(Q_1)&\lambda_1(Q_2)\\
                 \lambda_2(Q_1)&\lambda_2(Q_2)\end{pmatrix}.
 \tag{3}
$$
The positive-positive and negative-negative blocks vanish, including the two distinct negative characters against each other. The fourth character $\epsilon_1\epsilon_2$ has no rational point space. Thus the point height has determinant $x^2y^2\det(B(1,1))^2$.

At the finite level $D_n$ the restriction of $b$ takes values in $p^n\mathbf Z_p$. The integral Selmer-complex connecting map is linear in the additive character. With its ordinary local plus submodules and local homotopies it is therefore divisible by $p^n$ there. The usual point Kummer lattices are ordinary throughout. At $p$ this follows from good ordinary nonanomalous reduction, persisting in a $p$-extension by residual invariants. At old primes away from $p$ remove the finitely many residual local torsion exceptions over $L$; their vanishing persists on these $p$-extensions. At the other primes the unramified ordinary prescription is compatible with trace. The integral projection formula gives
$$
 h_{b,L}(P,\operatorname{Tr}_{D_n/L}Q)
   =h_{b|_{D_n},D_n}(\operatorname{res}P,Q)\in p^n\mathbf Z_p .
 \tag{4}
$$
One can equivalently use the integral Poitou–Tate cup defining the height, restricting the integral cocycle $b$ before dividing by $p^n$. Formula (4) applies to all completed points on both sides. Since $p$ is odd, the four character idempotents of the fixed degree-four base are integral. The inverse matrix in (3) and its transpose lose at most $C+r$ digits, with $C$ independent of the slope and level. This proves the upper inclusion in (1). Tracing a rational bottom point proves the lower inclusion. If $x$ is a unit and $r=v_p(y)$, the initial $\min(n,r)$ layers coincide with those of the pure first tower. A genuine lift of $T_2$ there, viewed in $D_n$, has trace $p^{n-\min(n,r)}T_2$. The proof with the indices exchanged is identical.

## The remaining part of the usual Selmer group

In the full rational ordinary Selmer space over $L$ the same sign decomposition has trivial-character part $S=\operatorname{Sel}(E/\mathbf Q,V_pE)$, the two one-dimensional parts $\mathbf Q_pT_i$, and zero fourth part. This uses finite-group restriction and the rank-zero and rank-one theorems on the three twists. Let $\widetilde\lambda_i$ denote the actual heights against $T_i$ on $S$. The two rows are independent on its subspace $W_{\mathbf Q_p}$. Thus
$$
 U=\ker(\widetilde\lambda_1,\widetilde\lambda_2)\subset S,\qquad
 S=W_{\mathbf Q_p}\oplus U,\qquad
 U\xrightarrow{\ \sim\ }V_p\Sha(E/\mathbf Q).
 \tag{5}
$$
The sign rule giving (3) still applies on the full space. It shows that $U$ is exactly the radical for every $xy\ne0$.

For clarity the simultaneous lift uses the Selmer complex with ordinary local data. On the two-variable rational completion take logarithmic parameters $X,Y$; conjugation changes them by $\epsilon_1,\epsilon_2$. A specialization class lifts modulo $(X,Y)^2$ exactly when both Bocksteins vanish, since $(X,Y)/(X,Y)^2$ is their direct sum. Ordinary Poitou–Tate duality pairs these obstructions perfectly with ordinary degree one. At the good ordinary nonanomalous $p$ the extended Selmer space and the usual one agree; all local exceptional invariant terms vanish as above. Hence the common liftable subspace in degree one at this order is exactly $U$: the two individual radicals intersect in $U$, by (3) and their distinct surviving negative lines. For a vector of $U$ average a first-order lift by the four automorphisms to keep the complete lifted class invariant. In the small extension from the square-zero first-order quotient to $\mathbf Q_p[[X,Y]]/(X^2,Y^2)$ the kernel is the one-dimensional span of $XY$ with character $\epsilon_1\epsilon_2$. Its invariant obstruction group is the same fourth character of the bottom degree-two Selmer cohomology. By self-duality it vanishes because the $E^{\chi_D}$ Selmer space has rational dimension zero. Thus the simultaneous lift exists with the genuine mixed coefficient, including the ordinary local corrections.

For the preassigned kernel point $P^0$ of a center with $\lambda_1\ne0$, the menu gives $\lambda_2(P^0)\ne0$. The second height can now be tested with the genuine point norms from the center tower itself, using (4) or the crossed Cassels–Tate construction. Equation (5) locates every possible extra usual Selmer class off the actual point lattice and shows which pure quadratic obstructions can matter at the next order. The construction does not bound the dimension of $U$ or force a rational point norm in either pure direction.
