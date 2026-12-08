# The common perfect-power exponent in the original half-point comparison

Let $p>37$ be an original exceptional prime in the negative-square case $K=k=\mathbf Q(\sqrt{-3})$. Write $u=a^{2p}$, $v=b^{2p}$ with distinct positive coprime $a,b$ prime to six. Set $S=u^2-v^2$. Assume $P_-=(-S,2uS)$ has a rational half on
$$
 C:\quad y^2=x^3-3S^2x+2(u^2+v^2)S^2 .
$$
For $P_+=(S,2vS)$ exchange $a,b$. The [fixed level and endpoint computations](2026-12-08-the-five-isogeny-and-the-fourth-power-bound-for-each-original-pole-factor.md) give coprime $X,Y>1$ of product $b$, an integer $z$ prime to $6b$, $j=1$ or $5$, and
$$
 3^jX^{4p}-Y^{4p}=2z^2,\qquad e=(z/3),\qquad
 E:y^2=x^3+4zx^2+2\cdot3^jX^{4p}x,\quad E_*:y^2=x^3+4x^2+6x .
$$
Put
$$
 m=\gcd_{q\mid b}v_q(b),\qquad D=\prod_{\ell\ge7\ {\rm prime}}\ell^{v_\ell(pm)} .
$$
Then there is a linear $G_{\mathbf Q}$-isomorphism
$$
                E[D]\simeq E_*^{(e)}[D],\qquad (D,b)=1 .       \tag{1}
$$
All sign choices in the following tests come from the same equation. Write $t_q=a_q(E_*)$. Then $D$ divides each positive integer
$$
 q+1-(ez/q)t_q\quad(q\mid X),\qquad q+1-(-2ez/q)t_q\quad(q\mid Y).
 \tag{2}
$$
In particular each $q\mid b$ satisfies $q\ge(\sqrt{2D}-1)^2$. On the opposite endpoint put $B:y^2=x^3+8x^2-2x$. For $q\mid a$ the sign $\varepsilon_q$ of the actual local twist from $B$ or its two-isogenous quotient to $E$ gives
$$
    4D\mid (e/q)t_q-\varepsilon_q a_q(B),\qquad
        q<D^2\ \Longrightarrow\ t_q^2=a_q(B)^2 .                \tag{3}
$$
This includes $q\mid a$ dividing $D$. The same known five-isogeny on $E_*$ requires $a_q(B)^2-4q$ to be a square or zero modulo five at every such $q<D^2$.

### The hypotheses at each residue characteristic

Fix $\ell^s\Vert D$. The Frey equation has minimal discriminant $-2^9 3^{2j}X^{8p}Y^{4p}$ and conductor $768\operatorname{rad}(b)$; these formulas, proved at both small primes in the fixed-level calculation, use $j\in\{1,5\}$ and $(z,6b)=1$. Thus $M=\operatorname{rad}(b)$ is squarefree and prime to $N_0=768$, and $\ell^2\nmid N_0M$. At each $q\mid M$ the multiplicative discriminant exponent is divisible by $\ell^s$. At two and three the exponents $9$ and $2j$ are prime to $\ell$.

The rational two-kernel implies that a rational $\ell$-isogeny for $\ell\ge11$ would give a rational cyclic isogeny of degree $2\ell$. The rational cyclic isogeny degree list over $\mathbf Q$ contains no such value. At $\ell=7$ the characteristic polynomial at five has discriminant $(-2)^2-4\cdot5=-16$, a nonsquare modulo seven, so $E[7]$ has no rational line either. These residual representations are strongly irreducible. Indeed $E$ is semistable at $\ell$, so the semistable irreducibility criterion recalled immediately before Theorem 2 of Dahmen and Yazdani applies. Alternatively the true multiplicative inertia at three has a transvection since $\ell\nmid2j$; irreducibility and the conjugates of this transvection imply that the image contains $\mathrm{SL}_2(\mathbf F_\ell)$. This subgroup is perfect and remains in the image of the index-two subgroup in the strong irreducibility condition. [Kenku, *On the number of $\mathbf Q$-isomorphism classes of elliptic curves in each $\mathbf Q$-isogeny class*](https://www.sciencedirect.com/science/article/pii/0022314X82900257) [Dahmen and Yazdani, *Level lowering modulo prime powers and twisted Fermat equations*, §2, Definition 1, Theorem 2 and Remark 4](https://arxiv.org/pdf/1009.0284#page=3)

When $\ell\mid b$, the input has multiplicative reduction at its own residue characteristic. After its unramified splitting twist, the Tate parameter has valuation divisible by $\ell^s$. Its Kummer class is represented by a unit after dividing by an $\ell^s$-th power of a uniformizer. The resulting extension of $\mathbf Z/\ell^s$ by $\mu_{\ell^s}$ extends as a finite flat group scheme over the integer ring: the Kummer torsors in the components are given by the $\ell^s$-th roots of consecutive powers of this unit, with the Tate multiplication. The unramified quadratic twist descends this construction. Theorem 2 permits $\ell\Vert N_0M$. When $\ell\nmid b$ the curve already has good reduction at $\ell$.

Residual level lowering gives a system at level $768$. The fixed norm-five Brandt computation, including the removal of old systems, leaves the nonrational characteristic polynomial $(T^2-8)^2(T^2-12)^2$. At $T=-2$ this is a power of two. The eight rational systems have traces in $\{0,2,-2\}$, and the only two with trace $-2$ are $E_*$ and $E_*^{(-1)}$. Directly $a_5(E)=-2$, and all the characteristics under consideration are different from five. At three the splitting sign of the node of $E$ is $(z/3)$; its inertia fixed line and that of either candidate are unique, because their multiplicative discriminant valuations are prime to $\ell$. Arithmetic Frobenius on that line has eigenvalue three times the splitting sign. Thus exactly $E_*^{(e)}$ remains. It is a rational coefficient system, with a single unramified coefficient prime above $\ell$. Theorem 2 now identifies the two full level-$\ell^s$ representations. On isogenous representatives the integral lattices give the same module: absolute residual irreducibility forces stable lattices in the common rational representation to be homothetic. Applying the Chinese remainder theorem proves the isomorphism in (1). [Fixed $768$ integral certificate and its input](2026-12-07-the-fourth-power-contact-at-either-end-of-the-square-c4-parameter.md)

### The residue characteristics on the two endpoints

Suppose $q=\ell\mid b$ divided $D$. Good supersingular reduction of $E_*^{(e)}$ would give two fundamental characters of level two on tame inertia, contradicting the two level-one characters $1,\chi_\ell$ of the Tate module modulo $\ell$. In the ordinary case its unramified quotient has Frobenius equal modulo $\ell$ to its good trace. On the Tate curve this quotient has Frobenius equal to the splitting sign. These quotients are intrinsic, since their inertia character differs from the cyclotomic character. Thus $\ell$ divides the difference of the good trace and $1$ or $-1$. The good trace is even by the rational two-point and has absolute value at most $2\sqrt{\ell}<\ell-1$ for $\ell\ge7$. This is impossible. This proves the coprimality in (1).

At $q\mid X$ the two tangents of the node have slopes $\pm\sqrt{4z}$. At $q\mid Y$ use the two-isogenous quotient $y^2=x^3-8zx^2-8Y^{4p}x$, with two tangents of slopes $\pm\sqrt{-8z}$. These are good tests of multiplicative splitting since $q\nmid 6z$. The local Frobenius trace modulo $D$ on the Tate representation is its splitting sign times $1+q$; the good reference has trace $(e/q)t_q$. This gives (2). Those integers are orders of good curves over $\mathbf F_q$ with rational two-points, hence positive and divisible by $2D$; Hasse gives the bound.

At $q\mid a$, the comparison in (5) of the fixed-level note identifies the reduction of $E$ with a quadratic twist of $B$ or $B':y^2=x^3-16x^2+72x$. The sign $\varepsilon_q$ is the Legendre symbol of the ratio of the two $x^2$-coefficients after choosing the matching value of $a_2^2/a_4$. It is computed once for this $q$. For each $\ell^s\Vert D$ with $\ell\ne q$, the two good integral traces are congruent by (1). If $\ell=q$, the two good curves have matching reduction type, since ordinary and supersingular residual inertia are distinct at $q\ge7$. The supersingular traces over $\mathbf F_q$ are both zero. In the ordinary case their maximal inertia-trivial quotients on level $q^s$ have the same unit-root Frobenius $\alpha\bmod q^s$. The cyclotomic line has a nontrivial tame inertia character already modulo $q$, which makes this quotient intrinsic at all levels. The formula for the good trace $\alpha+q/\alpha$ gives its congruence modulo $q^s$ as well.

Finally $(3/q)=1$ at these primes. In the rational two-isogeny pairs $(E_*,E_*')$ and $(B,B')$, the nontrivial two-point fields are respectively $(\sqrt{-2},\sqrt6)$ and $(\sqrt2,\sqrt{-2})$. Thus either both pairs contain a curve with full rational two-torsion or neither does. The common order in a two-isogeny pair is a multiple of four exactly in the first case, by mapping a rational point of order four to a point outside the dual kernel when required. Both traces are consequently even with the same residue modulo four, including after either sign change. This proves the divisibility by $4D$ in (3). Hasse bounds the difference by $4\sqrt q$.

The exponent $D$ records the common multiplicities in the given denominator. The argument gives a restriction on the two actual pole blocks even if only the first exceptional level at $p$ was supplied. The exponents at two, three and five are outside the definition of $D$.

### Simultaneous fourth-power lower bounds with the full exponent

For $\epsilon>0$ and all the same original inputs one has
$$
 \operatorname{sf}(X),\operatorname{sf}(Y)\gg_\epsilon D^{4-\epsilon},
 \qquad \operatorname{sf}(b)\gg_\epsilon D^{8-\epsilon}.              \tag{4}
$$
The constants may be ineffective. This allows $p$ to stay fixed while the common exponent varies.

Here are the modifications required in the proof of (1) of the fixed-level note. Use its two actual curves $A=E,E'$ with the corresponding fixed twists $A_0$, the two quadratic fields $J,J'$ and $s=\operatorname{sf}(Y),\operatorname{sf}(X)$ respectively. Write $\eta$ for the nontrivial additive character of $J'$ restricted to $G_J$. On $G_J$ the difference between the fixed part of the trace modulo sixteen and the reference trace, divided by eight, is a quadratic polynomial in finitely many fixed quadratic characters. If this polynomial does not vanish on $\ker\eta$, a prime of bounded size detects the discrepancy. There are only finitely many comparison frames. By (2) all primes of bad reduction outside six tend uniformly to infinity with $D$. At each fixed detecting prime the integral reference trace equals the actual one for $D$ sufficiently large, by (1) and Hasse. If the detecting prime itself divides $D$, use good ordinary or supersingular comparison as in (3). Thus on $G_J$ the trace difference has the same form $8\eta(\beta+e_s)\bmod16$ with $\beta$ one of finitely many fixed quadratic characters, for sufficiently large $D$.

The possibility of bounded $s$ as $D\to\infty$ is excluded independently. For fixed $s$ the correction restores an eight-division representation unramified outside $6s$, in a group of fixed order. Hermite gives finitely many such fields; all possible original eight-division fields for this $s$ lie in a fixed compositum. Over it a full marking gives a point of the genus-five curve $X(8)$. Faltings gives finitely many noncuspidal $j(A)$. For any given resulting $j(A)$, a prime of $b$ is a genuine multiplicative pole with positive valuation of its minimal discriminant divisible by $D$, since the two-isogeny only doubles or halves the two displayed exponents of the poles. Hence $D$ is bounded. Equivalently one can recover the finite possibilities for the primitive ratio from the rational map in $j$. This deals in particular with $s=1$.

In the remaining case use the product comparison over $J$ of the fixed-level note, with finite conductors of the two varying quadratic characters comparable to $s^2$. Delete the primes of $6s$ on both sides. It is unnecessary to delete any primes of $D$: at a prime where the target characters disagree, of rational norm $q$, good reduction gives an integral trace difference congruent to $8\bmod16$ and divisible by $D$ even for $q\mid D$ (the argument with ordinary unit roots and supersingular traces applies to the two good original and reference models). Thus $q\ge4D^2$. The derivation of the Burgess estimates on the fixed imaginary and real quadratic ideal lattices and the Brauer–Siegel lower bound are unchanged when the optional two prime ideals above $p$ are retained.

For the bad primes use the *same full exponent* in (2). For $q\le L$, (2) and Hasse give a positive integer $k$ with $|q+1-kD|\le2\sqrt q$. This is equivalent to
$$
                 (\sqrt{kD}-1)^2\le q\le(\sqrt{kD}+1)^2 .
$$
The interval contains $O(1+\sqrt{kD})$ integers, whose reciprocals are $O(1/(kD))$ for sufficiently large $D$. If $L<D/4$ no interval contributes for large $D$. Otherwise $k\ll L/D$, and
$$
           \sum_{\substack{q\mid b\\q\le L}}\frac1q\ll\frac{\sqrt L}D.
                                                                     \tag{5}
$$
Use $L=s^{1/2+3\delta}$ in the two-factor ideal-coefficient sums, with $\delta>0$ small. In the hypothetical range $s\le D^{4-\epsilon_0}$ choose $\delta$ so $L\le D^{2-\epsilon_1}$ with fixed $\epsilon_1>0$. The total contribution to the difference from all bad primes is $O_\sigma(L^{1+\sigma}\sqrt L/D)$ for arbitrarily small $\sigma>0$, using the divisor bound and the count of multiples of an ideal in a fixed quadratic field. It saves a fixed power of $D$. The short varying-variable sums and the fixed ideal lattice errors save a fixed power of $s$. The positive sum has its main term $\gg_\sigma Ls^{-\sigma}$, whereas the comparison has no main term. Taking $\sigma$ small gives a contradiction as $s$ tends to infinity. The two factors have disjoint support, giving (4) after relabeling $\epsilon$.
