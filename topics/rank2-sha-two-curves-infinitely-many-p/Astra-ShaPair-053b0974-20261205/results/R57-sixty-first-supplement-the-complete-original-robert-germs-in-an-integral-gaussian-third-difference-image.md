# The complete original Robert germs in a common integral Gaussian third-difference image

This is a proved intermediate implication. It retains the two fixed Robert functions and the usual rational Tate–Shafarevich groups. It does not prove that either original germ fails the integral-image test at infinitely many study primes.

Put $K=\mathbf Q(i)$, $F=K(\sqrt{137},\sqrt{219})$ and $E:y^2=x^3-x$. Let $R_d\in K(\sqrt d)(E)^\times$, $d=137,219$, be the exact normalized rational Coleman units of 4ec5 R6, not new functions with the same distribution norms. Put
$$
 f_d=D_E\log R_d,\qquad D_E=\frac{d}{dz_E},\qquad dz_E=\frac{dx}{2y},
 \quad t=-x/y.
$$
These are the same even centered source germs as 93e R32–R33. Fix an old marking multiple $N$ divisible by all fixed conductor and dyadic orders. For a Gaussian integer $\alpha\equiv1\bmod N$ define
$$
 \Delta_\alpha v=[\alpha]^*v-v=v([\alpha]t)-v(t).
$$
The source, the endomorphism and the parameter in this definition are fixed algebraic objects. Enlarge a fixed finite set of excluded primes for the registered source comparisons.

## Statement

Let $p>3$ be outside those exclusions and let $\mathcal O$ contain the original coefficient completion, unramified at $p$. At a split Gaussian prime use its embedding $K\hookrightarrow\mathbf Q_p$; at an inert prime use $K_p=\mathbf Q_{p^2}$. Let $B$ be any finite set of Gaussian integers congruent to $1\bmod N$, prime to $p$, whose images generate
$$
 \mathbf Z_p^\times \quad\hbox{in the split case},\qquad
 \mathcal O_{K_p}^\times \quad\hbox{in the inert case}
$$
topologically. Write $B^{\le s}$ for all products of between one and $s$ members of $B$, with repetitions.

If the usual $\Sha(E_d/\mathbf Q)[p^\infty]$ is infinite, there are centered integral formal germs $V_{\alpha,d,p}\in t\mathcal O[[t]]$ such that
$$
 \boxed{\quad
 f_d=\sum_{\alpha\in B^{\le3}}\Delta_\alpha^3 V_{\alpha,d,p}.
 \quad}                                                        \tag{1}
$$
The same set of algebraic operators works for both original curves if both groups are infinite. No single characteristic-zero tuple $V_{\alpha,d,p}$ common to different $p$ is asserted. At an inert prime the same argument gives first differences unconditionally, and gives differences of any fixed order $s<p$ when the usual Selmer corank is at least $s+1$. At a split prime the registered argument gives second differences unconditionally and fourth differences under usual-primary infinity.

In particular this result is about the complete native formal germ. It is not only a statement about a selected tame moment or about the maximal ideal $(p,X,Y)$.

## The finite-pool algebra

For a local group $G=\mu_e\times\Gamma$, with $\Gamma\simeq\mathbf Z_p^h$, $h=1$ or $2$, put $\mathcal A=\mathcal O[[G]]$. Take $e=p-1$ or $p^2-1$ respectively, with the appropriate unramified scalars. In the trivial tame factor use the augmentation ideal $I=(X_1,\ldots,X_h)$. On the full algebra let
$$
 J_s(B)=\sum_{\alpha\in B^{\le s}}([\alpha]-1)^s\mathcal A.
$$
For $p>s$,
$$
 J_s(B)=I^s\mathcal A_{\mathbf1}\ \oplus\
                   \bigoplus_{\eta\ne\mathbf1}\mathcal A_\eta .       \tag{2}
$$
On any nontrivial tame character some member of $B$ has $\eta(\bar\alpha)\ne1$, so its difference is a unit. On the trivial factor the principal logarithm coordinates of the members of $B$ span $\mathbf Z_p^h$. For $h=1$ one of them is a unit coordinate; its difference is a unit times $X_1$, proving the assertion.

For $h=2$ select $\alpha,\beta\in B$ with independent linear terms modulo $p$. Denote these linear terms by $x,y$ after a linear change of coordinates. The members
$$
 \beta,\quad\alpha,\quad\alpha\beta,\quad\ldots,\quad
                         \alpha\beta^{s-1}
$$
belong to $B^{\le s}$. Their $s$th powers of differences have leading forms
$$
 y^s,\quad x^s,\quad (x+y)^s,\quad\ldots,\quad(x+(s-1)y)^s.
$$
They span the degree-$s$ forms over the residue field: subtract the $y^s$ coefficient and use the Vandermonde matrix on the $s$ distinct elements $0,\ldots,s-1$, together with the nonzero binomial coefficients $\binom{s}{j}$ for $p>s$. Thus $I^s=J_s(B)+(p,I)I^s$. Nakayama, applied to the finitely generated quotient $I^s/J_s(B)$ in this tame factor, proves (2). This argument uses powers of actual products of Gaussian endomorphisms; it does not replace a product difference by its linear term as an exact operator.

The same proof applies at the arithmetic point of the tautological character $\theta:G\to\mathcal O^\times$. Namely the algebra automorphism $[\gamma]\mapsto\theta(\gamma)[\gamma]$ changes the augmentation to that arithmetic point. Equivalently, use $[\alpha]/\alpha-1$ on the weight-one tame factor. The selected tame character is then $\omega$, and the other factors are units.

These algebras act continuously on the integral formal germ modules used below. On any finite $(p,t)$-adic quotient, sufficiently small principal units act trivially. Consequently power series in principal group differences converge in the $(p,t)$-adic topology. No denominators arise from an inverse of a group-algebra unit.

## The true arithmetic-point input at an inert prime

Let $r_d$ temporarily denote the usual $p^\infty$-Selmer corank of the original rational curve. For $E_{137}$, the mother arithmetic-point theorem at commit cba7a1b16f1f9059356c4a921b74eb0cdc061c3a proves that, in its actual free global chain model, the complete elliptic-unit vector on the $\omega$ branch satisfies
$
                  \mathbf g_d\in I_\psi^{\,r_d-1}\mathcal C^1.       \tag{3}
$
Here $\mathcal C^1$ is the free degree-one term, not an assertion that a chosen abstract generator of $H^1_{\rm Iw}$ is divisible in that module. Chain localization sends (3) into $I_\psi^{r_d-1}\mathscr U$ in the genuine local unit module.
Here the local action on Coleman units is pullback by $[\gamma]$ and the character of the arithmetic point is $\psi(\gamma)=\gamma$. The conjugate CM character is the specialized coefficient representation, not a replacement of this point by $\bar\psi$.

The same integral statement for $E_{219}$ follows directly from its registered global complex, actual elliptic-unit identity and usual local comparisons in 4ec5 R2, commit c80fb57f7d2b69bcb598e99595c49a762466a7ed. We give the extension of the argument. At $\psi$ the local finite line of the dual representation contains the nonzero local Kummer image of a rational nontorsion point. Local Tate duality and global reciprocity make every relaxed global arithmetic class finite at $p$. Away from $p$ the registered good and invariant-free bad conditions are the usual ones. Thus the relaxed specialized cohomology has dimension $r_d$. In a free global presentation with $G$ columns and $G-1$ rows, the specialized differential has rank $G-r_d$. Each maximal minor consequently vanishes to order at least $r_d-1$ at $\psi$ over the fraction field. Quotients by powers of $I_\psi$ are $\mathcal O$-torsion-free, being translated truncated two-variable power-series rings. The vanishing is therefore integral. The actual complete-conductor smoothed elliptic unit differs from the signed cofactor vector by a single Iwasawa unit, as proved in R2 §3. This proves (3) for 219 with no added constant or changed local condition.

Localization carries (3) into the actual norm-coherent local unit module. The latter is free of rank two on this tame branch; we retain both of its coordinates. Only after this membership do we apply the integral map
$$
 \mathcal L(u)=D_E\log\operatorname{Col}(u).
$$
On scalar-extended units this map is extended $\mathcal O$-linearly. Its image is integral in the original Néron formal parameter. Its equivariance is
$$
 \mathcal L([\alpha]u)=\alpha[\alpha]^*\mathcal L(u),\qquad
 \mathcal L\big(([\alpha]-\alpha)u\big)
                 =\alpha\Delta_\alpha\mathcal L(u).                 \tag{4}
$$
Thus the arithmetic-point ideal becomes the ordinary principal-group augmentation ideal acting on functions. We do not assert that $\mathcal L$ is injective on the scalar-extended rank-two unit module; no such assertion is needed.

There is also no unproved identification of the fixed rational source with an arbitrary elliptic unit. The complete logarithmic coefficients in 4ec5 R6 (8), (10), (12) give, for every index $n\equiv1\bmod(p^2-1)$, the actual relation
$$
 h_n(R_d)=-\frac16\,\frac{(\sqrt d/\mathfrak f_d)^n}
                              {u_d^2-u_d^n}\,h_n(g_d).              \tag{5}
$$
The coordinates in that source include their displayed fixed differential unit. Such a unit is carried unchanged through (4). Formula (5) at $n>1$ is its complete primitive value formula, not a comparison of merely leading valuations. At $n=1$ both sides vanish by the registered arithmetic-point vanishing and the centered original germ. On the selected branch, (5) is exactly pullback by the local unit $\sqrt d/\mathfrak f_d$, multiplication by $-1/6$, and the inverse of the operator $u_d^2-[u_d]$. The latter is a group-algebra unit after excluding the fixed primes dividing $u_d(u_d-1)$. All these operations commute with the Gaussian action and preserve the augmentation-ideal image. The strict formal identifications and the fixed differential scalings are integral units, as established in R2 §4 and the original source comparison.

Differentiating the $\omega$ tame projection on units is the trivial tame projection on functions: the chain rule factor $\delta$ cancels the character factor $\omega(\delta)^{-1}$. It follows from (3)–(5) that the trivial tame part of the complete $f_d$ belongs to $I^{r_d-1}\mathcal O[[t]]$. Its other tame parts need no arithmetic assertion; by (2) the cube ideal is already the whole algebra on each of them. Hence, if $r_d\ge4$, (2) proves (1). Taking $s=1$ and $r_d\ge2$ proves the unconditional assertion. Subtracting the constant of each preimage centers it without changing any difference.

For sufficiently large $p$, the usual Selmer group is cofinitely generated, and the rational rank is two. If its usual Tate–Shafarevich primary is infinite, its divisible corank is positive. The unconditional $p$-parity theorem over $\mathbf Q$, with root number $+1$, makes the total corank even, hence at least four. This is the required hypothesis $r_d\ge4$; it does not claim that a finite primary must have a nonzero tested coefficient.

## The split-prime input uses the same operators

The proof of 93e R32 applies to arbitrary Gaussian units in the chosen split completion, not just rational integers. Explicitly the original unit-restricted Amice measure has trivial-Teichmüller Mellin order at least two, and at least four under usual-primary infinity. Convolution by $[\alpha]$, for the image of a Gaussian $\alpha$ in $\mathbf Z_p^\times$, is the multiplicative pushforward $x\mapsto\alpha x$. Under the fixed integral ordinary formal isomorphism its Amice transform is precomposition by the actual formal endomorphism $[\alpha]$. Thus (2) with $h=1$ supplies integral difference preimages for the unit-restricted original germ, for $s=2$ unconditionally or $s=3,4$ under the stated hypothesis.

To recover the full germ use exactly the registered distribution relation
$$
 f_d^\times=f_d-v f_d\circ[\pi],\qquad
                       v=\chi_d(p)/\bar\pi\in\mathcal O^\times.
$$
All $\Delta_\alpha$ commute with $[\pi]$. Given centered integral preimages $W_\alpha$ for $f_d^\times$, the series
$$
 V_\alpha=\sum_{j\ge0}v^j W_\alpha\circ[\pi^j]
$$
converges coefficientwise, is integral and telescopes to the desired decomposition of $f_d$. For each fixed positive degree, the coefficients of $[\pi^j]$ tend to zero; this is the same formal-multiplicative binomial argument as R32. The normalized source and the exact old distribution relation are unchanged. This proves (1) also in the split case, at each chosen place over $p$.

## A global finite-jet test with the local-unit restriction retained

Let $A=\mathcal O_F[S^{-1}]$ for a fixed finite set of rational primes containing all the old exclusions and denominators of the two rational source functions. Put $V_H=tA[t]/t^{H+1}$. For a place $v\mid p$, $p\notin S$, define
$$
 M_{H,v}=
 \sum_{\substack{\alpha\in\mathbf Z[i],\ \alpha\equiv1\bmod N\\
                         p\nmid N_{K/\mathbf Q}\alpha}}
       \Delta_\alpha^3(V_H\otimes_A\mathcal O_v),
 \qquad
 \mathcal M_H=\{v_0\in V_H:(v_0)_v\in M_{H,v}
                         \text{ for every }v\nmid S\}.              \tag{6}
$$
The unit condition in (6) is essential. The unrestricted global sum over all Gaussian integers would equal $V_H$ unconditionally: at each $p\nmid N$ one could choose $\alpha\equiv1\bmod N$ with $p\mid\alpha$, making $\Delta_\alpha^3$ triangular with unit diagonal on positive-degree jets. Such a global sum would yield no obstruction. Formula (6) is an intersection of the genuine local unit images and does not assert one common global tuple of preimages.

We make (6) a finite integral test, with an explicit bound. Put
$$
 q_p=\begin{cases}p,&p\text{ splits in }K,\\p^2,&p\text{ is inert in }K,\end{cases}
 \qquad
 B_{H,p}=3\sum_{a\ge0}\left\lfloor
                       \frac{H}{p^a(q_p-1)}\right\rfloor .
$$
Then
$$
 \operatorname{length}_{\mathcal O_v}
       ((V_H\otimes\mathcal O_v)/M_{H,v})\le B_{H,p}.                 \tag{7}
$$
Indeed $\Delta_\alpha^3(t^n)$ begins with $(\alpha^n-1)^3t^n$ and has no lower term. If $q_p-1\nmid n$, choose a local unit whose residue has nontrivial $n$th power. If $q_p-1\mid n$, choose a principal unit with logarithm of valuation exactly one. The least possible $p$-valuation of $\alpha^n-1$ is then $1+v_p(n)$. Such choices can be approximated by Gaussian integers in the old ray; at split primes impose a unit also at the other Gaussian place by the Chinese remainder theorem. Use the corresponding column for each $1\le n\le H$. The resulting triangular matrix has determinant valuation at most
$$
 3\sum_{\substack{1\le n\le H\\q_p-1\mid n}}(1+v_p(n))
 =B_{H,p}.
$$
Its image is contained in $M_{H,v}$, proving (7). In particular $M_{H,v}$ is the whole jet space whenever $q_p-1>H$. Only split $p\le H+1$ and inert $p\le\sqrt{H+1}$ can occur in the quotient in (6).

For completeness, each remaining local image has a concrete finite Gaussian generating pool. For every unit residue class $\beta\in(\mathbf Z[i]/p)^\times$ choose $\alpha_\beta\equiv1\bmod N$, $\alpha_\beta\equiv\beta\bmod p$. The matrices
$$
 \Delta_{\alpha_\beta+pN(a+ib)}^3,\qquad
                  a,b\ge0,\quad a+b\le3H                         \tag{8}
$$
generate the same image as all the allowed Gaussian operators at $v$. To see this, the coefficient of $t^n$ in $([\alpha]t)^j$ is a polynomial in $\alpha$ of degree at most $n$: expand the formal identity $[\alpha]t=\exp_E(\alpha\log_E(t))$. Hence the matrix of
$$
 \Delta_\alpha^3=[\alpha^3]^*-3[\alpha^2]^*+3[\alpha]^*-1
$$
on $V_H$ is polynomial in $\alpha$ of degree at most $3H$. On the residue class $\alpha=\alpha_\beta+pN(a+ib)$ this is a matrix-valued polynomial in $a,b$ of total degree at most $3H$. Its two-variable Newton expansion uses
$\binom a r\binom b s$, $r+s\le3H$. Its finite-difference coefficients are integral linear combinations of the values in (8). Generalized binomial coefficients are integers for all integers $a,b$, including negative ones. Therefore every Gaussian value in the residue class is an integral combination of (8). Conversely (8) consists of genuine local-unit operators. This proves the claim without an integral logarithm-coordinate change.

All the matrices in (8) are expansions of actual algebraic endomorphisms. By (7) their image can be tested modulo $p^{B_{H,p}}$, with the zero-bound cases omitted. Thus $\mathcal M_H$ is a finite-index $A$-lattice defined by finitely many explicit congruences. For example
$$
 D_H V_H\subseteq\mathcal M_H,\qquad
                   D_H=\prod_{p\notin S}p^{B_{H,p}}.               \tag{9}
$$
The product is finite. Its size satisfies
$$
 \log D_H\le \frac32H\log H+O_S(H).                                \tag{10}
$$
For split primes the $a=0$ part is bounded by
$3H\sum_{p\le H+1,\ p\equiv1\bmod4}\log p/(p-1)
=\frac32H\log H+O(H)$, using the fixed-progression prime number theorem and partial summation. The $a\ge1$ part is $O(H)$ by convergence of the sums with an extra factor $p^{-1}$. All inert-prime terms are $O(H)$ since $\sum_p\log p/(p^2-1)$ converges. This is an upper bound for the explicitly glued integral test; it does not replace any single-dilation minor's denominator.

If both original usual primaries are infinite for every $p\notin S$, then
$$
                         f_{137,H},\,f_{219,H}\in\mathcal M_H
                         \qquad\hbox{for every }H.                 \tag{11}
$$
At each such place choose an old-ray Gaussian pool which generates the required local unit group. Density follows from the Chinese remainder theorem; the full tame reduction and the principal units modulo $p^2$ are finite conditions ensuring topological generation. Products remain local units. The local result (1), truncated at $H$, gives the required membership in $M_{H,v}$, proving (11).

Unbounded prime support of the actual classes of $f_{137,H},f_{219,H}$ in $V_H/\mathcal M_H$ would therefore be sufficient for the first target. Neither (7) nor (10) proves this support: those bounds apply to the whole test quotient, while the actual classes might vanish or be supported at a fixed set of primes. A common global tuple of formal preimages, a height estimate for such a tuple, and an archimedean contradiction have not been supplied. The fixed original numerators remain essential throughout.

## Registered sources

- 4ec5 R6, 119d0638ea05bfd790c5c394cc003e88db9a684e, the fixed rational units, literal Coleman norms, and the exact original coefficient comparison (8), (10), (12).
- Mother R1082 arithmetic-point Taylor theorem, cba7a1b16f1f9059356c4a921b74eb0cdc061c3a, especially the complete integral $I_\psi^{r-1}$ statement before the one-variable sampling.
- 4ec5 R2, c80fb57f7d2b69bcb598e99595c49a762466a7ed, the actual E219 global complex, common elliptic-unit cofactor identity, strict local frame and usual Kummer conditions.
- 93e R32, 46fab499cfa58a69cb87482e519ea0d18d93b64f, the original ordinary Amice measure, full-germ reconstruction and common-dilation convention; its rational small-pool density assertion is not asserted here for a Gaussian pool.
