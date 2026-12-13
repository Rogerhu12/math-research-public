# A global uniformizer supported only at the study prime and an external-denominator-free four-layer test for the original critical value

Let $A:y^2=x^3+225$, $U=(0,15)$, $B=225$, $K=\mathbf Q(\sqrt{-3})$ and $p=\pi\bar\pi$ be a sufficiently large ordinary split prime. Mark the $\pi$ place and choose $[\pi]U=U$ by the choice of generator. In this note $T_b$ is on the **connected** line $A[\pi^b]$, primitive and compatible under $[\pi]$. Let $\Delta=\mu_{p-1}\subset\mathbf Z_p^\times$ act on all its layers, and let $L_b=K(T_b)^\Delta$. This is cyclic of degree $p^{b-1}$, totally ramified at $\pi$, by the CM character on principal generators and by the ordinary height-one formal group. Write $G$ for the [actual old function on $A$](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md), invariant by the six units with $G(O)=0$ and simple poles on the fixed conductor-ninety torsion. Define
$$
 g(Z)=4B/x(Z)^3,\quad
 S_b=\prod_{a\in\Delta/\mu_6}g([a]T_b),\qquad
 Y_b=\frac{\sum_{a\in\Delta}G([a]T_b)}{S_b}.                         \tag{1}
$$
Then $S_b$ is an algebraic integer generating $L_b/K$ and its ideal is the unique prime above $\pi$, to the first power. There is a sixth root of unity $\varepsilon$ with
$$
        S_1=\varepsilon\pi,\qquad
        N_{L_{b+1}/L_b}S_{b+1}=S_b,\qquad Y_1=0.                      \tag{2}
$$
One fixed old integer clears the denominators of *every* $Y_b$, for all these $p,b$. No prime above either side of $p$ enters that denominator.

Take any three distinct levels $b_2,b_3,b_4\ge2$, together with $b_1=1$. Let $P$ denote the polynomial of degree less than $\sum_j p^{b_j-1}$ which interpolates the four actual pairs $(S_{b_j},Y_{b_j})$ at **all** their conjugates over $K$. Its coefficients belong to $K$ and are integral at $\pi$. Put $m=(p-1)/6$, $L=(4B)^m(-1)^{m-1}$. The original one-sided critical value satisfies
$$
  \frac{\partial^{p-1}G(O)}{(p-1)!}
          \equiv \frac{L}{p-1}P(0) \pmod{\pi^4}.                      \tag{3}
$$
Thus $v_\pi(P(0))<4$ suffices for finiteness of the *whole* usual primary group of $A/\mathbf Q$, by the [original CM value bound and parity](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md). All four input pairs have denominators bounded independently of the levels. Moreover for every $p$ the three free levels can be taken arbitrarily deep with
$$
               h(S_{b_j}),\ h(Y_{b_j})\ll_A\sqrt p+\log p.             \tag{4}
$$
The height bound applies to the inputs; it does not assert the same bound for the interpolating polynomial.

## An exact CM polynomial norm at the rational three-torsion point

For $\alpha=\pi^b$ put $n=p^b$ and let $P_\alpha(x)$ be the monic polynomial whose roots are $x(V)$ for the nonzero kernel points up to sign. Set $\Psi_\alpha=\alpha P_\alpha(x)$ and $\Psi_2=-2y$. Their divisors are the corresponding full kernels minus $n[O]$ and $4[O]$. In the complex coordinate of $dx/(2y)$ their initial terms are $\alpha z^{1-n}$ and $2z^{-3}$. Comparison of divisors and initial terms therefore gives the exact identity
$$
     \Psi_\alpha([2]Z)\Psi_2(Z)^n
               =\Psi_2([\alpha]Z)\Psi_\alpha(Z)^4 .
$$
At $U$ one has $2U=-U$, $[\alpha]U=U$, and $\Psi_\alpha$ is even. Hence
$$
             (\alpha P_\alpha(0))^3=(-2y_U)^{n-1},\qquad y_U=15.
$$
Multiplying $g(V)$ over the primitive $V$ modulo $\mu_6$ is the same as multiplying $x(V)^{-1}$ over primitive $V$ modulo sign and multiplying by $(4B)^{\varphi(n)/6}$. Indeed the three $x$-coordinates in a unit orbit up to sign are $x,\omega x,\omega^2x$. Taking the ratio of the preceding evaluation for $\pi^b$ and $\pi^{b-1}$ (with $P_1=1$) proves that the full primitive product is a sixth root of unity times $\pi$. In particular $S_1=\varepsilon\pi$. Also
$$
                   \prod_{V\in A[\pi]}g(Z+V)=g([\pi]Z).
$$
The divisor of $g$ is $6[O]-3[U]-3[-U]$, so both sides have the same divisor. The quotient of their initial terms at $O$ is $\pi^{-6}S_1^6=1$. Norming the product (1) by the $p$ lifts of the primitive label proves (2).

Outside the study characteristic, pass at each old place to a fixed field of good reduction. A primitive label retains its $p$-power order there, so all such labels miss the reductions of $O,\pm U$. The valuation of $g$ at each label is consequently its single vertical valuation on the good model. The full primitive product just computed is a unit at every such place, forcing that common valuation to be zero. At $\bar\pi$ the same argument applies since the line is étale and $U$ has order three. At $\pi$ the formal parameter of a primitive $T_b$ has $v_\pi=1/\varphi(p^b)$ in the normalization $v_\pi(p)=1$. The order six of $g$ gives $v_\pi(S_b)=1/p^{b-1}$. This proves the ideal assertion and the field generation by valuation. The minimal polynomial $M_b(X)$ over $K$ is consequently integral, Eisenstein at $\pi$, and $M_b(0)=-\varepsilon\pi$ for every $b$.

## Integral tame parameter and interpolation

Let $t=-x/y$ at $O$. The genuine formal endomorphisms $[a]$ for $a\in\Delta$ are integral over $\mathbf Z_p$ on the ordinary formal group. This follows by completion of scalar multiplication, or its height-one multiplicative marking. The tame-linearizing parameter $\tau=(p-1)^{-1}\sum_{a\in\Delta}a^{-1}t([a]Z)$ has linear coefficient one. The invariant power-series ring is $\mathbf Z_p[[\tau^{p-1}]]$. The formal product defining $S$ in (1) generates this same ring: its initial term is $L t^{p-1}$, since the $a^6$ over $\Delta/\mu_6$ form all $m$th roots and have product $(-1)^{m-1}$. The integral invariant sum $\sum_aG([a]Z)$ vanishes at $O$ and can therefore be written uniquely $S W(S)$ with $W\in\mathbf Z_p[[S]]$. In the elliptic logarithm coordinate $z$, multiplication by $a$ scales $z$ by $a$, so
$$
             W(0)=\frac{p-1}{L}\frac{\partial^{p-1}G(O)}{(p-1)!}.
$$
All evaluations converge at $T_b$ and give $W(S_b)=Y_b$. In particular $Y_b$ is integral at $\pi$. Elsewhere $S_b$ is a unit and $G$ has fixed vertical denominator on the torsion labels, as above using its fixed old horizontal poles. The sum of $G$ over $A[\pi]$ at $O$ is zero: the distribution law for its old completed-zeta expression gives a scalar times $G(O)$ by reindexing old labels. Removing $O$ thus gives $Y_1=0$.

Divide $W$ in the integral power-series ring by the distinguished polynomial $\prod_{j=1}^4 M_{b_j}$. Its Weierstrass remainder is the polynomial $P$ in (3), by the interpolation property and uniqueness. Its constant agrees with $W(0)$ modulo the product of the four constant terms, which is a unit times $\pi^4$. The global interpolation problem is Galois invariant, so $P$ is over $K$. This also proves the indicated local integrality even when the Lagrange formula has denominators.

## The cost of the actual global inputs

Fix $p$ and let $b$ increase. The primitive points in the complex $\pi^{-b}$-lattice grid become Haar distributed on $A(\mathbf C)$. More generally, for two distinct labels in $\Delta/\mu_6$ the two points in a common primitive conjugate become jointly Haar distributed on $A(\mathbf C)^2$. To see this test by an additive Fourier character with coefficients in the dual lattice. The character on each full grid has mean zero unless the corresponding linear combination of the two integer representatives is divisible by the conjugate dual ideal to depth $b$. The same assertion at depth $b-1$ gives the primitive average by subtraction. For a fixed nonzero pair of Fourier indices the valuations of these combinations stay bounded: the limiting Teichmüller ratio is not in the embedded field $K$, whose only roots of unity are $\mu_6$. This proves the two-coordinate assertion, likewise for the conjugate embedding.

For $f=\log|g|$, all fourth moments on the primitive grids are bounded as $b$ increases. Near each of the three fixed divisor points a disk of radius $r$ contains $O_A(1+p^br^2)$ points; distinct primitive labels stay at distance $\gg_A p^{-b/2}$ from those points, by multiplying by three. Integrating the resulting exponential tail for $|\log \operatorname{dist}|$ proves the bound. Thus the pairwise Haar limit applies to products of $f$, by truncation. The Haar mean of $f$ is zero, since the product over each complete primitive orbit is $S_1^6$ by (2) and its mean logarithm tends to zero. Its Haar second moment is a fixed constant. The limiting mean square of $\log|S_b|$, a sum over $m$ coordinates, is consequently $m\int f^2$. Since $S_b$ is an integer, this bounds $\limsup_b h(S_b)$ by $O_A(\sqrt p)$.

The numerator of $Y_b$ has height at most $\log p+O_A(1)$ uniformly in depth: its finite denominators are fixed and the average of $|G(T_b)|$ is bounded by the same disk count at its simple poles. Jensen's inequality and the triangle inequality give the bound for the full sum. The height inequality for division now gives (4) for all sufficiently deep $b$ at each fixed $p$. This supplies three arbitrarily distant free layers in (3); the argument by itself gives no bound below four on their interpolated constant for infinitely many $p$.