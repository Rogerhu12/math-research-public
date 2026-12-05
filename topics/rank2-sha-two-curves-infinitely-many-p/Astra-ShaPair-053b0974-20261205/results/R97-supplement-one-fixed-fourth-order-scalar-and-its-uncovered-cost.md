# A single fourth-order scalar on the original crossed section, with its uncovered determinant cost

Retain the same eight distinct split Gaussian prime directions, original compact marked weight-one section $H(u)=\sum h_n u^n$ and normalized $T_i$ as R97. Take a fixed positive integer $b$ coprime to the eight odd norms $\ell_i=N\alpha_i$, and extend the coefficient field once by $\sqrt{-b}$. Set
$$
 D_i=T_i+T_i^{-1}-2=T_i^{-1}(T_i-1)^2,\quad
 Q_b(x_1,x_2,x_3,x_4)=(x_1+bx_2)^2+b(x_3+bx_4)^2,
$$
$$
 \mathcal A_b=Q_b(D_1,D_2,D_3,D_4)+\sqrt{-b}\, Q_b(D_5,D_6,D_7,D_8).
 \tag{1}
$$
This single fixed physical Hodge operator belongs to the original fourth difference ideal. It is not a new raw elliptic curve or a second product of the Jacobi sections. R74 treated a related cubic construction on four directions; R97 supplies the present fourth-order crossed source, full annuli, first-shell centre and normalization.

**Exact scalar values.** Let $A_b(n)$ be the eigenvalue in the horizontal coordinate on $u^n$. All $n>0$ have $A_b(n)\ne0$: write $D_i(\gamma_i^n)=-4\sin^2(n\arg(\gamma_i)/2)$ at the original complex embedding. The real block and its counterpart are strictly positive since $\gamma_i$ have infinite order and $b>0$. For even $n$ put
$$
 r_i(n)=(\gamma_i^{n/2}-\gamma_i^{-n/2})/i
       =(\alpha_i^n-\bar\alpha_i^n)/(i\ell_i^{n/2})\in\mathbf Q .
$$
Then $D_i(\gamma_i^n)=-r_i(n)^2$. At any $p\nmid 2b\prod\ell_i$ inert in $\mathbf Q(\sqrt{-b})$ this gives the exact identity
$$
 v_p A_b(n)=4\min_i v_p(\gamma_i^n-1).
 \tag{2}
$$
Indeed divide the $r_i$ by their common $p$-power. For residue variables in $\mathbf F_p$, $x^2+by^2=0$ forces $x=y=0$. Applying this twice on each four-tuple and using the independence of $1,\sqrt{-b}$ over $\mathbf F_p$ proves the remaining expression is a unit. The factor $i\gamma_i^{n/2}$ in the comparison with $\gamma_i^n-1$ is a unit. Formula (2) applies to the whole support $4\mid n$. For $b=1$ it includes all large Gaussian-inert primes. For $b=2$ it includes the two classes $p\equiv5,7\bmod 8$, one ordinary and one supersingular for the original curves.

**One common power series and both kinds of place.** Define
$$
 K_b(u)=\sum_{4\mid n,\ n>0} h_n u^n/A_b(n).
 \tag{3}
$$
It is the unique zero-constant horizontal power series with $\mathcal A_bK_b=H$. It retains the chosen physical frame upon division by the original horizontal multiplier. On the complex disk its radius is $R$ of R65: $A_b(n)$ is bounded, and its absolute value is at least a constant times $|\gamma_1^n-1|^4=e^{-o(n)}$ as a lower bound. The last bound is the fixed-place two-term case of Evertse, *On sums of S-units and linear recurrences*, Compositio Math. 53 (1984), 225–244, Theorem 2, p.228; the two-term sums do not vanish, and the elements have distinct powers. Equivalently the fixed complex logarithm estimate of Baker–Wüstholz applied to $n\log\gamma_1-2k\log(-1)$ suffices. R97's eight-angle sharp probability measure with everywhere positive density gives
$$
 \frac1{H_0}\sum_{1\le n\le H_0}\big|R^n h_n/A_b(n)\big|^2\longrightarrow\infty .
 \tag{4}
$$
Indeed the symbol on the complex torus vanishes only at the identity, and its modulus is comparable there to $|\theta|^4$: the two real nonnegative quartic blocks together dominate the fourth power of the maximum norm. The integral of $|A_b|^{-2}$ therefore diverges in dimension eight. Use continuous bounded truncations before passing to the limit.

For either Gaussian splitting type at the primes in (2), suppose the tame parts of the eight directions generate the tame group together with the known fourth-root symmetry. Let $g$ generate their wild closure with $v_p(\log g)=1+t$, and write $\langle\gamma_i\rangle=g^{l_i}$, $\min v_p(l_i)=0$. On a nontrivial tame sector occurring in $H$, at least one tame value $\epsilon_i^a$ differs from one. Here $4\mid a$. Write $D_i(\epsilon_i^a)=(\epsilon_i^{a/2}-\epsilon_i^{-a/2})^2$. In the Gaussian-inert case the parenthetical values all lie in $i\mathbf F_p$, while in the Gaussian-split case all lie in $\mathbf F_p$. Up to a common nonzero scalar the eight $D_i$ are squares in $\mathbf F_p$, so the same anisotropy proves the complete symbol at wild augmentation is a unit. With $A=\sigma_g-1$, the analytic symbol on the central block is
$$
 \mathcal A_b=A^4 U_b(A),\qquad
 U_b(0)=P_b(l)=Q_b(l_1^2,l_2^2,l_3^2,l_4^2)
                  +\sqrt{-b}\,Q_b(l_5^2,l_6^2,l_7^2,l_8^2)
       \in\mathcal O^\times .
 \tag{5}
$$
This follows by expanding $(1+A)^{l_i}+(1+A)^{-l_i}-2=l_i^2A^2+O(A^3)$. The higher coefficients are integral, hence $U_b$ is a formal unit. On noncentral blocks use the full symbols with their tame factors and unit constant.

At a Gaussian-split prime in (2) with $t=0$, R65's actual single Mellin product belongs to $T^4W[[T]]$ if and only if the original whole measure has a bounded preimage for the one operator (1). Divide each unit annulus in its tame group ring using its actual symbol (5) or the noncentral unit. Assemble all annuli by R65 (3), summing on the centred test $\varphi-\varphi(0)$; the total mass is zero. The resulting constant-zero Amice solution is (3), by positive moment uniqueness or the formal identity in the additive chart. Thus simultaneous usual infinity implies boundedness here. For $t>0$ the required central factor is $((1+T)^{p^t}-1)^4$, with its other roots retained.

At a Gaussian-inert prime in (2), assume the signed condition $s_p\ge4$, in particular under simultaneous usual infinity. R97 notation gives, in the central block of the *centred* horizontal scalar (3),
$$
 U_b(A)^{-1}(\log g)^{-4}B(A)^4 Z_4,\qquad B(A)=\log(1+A)/A .
$$
It has the same value $C_p/((\log g)^4P_b(l))$ at every first shell point. All other tame components have zero horizontal value at those points: their full symbols have unit inverse on each strict closed disk, the true CM actions preserve the shell zero ideal, and the original horizontal numerator vanishes there. Consequently (3) is meromorphic as a physical Hodge coefficient up to the next shell. Its unique correction by a horizontal constant that removes all first-shell poles is
$$
 -\,C_p/((\log g)^4P_b(l)).
 \tag{6}
$$
With that local correction the source is genuinely holomorphic there. Its centre valuation is at least $-4t$, and R97's through-$H_0$ estimate is $-H_0/[p(p+1)]-O(1+\log_p(2H_0))-4t$, since inverse integral unit series in $A$ are bounded by one on the stated disks. At $C_p\ne0$ (3) before correction has actual simple first-shell poles; at $C_p=0$ it needs no correction. Formula (6) at different primes need not come from one algebraic constant.

**The remaining determinant is quadratically large.** This calculation concerns the determinant of (1) on the entire positive-order $i$-invariant $H_0$-jet sector, before any cancellation against a particular $h_n$. At a good place $p\ne2$ use the integral fourth-root projector. The order filtration has one line of grade $n$ for each $4\mid n$ and the other graded lines vanish. Thus the determinant on this actual finite-jet lattice is $\prod_{4\mid n,\ 0<n\le H_0} A_b(n)$. We compute using its absolute rational norm from $\mathbf Q(\sqrt{-b})$. If divided by that field's degree, all the main coefficients below are correspondingly halved.

Write $A_b(n)=R_n+\sqrt{-b}S_n$ with $R_n,S_n>0$ rational. Then $N_b(n)=R_n^2+bS_n^2$ is rational and positive. At $\ell_i$ the numerator of $r_i(n)$ is a unit (one of the two conjugate Gaussian prime powers vanishes on each branch and the other does not); the other seven $r_j(n)$ are integral. The term of degree eight in this unique $r_i(n)$ has coefficient an $\ell_i$-unit. Hence the reduced positive denominator of $N_b(n)$ is exactly $\prod_i\ell_i^{4n}$, and $N_b(n)$ is bounded above at infinity by a constant. Moreover
$$
 \sum_{4\mid n,\ 0<n\le H_0}\log\operatorname{num}N_b(n)
 =4\sum_i\log\ell_i\sum_{4\mid n,\ 0<n\le H_0}n +o(H_0^2)
 =\tfrac12 H_0^2\sum_i\log\ell_i+o(H_0^2).
 \tag{7}
$$
For instance the complex estimate above gives $\log N_b(n)\ge-o(n)$. There is also an elementary averaged proof: $N_b(n)\gg_b |r_1(n)|^8$ and the nonzero rational $r_1(n)$ has size at least $\ell_1^{-n/2}$. Among $4\mid n\le H_0$ the upper density with $|r_1(n)|<\epsilon$ is $O(\epsilon)$ by irrational circle rotation. All other terms have bounded negative log depending on $\epsilon$. First let $H_0$ grow and then let $\epsilon$ decrease to zero.

Outside a fixed exceptional set the contribution to the numerator sum from primes inert in $\mathbf Q(\sqrt{-b})$ is $O(H_0^{9/8})$ by (2) and the eight-generator congruence counting proof in R97's energy/index supplement. There is no hidden order-$H_0^2$ positive contribution at any fixed good-direction prime $p$, including those dividing $2b$ or the old level. To see the cumulative bound $O_p(H_0)$ there, partition the multiples of four into fixed residue classes so each appearing principal unit power interpolates by a convergent exponential on the closed unit disk. $N_b(n)$ on each class is a nonzero convergent analytic function of the integer progression variable. It is nonzero at all positive integers on the progression, so Weierstrass preparation gives a fixed finite list of roots in the closed disk and a unit factor of constant absolute value. For each root choose, among the actual integers in the window, a closest $n_0$. The sum of the valuations of all other differences to the root is at most the sum of $v_p(n-n_0)$ in the progression variable, which is $O_p(H_0)$ by the factorial formula. The closest term is bounded by $O_p(H_0)$, using (7)'s individual numerator bound $\log\operatorname{num}N_b(n_0)=O(n_0+1)$, fixed nonnegative contributions of the other disk roots, and the fixed unit factor. At any $\ell_i$ there is only the denominator already counted. Thus the entire main term in (7) occurs at the remaining rational primes **split** in $\mathbf Q(\sqrt{-b})$, where (2) need not hold. This is the sum of the positive prime valuations of a single scalar jet determinant, or equivalently of its separate good-place triangular indices. It is not a lower bound of that size for a least common denominator of the individual target coefficients $h_n/A_b(n)$: cancellations with $h_n$ and repetitions between denominators are different questions. Nor does the $O(H_0^{9/8})$ upper bound for the full 330-column ideal extend to this scalar determinant. The original across-prime nonvanishing is still open.


## Exact sources and scope

The source and the complete multiplication measure are [R65](R65-the-mellin-product-of-the-two-original-sources-on-a-compact-quaternionic-curve.md), source blob `b54afc035603959a66952f7c9f989a3159d68a3c`. The actual rotations, full annuli and centre equation are [R97](R97-the-original-fourth-difference-image-and-the-actual-shell-centres.md), published at `a2077e3267cb97ce26d9224e174412ade4a74dbe`. The eight-generator physical index estimate is [the R97 energy/index supplement](R97-supplement-eight-rotation-energy-and-the-physical-index.md), published at `3977f1c904f809b5cf7e280ab9bf191b64d53ee1`. The separate quotient-line construction is [the one-line supplement](R97-supplement-one-global-quotient-line-and-its-exact-lattice-cost.md), published at `8b196984ed8c79a7bc6063343545bebe2f4ddf58`. For the accepted two-term bound see [Evertse's original published article](https://www.numdam.org/item/CM_1984__53_2_225_0/), Theorem 2. Root and the independent global reviewer read immutable draft `7dd2b6a8c64f77f6d229f9d6c018de3c3cca7403` in full, including both Gaussian splitting types, the true fourth-root invariant sector, all fixed primes and the distinction between this determinant and the one-target denominator. No original principal nonvanishing has been inferred from the quadratic determinant cost.
