# The two exact zero-digit coordinates of the ratio lattice

Use the good or quadratic-twist-good supersingular setting of [the two-coordinate test](R2119-the-full-interior-rectangle-of-tate-dual-local-coordinate-ratios.md), including its purely local version. Write $e=p^2-1$, $F=\mathbf Q_{p^2}(\lambda)$ with $\lambda^e=p$, and use the same marking. Let $\mathcal O$ be the integers of $\mathbf Q_{p^2}$, $\varphi$ their Frobenius and $k$ the residue field. In the true additive parameter write
$$
           X(z)=z^{-2}+\sum_{m\ge4}(m-1)G_m z^{m-2}.
$$
Use the actual lifted short equation in these coefficients. For an even integer $4\le a\le p-1$ put
$$
      D_a=\frac{(a-1)G_a+G_{pa}}{pa}-\frac{G_{e+a}}{e+a}.
$$

**Theorem (proved).** $G_a,G_{pa}$ and $D_a$ are $p$-integral, with
$$
          G_{pa}\equiv G_a\equiv pG_{e+a}/(e+a)\pmod p .
$$
There are two explicit additive coordinates identifying the local Kummer component of the orbit $\{a,pa\}$ with $k^2$, inertia acting on both coordinates by $v^a$. The coordinate-ratio subspace is exactly
$$
                  e_{[a]}W^{\rm loc}
                     = k\cdot\left(-\bar G_a/a,\overline{D_a}\right).     \tag{1}
$$
Thus a nonzero vector again forces primitivity of the actual global coordinate lattice on this orbit at integral invariants. In particular $a=4$ works whenever the reduction has nonzero $A$, and $a=6$ whenever it has nonzero $B$, where the equation is $y^2=x^3+Ax+B$. The two entries are given in the fixed local coordinates below, with no choice of lifts of the residue of an individual unit.

## 1. An additive description including the deeper coordinate

Represent a unit by $f(\lambda)$ with $f\in\mathcal O[[T]]^\times$ and put $F_n=[T^n]\log(f(T)/f(0))$. The coordinates are
$$
                A_a(f)=\bar F_a,\qquad
                B_a(f)=\overline{F_{e+a}+F_a/p-\varphi^{-1}F_{pa}} .
                                                                    \tag{2}
$$
In particular the second reading is not obtained by retaining only the coefficient at $e+a$.

Indeed $nF_n$ is integral by logarithmic differentiation. Moreover $pF_{pa}\equiv\varphi F_a\bmod p$, since the logarithm of
$f(T)^p/f^\varphi(T^p)$ belongs to $p\mathcal O[[T]]$ after normalization of the constant term. Here $f^\varphi$ has Frobenius applied just to its coefficients. Thus both expressions are integral before reduction and additive on products. They vanish on $p$th powers.

For independence of the representation take $f(\lambda)=1$. Division by $T^e-p$ writes $f=1+(T^e-p)g$, $g\in\mathcal O[[T]]$. At degrees $a,pa<e$ one has $F_a\equiv-pg_a\bmod p^2$ and $F_{pa}\equiv0\bmod p$, writing $g_i=[T^i]g$. At $e+a$ one has $F_{e+a}\equiv g_a\bmod p$: expand the logarithm after factoring off $1-pg$ and use $e+a<2e$. Constants have zero readings. This proves independence, and the formulas descend to classes of units modulo $p$th powers. Inertia replacing $\lambda$ by $[v]\lambda$ multiplies both readings by $v^a$, including the inverse Frobenius term.

These coordinates are onto $k^2$: the unit series $1+c T^{e+a}$ realizes the second axis, and $1+cT^a$ realizes every first coordinate. To see that they detect the whole orbit, filter the units by powers of $\lambda$. There is no contribution above depth $p(p+1)$ by logarithm and division by $p$. The only possible depths for the orbit are $a,pa,e+a$ since $pa>p+1$. Depth $pa$ contributes zero in the graded quotient modulo $p$th powers, by taking the $p$th power of $1+c\lambda^a$ with $pa<e+a$. Each remaining grade has dimension at most two over $\mathbf F_p$, and the valuation character is trivial. Hence surjectivity and equivariance prove the isomorphism. This argument keeps the effect of the depth $pa$ term on depth $e+a$ in (2).

## 2. A lifted formal coordinate calculation

Use $t=-x/y$ and the exact series $t(T)$ of [the supersingular parameter construction, §1](R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts.md). In the following equations $z(t)$ is the formal logarithm and $S(T)=z(t(T))$. With $q=p^2$ put
$$
      A_0(t)=\frac{[p](t)+t^q}{pt},\qquad
      B_0(T)= A_0(t(T))^{q/e}.
$$
The good rational special fibre gives $[p](t)=-t^q\bmod p$, and $A_0\in1+t^4\mathbf Z_p[[t]]$ by the short equation and the expansion of the formal logarithm. From $t(T)=T A_0(t(T))^{1/e}$ we get exactly
$$
                [p](t(T))=(pT-T^q)B_0(T),\qquad
                S(T)=p^{-1}z((pT-T^q)B_0(T)).
$$
Through relative degree $e+a$ one has
$$
                      S(T)/T=1-T^e/p+R(T),                           \tag{3}
$$
where $R$ has zero constant, is divisible by $p$ throughout this range and by $p^2$ in degrees less than $p$.

To check this, in the binomial expansion of $B_0$ the positive powers indexed by $j$ that occur have $j\le(e+a)/4<q$, with coefficient of valuation at least $2-v_p(j)$ by the binomial recursion. Through degree $a$ all such coefficients are divisible by $p^2$. This proves the assertions for $(1-T^e/p)B_0$. The nonlinear terms of $z=\sum z_m t^m$ start at $m=5$ and satisfy $v_p(z_m)\ge-v_p(m)$. Their terms without the factor $T^e$ have valuation at least $m-1-v_p(m)$; those with it have valuation at least $m-2-v_p(m)$ and there is no term needing two such factors. This proves (3). It also shows that $[T^{e+a}]\log(S/T)$ vanishes modulo $p$, since one may separate $\log(1+R)$ and the correction $-T^e/(p(1+R))$ at this precision. The same log has coefficients divisible by $p^2$ at $a$ and by $p$ at $pa$.

## 3. Extraction using one rational multiple

Choose $2\le j\le p-2$ such that
$$
              I_a\not\equiv0\bmod p,\qquad
              I_m=(1+j)^m+(1-j)^m-2-2j^m .
$$
For $a<p-1$ this is possible because the polynomial has degree $a-2<p-3$ with leading coefficient $a(a-1)$. For $a=p-1$ it takes value $-2$ on every such $j$. For $T=\lambda$ the labels $1,j$ correspond to points differing by multiplication by the integer $j$, by additivity of the marking. Thus the integral unit series
$$
     f(T)=\frac{T^2}{1-j^{-2}}\big(X(S(T))-X(j S(T))\big)
$$
represents the normalized difference. Its integrality follows by writing $X(S(T))=x(t(T))$ and $X(jS(T))=x([j](t(T)))$ **as formal series**. It is these integral series, not a substitution of torsion into the additive logarithm, which are evaluated.

By the twice-differentiated addition law over characteristic zero,
$$
       \log f=-2\log(S/T)+\sum_{m\ge4} L_m S^m,\qquad
                    L_m=-G_m I_m/m                                   \tag{4}
$$
with odd coefficients zero. The numbers $mL_m$ are integral for $m<e$: logarithmically differentiate the normalized difference in the additive variable, using integrality of its series through degrees $<e$ as in the supersingular parameter construction. For $e\le m<e+a$, those terms of $S^m$ needed below have relative degree $<p$. To treat possible denominators directly, set $Q(T)=T(1+R(T))$. Up to relative degree $e+a$, the substitution of $S$ for $Q$ in the sum in (4) gives the correction
$$
                   -\frac{T^e}{p}\sum_{m\le a} mL_m T Q^{m-1}
$$
at the required absolute degrees. At degree $e+a$ it is $-aL_a/p$ modulo $p$ since $Q/T\equiv1\bmod p^2$ through degree $a$. The analogous assertion with $a$ replaced by any $0\le i\le a$ holds at $e+i$, setting $L_i=0$ below four.

In particular $p L_m$ is integral for $e\le m\le e+a$. Here are details to avoid assuming integrality of the higher additive coefficients. Compare (4) at degrees $e+i$ in increasing order. The left coefficients are integral since the only index divisible by $p$ is $e+1=p^2$, which is odd, and that coefficient is zero by parity. The log term on the right has at worst a denominator $p$ by (3). In $L_m Q^m$ with $m<e$, every positive relative degree has a factor $p$ cancelling any denominator of $L_m$ (these have valuation at least $-1$). For $m\ge e$ already treated use the same argument and induction. The correction above has at worst denominator $p$. This proves the claim. Moreover at degree $e+a$ **all** the lower $L_m Q^m$ terms vanish modulo $p$: for $m\ge e$ this uses $p^2$ in low relative degree, and for $p\mid m<e$ it uses $(1+R)^m\equiv1\bmod p^2$ by the binomial theorem. The same reasoning at $pa$ and $a$ now gives
$$
            F_a\equiv L_a\bmod p^2,\qquad
            F_{pa}\equiv L_{pa}\bmod p,\qquad
            F_{e+a}\equiv L_{e+a}-aL_a/p\bmod p.                       \tag{5}
$$
The middle congruence is a congruence of elements possibly of valuation $-1$.

Since $I_{pa},I_{e+a}\equiv I_a\ne0\bmod p$, (5), integrality of $F_{e+a}$, and $p F_{pa}\equiv F_a\bmod p$ prove the two asserted congruences for $G$ and the integrality of $G_{pa}$. Substituting (5) in (2) gives before reduction
$$
          -\frac{G_{e+a}}{e+a}I_{e+a}
              +\frac{(a-1)G_a I_a+G_{pa}I_{pa}}{pa}.
$$
Here $\varphi$ is trivial on rational coefficients. For the integer bases occurring in $I_m$, all prime to $p$, expansion modulo $p^2$ gives
$$
                 I_{pa}-I_a\equiv a(I_{e+a}-I_a)\pmod {p^2}
$$
since $pa-a=a(p-1)$ and $e=(p+1)(p-1)$. The two $G$ congruences therefore permit replacement of both $I$'s by $I_a$ modulo $p$ in the **combined** expression. The result is $I_a D_a$. This proves integrality and gives the two readings of $f$.

Finally divide this difference by its translate by a label $v$ with $v^a\ne1$. The normalization contributes only a Teichmüller factor, and the readings are multiplied by $1-v^a$. The resulting formal vector is a generator at the orbit over $\mathbf Z_p[C]$: its coefficient $(1-v^a)I_a$ is a unit there, and this orbit is disjoint from the three symmetric-square characters. For global sources one may now apply [the ratio homomorphism, §1](R2119-first-cartan-exit-and-the-two-divided-classes-of-the-actual-pole-ideal.md). For an arbitrary local lift, a formal relation also evaluates to a root of unity. Indeed the rational function $\psi_m$ of divisor $[m]^*[O]-m^2[O]$ with leading coefficient fixed by its pole satisfies
$$
 x([m]P)-x([m]Q)
    =(x(P)-x(Q))^{m^2}
     \frac{\psi_m(P+Q)\psi_m(P-Q)}
          {\psi_m(P)^2\psi_m(Q)^2}
$$
up to a sign, by the sigma addition identity with $\psi_m(P)=\sigma(mz_P)/\sigma(z_P)^{m^2}$ for odd $m$. Take $m=1+2p$; all arguments are nonzero of order $p$. With a product of formal vectors summing to zero the $\psi_m$ terms cancel since $\psi_m$ is even as a function of the point for odd $m$. Thus the product raised to $m^2-1$ is a root of unity. In our local field roots of unity have no component on this orbit modulo $p$th powers. This proves the requisite factorization locally and hence (1). For the last examples the equation gives $X_2=-A/5$, $X_4=-B/7$ by comparing coefficients in $(X')^2=4(X^3+AX+B)$.
