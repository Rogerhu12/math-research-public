# All tame transfer tests for the affine obstruction and the long elementary divisors of a single ray class group

Use the fixed curve $E:y^2=x^3+225$, point $R=(-6,3)$ and field $K=\mathbf Q(\sqrt{-3})$. Let $b$ be the usual $p$-primary corank over $\mathbf Q$, $N=p^n$ and $C_n=\mathbf Z/N$. The [conjugate-column comparison](2026-12-09-the-conjugate-first-column-and-two-local-unit-pairings-on-the-field-of-a-single-division-point.md) constructs free strict multiplicative classes over a single point field. We give a finite ray class test at a specified modulus and complete the evaluation of the decomposable obstruction on arbitrary strict inputs, including those with a nonzero same-character cup.

## A finite modulus and a count of cyclic factors

For ordinary $p$ sufficiently large and split completely in $K(E[2])$, let $Y$ be either field in (4) of the conjugate-column comparison. Thus $Y$ has degree $p^n$ over $K$. At sufficiently large inert $p$ use $Y=K(R_n)$ of degree $p^{2n}$ over $K$. In both cases put $d=[Y:K]=r_2(Y)$. If $C$ is a finite abelian group, set $t_n(C)=\dim_{\mathbf F_p}(p^{n-1}C/p^nC)$, the number of its cyclic $p$-primary factors of order at least $p^n$. Then
$$
             t_n\!\left(\operatorname{Cl}_{p^{\,n+1}\mathcal O_Y}(Y)\right)
                  \ \ge\ 1+d+\max(b-1,0).                          \tag{1}
$$
In particular a count of $1+d$ at even one $n$ for one of these actual fields implies $b=0$, since $b$ is even. This statement asks for the count of long factors of a single ray class group. It needs no prior Leopoldt assumption on the field.

For the proof let $A_Y$ be the Galois group of the maximal abelian pro-$p$ extension of $Y$ unramified outside $p$, $\delta_Y$ its Leopoldt defect and $\mathcal T_Y$ the finite torsion subgroup of $A_Y$. Global class field theory gives $\operatorname{rank}_{\mathbf Z_p}A_Y=1+d+\delta_Y$. Write $G_{Y,p}$ for the full Galois group unramified outside $p$ and infinity. Then $H^2(G_{Y,p},\mathbf Z_p)$ has rank $\delta_Y$ by the global Euler characteristic. Its torsion subgroup is the Pontryagin dual of $\mathcal T_Y$: apply the coefficient sequence $\mathbf Z_p\to\mathbf Q_p\to\mathbf Q_p/\mathbf Z_p$ in degrees one and two, using $H^1(G_{Y,p},\mathbf Q_p/\mathbf Z_p)=\operatorname{Hom}_{\rm cts}(A_Y,\mathbf Q_p/\mathbf Z_p)$, whose maximal divisible subgroup is exactly the image of rational characters. Cohomological dimension two, including the inverse-limit statement for $\mathbf Z_p$, gives $H^2(G_{Y,p},C_n)=H^2(G_{Y,p},\mathbf Z_p)/N$. The finite-coefficient groups are finite so that no derived inverse-limit term in degree three intervenes.

Strict multiplicative classes in the conjugate-column comparison are locally trivial at the old primes. They are therefore unramified outside $p$ and still strictly zero at the primes above $p$. For $b\ge1$ their free $C_n^{\,b-1}$ in ordinary degree one over $Y$ lifts to $H^1_c(G_{Y,p},\mu_N)$ by projectivity over $C_n$ and the compact localization sequence. In the inert case tensoring the underlying Kummer group with the unramified free quadratic $S_n$ does not alter its number of cyclic factors of full length if counted over $S_n$; this follows directly from elementary divisors. Perfect compact duality now gives a free quotient of rank $b-1$ of $H^2(G_{Y,p},C_n)$. Thus
$$
                     \delta_Y+t_n(\mathcal T_Y)\ \ge\ b-1.           \tag{2}
$$
For $b=0$ the left side is nonnegative. These applications of duality and the Euler characteristic use full restricted Galois cohomology. [Milne, *Arithmetic Duality Theorems*, Chapters I and II](https://www.jmilne.org/math/Books/ADTnot.pdf).

For every completion $Y_w$ above $p$, the subgroup $1+p^{n+1}\mathcal O_{Y_w}$ consists of $N$th powers of units. In fact $\log(1+p^{n+1}a)/p^n\in p\mathcal O_{Y_w}$, where the exponential converges for odd $p$, independently of the ramification index. Thus class field theory at modulus $p^{n+1}\mathcal O_Y$ gives
$$
 A_Y/p^n A_Y\simeq
   \operatorname{Cl}_{p^{\,n+1}\mathcal O_Y}(Y)/p^n
             \operatorname{Cl}_{p^{\,n+1}\mathcal O_Y}(Y).
$$
Counting its factors of order $p^n$ proves (1) and the exact excess over $1+d$ is $\delta_Y+t_n(\mathcal T_Y)$. In particular $p$-rationality of a tested field suffices, in the sense of [Gras, Theorem 1.2](https://pmb.centre-mersenne.org/article/PMB_2019___2_29_0.pdf). The fields here are nonnormal single-point fields of a specified curve, with affine normal closures. The usual ascent of $p$-rationality in a $p$-extension of a $p$-rational base does not itself give the count in (1).

## Integral transfer in the three relevant characters

For the rest take $p$ inert. Put $S_n=\mathcal O_{K_p}/N$, $\alpha=\alpha_n$, $\bar\alpha=\alpha_n^c$, $\nu=\bar\alpha/\alpha$ and $V=K(E[N])$. Use the original set $\Sigma$ over $2,3,5,p$ and infinity. Characters of $\operatorname{Gal}(V/K)=S_n^\times$ will also denote their inflations. For $B=1,\nu,\bar\nu$ fix the basis of $S_n(B)$ over $V$. Shapiro followed by the coefficient map
$$
    S_n[S_n^\times]\longrightarrow S_n(B),\qquad [g]\longmapsto B(g),
                                                                         \tag{3}
$$
is transfer of the scalar input multiplied by the chosen basis. The three maps together surject:
$$
 H^1(V,C_n)\otimes_{C_n} S_n\longrightarrow
 H^1(K,S_n)\ \oplus\ H^1(K,S_n(\nu))\ \oplus\ H^1(K,S_n(\bar\nu)).
                                                                         \tag{4}
$$
This claim includes all finite levels, with no division by a wild group order.

Indeed let $\Delta=\mu_{p^2-1}$. The three tame characters are distinct; the two ratios have inverse characters of order $p+1$. In the convention of (3), use $\frac1{|\Delta|}\sum_{t\in\Delta}B(t)^{-1}[t]$. The corresponding direct summand maps onto $S_n(B)$, the other two summands map to zero in that coordinate, and all composition factors in the kernel are the residual character $B_1$. This follows since the remaining group is a $p$-group, using its nilpotent augmentation ideal in characteristic $p$. For $\nu_1,\bar\nu_1$, $H^2(K,S_1(B_1))=0$ by the two integral adjoint vanishings, local invariants, and global duality in [the marked Heisenberg comparison](2026-12-09-a-marked-heisenberg-quotient-of-the-unramified-tower-and-the-square-of-the-original-cm-character.md). For the trivial residual character, strict Kummer cohomology over $K$ is zero, and the local $\mu_p$ invariants vanish at every finite member of $\Sigma$, giving the same result. Dévissage gives $H^2$ zero on the kernel of each evaluation (3). The long exact sequence proves (4). The two ratio targets are free of $S_n$-rank one, and the trivial target has rank two by class field theory.

For $y\in H_c^1(K,S_n(\alpha))$ write $r(g)=gR_n-R_n$ in the CM basis. Fix any primitive $Q\in E[N]$, let $u_Q$ be the compact multiplicative Weil coordinate of $y|_V$, and let $\chi_c=\operatorname{Tr}_{S_n/C_n}(c r)|_{G_V}$. Then
$$
 \langle u_Q,\chi_c\smile\eta\rangle_V=0\
       \text{ for every }c\in S_n,\ \eta\in H^1(V,C_n)
 \quad\Longleftrightarrow\quad
 r\smile y=0\quad\text{and}\quad \bar r\smile y=0
                          \ \text{in their compact groups over }K.     \tag{5}
$$
These are one and two $S_n$ coordinates respectively. To see this, identify $\mu_N\otimes S_n$ through the chosen basis, and write the coordinate for $Q$ as $\operatorname{Tr}(b_Q y)$ with $b_Q$ a unit. Expanding both traces in the cup gives a term for $y\smile r$ with coefficient $b_Qc$, one for $y\smile\bar r$ with coefficient $b_Q\bar c$, and their coefficient conjugates. The first coefficient line is $\alpha^2$, whose Hom into the cyclotomic line is $\nu$; the conjugate line gives $\bar\nu$. The other two terms already have cyclotomic coefficient and give the trivial-character transfer. The projection formula pairs these compact cups with precisely the three coordinates in (4). Vanishing on integral scalar $\eta$ is equivalent to vanishing after the free scalar extension. Surjectivity (4) and compact duality isolate the first cup by testing the $\nu$ coordinate alone. For the trivial coordinate the two conjugate terms give the trace of $b_Q\bar c$ times the mixed cup pairing. Varying $c$ and using the perfect trace pairing isolates the mixed cup. This proves (5) in both directions with the usual sign for interchanging degree-one factors. In particular for $b>2$ a saturated submodule of the original strict lattice of rank at least $b-2$ annihilates all these decomposables at every level, by taking both compact cups integrally.

If $\eta$ is unramified at the unique prime over $p$ in $V$, all the left pairings of (5) already vanish for every $y$. For the trivial transfer, the mixed compact class is represented by a principal unit at $p$ by (2) of the conjugate-column comparison. It pairs trivially with the restricted unramified character. For either ratio transfer, restrict again over $V_w$ at $w\mid p$. The Mackey sum of conjugates of the original unramified local character remains unramified. Its values must transform according to the ratio character, which has nontrivial tame inertia, while inertia acts trivially on unramified homomorphisms. Its restriction therefore vanishes. Inflation–restriction descends this vanishing at $K_p$, since the abelian local linear group contains a central element with $B-1$ invertible. At $2,3,5$ the entire local $H^1(K_v,S_n(B))$ vanishes by the local Euler characteristic, since $B$ and its Tate dual have no residual invariants. The transferred class is thus strict over $K$ and vanishes by the same adjoint Selmer result. This includes every ordinary ideal class character of $V$.

The remaining mixed term of the Hochschild–Serre filtration can contain classes other than these decomposable products. Neither their integral transfer nor the upper bound $t_n\le d+1$ for one field on infinitely many study primes follows from (1)–(5).
