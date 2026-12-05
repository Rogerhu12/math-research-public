# Four samples of the original elliptic function determine the fourth-digit test

Use the fixed original function $g$ for $E:y^2=x^3+17$, the Abelian parameter $w=\int_O^P dx/(2y)$, $D_\varpi=d/dw$, and $\kappa=D_\varpi^{p-1}g(O)$. Put $b_n=[w^{6n}]g(w)$, so $b_0=0$. At a sufficiently large good split prime $p=6h+1$ put $e=p-1$ and choose the original Frobenius generator $\pi=\psi(\mathfrak p)$, with $\pi\bar\pi=p$. Valuations are normalized by $v_\mathfrak p(p)=1$. For the strict integral coordinate of [the $p$-typical note](2026-12-05-a-p-typical-coordinate-for-the-complete-original-test.md) set
$$
 I_m=[X^{me}]g(w(X))\,\frac{dw}{dX},\qquad m=3,4.
$$
Then $I_m\in\mathbb Z_p$ and
$$
 v_\mathfrak p(\kappa)<4
 \quad\Longleftrightarrow\quad
 v_\mathfrak p\left(I_3-\frac{5\pi}{3}I_4\right)<2 .
 \tag{1}
$$
Each coefficient uses just the original fixed elliptic sequence:
$$
 I_m=\sum_{l=1}^m\pi^{l-m}
 \left(\binom{le}{m-l}+p\binom{le}{m-l-1}\right)b_{lh}.
 \tag{2}
$$
Throughout, a binomial with negative lower argument denotes zero. Indeed $w(X)=X+X^p/\pi$ through degrees $<p^2$, and $dw/dX=1+\bar\pi X^e$ through degrees $<p^2-1$. Extracting the coefficient gives (2). Its integrality follows by substituting the strict integral $t(X)$ into the integral $g(t)$ and the invariant differential. Define $C_l(p)$ to be the difference of the two displayed binomial weights in (2) for $m=3$ and $5/3$ times that for $m=4$ (the weight is zero for $l>m$). Explicitly these four rational polynomials are
$$
 (C_1,C_2,C_3,C_4)=
 \left(\frac{(p-1)(-10p^2+41p-24)}9,\
 \frac{-20p^2+44p-21}{3},\
 \frac{18-20p}{3},\ -\frac53\right).
$$
Thus $\pi^2(I_3-5\pi I_4/3)=\sum_{l=1}^4\pi^{l-1} C_l(p)b_{lh}$.

## The finite-difference proof

Let $\mathfrak b$ be the formal multiplicative period and $\mathcal M$ the actual tame-trivial unit Mellin branch of [R1142](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md). Its original derivative comparison is
$$
 D_\varpi^{le}g(O)=\mathfrak b^{le}(1-\pi^{le+1}/p)^{-1}\mathcal M(le).
$$
The [finite-Weil-period note](2026-12-05-the-finite-weil-pairing-and-the-original-log-lattice.md) gives $\sigma\mathfrak b=\bar\pi\,\mathfrak b$, where $\sigma$ induces residue Frobenius; hence $\mathfrak b^e\equiv\bar\pi\bmod p$. Write $\alpha=p^2 A_2/2$, $\beta=p^3 A_3/6$ for the coefficients of the original double-zero Mellin expansion. Thus
$$
 \mathcal M(le)\equiv l^2 e^2\alpha+l^3e^3\beta\pmod{p^4}
$$
for $1\le l\le4$. Set $s=3$ if $v(\alpha)=2$ and $s=4$ if $v(\alpha)\ge3$. All four moments then belong to $p^{s-1}$. For $1\le l\le4$, Wilson's theorem gives
$$
 U_l=(le)!/p^{l-1}\equiv(-1)^{l-1}(l-1)!(p-l)!\equiv-1\pmod p.
$$
Here there are $l-1$ complete nonzero residue blocks, $l-1$ multiples of $p$, and a last partial block. In $\pi^{m-1} I_m$, (2) and $b_{lh}=D_\varpi^{le}g(O)/(le)!$ give the congruence
$$
 \pi^{m-1} I_m\equiv
 -\bar\pi\sum_{l=1}^m(-1)^{m-l}\binom{m-1}{l-1}\mathcal M(le)\pmod {p^s}.
$$
Indeed $\pi^{l-1}/p^{l-1}=\bar\pi^{1-l}$, the Euler factor reduces to one and $\binom{le}{m-l}\equiv\binom{-l}{m-l}$. Every discarded unit correction multiplies a moment in $p^{s-1}$. The finite differences of $l^2,l^3$ are $2,12$ for $m=3$ and $0,6$ for $m=4$. Hence
$$
 \pi^2\left(I_3-\frac{5\pi}{3}I_4\right)
 \equiv -2\bar\pi\,\mathcal M(e)\pmod {p^s}.
 \tag{3}
$$
When $s=3$ the right side has valuation two. When $s=4$ this congruence reads the entire threshold. Since $\kappa$ differs from $\mathcal M(e)$ by a unit, this proves (1).

The four samples give the whole test at each split prime. Their valuations have not been bounded at infinitely many such primes.

## A necessary condition from the whole usual primary group

Suppose the whole usual $\Sha(E/\mathbb Q)[p^\infty]$ is infinite at the chosen split prime. Write $t_{\mathbb Q,p}$ for its $\mathbb Z_p$-corank. This group is cofinitely generated, so $t_{\mathbb Q,p}>0$. The fixed curve has Mordell–Weil rank two and root number $+1$. The usual $p$-parity theorem therefore gives even $t_{\mathbb Q,p}$, hence $t_{\mathbb Q,p}\ge2$. Coates–Liang–Sujatha, *The Tate–Shafarevich group for elliptic curves with complex multiplication* (2009), Proposition 2.6 and equation (37), identify this corank with the corank $t_{\mathfrak p}$ of the chosen CM component over $K$. The corresponding ordinary base Selmer corank is $s_{\mathfrak p}=\operatorname{rank}_{\mathcal O_K}E(K)+t_{\mathfrak p}=2+t_{\mathfrak p}\ge4$. Their restriction map (31), one-variable main conjecture (Theorem 2.5), and equations (32)–(33) give
$$
 H_{\mathfrak p}((1+p)(1+T)-1)=T^{s_{\mathfrak p}}h(T),\qquad h(T)\in\mathcal I[[T]] .
$$
Evaluating at $T=(1+p)^{le}-1$ and using R1140's identification of the actual branch up to local units gives $\mathcal M(le)\in p^4$ simultaneously for $1\le l\le4$. This argument uses the full ordinary Selmer corank. The single weaker condition $v(\kappa)\ge4$ allows cancellation between $e^2\alpha$ and $e^3\beta$ and does not imply these four simultaneous congruences. [CLS, pp. 7–10](https://arxiv.org/pdf/0901.3832), [R290, root number of the original curve](../results/R290-jzero-original-schwartz-local-weil-and-full-weight-square.md), [R294, exact rank by three-isogeny descent](../results/R294-jzero-exact-rank-two-by-rational-three-isogeny.md), [R295, full ordinary Selmer comparison](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md), [R1140, original Mellin normalization](../results/R1140-the-entire-original-fourth-digit-on-prime-order-torsion.md).

The Euler and period factors above are units, and $v_p((le)!)=l-1$. Consequently
$$
 \Sha(E/\mathbb Q)[p^\infty]\ \text{infinite}
 \quad\Longrightarrow\quad
 v_p(b_{lh})\ge 5-l\quad(1\le l\le4).
$$
In particular, $v_p(b_{4h})<1$ alone suffices for finiteness of the whole usual primary group. Establishing this inequality at infinitely many split primes would suffice for the original question.

## A fixed rational sequence retaining the same threshold

There is also a fixed rational sequence, with no choice of a CM prime in its definition, that retains (1). Put
$$
\gamma_n=3[w^{6n}]z(w),\qquad P=6n+1,\qquad
d_n=\sum_{l=1}^4 P^{l-1}\gamma_n^{\,4-l}C_l(P)b_{ln}
\quad(n\ge1).
$$
Then at every sufficiently large good split prime $p=6h+1$,
$$
v_p(\kappa_p)<4\quad\Longleftrightarrow\quad v_p(d_h)<4.
\tag{4}
$$
This statement does not provide a small denominator bound for $d_n$.

To check the normalization, the equation of the curve gives $Dt=1-3z$. Thus $\gamma_h=-p[w^p]t(w)$. Let $w_p=[t^p]w(t)$ and $c_p=[w^p]t(w)$. The invariant differential is integral, so all coefficients of $w(t)$ below degree $p$ are integral and $v_p(w_p)\ge-1$. Formal inversion gives $c_p+w_p\in\mathbb Z_p$, with the same integrality below degree $p$. The chosen $[\pi]$ reduces to Frobenius, so $[\pi](t)\equiv t^p\bmod\pi$. In the identity $[\pi](t)=t(\pi w(t))$, its degree-$p$ coefficient is $\pi w_p$ modulo $\pi$: all intermediate inverse coefficients use only the integral lower coefficients and contain at least $\pi^2$, while $c_p\pi^p$ is also divisible by $\pi$. Hence
$$
\pi w_p\equiv1\pmod\pi,\qquad
\gamma_h=-pc_p\equiv pw_p\equiv\bar\pi\pmod p.
$$
In particular $\gamma_h$ is a $p$-adic unit. Set $\pi'=p/\gamma_h$, so $\pi'/\pi=\bar\pi/\gamma_h\in1+p\mathbb Z_p$.

Use the same $s=3$ or $4$ as in the finite-difference proof. Each $\pi^{l-1}C_l(p)b_{lh}$ has valuation at least $s-1$. Replacing $\pi$ by $\pi'$ therefore changes their sum only by an element of $p^s$. Its value before replacement is the left side of (3), while after replacement it is $d_h/\gamma_h^3$. When $s=3$ both sums have valuation two; when $s=4$ they have the same image modulo $p^4$. Multiplication by the unit $\gamma_h^3$ proves (4).

The [actual denominator calculation](2026-12-05-factorial-denominators-of-the-combined-four-mode-source.md) proves
$\log\operatorname{LCD}(d_1,\ldots,d_J)\ge(12-o(1))J\log J$.
Thus elimination of the moving scalar has a real arithmetic cost for this particular representative. A determinant could have further cancellation, which is a separate question.
