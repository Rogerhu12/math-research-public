# R3261 — Two actual norm-compatible units of the heat disk and the exact linear term of their twisted division

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-actual-norm-compatible-units-of-the-heat-disk-and-the-exact-linear-term-of-their-twisted-division.md)。以下保留全部证明正文。

# Two actual norm-compatible units of the heat disk and the exact linear term of their twisted division

Fix a sufficiently large split prime and the [two-step trace](../notes/2026-12-13-a-weight-four-eigenvalue-for-the-exact-frobenius-trace-and-recovery-of-the-entire-ordinary-angular-obstruction-from-arbitrarily-sparse-cartier-extractions.md) of the original $E_{225}$ heat primitive $V(t)$. Keep $Y,\Phi,\lambda=pu,u=\bar\pi^{-2},\eta,c=\eta/u^2,\omega=dV,T=T_\Phi$ from that calculation. In particular $\eta\ne1$ since its complex absolute value is $p^{-1/2}$. We impose **no** unit condition on $1-\eta$. Write $\mathcal O$ for the completed unramified integers, $\phi$ for arithmetic Frobenius on coefficients, and
$$
 S(t)=\exp(Y(t)/(4\Omega_p^2))-1,\quad
 [a]_t=Y^{-1}(aY),\quad \gamma=1+p,\quad \Delta=\mu_{p-1}.
$$
For $a\in\mathbf Z_p$, the indicated multiplication is integral over $\mathbf Z_p$ since it is multiplicative multiplication by $a$ in the integral parameter $S$. We use $\Phi=[\lambda]_t$.

Choose a unit $\beta\in\mathcal O$ satisfying $\phi^2\beta=c\beta$ and a unit $\rho$ in the unramified quadratic ring with $\phi\rho=-\rho$. Such a $\beta$ exists: start with a nonzero root of $x^{p^2-1}=\bar c$ in the residue field, and multiply successive approximations by $1+p^j y$, solving an equation $y^{p^2}-y=b$ over that field at each step. A nonzero Teichmüller lift of a trace-zero residue gives $\rho$.

For each $\alpha=\beta,\rho\beta$ start with the following explicitly given formal unit:
$$
 U_\alpha=\exp\left((\phi\alpha)V(t)+\frac{c\alpha}{p}V(\Phi(t))\right),
 \qquad
 B_\alpha=\prod_{\delta\in\Delta}
                  U_\alpha([\delta]_t)^{1/((p-1)\delta)} .
$$
We call a series $Z\in1+t\mathcal O[[t]]$ norm-compatible here if
$$
           \prod_{\Phi(z)=t}Z(z)=(\phi Z)(t)                            \tag{1}
$$
on the open disk. The product is over the $p$ preimages on this disk, with ordinary values of the convergent series. We prove the following assertions.

* $U_\alpha$ and $B_\alpha$ are integral and norm-compatible, with $\phi^2 Z=Z^c$.
* There is a **unique** $W_\alpha\in1+t\mathcal O[[t]]$ satisfying
$$
 \frac{W_\alpha([\gamma]_t)}{W_\alpha(t)^\gamma}=B_\alpha(t)^{1-\eta},
                   \qquad \phi^2 W_\alpha=W_\alpha^c,\qquad (1).        \tag{2}
$$
It satisfies $W_\alpha([\delta]_t)=W_\alpha^\delta$ for every $\delta\in\Delta$.
* With $t_p$ the original angular derivative valuation,
$$
       \min_{\alpha=\beta,\rho\beta} v_p(W_\alpha'(0))=t_p .             \tag{3}
$$
In particular the two divisions can both be made with zero linear term exactly when the whole usual $p$-primary Tate–Shafarevich group of the original rank-two curve is infinite. Every depth of (3) is retained. The two inputs use the same rational analytic series and the same Frobenius lift.

## Integrality and the norm constant

For any integral differential $X$ with $TX=\phi X$ and $L=\int_0^t X$, one has $\exp L\in1+t\mathcal O[[t]]$. In fact the trace comparison with $t^p$ gives
$$
 a_{pn}(X)-\phi a_n(X)\in p^{1+v_p(n)}\mathcal O,\qquad
                      pL-(\phi L)(t^p)\in p t\mathcal O[[t]] .
$$
Here $a_n$ denotes the coefficient at $t^{n-1}dt$. Consequently $Z=\exp L$ satisfies $Z^p=(\phi Z)(t^p)(1+pR)$ with $R\in t\mathcal O[[t]]$. Induct on the coefficient degree $n$. The contribution from previous coefficients on the left agrees modulo $p$ with the right side at that degree by residue Frobenius. The new contribution on the left is $p[t^n]Z$. This proves the claim.

In the multiplicative parameter set $e_y=(1+S)^y\,d\log(1+S)$. For an integral measure $\nu$ on $\mathbf Z_p$ write $X=\int e_y\,d\nu(y)$. This representation is injective by density of binomial polynomials among continuous functions. The trace calculation gives
$$
 T e_y=u^{-1}{\bf1}_{p\mid y}e_{y/\lambda},\qquad
 \phi(e_y)=u^{-1} e_{y/u}.
$$
In the first formula a vanishing indicator means zero. Thus $TX=\phi X$ is equivalent to
$$
                  \nu(pD)=(\phi\nu)(D)                                \tag{4}
$$
for compact open $D\subset\mathbf Z_p$. Likewise $\phi^2 X=cX$ is equivalent to
$$
                  \phi^2\nu=\eta [u^2]_*\nu,                           \tag{5}
$$
where the pushforward is by multiplication on the exponent variable.

Suppose (4) holds and $\int_{\mathbf Z_p^\times}y^{-1}\,d\nu=0$. Then the integral $Z=\exp L$ just constructed satisfies (1) exactly. Indeed $d\log$ of the product on the left is $TX$, by summing the $p$ inverse branches in the multiplicative coordinate on each sufficiently small disk. The identity on $e_y$ follows from the sum of the $\zeta^y$ for $\zeta^p=1$ and passes to the integral. To see the constant globally, evaluate the quotient of the two sides after substituting $t=\Phi(z)$. It is an analytic function of $z$ on the whole open disk, with zero derivative, hence constant by its power series at zero. At $t=0$ the logarithm of the product is
$$
 \sum_{\zeta^p=1}\int\frac{\zeta^y-1}{y}\,d\nu(y)
                       =-p\int_{\mathbf Z_p^\times} y^{-1}\,d\nu(y)=0 .
$$
At $y=0$ the integrand means $\log\zeta=0$. Termwise integration is valid since $\binom{y}{n}/y=\binom{y-1}{n-1}/n$ has norm at most $|1/n|_p$ for $n\ge1$. The product is a principal unit in the completed unramified field: $S^{-1}$ and $Z$ have unramified coefficients and the roots were all included. The logarithm is injective on these units for odd $p$. This proves (1) including the constant.

## The original measure, and division on its unit part

Let $\mu$ be the [original integral measure](../notes/2026-12-13-every-denominator-jump-of-the-other-period-primitive-at-split-primes-and-the-two-digit-return-of-the-original-angular-moment.md) with moments $\Omega_p^n u_n$. Its restriction to $p\mathbf Z_p$ equals $\eta[\lambda]_*\mu$. Thus
$$
     T\omega=(\eta/u)H(\lambda Y)dY=(c/p)d(V\circ\Phi).
$$
It follows that $X_\alpha=d\log U_\alpha=(\phi\alpha)\omega+\alpha T\omega$ satisfies $TX_\alpha=\phi X_\alpha$ and $\phi^2 X_\alpha=cX_\alpha$. The measure of $X_\alpha$ has mass zero, and its unit restriction is
$$
             4\Omega_p^2(\phi\alpha)(x\mapsto x^2)_*
                               (\mu|_{\mathbf Z_p^\times}).            \tag{6}
$$
The second summand in $X_\alpha$ only has exponents divisible by $p$. Invariance of $\mu$ under the sixth roots follows from its moments since $6\mid n$ on their support. In particular the inverse first moment of (6) vanishes. This proves the claims for $U_\alpha$. The measure for $d\log B_\alpha$ is the average of the multiplicative translates by $\Delta$, as pullback acts by $\delta[\delta]_*$ on the measure of a differential. It has the same total mass and satisfies (4), (5) with inverse first moment zero. Denote its unit restriction by $b_\alpha$. It has mass zero by (4).

Identify $\Delta$-invariant unit measures with measures on $\Gamma=1+p\mathbf Z_p$ by pushforward $y\mapsto\langle y\rangle$. The inverse uses uniform averaging on $\Delta$. The group ring of integral measures on $\Gamma$ is $\mathcal O[[X]]$ under $[\gamma]\mapsto 1+X$. Explicitly a measure maps to the integral of $(1+X)^{\ell(y)}$ with
$$
                   \ell(y)=\log\langle y\rangle/\log\gamma.
$$
This is the binomial expansion on $\mathbf Z_p$ via $\ell$. The coefficients against the binomial basis are arbitrary integral elements, so it gives an isomorphism and takes convolution to multiplication. There is a unique invariant integral unit measure $d_\alpha$ satisfying
$$
          \gamma([\gamma]_* -1)d_\alpha=b_\alpha                       \tag{7}
$$
since the latter has zero mass. Equation (5) persists by uniqueness since scalar pushforwards commute. Write $z_\alpha$ for its mass. Then
$$
 z_\alpha=\gamma^{-1}\int\ell(y)\,db_\alpha(y)
   =\frac{8\Omega_p^2(\phi\alpha)}{\gamma}
                    \int_{\mathbf Z_p^\times}\ell(x)\,d\mu(x),
            \qquad \phi^2 z_\alpha=\eta z_\alpha .                       \tag{8}
$$

Extend $(1-\eta)d_\alpha$ from the units to a measure $w_\alpha$ on $\mathbf Z_p$ by (4), prescribing total mass
$$
                         m_\alpha=z_\alpha+\phi z_\alpha.
$$
This is consistent since $m_\alpha-\phi m_\alpha=(1-\eta)z_\alpha$. Indeed the mass of $p^k\mathbf Z_p$ must be $\phi^k m_\alpha$, and its outer shell is already prescribed by iterating (4). This gives compatible bounded values on all residue balls. It satisfies (5) both on shells and on the balls at zero. Invariance under $\Delta$ gives vanishing inverse first moment on the units. Taking $X=\int e_y\,dw_\alpha$ and $W_\alpha=\exp\int_0^t X$ now proves integrality, (1), the Frobenius-square and tame relations. Equation (7) proves the differential of the first relation of (2) on the unit part and then on all shells by (4). Both sides have zero total differential measure mass, so the relation holds on the full disk, with constant fixed by $W_\alpha(0)=1$.

For uniqueness the logarithm of the quotient of two solutions is a formal series in $Y$ satisfying $f(\gamma Y)=\gamma f(Y)$, hence $f=aY$. Differentiating its norm identity gives $\phi a=u^{-1}a$, either by summing the $p$ inverse branches of $\Phi$ or by $T(dY)=u^{-1}dY$. Thus $\phi^2 a=u^{-2} a$, whereas the second relation of (2) gives $\phi^2 a=c a$. Since $cu^2=\eta\ne1$, this forces $a=0$.

Finally $W_\alpha'(0)=S'(0)m_\alpha$ with $S'(0)$ a unit. We have $z_{\rho\beta}=-\rho z_\beta$, so that the two masses are $z_\beta+\phi z_\beta$ and $-\rho(z_\beta-\phi z_\beta)$. The minimum of their valuations is $v_p(z_\beta)$. This is $t_p$ by (8): for $n=(p-1)p^{h-1}$, the quotient of the unit moment of degree $n$ by $n\log\gamma$ converges to $\int\ell\,d\mu$ by the uniform logarithm limit and zero unit mass. The moment is $(1-\eta\lambda^n)\Omega_p^n u_n$, and the [original minimum-weight formula](../notes/2026-12-12-the-norm-one-torus-factorial-all-inert-reference-factors-and-the-exact-gaussian-types-in-every-weight-progression.md) gives its valuation capped at $2h$ as $h+\min(h,t_p)$. This proves (3) also for infinite valuation.

The linear term in (3) belongs to the divided units. The input units themselves start above degree one for every split prime. It remains to force a nonzero divided linear term at infinitely many different primes.
