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

## Allowing all lower marks in the original two elementary norms

There is a stronger conclusion. Put $\mathcal T=(\bigcup_j S_j)\cup E'[2\delta]$.

**Theorem.** A function in $K(E')^\times$ with divisor supported on $\mathcal T$ which has **one common finite, nonzero value at all the points of any one primitive orbit** is constant. Consequently, if $f$ and $1-f$ both have their divisors supported on $\mathcal T$, every point over $0,1,\infty$ lies in $E'[2\delta]$ unless $f$ is constant.

The lower points are precisely the four $W$-fibres $\infty,0,1,9/8$, of sizes $2,3,1,6$, respectively. For the final fibre, add a nonzero $\delta$-division point to a nonzero two-division point, or scale the point $(2,3)$ of $y^2=x^3+1$ and rotate. Each fibre is transitive over $K$: the nonzero two-division points give the cubic extension $K(\sqrt[3]{3})$, and the nonzero $\delta$-division points the quadratic $K(\sqrt{-2})$. These Galois extensions of coprime degree are disjoint.

Add to the six positive products the four functions
$$
 W,\qquad 1-W,\qquad 8W-9,\qquad
 A(P)=\prod_{T\in\mathcal P}(x'(P)^3-x'(T)^3).
$$
The last function has simple zeros at all $2592$ primitive points and its only pole is $O$. The ten divisors span the lattice of $K$-invariant degree-zero divisors on $\mathcal T$ after inverting $6$. Indeed $A$ supplies the constant primitive vector and (2) the primitive sum-zero vectors. The three quotient functions span the remaining degree-zero divisors on the four lower orbits: $W$ has order $2$ on its three zeros, $1-W$ has order $6$ at $O$, and $8W-9$ has order $1$ on the six mixed points; the common pole orbit then follows by degree. All indices in this argument have prime divisors among $2,3$.

Rotate so the specified orbit is $S_0$. Use the same ratios of leading coefficients as in (6), adding the four new columns. For $A$ in the unscaled model the leading coefficient at $T$ is
$$
 6x(T)^2 y(T)\prod_{\substack{Q\in\mathcal P\\Q\ne T}}
 (x(T)^3-x(Q)^3).
$$
The scale cancels between rows. The other three functions have regular nonzero values there. The new row indices are $1,2,3,4,5,6,7,12,13$ relative to the base mark of index $0$ in the very same enumeration. The [exact certificate](../scripts/e24-primitive-orbit-steinberg-certificate.js) gives
$$
 \begin{pmatrix}
3&0&4&0&0&0&6&2&5&5\\
3&0&0&0&4&0&6&2&5&5\\
2&5&5&5&2&2&0&1&5&5\\
4&4&2&6&3&2&1&0&4&6\\
5&4&4&5&0&3&6&3&3&3\\
4&0&0&3&0&0&1&0&1&2\\
6&0&5&4&0&6&0&2&6&0\\
4&2&6&3&4&2&3&4&2&4\\
4&4&6&6&4&4&6&3&0&5
 \end{pmatrix}.
$$
Deleting the sixth column gives determinant $2\bmod7$. The kernel consists of the multiples of $(1,1,1,1,1,1,0,0,0,0)$, which has zero divisor. Applying the matrix to an expression for $f^N$ in the ten functions with $(N,7)=1$ shows that $\operatorname{div} f$ is divisible by $7$.

The degree-zero divisor $\operatorname{div}(f)/7$ is principal: its Picard class is at once $7$-torsion and a sum of points in $E'[72]$. It is defined over $K$, and fixing the leading coefficient at the rational origin descends a function with that divisor to $g\in K(E')$. Thus $f=c g^7$. The ratios $g(T)/g(T_0)$ for $T,T_0\in S_0$ are seventh roots of unity in $K(E'[72])$. That field is unramified above $7$ by good reduction and the prime-to-$7$ division order, whereas $\mathbf Q(\zeta_7)/\mathbf Q$ is totally ramified there. Hence the ratios equal $1$. Applying the matrix again to $g$ and repeating shows that every order of $f$ is divisible by all powers of $7$. Its divisor is zero. The assertion about $0,1,\infty$ follows by permuting these three values.

This distinguishes identities over $K$ after descent from the individual translated pairs $(W(P-T),1-W(P-T))$ over the division field. The latter have valid Steinberg symbols before taking the Galois trace. A trace of symbols or a relation involving further divisors does not reduce to a normalized pair of the stated support over $K$ by this argument.
