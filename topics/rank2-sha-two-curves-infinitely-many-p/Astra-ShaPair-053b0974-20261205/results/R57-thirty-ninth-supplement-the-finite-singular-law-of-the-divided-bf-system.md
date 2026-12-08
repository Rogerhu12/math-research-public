# The finite–singular relation for the globally divided Beilinson–Flach class

Use the coefficient rings, selected arms, smoothing, ordinary refinements and reciprocity convention of the global division theorem. Write $m=p^a$, $\Gamma=1+p\mathbf Z_p$, and $p^a\parallel q+1$ at each moving prime. For a subset $I$ of the four weak inert primes retain the actual cyclotomic quotient $w_I$ before angular division, with its globally normalized cocycle at the same $g_0$. Let $k_I\in H^1(M,T_0/m)$ be the augmentation of the global class after both divisions. Fix $q\in I$ and put $I'=I\setminus\{q\}$. All orientations and the ordinary root on the smaller set are inherited.

The two-stage geometric degeneracies of R57.32, with the cyclotomic variable retained and the global Euler factors divided out, give
$$
 \epsilon_q w_I=C_q u\,w_{I'},\qquad C_q=1+q^{-1}\sigma_q^{-2}.
$$
Here $\epsilon_q$ only sets $\gamma_q=1$, $\sigma_q$ is arithmetic Frobenius in $\Gamma$, and $u$ is the invertible scalar from the actual change of the lower monomial coordinates. With the fixed tame lattice isomorphisms it comes from the lower tame coefficient ring. The calculation also allows an invertible scalar over its cyclotomic extension. The identity holds for the normalized cocycles by uniqueness at $g_0$.

At the selected prime of $M$ over $q$ take a tame generator $\tau$ and an arithmetic Frobenius lift $\Phi$ with trivial angular component. Write $s=\gamma_q^b$ for the action of $\tau$, with $b$ prime to $p$. The action of $\Phi$ on this cyclotomic coefficient is $t=-q\sigma_q^{-2}$: the elliptic Frobenius squared is $-q$, the universal KLZ cyclotomic twist is $-\mathbf j$, and the residue field has order $q^2$. The other angles take value one on the rational uniformizer. With $B=w_I(\tau)$ and $D=w_I(\Phi)$ the tame relation gives, in the full $C_m$ group ring,
$$
 (s-1)D=(t-1)B-\frac{q^2-1}{m}N_qB,\qquad N_q=\sum_{j=0}^{m-1}s^j.
$$
Indeed $s^{q^2}=s$ and the sum of the $q^2$ powers occurring on the right of the cocycle identity is $1+((q^2-1)/m)N_q$. After $\epsilon_q$ one obtains $(t-q^2)\epsilon_qB=0$. This multiplier is injective on the lower coefficient ring: after extension to the characteristic-zero tame character components it is a nonzero power series on each, and those components detect the integral ring. Thus $\epsilon_qB=0$. Choose $b_0$ such that $B=(s-1)b_0$. We have $N_qB=0$ and, for a lower-ring coefficient $c$,
$$
 D-(t-1)b_0=N_qc,\qquad
 m c=C_qu\,w_{I'}(\Phi)-(t-1)\epsilon_qb_0 .
$$
The second identity precedes cyclotomic specialization. Modulo $m$, $C_q\equiv 1-\sigma_q^{-2}$ and $t-1\equiv \sigma_q^{-2}-1$. The multiplier $\sigma_q^{-2}-1$ is a nonzero divisor over the lower group ring modulo $m$. In the coordinate $X=[1+p]-1$, the exponent of $1+X$ representing $\sigma_q$ has valuation $a-1$ since $\langle q\rangle=-q$ and $p^a\parallel q+1$. The power series has Weierstrass degree $p^{a-1}$. Multiplication is injective over the residue field power series ring and induction on a coefficient uniformizer through $p^a$ proves injectivity modulo $p^a$. The extra lower angular factors are free over that base. Canceling therefore yields
$$
 \epsilon_qb_0\equiv -u\,w_{I'}(\Phi)\pmod m .
$$
Changing $b_0$ by a multiple of $N_q$ preserves this congruence.

To read the fully divided angular classes at cyclotomic character zero, let $\partial_I$ denote the mixed first derivative in the group variables at $1$, reduced modulo $m$. It is well defined because the derivative at $1$ of $\gamma_i^m-1$ is $m$. For every $g$ in the global Galois group,
$$
 k_I(g)=\partial_I\big(w_I(g)|_{X=0}\big).
$$
Indeed apply the mixed derivative to the projector identity
$\prod_i(1-N_i/m) w_I=(\prod_i\delta_i)\widetilde z_I$ at $X=0$, using the identification of the product augmentation ideal with $T_A$. In each cyclic factor use representatives of degrees $0,\ldots,m-1$. Derivation of the right side gives the augmentation of $\widetilde z_I$ modulo $m$. In a projected-face term for a nonempty subset $J$ on the left, every derivative on $N_j/m$ gives $(m-1)/2$. The remaining derivatives act on a face coefficient divisible by $\prod_{j\in J}H_j$, hence by $m$. This computation uses the rational projector only at $X=0$, where those face terms are integral.

Apply $\partial_{I'}$ to the congruence at $X=0$. Differentiating $B=(s-1)b_0$ in the $q$-variable multiplies by $b$. A derivative hitting $u$ instead of $w_{I'}$ leaves the corresponding coordinate of $w_{I'}$ merely augmented. That face is divisible by $H_j$ at $X=0$. Such terms all vanish modulo $m$. We conclude that
$$
 \boxed{\displaystyle k_I(\tau)=-b\,u(1)\,k_{I'}(\Phi)\quad\text{in }T_0/m.}
$$
Here $u(1)$ is the full augmentation, including cyclotomic character zero. The left side is the upper singular reading on the selected arm, whose finite reading is zero. The right side is the lower finite reading: $q$ is absent on that level and the lower restriction is unramified. The two actual local orders agree through $p^a$. Canceling the distinguished factor after putting $X=0$ would lose this conclusion.

At the study prime, the divided class has zero $\mathscr F^{--}$ component. Indeed the corresponding local $H^1$ has no $\mathcal O$-torsion by residual nonanomaly and the scalar $H_I$ is nonzero. The remaining ordinary coordinate for the four-prime target generates $(U_J)$ in the indicated line, with the same refinement comparison as R57.37. For the augmented, globally divided class, simultaneous usual conditions on both original components require $\epsilon U_J=0$ modulo $m$. The unconditional usual condition on the one component selected by each refinement persists. The finite–singular equality does not presume either a nonzero lower finite reading or a primitive target at the study prime.
