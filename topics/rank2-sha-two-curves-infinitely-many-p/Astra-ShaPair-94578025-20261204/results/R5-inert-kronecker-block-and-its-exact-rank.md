# The full inert Kronecker array modulo $p$ and its exact rank on the first $p^2$ indices

**Proved intermediate result.** For $d=137,219$ use exactly the kernel $H(u,z)$ of [R70, (1)](../../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md). Put $h_{k,l}=\partial_u^k\partial_z^lH(0,0)$. For $k>0$ these are the original raw $S_{k,l,d}$, whereas $h_{0,l}=\partial^lf_d(0)$ is an added row; $S_{0,l,d}=0$. For every sufficiently large inert prime $p$, reduce at a good place over $p$ and extend the residue field to $\kappa=\overline{\mathbf F}_p$. The augmented matrix $(h_{k,l})_{0\le k,l<p^2}$ has rank exactly $(p-1)^2$. After deleting row zero the genuine $(p^2-1)\times p^2$ array still has rank $(p-1)^2$, with cokernel dimension $2p-2$ and kernel dimension $2p-1$. Restoring the identically zero raw row leaves that rank unchanged.

## Integral functions and the two derivative recurrences

Write $V$ for the fiber coordinate in the complex presentation of $E^\natural$ as the quotient by $(\lambda,c\bar\lambda)$. The functions
$$
 H_k(z,V)=\left.\partial_u^k(e^{-uV}H(u,z))\right|_{u=0}
$$
descend by the translation law for $H$. As in the ruled-surface argument of R70 they are rational functions with simple poles at most on the marked fibers and a pole of order at most $k$ on the infinity section. They are defined over a number field independent of $k$: in the rational zeta chart the coordinate is $U=\zeta(z)-V$ and at the identity the regular chart is $U-1/t$, $t=-x/y$. The series of $\zeta(z)-1/t$ has algebraic coefficients, as do $z=z(t)$ and all the $h_{k,l}$ by R68 and the definition of $f_d$. Thus the formal germ of $H_k$ at the identity of the surface is over the fixed marking field. A section of the stated bounded-pole linear system is determined by finitely many of its germ coefficients (the space of sections is finite dimensional and the full germ is injective). Linear algebra in a marking-field basis of that linear system descends the section.

Here integrality must hold independently of $k$. Remove the finitely many bad places for the fixed marked good model and bases in the [R69 integrality supplement](../../Astra-TwoSha-421b40c0-20261203/results/R69-supplement-integrality-of-the-original-raw-kronecker-array-at-all-good-primes.md). For a torsion point $P$ of order prime to $p$ and to the fixed mark order $N$, of order $>1$, its canonical torsion lift has $V_P=c\bar P$ in the chosen lift of $P$ to the plane. At $(P,V_P)$ the kernel for $H_k$ is the sum of the translated theta functions for $P-T$ with original weights $r_T$. Formula (2) and the integral torsion specialization (3) in that supplement, with $x=P$ and $l=0$, give integral values of $H_k(P,V_P)$ for $k>0$. The common sign and fixed de Rham basis ratio are units at the good places. For $k=0$ use the original integral rational logarithmic derivative $f_d$, with its tame poles removed. No bound depending on the torsion order is used at a prime not dividing that order. In particular every lower $H_j$ with $j\le k$ has the same property. For every integral vertical shift $y$, including over any finite unramified extension, the binomial expansion then gives integral $H_k(P,V_P+y)$. The lifts themselves are integral: the torsor point above $P$ is corrected by dividing its torsion-multiple discrepancy by the invertible torsion order, as in [R14](../../Astra-2Sha-a091f83b-20261203/results/R14-fixed-characteristic-zero-functions-for-all-marked-cartier-polynomials.md).

These reductions are Zariski dense in the open special fiber of $E^\natural$ away from the tame marks. Prime-to-$Np$ torsion specializes to an infinite set of base points by étaleness, and all the integral shifts over finite unramified extensions give the entire geometric additive fiber at each such point. The open model is smooth and its special fiber is integral. If the rational function had a pole along that fiber, multiplication by a positive power of a uniformizer would give a generically nonzero reduction; away from the removed horizontal divisors the multiple would be regular by normality. Its vanishing on this dense set of reductions is impossible. Thus $H_k$ is regular integrally on that open model, for all $k$ with the same good-prime exceptions.

The horizontal invariant derivation $\mathcal D$ is $\partial_z$ at fixed $V$, and in the rational chart is $D-x\partial_U$ with $D=d/\omega$ on $E$. In particular $\partial_U H_k=kH_{k-1}$: the sign is positive because $V=\zeta-U$. At a good inert prime the reduced $D^p$ is zero on $E$, and $D^{p-1}x=-\eta_p$ for $\eta_p\in\mathbf F_p^\times$ as computed in R14, section on the special fiber. The $p$th power of $\mathcal D$ is a derivation in characteristic $p$; on $U$ it takes value $-D^{p-1}x=\eta_p$. Therefore $\mathcal D^p=\eta_p\partial_U$ there. Applying this integral operation and evaluating at the identity yields
$$
 h_{k,l+p}=\eta_p k h_{k-1,l}\pmod p .                             \tag{1}
$$
A term with coefficient zero at a boundary is taken as zero. For the transposed recurrence R70, (4), gives
$$
 C_{k+l}h_{k,l}=\frac{\alpha^{l+1}}{\bar\alpha^k}h_{l,k},
 \quad C_m=-2id(1+i^{-1-m}),\qquad \alpha=-2d(1+i).
$$
When $m$ is even, $C_m$ is a unit at the study prime. All odd total degrees vanish since the original divisor is antisymmetric and simultaneous negation of the two kernel arguments preserves $H$. Using (1) after transposition, $C_{k+l+p}=C_{k+l-1}$, and $\bar\alpha^p=\alpha\bmod p$ proves the second identity
$$
 h_{k+p,l}=\eta_p l h_{k,l-1}\pmod p.                              \tag{2}
$$
For $l=0$ the use of (1) on the transposed index gives zero directly. The analogous convention applies for $k=0$ in (1).

## Identification with multiplication in the truncated polynomial ring

Write $k=a+pi$, $l=b+pj$, with all four digits in $[0,p-1]$. Repeating (1) $j$ times gives zero if $j>a$ (including the boundary $k=0$). Otherwise it gives the factor $\eta_p^j(a)_j$ and an entry in column $b$. Repeating (2) $i$ times now gives zero if $i>b$, and otherwise
$$
 h_{a+pi,b+pj}=\eta_p^{i+j}(a)_j(b)_i h_{a-j,b-i}\pmod p.          \tag{3}
$$
The falling factorials are read in $\kappa$. Define
$$
 T=\kappa[X,Y]/(X^p,Y^p),\qquad
 G=\sum_{r,s=0}^{p-1}\frac{h_{r,s}}{r!s!}X^rY^s\in T .
$$
Divide row $k$ by $a!\eta_p^i$ and column $l$ by $b!\eta_p^j$, all units. Relabel rows by monomials $X^aY^{p-1-i}$ and columns by $X^jY^{p-1-b}$. Formula (3) is precisely the matrix of multiplication by $G$ on $T$.

## The quadratic part and the deleted row

The polynomial $G$ has zero constant and linear terms: $h_{0,0}=f_d(0)=0$ for both target curves and odd degrees vanish. Its degree-two part is
$$
 Q(X,Y)=\tfrac12 h_{2,0}X^2+h_{1,1}XY+\tfrac12 h_{0,2}Y^2 .
$$
In characteristic zero $h_{0,2}=f_d''(0)\ne0$. Indeed by the original marked principal divisor in [R17](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md), differentiating twice the zeta expansion of $f_d$ gives a nonzero fixed scalar times the sum of $(P_{d,u}+\lambda)^{-3}$ with the primary Jacobi weights. This equals a nonzero scalar times $L(\bar\psi_d^3,3)$ by [R3, Exact weight](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md), in the absolutely convergent nonvanishing Euler-product range. The Gaussian reciprocity just above (2) with $(k,l)=(2,0)$ gives
$$
       h_{2,0}=\frac{h_{0,2}}{i\bar\alpha^2}=\frac{h_{0,2}}{8d^2}.
$$
R68 places $h_{1,1}=S_{1,1,d}$ and $h_{2,0}=S_{2,0,d}$ in $\sqrt d\,\mathbf Q(i)$. Thus $h_{1,1}/h_{0,2}\in\mathbf Q(i)$ and its square cannot equal $1/(8d^2)$, whose square roots do not belong to $\mathbf Q(i)$. Consequently $Q$ splits into distinct linear forms over $\kappa$ for every sufficiently large inert $p$, and neither factor is $Y$.

In $\kappa[[X,Y]]$, $G$ is a unit times a product of two regular parameters $A,B$ with these distinct linear parts. Explicitly, after a linear change its leading quadratic term is $uv$. To absorb a homogeneous error of degree $m\ge3$ in a product of two series starting with $u,v$, express that error as $uP_{m-1}+vQ_{m-1}$ and add the two corrections to the opposite factors. Repetition converges formally and their independent linear parts make them regular parameters. In characteristic $p$ the ideal $(X^p,Y^p)$ equals $(A^p,B^p)$: each $p$th power in the maximal ideal lies in the first ideal, and the inverse change proves the other inclusion. The cokernel of multiplication by $G$ on $T$ consequently has basis $1,A,\ldots,A^{p-1},B,\ldots,B^{p-1}$ and dimension $2p-1$. The rank is $(p-1)^2$.

Deleting row $k=0$ projects the target modulo the coordinate line $\kappa Y^{p-1}$. This line meets $GT$ trivially. Indeed on a smooth branch transverse to $Y=0$ the restriction of $Y$ has order one. In its quotient by $(A^p,B^p)$, $Y^{p-1}$ is nonzero while $G$ vanishes. Thus the rank survives deletion, proving all dimension claims.

For scale, over the unramified local integer ring the reduction of the *genuine rectangular* matrix modulo $p^4$ has cokernel length at most $4(2p-2)$, since each of its $2p-2$ residual cokernel generators costs at most four in this truncated ring. This remains true with a free characteristic-zero summand before reduction, and places no upper bound on unrestricted positive elementary-divisor exponents. The entries with $k=l=j(p+1)$, $0\le j<p$, reduce by (3) to $(j!)^2\eta_p^{2j}h_{0,0}=0$. They occupy only the $p$ positions with labels $(j,p-1-j)$ on both sides of the permuted block. The full rank calculation is unconditional; a change at those entries modulo higher powers has not been shown to force an excess in the asymptotic determinant of R4.
