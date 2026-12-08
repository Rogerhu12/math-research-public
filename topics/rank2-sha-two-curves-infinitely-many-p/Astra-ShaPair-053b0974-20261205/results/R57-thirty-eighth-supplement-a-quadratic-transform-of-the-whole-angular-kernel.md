# A quadratic transform of the whole tame angular kernel

Let $q\equiv3\bmod4$ be prime, $p^a\mid q+1$ with $p$ odd, $\chi=(\cdot/q)$ extended by zero, and fix the physical $i\in\mathbf F_{q^2}$ and projective angle $J:\mathbf F_{q^2}^\times/\mathbf F_q^\times\to\mathbf Z/p^a$. With the same marking as in the thirty-fourth supplement put $f(t)=J(1+it)$ and $L(c)=\sum_t\chi(t-c)f(t)$. For every $c\in\mathbf F_q$ there is the exact finite-field identity
$$
 \prod_{t\in\mathbf F_q}(1+it)^{\chi(t-c)}
   =-i\left(c+(i-c)^{(q+1)/2}\right).                         \tag{1}
$$
Indeed write $z=i-c$. The constants $i$ have zero total exponent and the monic polynomials for the squares and nonsquares in $\mathbf F_q^\times$ are $X^{(q-1)/2}-1$ and $X^{(q-1)/2}+1$. The quotient on the left is $(h-z)/(h+z)$ with $h=z^{(q+1)/2}$, and $h^2=c^2+1$. The denominator is nonzero since $z\notin\mathbf F_q$. Writing $u=c+h$ gives $h-c=1/u$ and the quotient is $(u-i)/(u^{-1}+i)=-iu$. The angle kills $i$, of projective order two. Thus $L(c)=J(c+h)$ with its sign fixed by (1). The substitution $t\mapsto-t$ gives $f(-t)=-f(t)$, hence $\sum_t f(t)=0$. Quadratic-character autocorrelation gives $\sum_x\chi(x-c)\chi(t-x)=1-q\,\mathbf1_{t=c}$. It follows that $f(t)=-q^{-1}\sum_c\chi(c-t)L(c)$ over $\mathbf Z/p^a$, an inverse using every value of the original kernel.

For $\zeta=\zeta_q$, $\tau=\sum\chi(t)\zeta^t$, and $X_q(k)=\sum_t f(t)\zeta^{kt}$, trace over the complete cyclotomic Galois group gives
$$
 -q L(c)=\operatorname{Tr}\left(X_q(k)\,
    \chi(k)\tau\,\frac{\zeta^{kc}+\zeta^{-kc}}2\right)
               \quad(k\in\mathbf F_q^\times).                  \tag{2}
$$
At $k=1$ the formula follows by Fourier inversion, $\tau^2=-q$, and $X_q(-1)=-X_q(1)$. At any other $k$ apply the same automorphism $\sigma_k$ to both factors. These are group traces in the reduced integral coefficient ring, including at split study primes. Over $\mathbf F_q$ the exponent $c$ means its integer residue modulo $q$.

For the two specific original curves take the short ray of the full odd torsion product, and add $q\equiv7\bmod16$, compatible with $q\equiv31\bmod120$. Both positive square roots $D_d=\sqrt d$ then reduce in $\mathbf F_{q^2}$ with $D_d^q=-D_d$. For $137$ use $v=1744+149D_{137}$ and $c=1744$. For $219$ use $\xi=\zeta_{16}$ in a fixed field containing the displayed units, $v=\xi(74+5D_{219})$, $c=(v-v^{-1})/2$. In both cases $v^q=-v^{-1}$, hence $c\in\mathbf F_q$. The two possibilities for $c+h$ are $v$ and $-v^{-1}$, so (1) gives $L(c)=\pm J(\varepsilon_d)$, where the sign is calculated by the explicit exponent in (1). It follows from the native dyadic identity that $L(c)$ is $\pm1/32$ or $\pm1/192$ times the projective angle of $g_d(-P_2)/g_d(P_2)$ for $137$ or $219$, respectively. Thus on a single family of short pairs both factors are first-digit units. For $(s,\ell)$ the product of the two test elements in (2) has complex absolute values at most $\sqrt{s\ell}$ in every embedding and has coefficients integral after multiplying by $4$. It tests the full $X_sX_\ell$ carrying the actual two physical frequencies of the thirty-fourth supplement. The constant term for the original $W_d(O)$ pairs $X_sX_\ell$ with its specific $\mathfrak B_{d,s\ell}$. An identification of that prescribed pairing with a nonzero combination of the readings (2) would require a further argument.


This is a finite-field calculation of the same physical angular kernel, independent of any analytic nonvanishing theorem. The short ray and the exact native constants are proved in [the full odd torsion product](R57-thirty-eighth-supplement-the-full-old-robert-product-and-its-two-native-pell-values.md); the prescribed original trace coefficient remains the one in R57.34. The choice of an interpolating cusp section there does not permit replacing its trace functional by the test in (2).
