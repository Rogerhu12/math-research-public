# R1542 — 一条全局代数系数读取原普通四阶门

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md)。以下保留全部证明正文。

# A single cyclotomic Fourier coefficient detecting the fourth-order ordinary condition on the curve with coefficient 225

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and let $G$ be the original invariant rational function on the 648 primitive conductor-$90$ marks for $E$. Use $t=-x/y$, $J=1/t=-y/x$ and the derivation $D$ dual to $dx/(2y)$. In the additive elliptic variable put $G(\exp_Ez)=\sum a_nz^n$, $zJ(\exp_Ez)=\sum H_nz^n/n!$. The fixed function
$$
 S(z)=\frac d{dz}\sum_{n>0}a_n(H_n/n)^4z^n
$$
has the geometric parameter $L_Y$ from [the top formal group and its differential action](../notes/2026-12-09-the-top-formal-group-of-a-fivefold-and-its-integral-differential-action-on-the-original-elliptic-factors.md). At each sufficiently large good split prime $p$ fix the original embedding over the connected prime $\mathfrak p$, $\pi=\psi(\mathfrak p)$ and $\pi\bar\pi=p$. Let $C_p$ be the trivial tame part of the unit measure of $G$, and write $h_p=\operatorname{ord}_{X=0}C_p$ with $h_p=\infty$ allowed. We use the unconditional bound $h_p\ge2$ and the implication $h_p<4\Rightarrow\#\Sha(E/\mathbf Q)[p^\infty]<\infty$. These refer to the original curve and the usual primary group; see [the ordinary marked comparison](../notes/2026-12-09-the-ordinary-teichmuller-average-of-the-original-marked-elliptic-function-and-its-rank-in-fixed-cm-jet-matrices.md).

The following single sequence of algebraic numbers detects $h_p<4$. All five factors in its finite sums are evaluated on the original $E$.

## The finite coefficient and its field

Let $N=p^m$, $m\ge1$, $\lambda=\pi^m$, $\gamma=1+p$. Use a compatible generator $P_m$ of $E[\lambda]$ and a compatible primitive $N$th root $\zeta_N$. They are matched by the ordinary Igusa marking: $P_m=\iota(\zeta_N-1)$. The $P_m$ are compatible under $[p]$ on the full local Tate module. This is also a global algebraic choice up to the fixed embedding. Simultaneously replacing the generators by the same unit multiple preserves this matching. For $f=DG$ or $J$ set
$$
 \beta_{f,m}(a)=\frac1N\sum_{b\bmod N}\zeta_N^{-ab} f([b]P_m),
 \qquad
 R_m(u)=\sum_{\substack{a_0,\ldots,a_4\bmod N\\
                         a_0a_1a_2a_3a_4=u}}
           \beta_{DG,m}(a_0)\prod_{i=1}^4\beta_{J,m}(a_i).           \tag{1}
$$
In this formula alone put $J(O)=0$, the constant Laurent coefficient in the additive variable. Every other evaluation is at a regular point. Both functions are odd, so $\beta_{f,m}(0)=0$. Orthogonality shows that the arrays $\beta_{f,m}$ are compatible under ordinary reduction of their indices, including the anchor at zero. Multiplication commutes with reduction, so the same holds for $R_m$.

Let $\psi_\pi$ denote the character of $G_K$ on the connected Tate summand, reduced modulo $N$ when used in an index, and let $\chi_{\rm cyc}$ denote the cyclotomic character. Since the two functions are over $K$, for $g\in G_K$ a change from $b$ to $\psi_\pi(g)b$ gives
$$
 \begin{split}
 g\beta_{f,m}(a)&=\beta_{f,m}\big(a\,\chi_{\rm cyc}(g)/\psi_\pi(g)\big),\\
 gR_m(u)&= R_m\big(u\,\psi_{\bar\pi}(g)^5\big),\qquad
             \psi_{\bar\pi}=\chi_{\rm cyc}/\psi_\pi .                \tag{2}
 \end{split}
$$
The factor of five comes from all five Fourier transforms. Thus the values belong to $K(E[\bar\lambda])$, in fact to the subfield fixed by the kernel of the fifth power of its scalar action. At $\mathfrak p$ this is an unramified extension. The local arithmetic Frobenius $\sigma$ acts on this opposite Tate module by the ordinary unit root $b=\bar\pi$ in the marked embedding. This follows from good ordinary reduction and the characteristic polynomial $(X-\pi)(X-\bar\pi)$ on the $p$-divisible group: the opposite module maps to the étale part. In particular $b$ is not a root of unity, as its complex absolute value is $\sqrt p$.

For the next finite projection fix the roots of unity $\mu_{p-1}\subset\overline{\mathbf Q}$ whose marked local embedding gives the Teichmüller section of $\mathbf F_p^\times$. For a root $\epsilon$, use its reduction in $\mathbf Z/p^m$ in the argument of $R_m$, and use the algebraic number itself as a coefficient. With $M=p^{m-1}$, define for $j\in\mathbf Z/M$
$$
          r_m(j)=\sum_{\epsilon\in\mu_{p-1}}\epsilon^{-1}
                 R_m\big(\epsilon\,\gamma^{-1-j}\bmod p^m\big).
                                                                         \tag{3}
$$
The projection is an evaluation of the tame group algebra at a character and has no averaging denominator. The chosen finite roots are in $\mathbf Q_p$ at the marked place. Frobenius on its unramified closure fixes them. They may enlarge the global field of (3) by a subfield of $\mathbf Q(\mu_{p-1})$.

Our single-coefficient assertion is
$$
 \begin{array}{ll}
 h_p\ge4:&R_m(u)\text{ is integral at }\mathfrak p
                      \text{ for every }m,u,\\[2pt]
 h_p<4:&\displaystyle
    A=\lim_{m\to\infty}p^{m-1}r_m(0)\ne0,\qquad
    v_{\mathfrak p}(r_m(0))=1-m+v_{\mathfrak p}(A)
                      \quad\text{for every sufficiently large }m .
 \end{array}                                                            \tag{4}
$$
Consequently boundedness at $\mathfrak p$ of just the sequence (3) with $j=0$ is equivalent to the fourth-order condition. A nonintegral $r_m(0)$ suffices for finiteness of the usual primary group. The limit and its valuation are in the completed unramified field. Equation (4) does not assert that (3) has the same valuation at a prime above the opposite place.

## Removing the smoothing at each finite level

Fix an integer $c>1$ prime to the study prime. Replacing $J$ in (1) by the actual regular function $J_c=J-cJ\circ[c]$ gives its bounded ordinary Amice measure. The identity remains true at $b=0$ since the regular function is odd. On finite distributions this replacement applies the operator $1-c[c]$, where $[c]$ carries a mass at $a$ to a mass at $ca$. Thus the four replacements give $(1-c[c])^4R_m$. Equivalently this follows by forming the differential action of the fivefold on $(DG)\otimes J_c^{\otimes4}$ and evaluating its transform at $\zeta_N$. Every step takes place in the finite group ring. The operator $[c]$ permutes the full set $\mathbf Z/N$, hence $1-c[c]$ is invertible over characteristic zero there. This proves uniqueness of the finite inverse without claiming that its integral inverse exists.

If $h_p\ge4$, the full series $S(L_Y(T))$ is integral. In the ordinary coordinate $\exp(L_Y(T)/\Omega_p^5)-1$ it is a bounded integral additive measure. Equation (3) of the top-formal-group comparison says that its fourfold difference is precisely the preceding smoothed measure. The finite inverses are unique, so its actual masses modulo $N$ equal (1). This proves the first line of (4) on all residues and all tame components. The original elliptic pseudomeasure is integral on every nontrivial tame component; the check on the trivial component is what makes this argument apply to the full additive measure.

For the opposite implication it suffices to work with units. Denote the original unit measure of $G$ by $\mu^\times$, and the elliptic Bernoulli–Hurwitz pseudomeasure by $B_{E,p}$ in [the integral elliptic comparison](../notes/2026-12-09-an-elliptic-bernoulli-hurwitz-series-with-integral-coefficients-at-inert-primes-and-the-original-ordinary-fourth-order-test.md). Let $x\nu$ mean multiplying a measure on units by its argument. The unit measure of $DG$ is $\Omega_p^{-1}x\mu^\times$, by the invariant derivative in the ordinary chart. The unit measure of $J_c$ is $x(1-[c])B_{E,p}$. In the multiplicative algebra the entire smoothed unit row in (1) consequently equals $(1-c[c])^4$ times
$$
                     \Lambda=\Omega_p^{-1}x\big(\mu^\times B_{E,p}^4\big).
                                                                         \tag{5}
$$
Multiplication by $x$ carries $[c]\nu$ to $c[c](x\nu)$, and it commutes with multiplicative convolution when applied to all factors simultaneously. The formulas include the true original unit restriction; in moment degree $n$ its factors are $1-\pi^{n+1}/p$ for $G$ and $1-\pi^n/p$ for the four pseudomeasures. The coefficient $\Omega_p^{-1}$ in (5) is a single unit.

Write $Y=[\gamma]$, $y=\gamma^{-1}$. Before multiplication by $x$ the only possible pole is at $Y=1$ in the trivial tame component. After multiplication by $x$ it is at $Y=y$ on the component (3). Its order is $k=\max(4-h_p,0)\le2$ since $B_{E,p}$ has a simple pole with unit leading coefficient. Thus in the completed local group algebra of this component
$$
       \Lambda(Y)=H(Y)+\frac{u_1}{Y-y}+\frac{u_2}{(Y-y)^2},
             \qquad H\in I[[Y-1]],\quad u_1,u_2\in I,               \tag{6}
$$
where $I$ is the completed unramified integer ring. The polar terms are both zero exactly for $h_p\ge4$. Integral coefficients follow by expanding the integral numerator at $Y=y$, since $y-1\in p\mathbf Z_p$. For $k=1$ the second coefficient vanishes.

In the finite quotient $Y^M=1$, $Y-y$ is invertible over the fraction field. Reducing (6), including the bounded part via continuous group-algebra projection, gives the actual row (3): the smoothed finite quotient agrees, and $1-c[c]$ is invertible there. This argument avoids division of individual character values at an augmentation zero.

## The polar limit and its Frobenius translation

For $0\le j<M$ the coefficient at $Y^{M-1-j}$ of $(Y-y)^{-1}$ in the finite quotient is $-y^j/(y^M-1)$. The coefficient for $(Y-y)^{-2}$ is its derivative with respect to $y$. Since $(y^M-1)/M\to\log_p y$, for any such $j_m\to j\in\mathbf Z_p$ we obtain
$$
 \lim_m M r_m(j_m)=y^j(A+Bj),\qquad
 A=-\frac{u_1}{\log_p y}+\frac{u_2}{y(\log_p y)^2},\qquad
 B=-\frac{u_2}{y\log_p y}.                                         \tag{7}
$$
Indeed the bounded coefficients of the finite projection of $H$ disappear on multiplying by $M$. In the derivative, the factors $j_m y^{j_m-1}$ and $y^{M-1}$ converge to $jy^{j-1}$ and $y^{-1}$. The limiting affine polynomial is zero exactly when both polar coefficients vanish. It remains to check that its value at $j=0$ suffices.

Set $\alpha=b^5$, $\theta=\omega(\alpha)$ its Teichmüller part, and $d=-\log_p\alpha/\log_p\gamma\in\mathbf Z_p$. The CM unit $b$ has infinite order, so $d\ne0$. Equation (2), the fixed local Teichmüller coefficients and the substitution $\epsilon'=\epsilon\theta$ give the exact finite rule
$$
                       \sigma r_m(j)=\theta\,r_m(j+d\bmod M).         \tag{8}
$$
The inverse of $\gamma$ in (3) determines the sign of $d$. Representatives of $j+d\bmod M$ converge to $j+d$ in $\mathbf Z_p$, even when their integer sizes grow with $m$. Arithmetic Frobenius acts by a continuous isometry on the completed unramified field and fixes $M$. Passing to the two limits in (7) gives
$$
                  \sigma B=\alpha B,\qquad
                  \sigma A=\alpha(A+Bd),                             \tag{9}
$$
since $\theta y^d=\alpha$. In particular $A=0$ implies $B=0$. If $k>0$ then $A\ne0$, and convergence determines the exact eventual valuation in (4).

The Frobenius normalization in this calculation may also be checked against the original Igusa period. Using $\sigma\Omega_p=\Omega_p/b$, (7) and (9) give $u_2\Omega_p^5\in\mathbf Q_p$. When $u_2\ne0$ they give
$$
          \frac{u_1}{u_2}-\frac{5\log_p\Omega_p}{y\log_p\gamma}
                    \in\mathbf Q_p .                                 \tag{10}
$$
Here the logarithm on an unramified unit kills its Teichmüller part. To verify (10), use $A/B=yu_1/u_2-1/\log_p y$ and $\sigma(A/B)=A/B+d$. The fixed field of arithmetic Frobenius in the completed unramified field is $\mathbf Q_p$, as is seen from the Witt expansion. Formula (10) accounts explicitly for the unramified period which need not belong to a finite extension.

## Which global estimates follow from the finite sums

At all good places away from $p$ and the old data the powers of $P_m$ retain their exact orders, and poles supported on old torsion are disjoint from them. The Fourier denominator $N$ is a unit there. At fixed bad places there is a uniform denominator after a fixed extension of potential good reduction and a fixed scaling of the functions. Indeed the pole divisors are fixed torsion and their closures can meet a nonzero point of $p$-power order only if their prime-to-residue-characteristic reductions have compatible orders. Outside the fixed old primes this already gave disjointness; at the fixed bad places the $p$-power torsion still reduces injectively and its order is coprime to the old torsion. The assigned values at $O$ are fixed. This bounds the bad-place loss independently of $m$ and of all sufficiently large $p$. All such statements persist under Galois conjugation.

One direct archimedean estimate for every unit $u$ is $|R_m(u)|\ll N^2(1+\log N)^2$ on all complex conjugates. In the elliptic period lattice the kernel is a triangular lattice of mesh proportional to $N^{-1/2}$. A nonzero distance to a fixed old division point is bounded below by a fixed multiple of this mesh, by multiplying the difference by the old conductor. Summing over lattice annuli shows that the restriction of $DG$ to the kernel has Euclidean norm $O(N)$, using its double poles. For $J$ with the assigned zero it is $O((N(1+\log N))^{1/2})$, using its simple poles. Normalized Fourier transformation divides both Euclidean norms by $\sqrt N$. On the unit group use two factors in the Euclidean norm and the other three in the sum norm, which costs at most $\sqrt N$ on each. Cauchy–Schwarz and convolution give the claimed bound.

For applying a global height argument the connected and opposite primes are different. The denominator of (1) on the opposite CM side contributes positively to the nonarchimedean height. A bound from above on the positive archimedean part alone does not force this denominator to vanish. Nor does the Galois rule (2) exchange the two primes. In particular (4) is a single exact local reading by global algebraic numbers, and proving that it is unbounded for infinitely many different study primes requires an additional arithmetic argument.