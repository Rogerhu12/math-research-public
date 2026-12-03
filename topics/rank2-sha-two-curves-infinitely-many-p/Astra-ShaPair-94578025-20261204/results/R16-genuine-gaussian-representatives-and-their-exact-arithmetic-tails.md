# R16 — Genuine Gaussian representatives of one marked elliptic difference class

**已证明，中间结果。主目标尚未解决。**

Fix an individual based numerator $J(t)=\log_{\omega_A}F(t)$ on $A:y^2=x^3-5x$ from the registered conductor-800 calculation. It has fourth-order contact at its marked center. Choose a fixed genuine marked Gaussian branch $P$ of infinite-order multiplier $\gamma$, with $P(X)=\gamma X$ in the period coordinate $X=t+O(t^2)$. Write $\delta=P-1$. Use the raw algebraic parameter $t$, the normalized absolute values of the fixed number field $K$, and the invariant $\tau$ of André §5.3.

## Exact geometric tail

For every fixed nonzero logarithm $Y=\log_{\omega_A}G(t)$ of a genuine based algebraic map germ into this target (including finite common marked correspondences and rational quasi-maps), put $a=\operatorname{ord}_tY$. Then
$$
                              \tau(Y)=\frac1{2a}.                            \tag{1}
$$
Clear fixed quasi-map denominators. Multiplication by a fixed nonzero integer does not affect the tail. In a smooth target parameter $z$ we have $z(G(t))=u t^a+O(t^{a+1})$, integral with $u$ a unit outside a fixed finite set. Write $\lambda_A(z)=\sum b_jz^j$; the invariant differential is integral, hence $jb_j$ is integral and $b_1$ is a unit. At good ordinary/split primes $p$, comparing degree $p$ in $\lambda_A([p](z))=p\lambda_A(z)$ gives $v_p(b_p)=-1$. Consequently all source jets strictly below $ap$ are integral and $v_p([t^{ap}]Y)=-1$: only $b_pu^p$ contributes a nonintegral term. At good inert primes the target formal group has height two. Every coefficient of $[p](z)$ below degree $p^2$ is divisible by $p$. Induction on $j<p^2$ in the same identity yields integrality of $b_j$: $(p-p^j)b_j$ is a sum of integral lower-index terms, each divisible by $p$. All source jets below $ap^2$ are therefore integral.

For $N_0=\lfloor n/a\rfloor$, the maximum negative valuation through order $n$ at every good prime $p\le N_0$ is at most $\lfloor\log_p N_0\rfloor$. At every retained split $p\le N_0$ it is at least one at each $v\mid p$. The weights $[K_v:\mathbf Q_p]/[K:\mathbf Q]$ sum to one. The higher prime powers in the upper bound cost at most $O(\sqrt{N_0}\log N_0)$; the whole inert contribution obeys this bound since only $p\le\sqrt{N_0}$ can occur. For each fixed cutoff $L$ beyond the finite exceptional primes, excluding the good primes below $L$ costs $O_L(\log n)$. The prime number theorem in the split progression gives $n/(2a)+o(n)$ in the numerator defining the tail. This proves (1); in particular $\tau(J)=1/8$.

## Geometric representatives with arbitrarily large contact

For each fixed integer $N\ge1$, let
$$
 B_N(z)=\prod_{m=1}^{N}(z-\gamma^m),\qquad
 Q_N(z)=B_N(z)\left(B_N(1)^{-1}
       -\frac{B_N'(1)}{B_N(1)^2}(z-1)\right).
$$
As $\gamma$ is nontorsion, all denominators are nonzero. We have $Q_N(1)=1,\ Q_N'(1)=0$, so $R_N=(Q_N-1)/(z-1)^2\in\mathbf Q(i)[z]$. In particular
$$
               J_N:=Q_N(P)J=J+\delta^2 R_N(P)J.                            \tag{2}
$$
These are genuine geometric logarithms. On a common finite cover, the finitely many iterates of the marked correspondence are actual algebraic branches at the chosen center. Add their maps into $A$ and use $\operatorname{End}^0(A)=\mathbf Q(i)$ in its fixed differential embedding for all Gaussian coefficients. Fixed quasi-map denominators can be cleared. All claims about finite exceptions are made with $N$ fixed. The correcting logarithm is analytic on the original entire residue disk outside its fixed exceptional primes. Equation (2) preserves exactly the same marked class modulo second Gaussian differences, including the same local secondary wherever its original quotient readout is defined. No comparison of two different Selmer conditions occurs.

Writing $J=\sum j_mX^m$ gives $[X^m]J_N=Q_N(\gamma^m)j_m$; hence $a_N=\operatorname{ord}_tJ_N>N$. At a large good inert prime $J(t)$ is analytic on the open unit disk by termwise integration of its algebraic differential, while $X=T/B$ has poles at the first true nodes by R18. A nonconstant polynomial in $X$ therefore cannot agree with this analytic germ: such an identity would persist meromorphically on a common disk containing a node. As $J$ is nonconstant, its $X$-expansion has infinite support. The powers of $\gamma$ are distinct, so a nonzero polynomial $Q_N$ annihilates only finitely many of these supported indices and $J_N\ne0$.

Combining (1) and (2) shows
$$
        0<\tau(J_N)=\frac1{2a_N}\le\frac1{2(N+1)}.
$$
The infimum of the raw André tail over the above true representatives of this one quotient class is zero, and the fixed-order jets of these representatives tend to zero in the formal jet topology. No single nonzero fixed geometric representative in this family has zero tail. The actual normalized order for an elliptic $n$-jet under a contact-$a$ substitution is $an$; relative to that same elliptic jet the factor $a\tau(Y)$ is always $1/2$.

## A fixed-place cost of this family

Take one of the R43 angles $\gamma=\alpha/\bar\alpha$ with split prime norm $l=N\alpha$ chosen outside all original marking/curve exceptions. At a place $v\mid l$ with $|\gamma|_v=l$ use $v(l)=1$. The ordinary Taylor radius $r$ of $J$ in $X$ here is finite and positive. Indeed $X=C\log q$ in the integral marked Serre–Tate coordinate $q=1+s$, where $C$ is a unit. The integral differential $q\partial_qJ$ is the Amice transform of a bounded additive measure $\mu$ on $\mathbf Z_l$. This measure cannot be supported on $\{0\}$, since a bounded measure supported on a single point is a multiple of its Dirac mass, making $J$ linear in $X$, contrary to contact four. Let $e\ge0$ be the least shell index with nonzero restriction of $\mu$ to $l^e\mathbf Z_l^\times$. Some power $(x/l^e)^b$, $b\ge0$, then has nonzero integral over this shell, by polynomial density on the units. For $m_\nu=b+1+(l-1)l^\nu$, the values $l^{-e(m_\nu-1)}\int x^{m_\nu-1}\,d\mu$ converge to that nonzero integral: convergence on the minimal shell is uniform and the deeper shells contribute zero in the limit. At every positive weight $|\int x^{m-1}\,d\mu|\le O_v(1)l^{-e(m-1)}$. The identity
$$
                 m!C^m[X^m]J=\int x^{m-1}\,d\mu
$$
and Legendre's formula thus give exactly $r=l^{e-1/(l-1)}$.

Write $d_N=\deg Q_N\ge N$. In the finite sum $J_N=\sum_{j=0}^{d_N}c_j J(\gamma^jX)$, the unique top term has ordinary Taylor radius $r l^{-d_N}$ while every other nonzero term has strictly larger radius. By subtraction the sum has exactly the smallest radius. The changes $t\leftrightarrow X$ have unit tangent and are analytic isometries on a fixed small disk at this one place. Hence for every sufficiently large $N$ the $t$-Taylor radius is also exactly $r l^{-d_N}$. This place alone contributes at least $([K_v:\mathbf Q_l]/[K:\mathbf Q])d_N\log l-O_v(1)$ to $\rho(J_N)$. The computed radius is the ordinary Taylor radius; this does not upper-bound the allowed radius of simultaneous meromorphic uniformization in André's theorem. For this family, the vanishing infimum of $\tau$ is accompanied by unbounded $\rho$.

Sources are the registered common-800 pair of genuine maps and exact fourth contact, R18's actual first nodes, R43's ray primes/marked Gaussian angles and R49's integral Serre–Tate comparison, together with André §5.3 and Theorem 5.4.3 (https://doi.org/10.1515/9783110198133.1.55) and Tang §§3.1.3–3.1.5 (https://math.berkeley.edu/~ytang/p-curv.pdf#page=9).

Registered source links: [common-800 maps](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md), [fourth contact](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-fourth-contact-on-the-common-conductor-800-curve.md), [R18 periods/nodes](../../Astra-TwoSha-421b40c0-20261203/results/R18-one-fixed-quadrature-on-the-same-nodes-at-all-primes.md), [R43 fixed angles](../../Astra-TwoSha-421b40c0-20261203/results/R43-thirteen-fixed-gaussian-isogenies-with-tame-primitive-primes.md), [R49 ordinary coordinate](../../Astra-TwoSha-421b40c0-20261203/results/R49-ordinary-serre-tate-measure-and-the-original-signed-square.md), [our raw-tail convention](R14-the-original-euler-equation-forces-a-positive-raw-arithmetic-tail.md).
