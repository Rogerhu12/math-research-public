# One identity-coordinate Gaussian number for the full denominator test

Use the actual R99 vectors, the mixed-primitive estimate and the two local costs in the relative-tensor supplement. Fix a sufficiently large eligible split $p$, $N=p^{j-1}$, $\kappa=1+p$, and the same three compatible units $\beta_i\in\mathbb Z_p^\times$. Denote the wild generator by $\sigma$, write $\delta=\sigma-1$, and interpret $1/2$ modulo the odd $N$. Define centered differences and their canonical third primitive by
$$
 L_i=\sigma^{\beta_i/2}-\sigma^{-\beta_i/2},\qquad
 \operatorname{aug}C_j=0,\quad L_1L_2L_3 C_j=w_j .
$$
Here $w_j$ is the unaveraged sum of the full original cross-correlation over its $p-1$ tame labels. This $C_j$ is a translate of $Q_{j,3}$, so it satisfies the same exact Hecke tree and archimedean estimate. Our scalar is the coefficient of the identity, $z_{p,j}=C_j(1)\in\mathbb Q(i)$, where $1=\sigma^0$.

Set $P=M_{137}((1+T)^{-1}-1)M_{219}(T)$, $r=\operatorname{ord}_T P$, and write $d_v(z)=\max(0,-v(z))$, with $d_v(0)=0$. Put
$$
 \rho=-219/137,\qquad t_p=v_p\!\left(\frac{\log\langle\rho\rangle}{\log(1+p)}\right).
$$
The actual $\rho$ is different from every root of unity, hence $t_p$ is a finite nonnegative integer. Then
$$
 \begin{array}{ll}
 r\ge4:& z_{p,j}\in\mathbb Z[i]\ \text{for every }j;\\[2pt]
 r\le3:& j-1-v_\pi(C_0[T^r]P)-t_p
   \ \le\ \max_{v=\pi,\bar\pi}d_v(z_{p,j})\ \le\ j-1
       \quad\text{for all sufficiently large }j .
 \end{array}                                                        \tag{1}
$$
Thus the boundedness of the denominators along any unbounded subsequence at this one coordinate characterizes order at least four. It characterizes the total order of the product; the original double-bad hypothesis is sufficient for that order.

Both principal factors vanish at zero, so $r\ge2$ unconditionally. By the bilateral integral criterion $w_j\in I_j^2$ over $\mathbb Z[i]$. Its unique augmentation-zero $\delta^{-1}w_j$ belongs to $I_j$ integrally. Writing $b_i$ for integer representatives of $\beta_i\bmod N$, each $U_{b_i}=(\sigma^{b_i}-1)/\delta$ is an integral automorphism of $I_j$. Consequently
$$
 \delta^2 C_j=\sigma^{(\beta_1+\beta_2+\beta_3)/2}
       \Big(\prod_i U_{b_i}^{-1}\Big)\,\delta^{-1}w_j\ \in I_j .
$$
Therefore $C_j(\sigma^s)$ modulo $\mathbb Z_{p}$ at $\pi$ is an affine function of the integral exponent $s$, say $a+sb$ in $\mathbb Q_p/\mathbb Z_p$, with $Nb=0$. This follows from the vanishing of its second cyclic difference in that quotient.

The exact bilateral reflection is $\bar w_j=\eta_j[\rho]w_j^\#$, with $\eta_j$ a unit at both $p$-places outside fixed exceptions. Since $L_i^\#=-L_i$, uniqueness of the zero-augmentation solution gives
$$
 \bar C_j=-\eta_j[\rho]C_j^\#,\qquad
 C_j([\rho])=-\bar z_{p,j}/\eta_j .                                  \tag{2}
$$
In (2), $[\rho]$ is the wild class of the original slope. If $j-1>t_p$, an integral representative of its exponent $s_j\bmod N$ has valuation exactly $t_p$. When $p^a z_{p,j}$ is integral at both places over $p$, (2) makes both $p^a C_j(1)$ and $p^a C_j(\sigma^{s_j})$ integral at $\pi$. Subtracting the two affine values gives $p^{a+t_p}b=0$, hence $p^{a+t_p}C_j$ is integral in every coordinate at $\pi$. The lower bound for the full augmented vector at $\pi$ in the relative-tensor supplement now gives (1). The upper bound there gives $N C_j$ integral at both places. All other places preserve the augmentation lattice under inversion of the three differences since the only denominator prime of that inverse divides $N$. If $r\ge4$, the bilateral theorem gives integral $C_j$ directly.

For an arbitrary finite set $\mathcal S$ and chosen levels $j_p$, form the single Gaussian rational number
$$
 Z_{\mathcal S,\mathbf j}=\sum_{p\in\mathcal S} z_{p,j_p}.
$$
It is the identity-coordinate evaluation of the actual finite-compositum tensor sum of the centered primitives. At every $v\mid p$, all summands with other study primes are integral, so
$$
 d_v(Z_{\mathcal S,\mathbf j})=d_v(z_{p,j_p}).
$$
In particular the logarithm of the absolute norm of its Gaussian denominator ideal is exactly the sum of these two local denominator exponents times $\log p$ over $\mathcal S$. At infinity the mixed-primitive theorem gives, with its one choice of three directions per $p$,
$$
 |Z_{\mathcal S,\mathbf j}|
 \le C B\sum_{p\in\mathcal S} (p-1)\sqrt{N_{j_p}}\,
                \log^3(2N_{j_p})\,j_p\log^2(j_p+2) .
$$
These are estimates on a single number in $K$ for each specified finite set and set of levels. They give no positive lower bound for its denominator, or even for its absolute value, when every product order in the set is at least four.