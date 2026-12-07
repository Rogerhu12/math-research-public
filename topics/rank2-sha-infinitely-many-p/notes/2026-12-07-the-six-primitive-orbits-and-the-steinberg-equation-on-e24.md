# The six primitive orbits on the rank-two $E_{24}$ model

On $E':y'^2=x'^3-648$ put $W=y'^2/x'^3$, $K=\mathbf Q(\sqrt{-3})$, $\omega=(-1+\sqrt{-3})/2$ and $\epsilon=-\omega^2$. Let $\mathcal P$ be the positive orbit of $432$ primitive $72$-division points constructed in [the rational-unit proof, (3)–(4)](2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). Its six rotations $S_j=[\epsilon^j]\mathcal P$ are disjoint. They are the six $K$-Galois orbits in the primitive set. Indeed $\mathcal P$ is transitive over $\mathbf Q$ and has a real member, so adjoining the imaginary quadratic $K$ does not change its degree; rotations are defined over $K$.

The positive product
$$
 U_0(P)=\prod_{T\in\mathcal P}W(P-T)\in\mathbf Q(E')
$$
retains all six characters. Two statements below determine its complete scalar and exclude an entire class of attempts to couple these characters through the Steinberg equation. The finite-field computation is an exact certificate about functions in characteristic zero.

## The six multiplicities and the scalar

Write $[S_j]$ for the divisor consisting of all $432$ points once. In order $j=0,\ldots,5$, the orders of $U_0$ are
$$
 d=(2,0,-3,4,-3,0).
 \tag{1}
$$
In fact $\operatorname{div} W=2[E'[2]]-3[E'[\delta]]+[O]$, $\delta=\sqrt{-3}$. On the four top lifts above a dyadic mark the two possible signs occur twice each. On the three top lifts above a ternary mark the three cubic phases occur once each. This is the original primitive $w$ of [the $36$-mark computation](2026-12-07-the-native-six-torsion-lame-sum-for-e24.md). Convolution against the orbit $\mathcal P$ gives a contribution $4$ on $S_0,S_3$, a contribution $-3$ on $S_0,S_2,S_4$ and a contribution $1$ on $S_0$. Addition of a point from either kernel preserves primitivity. This proves (1) on the whole curve.

The circulant divisor map on the six rotations, with reversal of the column convention if necessary, has eigenvalues
$$
 \lambda_k=2+4(-1)^k-3(\omega^k+\omega^{-k})
       =(0,1,9,-8,9,1)_k.                                         \tag{2}
$$
The powers specifying the original unit $U$ in the rational-unit proof are $m=(2,1,-1,-2,-1,1)$. Its product formula (8) gives
$$
 U(P)=\prod_{j=0}^5 U_0([\epsilon^j]P)^{m_j}.
$$
The Fourier transform of $m$ equals $6$ at characters $1,5$ and $0$ elsewhere. In particular the complete native $1,p$ tame logarithmic projections of $U$ at an inert $p>7$ are exactly six times those of $U_0$. This is an equality before any truncation.

For $c=(27/16)^6$ the norm of $W$ through $[2\delta]$ is the **constant** $c$. Indeed, in the quotient coordinate $w=W$ the two maps are
$$
 L_2(w)=(8w^2-36w+27)^2/(9-8w)^3,\qquad
 L_\delta(w)=w(8w-9)^2/(4w-3)^3.
$$
Taking the product of the preimages of $w$ under $L_2$ gives $729(1-w)/64$; taking the product of $1-z$ over the preimages $z$ under $L_\delta$ gives $1/64$. These are the elliptic isogeny norms because a generic quotient fibre is free under $\mu_6$. The primitive $72$-marks form $216$ complete fibres of $[2\delta]$. At $O$ all rotations of $U_0$ coincide, hence $U_0(O)^6=c^{216}$. The primitive points are stable under complex conjugation. Nonreal pairs contribute positively and real points have $x'^3\ge648$ and $W>0$. Thus
$$
 C=U_0(O)=(27/16)^{216},\qquad
 \prod_{j=0}^5 U_0([\epsilon^j]P)=C^6.                            \tag{3}
$$
The last equality follows from (1) and evaluation at $O$.

For every good inert $p>7$, $[-p]$ permutes $\mathcal P$ by [the all-inert comparison, (1)](2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md). As a function on the target of $[p]$, $N_pW=k_p W$: pushforward fixes all three terms in its divisor. Norms commute and so $k_p^{12}=c^{p^2-1}$. Taking the product over all $432$ points eliminates any root ambiguity and gives $k_p^{432}=C^{p^2-1}$. Evenness of $W$ then gives the exact distribution
$$
 \prod_{Q\in E'[p]}(U_0/C)(P+Q)=(U_0/C)([-p]P).                 \tag{4}
$$
The scalar (3) enters the trivial rotation character. Projection to either original nontrivial tame character kills it.

## No Steinberg pair supported on the primitive orbits

**Theorem.** Suppose $f\in K(E')$ and $f,1-f$ are nonzero. If both divisors are supported on $\bigcup_{j=0}^5 S_j$, then $f$ is constant.

For a nonconstant $f$ let $N=\deg(f:E'\to\mathbf P^1)$. Riemann–Hurwitz in characteristic zero gives $2N\ge3N-2592$ by counting ramification over $0,1,\infty$, whence $N\le2592$. The orders $n_j$ of $f$ are constant on each $S_j$, $\sum n_j=0$ and $\sum_{n_j>0}n_j=N/432\le6$. Thus $|n_j|\le6$. After rotating the argument we may assume $f=1$ on all of $S_0$: some point lies over $1$ and its whole $K$-orbit does. In particular $n_0=0$.

The divisor circulant (2) has determinant $-648$ on the sum-zero subspace, which also equals its determinant on the integral sum-zero lattice in any lattice basis. The divisor convention for composition gives the same image since $d_j=d_{-j}$. The adjugate on that lattice provides integers $b_j$ with
$$
 \prod_{j=0}^5 U_0([\epsilon^j]P)^{b_j}=c_f f(P)^{648},\qquad
 c_f\in K^\times.                                                \tag{5}
$$
The only use of $c_f$ below is in ratios, where it cancels. The order on $S_0$ of the left side is zero. At every $T\in S_0$ its value therefore equals the product of the individual leading Laurent coefficients with exponents $b_j$, including those factors having zeros or poles.

At $71$ the curve has good reduction and $72$-division is étale. Tame marks and all their differences occurring in (5) reduce with their exact order. Use the change of scale to $y^2=x^3+1$ from the rational-unit proof. It preserves $W$ exactly. In the local Néron parameter at the argument, the leading (order, coefficient) for $W$ is $(0,1)$ at $O$, $(-3,1/(8y))$ at $x=0$, $(2,9x)$ at $y=0$, and $(0,W)$ elsewhere. The constants from Néron scaling and rotation in each column are the same on $S_0$ and cancel in the ratios. Every leading coefficient is a unit at $71$.

Choose the first six points of $S_0$ in the order of the [certificate](../scripts/e24-primitive-orbit-steinberg-certificate.js). These are the six $j=0,1,2$ lifts of the first old mark with top binary indices $(s,t)=(0,0),(0,1)$, in that order. Reduce the leading coefficient in column $j$ at each point, divide by its value at the first point, raise to $720=(71^2-1)/7$, and take the discrete logarithm with base $48\in\mathbf F_{71}^\times$ of order $7$. For the other five points this gives
$$
 \begin{pmatrix}
 3&0&4&0&0&0\\
 3&0&0&0&4&0\\
 2&5&5&5&2&2\\
 4&4&2&6&3&2\\
 5&4&4&5&0&3
 \end{pmatrix} .                                                  \tag{6}
$$
The $5$-column left minor has determinant $3\bmod7$. Every row sums to zero. Since $f=1$ at all six points, (5) and (6) force $b$ to be constant modulo $7$. Constant vectors have zero divisor by (3). Therefore $648n_j=0\bmod7$ for all $j$, hence $n_j=0$ by the degree bound. This contradicts nonconstancy.

The certificate uses exact finite-field group operations and checks all $2592$ rotated marks, all orders used in (6), the origin constant and the minor. It was executed in JavaScript with the displayed output. The theorem concerns $K$-rational units whose two complete divisors have primitive support. The elementary pair $(W,1-W)$ before convolution has lower-order support, and remains available for identities that retain these additional divisors. No horizontal value of either original tame coordinate follows from (3) or (6).
