# Archimedean height carried by genuine split poles and the common Eisenstein cubic residue

Let $E/\mathbf Q$ be non-CM, $J=A/H$ in lowest terms, $H>1$, and suppose the signed integer $A$ is a cube. This holds automatically if any original nonsplit-normalizer coefficient $p>37$ is $1\bmod3$. Fix any product $P$ of genuine attained prime powers at coefficients $p>37$, and write $P_{\rm all}$ for the product of all such maximal depths. The quotient fields may differ. Set
$$
 F=\mathbf Q(\sqrt{J(J-1728)}),\quad u+u^{-1}=2-J/432,\quad
 R_\infty=\max_\sigma|\sigma u|,\quad m=\max\{n\mid P:u\in F^{\times n}\}.
$$
The set of exponents consists exactly of the divisors of $m$. The field $F$ is quadratic on this actual exceptional stratum: $J(J-1728)=c_4^3 c_6^2/\Delta^2$ has the squareclass of $c_4$, and the positive square case is excluded under the signed cube-numerator hypothesis. When $F$ is real, $m$ includes the unit obstruction. When $F$ is imaginary, $R_\infty=1$. [R2101, signed-square $c_4$](../results/R2101-signed-square-c4-and-a-cubic-original-numerator.md).

Call $a\mid m$ admissible when $a=1\bmod6$ and $3\mid v_\ell a$ for every $\ell\mid(a,A)$. Include $1$. Take two distinct nested admissible indices $a\mid a'$ and at a true denominator prime $q$ write $L_q(a)$ for the genuine third-root label defined below. Then
$$
 \sum_{\substack{q\mid H\\L_q(a')\ne L_q(a)}}v_qH\log q
 \ \ge\ \frac{\log H+\log R_\infty}{3}-11a'.                         \tag{1}
$$
Every $q$ on the left is $1\bmod3$. Thus (1) measures the archimedean height using the *same* genuine denominator primes and their original multiplicities. There is no sign or boundedness restriction on $J$ in (1). For $m>1$, $\log H+\log R_\infty=2h(u)$ exactly, with the absolute logarithmic Weil height.

Two consequences, including the cases $J<0$ and $J>1728$, are
$$
 \begin{split}
 & L_q(a')=L_q(a)\text{ for all true poles }q
                 \quad\Longrightarrow\quad
                     P_{\rm all}R_\infty^{\,2/a'}<e^{66},\\
 & |A|\le 2160\,H^{\,3+66/\log P_{\rm all}}
                \qquad\text{whenever any such nested pair exists.}    \tag{2}
 \end{split}
$$
In particular, if $P_{\rm all}>e^{66/\epsilon}$ and $|A|>2160H^{3+\epsilon}$, no such pair exists. Every attained $1\bmod3$ prime power divides the quotient $P/m$: if even one of its occurrences survived in $m$, R15 gives $p\nmid A$ and $(1,p)$ would be such a pair. More precisely this assertion concerns the full exponents of the chosen product $P$. In the imaginary case with $m>1$, $P/m$ is the ordinary pole-ideal class order; in the real case it includes the possible loss from the norm-one unit. The quantitative bound on $|A|$ is relevant for real $F$.

Suppose in addition there is at least one true coefficient with quotient field $M=\mathbf Q(\sqrt{-3})$. Let $P_M$ be the entire product of the selected attained powers with this field (one can take all of them, independently of the $P$ used for $m$). For each $q$ contributing to (1) we have
$$
                               q\ge P_M^2/4 .                          \tag{3}
$$
If the common quartic sign at $q$ is positive this improves to $q\ge3P_M^2/4$. In particular the whole left side of (1) comes from true primes passing this simultaneous quadratic threshold, even if the nested indices include coefficients from other Cartan fields. If $\log R_\infty\ge (2+\epsilon)\log H$, the incompatibility in (2) also follows once $P_{\rm all}>e^{66/\epsilon}$.

There is a separate exact residue at *every* true pole, independent of $m$ and the indices in (1). Use the unique $a_M\in\{-1,0,1\}$ from the established common Eisenstein cubic twist in §3 below. For every actual $p>37$ with quotient $M$, set $e_p=(p^2-1)/3$. Then
$$
                    p\,3^{-a_M e_p}\in\mathbf F_q^{\times3}
                          \qquad(q\mid H).                            \tag{4}
$$
For a rational cube $J$ the parameter is $a_M=0$, so **each such $p$ is a cube at every actual pole**, without any assumption on its multiplicity or survival in $m$. The same is true if $p=8\bmod9$. If a true pole has noncubic $2$ and the single possible retained minus coefficient $p$ belongs to the $M$-group, then $2\cdot3^{a_M e_p}$ must be a cube simultaneously at all true poles. In particular that combination of a retained $M$-coefficient and noncubic $2$ is impossible for a rational cube $J$, and impossible for $p=8\bmod9$ on the entire signed-cube numerator stratum.

## 1. The exact global element and its finite places

We use the integer factorizations and the two integral rectangular Padé approximants from the preceding results. We give the new real-place estimate explicitly. If $a'>1$ the small valuations $v_2J\ge4,\ v_3J\ge3$ hold automatically. Indeed for $z=u^{1/a'}$ the rational trace $z+z^{-1}=b/c$ in lowest terms gives $J=432(2c-b)Q^2/c^{a'}$, with $(Q,c)=1$ and $(2c-b,c)=1$. A denominator factor $2$ or $3$ would remain a genuine pole after cancellation by $432$, which the original Tate conditions prohibit. Consequently $c^{a'}=H$, $(c,6)=1$. Every genuine $q$ splits in $F$ by the two distinct valuations of the trace-root polynomial at $q$. The original $u$ is a unit at all remaining finite places. Its valuation at the negative place is $-v_qH$, and the archimedean embeddings are reciprocal; these statements give the displayed Weil height identity. [Simultaneous numerator factors at the retained indices](../results/R2119-integral-cubes-at-all-retained-original-pole-class-divisors-and-four-cm-fiber-budgets.md).

For an admissible $a$ let $z_a=u^{1/a}$, unique in $F$. Its conjugate is its inverse. Write
$$
 D_a(z_a+z_a^{-1})=z_a^{-(a-1)/2}(1+z_a+\cdots+z_a^{a-1}),\qquad
 \xi_a=z_a^{(a-1)/6}\sqrt[3]{D_a(z_a+z_a^{-1})}.
$$
The cube root in this expression is rational. To see this with either sign of $J$, multiply $D_a$ by the denominator of its trace to the power $(a-1)/2$, a multiple of three. The resulting integer has cube class the product of $\ell^{v_\ell(a)}$ at the common numerator primes $\ell\mid(a,A)$ where $z_a=1$ in the residue field. Each exponent in that product is divisible by three by admissibility. This is the signed factorization of the original numerator and includes ramified local fields at those coefficients. At $a=1$ set $\xi_1=1$. At each $q\mid H$ define $L_q(a)$ to be the reduction of $\xi_a$ at the place where $u$ has positive valuation. Its cube is one independently of $a$.

Put $n=a'/a=6k+1>1,\ Z=z_{a'},\ Y=\xi_{a'}/\xi_a$. The following equality is inside the one quadratic field:
$$
 Y^3=(1-Z^n)/(1-Z),\qquad \overline{Y}=Z^{-2k}Y.                     \tag{5}
$$
In particular $Y$ is integral wherever $Z$ is integral, and is a unit at every positive-valuation place. There its residue is $L_q(a')/L_q(a)$. At the companion negative place it has valuation $-2k v_qH/a'$ by (5). For $q=2\bmod3$ the positive-place residue is always one. [Label construction and the two integral rectangles](../results/R2119-a-uniform-cubic-residue-obstruction-at-the-true-poles-of-every-retained-divisor.md).

## 2. The contracting real embedding

For $(A_0,B_0)=(2k-1,4k-1)$ and $(2k,4k-1)$ write $V_0,U_0$ for the corresponding integral Padé polynomials for $f(x)=(1-x)^{-1/3}$ from the preceding result. Their degrees are bounded by $A_0,B_0$, their coefficient $\ell^1$ norms by $100^n$, and $fV_0-U_0$ vanishes through order $t_0-1$ at zero, $t_0=A_0+B_0+1$. The two-pair determinant is a nonzero constant times $x^{6k-1}$. Hence for one pair $W=V_0(Z)Y-U_0(Z)\ne0$, and its conjugate is also nonzero. Set $t_-=\max(A_0+2k,B_0)$.

At a positive place with equal labels $v(W)\ge t_0 v_qH/a'$: the power series is integral at $q>3$ and $(Y/f(Z))^3=1-Z^n$ with $Y/f(Z)=1$ in the residue, so $v(Y-f(Z))=n v_qH/a'$. At all other positive places $W$ is integral. At every negative place $v(W)\ge-t_-v_qH/a'$. Write $H_{\rm eq}$ for the part of $H$ supported on the equal labels, with full multiplicities. The rational norm therefore satisfies
$$
       t_0\log H_{\rm eq}-t_-\log H\le a'\log|N_{F/\mathbf Q} W|.     \tag{6}
$$

For imaginary $F$ the existing bound is $\log |N W|\le10n$ and $R_\infty=1$. For real $F$ choose the embedding with $r=|Z|=R_\infty^{-1/a'}<1$. In this embedding $Y$ is the unique real cube root in (5); the geometric sum is positive for every such real $Z$, including negative $Z$. Thus $Y=f(Z)(1-Z^n)^{1/3}$ with the real analytic branches at zero. If $r\le1/2$, all the Taylor coefficients of $f$ have absolute value at most one. Past the canceled coefficients the series $fV_0-U_0$ has coefficients of absolute value at most $100^n$. Its value has absolute value at most $2\cdot100^n r^{t_0}$. Also $|Y-f(Z)|\le2r^n$ by the real mean value theorem on $[1-2^{-n},1+2^{-n}]$ and $|f(Z)|\le2^{1/3}$. Hence $|W|\le4\cdot100^n r^{t_0}$.

For $1/2<r\le1$ use $|Y|\le n^{1/3}$ and $r^{-t_0}\le2^{t_0}$. Combining the two intervals gives in this embedding
$$
                      |W|\le100^n(n^{1/3}+1)2^{t_0}r^{t_0}.
$$
At the other real embedding the polynomial in (5) bounds $|\bar Y|\le n^{1/3}r^{-2k}$, and the two polynomial degrees give $|\bar W|\le100^n(n^{1/3}+1)r^{-t_-}$. Since $n\ge43$ and $t_0\le n$, the product satisfies
$$
       \log|N W|\le 10n-\frac{t_0-t_-}{a'}\log R_\infty .            \tag{7}
$$
Indeed $2\log100+\log2+(2/n)\log(n^{1/3}+1)<10$ for $n\ge43$ (the last term decreases there). The zero at the contracting embedding supplies the favorable sign in (7). A separate upper bound on the expanding embedding alone would lose it.

For the two pairs $(t_0,t_-)=(6k-1,4k-1),(6k,4k)$. Consequently $(t_0-t_-)/t_0\ge1/3$ and $10n/t_0<11$. Substitution in (6) yields (1). If there is no unequal label, $\log H+\log R_\infty\le33a'$. Since $a'\mid P$ and $P\mid v_qH$ at every true pole, $H^{1/a'}\ge q$ at any one of them. Also $P_{\rm all}\mid q^2-1$. This proves the strict first bound of (2). In general $\log R_\infty\le2\log H+33a'$. The same inequalities give $a'<2\log H/\log P_{\rm all}$. From $J=432(2-u-u^{-1})$, $|A|\le1728H R_\infty$; using the slightly looser constant in (2) proves the second assertion. The same estimate gives the weighted separated-label and chain bounds from the earlier theorem over all signs, replacing the previous total $\log H$ in the separation threshold by $\log H+\log R_\infty$. Only nested indices are compared.

## 3. Why an Eisenstein quotient moves this mass to large split primes

A signed cube numerator implies $3\mid v_qJ$ at every rational place of positive valuation, including two. Hence if a quotient $M$ actually occurs, the compulsory Eisenstein support and common-angle theorem give exactly one rational $B_{a_M}:y^2=x^3+16\,3^{2a_M}$ for all these coefficients. For a rational cube $J$ one has $a_M=0$. Over $G_M$, for each $m_p=p^{h_p}$ the two actual oriented characters satisfy
$$
 \lambda_{m_p}=\psi_{B_{a_M},m_p}\rho_{m_p},
 \qquad \rho_{m_p}^4=1,\qquad
 \rho_{m_p}^2=\theta
$$
with a **single** quadratic $\theta$ for all the powers. Indeed the common cubic twist changes the old ratio $\nu_{m_p}$ to $\nu_{m_p}^{-3}$ and $\nu_{m_p}^6=\theta$. [Common Eisenstein cubic angles, §§1–2](../results/R2119-counting-the-actual-eisenstein-cubic-angles-and-testing-the-remaining-quartic-part.md).

Let $q\mid H$ with $q=1\bmod3$. It splits in $M$ and is distinct from every attained coefficient. Choose one $\mathfrak q\mid q$. A degree-one arithmetic Frobenius lift in $G_M$ at $\mathfrak q$ acts on $E[m_p]$ inside the original Cartan. The primitive Tate line therefore makes it scalar $\pm1$ in the unramified quadratic algebra modulo $m_p$: its line generator is a unit and one of the two primitive eigenvalue characters on a quotient is the Tate sign; equivalently the triangular matrix has one eigenvalue $\pm1$, and its characteristic polynomial forces the determinant $q=1\bmod m_p$ for an inner Cartan element with rational eigenline. More explicitly use the cyclotomic Tate line with eigenvalue $\epsilon q$; making the Cartan scalar $\epsilon q$ and comparing determinants gives $q=1\bmod m_p$ and scalar $\epsilon$. Thus the fixed CM Frobenius $\pi_B$ of $B_{a_M}$ at $\mathfrak q$ satisfies $\pi_B^2=\theta(\mathfrak q)\bmod m_p$ in the chosen CM embedding for each $p$; replacing either orientation by its conjugate preserves this congruence. The prime $q$ is a place of good ordinary reduction for this CM curve and $\pi_B\in\mathcal O_M$ has norm $q$. Write it as $(t+y\sqrt{-3})/2$. Its trace $t$ and its trace-zero coefficient $y$ are both nonzero since $q>3$ is a split rational prime. Its norm is $1\bmod P_M$. If $\theta=+1$, then $\pi_B-\bar\pi_B=0\bmod P_M$ and $P_M\mid y$. If $\theta=-1$, then $\pi_B+\bar\pi_B=0\bmod P_M$ and $P_M\mid t$. Now $4q=t^2+3y^2$ proves (3). Every unequal-label prime in (1) is among these.

## 4. The rational residue of every Eisenstein coefficient at that same pole

Fix a convention once: on the short model $B_*=B_0$ the automorphism $[\zeta_3]$ sends $(x,y)$ to $(\zeta_3 x,y)$, so its tangent character is $\zeta_3$. With the prime $\mathfrak q$ fixed as above let $\pi$ be the actual Frobenius endomorphism of $B_*$ at $\mathfrak q$ in $\mathcal O_M$. The ordinary reduction has the maximal order $\mathcal O_M$ (it contains that order in the ordinary endomorphism field); the zero differential of the degree-$q$ Frobenius and this tangent convention put $\pi$ in $\mathfrak q$. Its norm is $q$, hence it generates precisely that prime. Moreover $B_*[3]$ is rational over $M$: the abscissas for the eight nonzero points of $y^2=x^3+16$ are $0$ and $-4\mu_3$, and their ordinates are $\pm4$ and $\pm4\sqrt{-3}$ respectively. Thus $\pi=1\bmod3\mathcal O_M$ by faithful maximal-order CM action on the full three-torsion. It is a primary generator. Interchanging primes conjugates all the formulae.

Put $w^3=3^{a_M}$. The isomorphism $f:B_{a_M}\to B_*$ over $M(w)$ sends $(x,y)$ to $(x/w^2,y/w^3)$. If $\kappa=(3/\pi)_3$ is the cubic residue symbol defined by arithmetic Frobenius, then $g(f(P))=[\kappa^{a_M}]f(g(P))$ for a Frobenius lift $g$ at $\mathfrak q$. Consequently the eigenvalue of the twisted reference equals $\kappa^{-a_M}\pi$, using the above common CM action. A conjugated orientation conjugates both factors. The scalar Tate condition therefore gives
$$
                    \pi\bmod p\ \in\ \kappa^{a_M}\mu_4 .
$$
Here one may use either chosen residual embedding $\mathcal O_M/p=\mathbf F_{p^2}$: scalar $1$ or $-1$ times a fourth root remains a fourth root also after inversion of the CM orientation. The coefficient $p$ is inert in $M$. The rational integer $-p$ is primary, and $-1$ is a cube. Cubic reciprocity (Cox, §4A, Theorem 4.12, with the conventions checked in [Fernando, *Morehead-like restrictions on Fermat divisors*, §3](https://ravif.web.illinois.edu/fermat_divisors.pdf)) now gives
$$
       (p/\pi)_3=(\pi/(-p))_3
          =\kappa^{a_M(p^2-1)/3}.
$$
Indeed $(p^2-1)/3$ is divisible by four for every prime $p>3$, so it kills the permitted fourth-root factor. This is exactly (4) at the split pole. At a pole $q=2\bmod3$, cubing is an automorphism of the multiplicative residue group. Finally in the noncubic-$2$ situation the prior simultaneous numerator factors force $2p$ to be a cube at all true poles for any remaining minus coefficient. Dividing that constraint by (4) proves the last claims. Neither the local label sum nor this reciprocity conclusion assumes that a locally compatible curve is an actual exceptional input.
