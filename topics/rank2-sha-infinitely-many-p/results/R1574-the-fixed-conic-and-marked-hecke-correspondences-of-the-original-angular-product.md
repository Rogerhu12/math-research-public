# R1574 — The fixed conic and marked Hecke correspondences of the original angular product

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-optimal-embeddings-of-prime-power-conductor-and-the-marked-tangent-values-of-the-original-angular-product.md)。以下保留全部证明正文。

# Optimal embeddings of prime-power conductor and the marked tangent values of the original angular product

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and $\mathcal O=\mathbf Z[\omega]$. Use the definite quaternion algebra with maximal order $\mathcal R=\mathcal O+j\mathcal O$, $j^2=-1$, $jx=\bar xj$. In its split matrix marking write
$$
 Q(\alpha,\beta)=
 \begin{pmatrix}\alpha&-\bar\beta\\ \beta&\bar\alpha\end{pmatrix},
 \qquad n=NQ=N\alpha+N\beta.
$$
Keep the integer weights $w_c(\alpha,\beta)$ of [the fixed split-prime divisor series](../notes/2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md), including their zero extension off the old support. We give a fixed algebraic curve, modulus, and evaluation formula for its complete multiplicative coefficient $u_{n,c}$. In the native even-depth coefficient the divisors run exactly over the optimal embeddings of the indicated quadratic order into this fixed maximal order.

## Marked evaluation on the fixed conic

Let $X$ be the Severi–Brauer conic of the quaternion algebra. Choose the coordinate $z$ on $X_K=\mathbf P^1_K$ in which the $Q$ above act by fractional linear transformations and the nontrivial descent acts by $z\mapsto-1/\bar z$. Indeed conjugating the matrix of $Q$ by the semilinear transformation with matrix $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ fixes $Q$. Let $\mathfrak m$ be the reduced divisor $\{0,\infty\}$, the two fixed points of the original diagonal $K$-action, and let $D_*=[1]+[-1]$. Both divisors are defined over $\mathbf Q$. The generalized Jacobian $J_{\mathfrak m}(X)$ is the norm-one torus of $K/\mathbf Q$. In fact after base change to $K$ it is the torus $\mathbf G_m$, since the ordinary Jacobian is zero. For a degree-zero divisor $\sum_j n_j[z_j]$ disjoint from the modulus take its coordinate to be $\prod_j z_j^{n_j}$. Weil reciprocity, or the numerator and denominator of a rational function whose divisor is given, identifies this coordinate with the generalized divisor class. The descent sends it to its inverse conjugate since $\sum n_j=0$.

For $\alpha\beta\ne0$ put
$$
 P_Q=Q^{-1}0=\bar\beta/\alpha,\qquad P'_Q=Q^{-1}\infty=-\bar\alpha/\beta,
 \qquad Z_Q=D_*-[P_Q]-[P'_Q].
$$
The two points are conjugate under conic descent. Thus $Z_Q$ is a rational degree-zero divisor with disjoint support from $\mathfrak m$, and
$$
 \operatorname{AJ}_{\mathfrak m}(Z_Q)=\frac{-1}{P_QP'_Q}
                   =\frac{\alpha\beta}{\bar\alpha\bar\beta}.         \tag{1}
$$
Equivalently, take the actual differential $dz/z$ on the split conic and the local parameters $z,1/z$ at $0,\infty$. The rational differential $Q^*(dz/z)$ is
$$
 \frac{n\,dz}{(\alpha z-\bar\beta)(\beta z+\bar\alpha)}.
$$
Its value in the first parameter at $0$ is $-n/(\bar\alpha\bar\beta)$ and in the second at $\infty$ it is $-n/(\alpha\beta)$. Their quotient is (1), with no choice of a logarithm. In particular the entire original product, for every $n$, equals
$$
         u_{n,c}=\operatorname{AJ}_{\mathfrak m}
               \left(\sum_{NQ=n,\;\alpha\beta\ne0} w_c(\alpha,\beta)Z_Q\right).
                                                                    \tag{2}
$$
The ordinary four-point cross-ratio of the two CM pairs gives $P_Q/P'_Q=-N\beta/N\alpha$ in this orientation, losing the two separate marked tangent values. This distinguishes (2) from the cross-ratio in [Daas, Proposition 57 and Theorem 58](https://arxiv.org/html/2309.17251v1#S4.SS2). Under right multiplication by $\operatorname{diag}(t,\bar t)$ for $Nt=1$ the quantity in (1) transforms by $t^4$, while the ordinary cross-ratio is unchanged. Under left multiplication by the same diagonal torus, (1) is invariant.

## All optimal embeddings in the original prime-power shell

Let $p>5$ be inert, $n=p^k$ with $k\ge1$, and put $\mathcal O_n=\mathbf Z+n\mathcal O$. In the norm-$n$ shell remove pairs with both entries divisible by $p$. The norm equation implies that every remaining $\alpha,\beta$ is a $p$-unit, so in particular both are nonzero. There is a bijection
$$
 \left\{Q(\alpha,\beta):NQ=n,\ p\nmid\alpha\beta\right\}/\mathcal O^\times
 \ \xrightarrow{\;\sim\;}\
 \left\{\text{optimal embeddings }\mathcal O_n\hookrightarrow\mathcal R\right\}.
                                                                    \tag{3}
$$
The action on the left is $(\alpha,\beta)\mapsto(e\alpha,e^{-1}\beta)$, $e\in\mu_6$. The embeddings on the right are actual maps, with their conjugate orientations distinguished; there is no additional quotient by quaternion units. The map sends $Q$ to $\iota_Q(x)=Q^{-1}\operatorname{diag}(x,\bar x)Q$. The pair of its projective fixed points is $P_Q,P'_Q$.

Here is the integral inverse. Put $X=N\alpha-N\beta$ and $Y=\alpha\beta$. Then
$$
 \iota_Q(n\delta)=\delta
       \begin{pmatrix}X&-2\bar Y\\-2Y&-X\end{pmatrix},\qquad
             X^2+4NY=n^2.                                         \tag{4}
$$
Since $X$ and $n$ are odd, $n\iota_Q(\omega)=(\iota_Q(n\delta)-n)/2$ is integral. Its lower-left entry is $-\delta Y$, a unit at $p$. Thus the order cut out in $K$ by $\mathcal R$ has conductor exactly $p^k$: it contains $\mathcal O_n$ and cannot contain $\mathbf Z+(n/p)\mathcal O$. Conversely, for any optimal embedding of $\mathcal O_n$ extend it to $K$ and write $\iota(n\delta)=Q(u,v)$. Trace zero gives $u=\delta X$, $X\in\mathbf Z$. Norm $3n^2$ implies $\delta\mid v$, since reduction modulo the ramified prime puts $Nv=0\bmod3$. Integrality of $(\iota(n\delta)-n)/2$ gives $2\mid v$ and $X\equiv n\bmod2$. Hence $v=-2\delta Y$ with $Y\in\mathcal O$, and (4) holds. If $p\mid Y$, then $p\mid X$ by (4); the matrix of $n\iota(\omega)$ also has all entries divisible by $p$ and the embedding would extend integrally to $\mathcal O_{n/p}$. Thus $p\nmid Y$. Equation (4) and positivity give $|X|<n$.

Set $A=(n+X)/2,\ H=(n-X)/2$. These are positive coprime integers. Indeed their only possible common prime is $p$, while $AH=NY$ is prime to $p$. The unique ideal factor of $(Y)$ supported on the primes above the prime divisors of $A$ is $\mathfrak a=(A,Y)$ and has norm $A$. To check the gcd formula prime by prime, the sum of the contributions of $(Y)$ to its rational norm at $\ell\mid A$ is exactly $v_\ell(A)$; consequently every individual prime-ideal valuation there is at most its valuation on $(A)$. At $\ell\nmid A$ the gcd ideal has trivial valuation. Choose $\alpha$ generating $\mathfrak a$, possible since $h_K=1$, and let $\beta=Y/\alpha$. Then $N\alpha=A$, $N\beta=H$, and (4) recovers the original embedding. The six generator choices are exactly the stated orbit. This proves (3) including surjectivity.

In particular an entirely explicit old marking on these embeddings is
$$
 \widetilde w_{n,c}(\iota)=w_c(\alpha,Y/\alpha),\qquad
                    (\alpha)=((n+X)/2,Y).                          \tag{5}
$$
This is well defined by the separate six-unit invariances of the physical old table. Formula (5) retains the ray of the ideal generator in the two original coordinates; replacing it by a uniform unmarked class multiplicity is not part of the identity. For $k=2h$, $h\ge1$, deleting the pairs divisible by $p$ gives exactly $u_{n,c}/u_{n/p^2,c/p}$, since both the normalized old matrix and the norm-one angular ratio are unchanged under the common division. Thus
$$
 \frac{u_{p^{2h},c}}{u_{p^{2h-2},c/p}}
   =\operatorname{AJ}_{\mathfrak m}
     \left(6\sum_{\iota:\mathcal O_{p^{2h}}\hookrightarrow\mathcal R\ {\rm opt}}
        \widetilde w_{p^{2h},c}(\iota)
           (D_*-[P_\iota]-[P'_\iota])\right).                       \tag{6}
$$
For $c=p^h\bmod180$ the logarithm of (6), with all factors as displayed, is the complete signed first-moment congruence of the split-divisor source, equation (4), at every depth. In the ternary coordinates it is the physical weighted logarithm of $Y/\bar Y$ with (4)–(5). This involves one fixed algebraic linear coordinate $Y=-v/(2\delta)$ of the optimal embedding of $n\delta$ in the fixed lattice.

There is an explicit transport formula for passing from the conic to a group quotient. For a norm-one quaternion $M$ put $h_M(z)=(M^{-1}z)/z$. Whenever the points involved avoid $0,\infty$, replacing $Q$ by $QM$ changes (1) by
$$
     \frac{1}{h_M(P_Q)h_M(P'_Q)}
            =\frac{\overline{h_M(P_Q)}}{h_M(P_Q)}.                 \tag{7}
$$
Here $P'_Q=-1/\bar P_Q$ and $M$ commutes with the descent. The functions satisfy $h_{MN}(z)=h_N(M^{-1}z)h_M(z)$. At even depth $Q/p^h$ has norm one over $\mathcal R[1/p]$. Its reduction modulo $180$ determines the coset modulo the principal level-$180$ subgroup, so the images of the two CM points in its quotient range over the finite old translates. Formula (7) keeps the multiplier lost by identifying lifts in that quotient. Equations (2) and (6) provide one fixed geometric evaluation of all the true multiplicative coefficients and all their full native shell differences. They leave open whether the signed logarithmic limit is nonzero for infinitely many study primes.
