# R1503 — 第一个反圆分层中的完整原标角迹及精确第三数字判据

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-full-angular-trace-of-weight-one-in-the-first-anticyclotomic-field-of-the-coefficient-225-curve.md)。以下保留全部证明正文。

# A full angular trace of weight one in the first anticyclotomic field of the coefficient-225 curve

Let $E:y^2=x^3+225$, let $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and take the marked differential $\omega=dx/(2y)$. Write $\mathcal O_K=\mathbf Z[(-1+\delta)/2]$. Fix the smoothing ideal $\mathfrak l$ and its Robert function on $E$ from [the fixed primitive Hamilton shell](../notes/2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md). Use $f={}_{\mathfrak l}\theta_E^{-1}$. One can also take the Hamilton isogeny-norm quotient in that source. Its binomial transfer gives the same test multiplied by the fixed nonzero integer $-d$, which is a unit at all sufficiently large study primes.

We work at sufficiently large rational $p\equiv-1\pmod {90}$. Further fixed congruences on this ray are allowed. Put $F=K_p$, $q=p^2$ and $\mathfrak f=(90)$. Take the old component $A_0$ of the full marked point of modulus $\mathfrak f p^2$, and its component $R$ of exact order $p^2$. Thus $R$ generates $E[p^2]$ over $\mathcal O_K/p^2$. The orbit $\mathcal A$ of $A_0$ under the kernel of the finite part of the Hecke character of $E$ is the complete old orbit of 648 points. It is fixed on our ray. Define the rational function
$$
      J(Z)=\sum_{A\in\mathcal A}\frac{d\log f}{\omega}(A+Z).
      \tag{1}
$$
It is defined over $K$: the arithmetic action on the old points is exactly that finite kernel, and the logarithmic derivative of the specified function is defined over $K$. The functions $f(A+Z)$ and their reciprocals are integral at the formal disc of $Z=O$ outside a fixed finite set. For our smoothing, the support of its divisor is in $E[\mathfrak l]$, while the marked $A$ have prime-to-$\mathfrak l$ order and are nonzero. We enlarge the fixed exceptional set to retain these conditions after reduction.

Let $D_1/K$ be the degree-$p$ layer in the anticyclotomic $\mathbf Z_p$-extension. The local extension $D/F$ at its unique prime over $p$ is totally ramified cyclic of degree $p$, with unique lower break one. Indeed the full wild unit quotient modulo $1+p^2\mathcal O_F$ is the additive residue field, and the quotient giving $D$ kills precisely the rational line. All its nontrivial characters have conductor exponent two over $F$ by local reciprocity. Normalize $v_D$ by $v_D(p)=p$ and set $v_D(0)=+\infty$. Fix a generator $\sigma$ of $\operatorname{Gal}(D_1/K)$ compatible with the cyclic marking in [the local quadratic derivative](../notes/2026-12-09-the-local-quadratic-derivative-of-the-actual-robert-products-and-four-honda-coefficients-at-an-inert-prime.md).

## The marked global number

Write $x\in(\mathcal O_K/p^2)^\times$ uniquely as $\widetilde u(1+p\widetilde a)\bmod p^2$, with $u\in\mathbf F_q^\times$, $a\in\mathbf F_q$ and Teichmüller lifts at $p$. Write $j(x)\in\mathbf F_p$ for the index of its anticyclotomic image. In these coordinates $j(\widetilde u(1+p\widetilde a))=\kappa(a-a^p)$ for the fixed scale $\kappa^p=-\kappa\ne0$. In particular $j$ is a homomorphism to the additive group and it is trivial on $(\mathbf Z/p^2)^\times$. The cyclic subgroup $C=\langle[x]R\rangle$ of order $p^2$ determines a unique label $j(C)=j(x)$, since its generators differ by exactly the rational units modulo $p^2$. Define
$$
    \xi_j=\sum_{\substack{C\subset E[p^2]\text{ cyclic of order }p^2\\
                     j(C)=j}}\ 
               \sum_{\langle T\rangle=C} J(T),
          \qquad \xi_p=\xi_0.                                      \tag{2}
$$
Changing the initially marked generator shifts the labels by a constant. All the $\xi_j$ are conjugate and therefore have the same valuation.

To see the field in (2), apply the class-number-one CM ray description. Via the Hecke character the full ray action is the product of the old kernel and $(\mathcal O_K/p^2)^\times$: on principal ideals its value is $a\eta(a)$, where $\eta(u)=u^{-1}$ on $\mu_6$. Each old unit class modulo the global units has exactly one representative in $\ker\eta$, and the component at $p$ is arbitrary by the Chinese remainder theorem. The entire old kernel fixes (1), and the stabilizer of the index is precisely the kernel of the quotient to $D_1/K$. Thus $\xi_p\in D_1$ and $\sigma^j\xi_p=\xi_j$. A different additive marking composes these identities with the matching automorphism of the cyclic index. No individual torsion-point value in (2) is asserted to lie in $D_1$.

For $s_p=v_p([t^2]\mathscr L_{\mathfrak l,v})$ in the integral normalization of the local quadratic derivative, we prove
$$
               v_D(\xi_p)\ge3,\qquad
               s_p=0\Longleftrightarrow v_D(\xi_p)=3 .             \tag{3}
$$
The integer on the right is independent of $p$. The quantity being valued is a globally defined algebraic number with the complete old projection.

## Evaluation on two successive isogenies

For a finite subgroup $C$ of $E[p^2]$ use $\phi_C:E\to E_C=E/C$ and its function-field norm $\mathcal N_C$. Then $(\mathcal N_C f)(\phi_C P)=\prod_{T\in C} f(P+T)$. Work temporarily over a finite local field containing the points in question and the subgroup. All curves have good reduction. Choose a Néron differential $\omega_C$ and set $\phi_C^*\omega_C=\lambda_C\omega$. Logarithmic differentiation gives the exact equality
$$
       \sum_{T\in C} J(T)
        = \lambda_C\sum_{A\in\mathcal A}
                \frac{d\log(\mathcal N_C f)}{\omega_C}(\phi_C A).
       \tag{4}
$$
The left side uses each point once, including $O$. The right side is unchanged by rescaling $\omega_C$. The displayed derivatives on $E_C$ are integral at these marked points. In fact the finite flat isogeny on the good models sends the formal translates of the old marks to the formal translates of their images. Modulo the maximal ideal the kernel is connected, as $E$ is supersingular, and the sole geometric preimage of $\overline{\phi_C A}$ is $\bar A$. The original $f$ is a unit near that point of the special fiber. Its norm and inverse are therefore regular units near the marked image, and division by a Néron differential is integral.

For an order-$p$ subgroup $L$ we have $v_F(\lambda_L)=1/(p+1)$, with the extension of $v_F$ normalized by $v_F(p)=1$. For a cyclic order-$p^2$ subgroup $C$ we have $v_F(\lambda_C)=1/p$. Here is a direct check in the formal parameters of the good models. The reduction of $\phi_C$ is purely inseparable of degree $|C|$. Weierstrass preparation factors its power series as a unit times the product of the linear factors at the kernel parameters. Its linear coefficient has valuation equal to the sum of the valuations of all its nonzero kernel parameters. In $E[p]$ every nonzero parameter has valuation $1/(q-1)$, and a primitive parameter at level $p^2$ has valuation $1/(q(q-1))$, by the Lubin–Tate Newton polygon. There are $p-1$ points of the first kind on $C$ and $p^2-p$ of the second. Their contributions add up to $1/p$; the first contribution alone is $1/(p+1)$.

The inner sum in (2) is the difference between (4) for $C$ and for $L=pC$. In particular every such difference has positive valuation. Its sum $\xi_p$ belongs to the maximal ideal of $D$. More precisely, for each $L$ there are $p$ cyclic lifts $C$ with $pC=L$. Their distinct labels run over $\mathbf F_p$: they correspond to the quotient of the last wild CM scalars by the rational line, while the first-level line is fixed by all these scalars. Hence the sum of the parent contributions appearing in any one fixed $\xi_j$ is the same $K$-rational number
$$
  B_p=\sum_{L\subset E[p],\ |L|=p}\sum_{T\in L}J(T)
      =\sum_{T\in E[p]}J(T)+pJ(O).                                 \tag{5}
$$
It is in $p\mathcal O_F$ by rationality and the positive valuation just proved. In particular the order-three test (3) is also valid for the sum of the right sides of (4) over the children of label zero with this single parent term omitted. The new curves and differentials remain in (4), and all $p+1$ lines at the first stage are retained.

## The cyclic difference at the weakly ramified place

For $j\in\mathbf F_p$ take its representative $0,\ldots,p-1$ in the binomial, and put
$$
              D_2=\sum_{j=0}^{p-1}\binom j2\sigma^j .
$$
The residue in equation (13) of the local quadratic derivative is exactly the reduction of $p^{-1}D_2\xi_p$, up to its stated unit scalings. Indeed the units $\widetilde u(1+p\widetilde a)$ enumerate all primitive points in $E[p^2]$, and the surviving residue embedding in that equation already removed the twist times its differential multiplier. Grouping by their labels is precisely (2). In particular $D_2\xi_p\in p\mathcal O_D$, and its quotient has nonzero residue if and only if $s_p=0$.

In $\mathbf F_p[\langle\sigma\rangle]$ one has
$$
                       D_2=\sigma^2(\sigma-1)^{p-3}.                  \tag{6}
$$
Indeed $1+X+\cdots+X^{p-1}=(X-1)^{p-1}$ in characteristic $p$. Apply $X^2(d/dX)^2/2$ before substituting $X=\sigma$; $\binom{p-1}{2}=1\bmod p$. When acting on an element of the maximal ideal the integral error from lifting (6) belongs to $p\mathfrak m_D$.

Choose a uniformizer $v$ of $D$. Since the extension has break one, $\sigma(v)=v+c v^2\bmod v^3$ with nonzero residue $\bar c$. Residue Teichmüller representatives belong to $F$ and are fixed. For each $x\ne0$ with $v_D(x)=k\ge1$, expansion at $v$ gives
$$
    v_D((\sigma-1)x)\ge k+1,\quad
    v_D((\sigma-1)x)=k+1\quad\text{if }p\nmid k.                    \tag{7}
$$
Indeed the leading possible coefficient is $k\bar c$ times the leading residue of $x$; every higher starting term has difference divisible by $v^{k+2}$. This also proves the lower bound when $p\mid k$, and zero causes no exception to the bound. If $k=1,2,3$, the successive pre-increment orders for $p-3$ applications of (7) are $k,\ldots,k+p-4$, all between $1$ and $p-1$. Equality persists at every step. For $k\ge4$ the uniform lower bound gives at least $p+1$. As $\sigma^2$ preserves valuation and the lift error belongs to $\mathfrak m_D^{p+1}$, the integer $v_D(D_2x)$ is exactly $k+p-3$ for $k=1,2,3$, and at least $p+1$ for $k\ge4$. Apply this to $x=\xi_p$. The known integrality $v_D(D_2\xi_p)\ge p$ rules out $k=1,2$. At $k=3$ the quotient by $p$ has nonzero residue; all larger orders give zero residue. This proves (3).

One consistency check gives exact vanishing of the unweighted global trace on the full ray. By the original Robert norm distribution for multiplication by an integer prime to the smoothing degree,
$$
   \operatorname{Tr}_{D_1/K}(\xi_p)
      =\sum_{T\in E[p^2]\setminus E[p]} J(T)
      =\sum_{A\in\mathcal A}
        \left(p^2\frac{d\log f}{\omega}([p^2]A)
                        -p\frac{d\log f}{\omega}([p]A)\right)
      =p(p+1)J(O) .                                                   \tag{8}
$$
The last equality uses $[p^2]A=A$, $[p]A=-A$ and the evenness of $f$ (or equality under inversion up to a constant). For the Hamilton quotient the same computation follows from the three genuine Robert factors and commuting the prime-to-old pullbacks with the $p$-norm. The different of $D/F$ has exponent $2(p-1)$ from its one weak break. Thus $\operatorname{Tr}_{D/F}(\mathfrak m_D^3)\subset p^2\mathcal O_F$, by the definition of the inverse different (equivalently $\lfloor(2(p-1)+3)/p\rfloor=2$). Combining (3) and (8) gives $J(O)\equiv0\bmod p$. It is one fixed algebraic number on this ray. There are infinitely many primes in the ray, so $J(O)=0$ and the trace in (8) vanishes in characteristic zero. In particular the parent term (5) vanishes on the ray as well.

The uniformizer order three in (3) measures the first successful local test. It does not bound the first successful layer when $s_p>0$, and the present argument does not show that equality in (3) occurs for infinitely many inert primes.
