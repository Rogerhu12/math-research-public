# R1299. Uniform integral Taylor coefficients for the two original rank-one Heegner maps

**Proved.** On the fixed algebraic CM disk all normalized original coefficients $p^{k-1}h_{i,k(p+1)}$ are integral, with an explicit common Fuss–Catalan residue for every $k$. The entire second numerator residue is the product of the actual reference residue and the original first derivative.

Retain the common fixed marked CM source, the two original modular maps to $A=E_{-72}$, their algebraic invariant differential and their fixed centers in the whole-disk comparison. Write $p>7$ for a sufficiently large inert prime of $K=\mathbf Q(\sqrt{-3})$, $d=p+1$, and $L$ for the fixed field defining the markings. We work at a place of $L$ above $p$, unramified after finitely many primes have been excluded. The positive weights in that comparison are multiples of $d$. We choose the same algebraic normalization on both sources and compute its denominators. For every integer $k\ge1$,
$$
 p^{k-1}h_{i,kd}\in\mathcal O,\qquad
 p^{k-1}h_{i,kd}\equiv
 \frac{\binom{kd}{k}}{kp+1}\lambda_p^{k-1}h_{i,d}\pmod p,\qquad i=B,E,                 \tag{1}
$$
where $\lambda_p$ is the following explicit nonzero residue, common to both columns. The formula includes the genuine indices $k=p^a$ for arbitrarily large $a$. The denominator $kp+1$ is always a unit. We prove the congruence in a ring of formal series, so the precision is uniform in $k$.

## The normalized period and its fixed algebraic differential equation

At the original $j=0$ CM source use, after one fixed extension and one common algebraic scaling of its de Rham basis, the family
$$
 Y_t:\ y^2=x^3+tx+1,\quad \omega=dx/(2y),\quad \eta=x\omega,\quad \Delta=27+4t^3 .
$$
Fix the fine prime-to-$p$ old marking above $t=0$. The parameter $t$ is étale there on the marked moduli problem: the $t$ tangent has nonzero Kodaira--Spencer as is also explicit from the off-diagonal term $9/(2\Delta)$ in the connection computed below. Each of the finitely many old prime-to-$p$ morphisms is pulled back to this same disk. Thus the actual differential on this master curve is $g_i(t)\,dt=\mathcal P_i^*\omega_A$, including the same old cubic character and physical CM projection. The finite correspondences, their algebraic maps and the fixed normalized differential extend over $\mathcal O_L[1/N]$ for a fixed $N$. The étale local algebra of the marked curve over this $t$-line (or an algebraic étale neighborhood containing all the finitely many branches on the common fine cover) identifies its completed local ring at the point with $\mathcal O[[t]]$. Therefore all coefficients of both $g_i$ are integral at every sufficiently large $p$. Write $L_i(t)=\int_0^t g_i(v)\,dv$, the actual centered formal elliptic logarithm. It has $[t^n]L_i\in n^{-1}\mathcal O$. All its coefficients for $n<p^2$ are integral: the reduction of the formal pullback of the supersingular invariant differential is exact in characteristic $p$, so $g_{jp-1}\in p\mathcal O$ for every $j\ge1$.

The Gauss--Manin matrix, with row order $\omega,\eta$, equals
$$
 \frac1\Delta\begin{pmatrix}-t^2&9/2\\3t/2&t^2\end{pmatrix}.
$$
For a direct reduction, put $P=x^3+tx+1$. For the first respectively second row write $-x/2$ respectively $-x^2/2$ as $(a+b x)P+J'P-JP'/2$; the second summand gives an exact differential after multiplication by $\omega/P$. In both cases $J=-2b x^2+2a x+q$. In the first case $q=-4bt/3$, $a=-t^2/\Delta$, $b=9/(2\Delta)$; in the second $q=1/3-4bt/3$, $a=3t/(2\Delta)$, $b=t^2/\Delta$. Substitution verifies the polynomial identities. Eliminating the second row gives
$$
 \Delta f''+12t^2 f'+7tf/4=0.                                              \tag{2}
$$
Let $A(0)=1,A'(0)=0$ and $B(0)=0,B'(0)=1$ specify its two solutions (the letter $A$ used as a function here is a period, distinct from the target curve). At the equianharmonic center $\omega,\eta$ belong to the two distinct CM lines. The normalizations select exactly the two eigen-directions, and the horizontal algebraic coordinate may thus be fixed as $\tau=B/A$, with $\tau'(0)=1$. The Wronskian is $AB'-A'B=27/\Delta$. Set $B=tB_1$, $R=A/B_1$. The genuine old coefficients are
$$
 h_{i,m}=[\tau^m]L_i(t(\tau)),\qquad
 m h_{i,m}=[t^{m-1}]g_i(t)R(t)^m.                                         \tag{3}
$$
This is formal Lagrange inversion for $t=\tau R(t)$. Both periods have the recurrence $f_{n+3}=-(4n+1)(4n+7)f_n/(108(n+3)(n+2))$, with $f_2=0$. Hence $A,B_1$ are supported in degrees $0\bmod3$. In degree $3j$ their coefficients are $(-4/27)^j$ times
$$
 \frac{(1/12)_j(7/12)_j}{(2/3)_j\,j!},\qquad
 \frac{(5/12)_j(11/12)_j}{(4/3)_j\,j!},                                   \tag{4}
$$
respectively.

There is also a single characteristic-zero integral differentiation procedure, for all $m$ and all the good primes. On the algebraic extension of $\mathcal O_L[1/N][t,\Delta^{-1}]$ for the marked branch, enlarged with two variables $U,V$, use the derivation
$$
 \mathcal D=\frac{\Delta U^2}{27}
 \left(\partial_t+V\partial_U-\frac{12t^2V+7tU/4}{\Delta}\partial_V\right).
$$
Choose the étale neighborhood around the fixed point so that $\partial_t$ preserves its coordinate ring, using étale lifting of derivations. One may further localize where any of the two $g_i$ are regular, without inverting anything at the fixed point outside the fixed bad primes. By (2) and the Wronskian, along $U=A(t), V=A'(t)$ this is $d/d\tau$. Hence
$$
 m!h_{i,m}=\left.\mathcal D^{m-1}\left(\Delta U^2g_i/27\right)\right|_{(t,U,V)=(0,1,0)}
 \in\mathcal O_L[1/N].
$$
Individual $h_{i,m}$ are not asserted integral without their normalization.

## Counting every local denominator of (4)

For any $e\ge1$ and progression $ar+b$ with $a$ a $p$-unit, the number of $0\le r<j$ satisfying $p^e\mid ar+b$ is $\lfloor j/p^e\rfloor$ or one greater. At each $e$ the denominator $j!$ contributes exactly $\lfloor j/p^e\rfloor$. Thus the deficit of either product in (4) at a fixed $e$ is at most one. Only powers up to $3j+1$ can divide either denominator progression or a term of $j!$. In particular both degree-$n$ coefficients have valuation at least $-\lfloor\log_p(n+1)\rfloor$ for $n\ge1$.

For $n=3j< p^2-1$, only $e=1$ matters in the denominator. In $B_1$ the congruence $3r+4=0\bmod p$ first occurs at $r=(2p-4)/3$. One of $12r+5$ and $12r+11$ equals $p$ at $r=(p-5)/12$ for $p=5\bmod12$, or $r=(p-11)/12$ for $p=11\bmod12$. This occurs first; after each complete block of length $p$ the same comparison applies to the remainder. Thus $B_1$ is integral in this whole range. In $A$ the first denominator $p$ occurs at $r=(p-2)/3$, entering the coefficient of $t^{p+1}$. Before and including this $r$, no numerator term $12r+1$ or $12r+7$ can be a multiple of $p$: each is at most $4p-1$, and the residues of $p,2p,3p$ modulo $12$ for $p=5,11\bmod12$ are never $1,7$ (likewise $4p$ is $8\bmod12$). Therefore
$$
 \lambda=p[t^{p+1}]A\ \in\mathcal O^\times .
$$
Write $\lambda_p$ for its reduction. For coefficients of $t^{d+j}$ with $0\le j<d$ the sequence $p[t^{d+j}]A$ modulo $p$ is exactly $\lambda_p[t^j]B_1$. For $j=0$ this is the definition, the $j=1,2\bmod3$ positions are zero, and the degree-three recurrence (2) shifted by $d\equiv1\bmod p$ is precisely that for the second solution $B=tB_1$. In all required steps neither $j+3$ nor $j+4$ for the index $j=0\bmod3$ is divisible by $p$ before reaching the last needed position. This proves the assertion by induction, retaining the zero coefficients after any numerator vanishes.

## The complete scaled disk and removal of the factor $k$

Let $\pi^d=p$, and denote reduction modulo $\pi^{d+1}$ or $\pi^d$ in formal power series coefficientwise. The rescaled series $A(\pi s)$ and $B_1(\pi s)$ are restricted convergent series on the closed integral disk: use the preceding logarithmic bound and $n/d-\log_p(n+1)\to\infty$. In fact $B_1(\pi s)$ is a unit in its Tate algebra as every positive coefficient lies in $\pi\mathcal O[\pi]$. For $n\ge2d$ the coefficients of both scaled periods lie in $p\mathcal O[\pi]$: if $p^a\le n+1<p^{a+1}$ and $a\ge2$, then $(p^a-1)/d-a\ge1$ for $p>7$; if $a=1$ use $n/d\ge2$. Combined with the preceding first two blocks and division by the bounded unit $B_1(\pi s)$, this yields the exact congruence of entire series
$$
 R(\pi s)\equiv R_{<d}(\pi s)+\lambda s^d\pmod{\pi^d},                    \tag{5}
$$
where $R_{<d}$ is the degree-$<d$ Taylor truncation in characteristic zero. To verify division at the claimed precision, one can multiply the right-hand side by $B_1(\pi s)$. The first product has integral low coefficients and its terms of degree $\ge d$ lie in $p$ except possibly from the far coefficients of $B_1$, already in $p$ after rescaling. The other product through degree $2d-1$ gives exactly the shifted congruence for $pA$, and beyond this range it lies in $p$ by the same estimates.

Define $s(x)=t(\pi x)/\pi$, so $s=xR(\pi s)$. This defines an integral formal series with zero constant term. Define $s_0=x(1+\lambda s_0^d)$ likewise in $\mathcal O[[x]]$. Because $R_{<d}-1$ starts in degree at least three, (5) and uniqueness of implicit formal solutions give $s-s_0\in\pi^3\mathcal O[\pi][[x]]$. In particular the binomial theorem gives $s^p=s_0^p\bmod\pi^d$. Thus (5) implies
$$
 s=s_0 R_{<d}(\pi s)\bmod\pi^d .
$$
Indeed $s(1-\lambda x s_0^p)=x R_{<d}(\pi s)\bmod\pi^d$ and $s_0(1-\lambda x s_0^p)=x$ exactly. Let $T_*(y)=yR_{<d}(T_*(y))$, integral coefficientwise. Uniqueness of the implicit solution modulo the indicated ideal gives
$$ t(\pi x)=T_*(\pi s_0(x))\pmod{\pi^{d+1}}.$$
The preceding estimates for $L_i$ show $L_i(\pi s)$ is integral and belongs to $\pi\mathcal O[\pi][[s]]$. Through degree $n<p^2$ its unscaled coefficients are integral; for $n\ge p^2$, $n/d-v_p(n)>1+1/d$, using $n\ge p^a$ when $v_p(n)=a\ge2$. In particular all $n>d$ disappear mod $\pi^{d+1}$. The substitution in the last display preserves congruence after applying $L_i$: its low coefficients are integral and its scaled tail already vanishes at that precision on arbitrary $\pi$-divisible inputs. Consequently
$$
 L_i(t(\pi x))\equiv\sum_{n=1}^d l_{i,n}\pi^n s_0(x)^n\pmod{\pi^{d+1}},
 \qquad l_{i,n}=[y^n]L_i(T_*(y)).
$$
We have $l_{i,d}=h_{i,d}$ by (3), which only uses $R$ to degree $d-1$. Since $s_0\in x\mathcal O[[x^d]]$, only $n=d$ contributes to $x^{kd}$, for *every* $k$. Comparing the actual coefficient $\pi^{kd}h_{i,kd}$ proves its divisibility by $p$, and division by $p$ followed by reduction modulo $\pi$ gives
$$
 p^{k-1}h_{i,kd}\equiv h_{i,d}[x^{kd}]s_0(x)^d
 =h_{i,d}\,\frac1k\binom{kd}{k-1}\lambda^{k-1}\pmod\pi .
$$
The rational binomial expression is $\binom{kd}{k}/(kp+1)$ (as $d=p+1$). All normalized coefficients are in the original unramified field, so this congruence is modulo $p$ there, as asserted in (1). For $k=p^a$ the binomial is $1\bmod p$ by Lucas's theorem. Therefore if $h_{E,d}$ is a unit the entire explicit reference subsequence has exact valuation $-(p^a-1)$ at weights $dp^a$. If it is not a unit, (1) remains valid and gives a zero first residue for both reference and numerator along these weights. No assertion on the frequency of such units is needed for (1).

The unnormalized weight ratios are still the original values $F(b^{kd}-1)$. In particular $F(0)=0$ implies $h_{B,d}\in p\mathcal O$, even if $h_{E,d}$ is zero. Equation (1) shows why the first scaled residue of the numerator alone cannot detect usual-primary finiteness. In particular the exact order formula for the original $F$ still requires a further valuation comparison; nonzero complex coefficients do not settle it.


## The full second residue and the other residue classes

Set $G_i(Z)=\sum_{k\ge1}p^{k-1}h_{i,kd}Z^k$ and write $D$ for the substitution $Z\mapsto b^d Z$. By (1), both $G_i$ are integral. On this ring $D-1$ is divisible by $p$ as an operator. The exact positive-weight comparison gives
$$
 G_B=F(D-1)G_E.
$$
As $F(0)=0$, this also proves $G_B\in p\mathcal O[[Z]]$. If $C(Z)=Z(1+C(Z))^{p+1}$ with $C(0)=0$, (1) gives
$$
 \bar G_E=\frac{\bar h_{E,d}}{\lambda_p}C(\lambda_p Z).
$$
In characteristic $p$, $Z\,dC/dZ=C(1+C)$. Thus the entire second residue on the numerator, even at $p$-divisible indices, is
$$
 \overline{G_B/p}
 =\overline{F'(0)}\,\overline{\frac{b^d-1}p}\,
     \frac{\bar h_{E,d}}{\lambda_p}
       C(\lambda_p Z)(1+C(\lambda_p Z)).
$$
Indeed on every monomial $Z^k$ the operator $(D-1)/p$ reduces to the indicated constant times $k$, by the binomial theorem. All higher Iwasawa terms vanish at this precision. The formula isolates exactly the product of the true local reference residue and the original first derivative. It does not divide by this reference when it vanishes.

One can also extract all arithmetic residues from the same complete scaled disk. If $1\le j\le d$, $k\ge0$, then
$$
 p^k h_{i,kd+j}\in\mathcal O,\qquad
 p^k h_{i,kd+j}\equiv
 h_{i,j}\,[x^{kd+j}]s_0(x)^j
 =h_{i,j}\,\frac{j}{kd+j}\binom{kd+j}{k}\lambda_p^k\pmod p .
$$
The final rational factor is interpreted as its integral binomial coefficient difference (or directly as the indicated coefficient of the integral $s_0^j$); this convention includes indices at which a written denominator is divisible by $p$. The coefficient extraction follows from the last proof because only $n=j$ contributes, and after division by $\pi^j$ the residual error remains divisible by $\pi$. For $j=d$ the preceding $k$ is one less than the index in (1). This broader fixed-field congruence holds for either raw map; the global Heegner comparison $F$ was proved only on the residue $0\bmod d$ and supplies no extra Selmer condition on other residues.
