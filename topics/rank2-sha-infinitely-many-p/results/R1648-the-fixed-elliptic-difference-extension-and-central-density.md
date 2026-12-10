# R1648 — A fixed elliptic difference extension and the exact central spectral density

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-fixed-elliptic-difference-extension-and-the-exact-central-spectral-density-of-the-coefficient-225-section.md)。以下保留全部证明正文。

# The fixed elliptic difference extension and the exact central spectral density of the coefficient-225 section

Let $C=s_{225}$, $\lambda=4+\omega$ of norm 13, $\alpha=1+2\sqrt{-3}=-\omega^2\lambda$, $u=\alpha/\bar\alpha$ and $\sigma f(z)=f(uz)$. Use the canonical primitive $Z$ in [the native congruence calculation](../notes/2026-12-10-the-gaussian-spectrum-on-each-native-congruence-class-of-the-original-hermite-indices.md), normalized by $(\sigma+\sigma^{-1}-2)Z=108C$. Define $Y=(1-\sigma^{-1})Z$.

Let $\mathcal K$ denote the union of the fields of elliptic functions for the period lattices $13^j\Lambda$ of $E_1$, with complex constants. The automorphism $\sigma$ and its inverse act on this union. We prove that $C,Y,Z$ are algebraically independent over $\mathcal K$. They satisfy one fixed linear difference system
$$
  \sigma C=aC,\qquad \sigma Y=Y+108C,\qquad
                 \sigma Z=Z+Y+108C.                                  \tag{1}
$$
The coefficient $a$ is defined over $K=\mathbf Q(\sqrt{-3})$ on a degree-thirteen isogeny cover. For the disk mean $v_0=\lim_R\|C\|_R^2$ of the preceding calculation, the normalized spectral measure of $\sigma$ on each nonempty native congruence sector has the same Poisson density. Its value at the central angle is $4/7$.

## The algebraic coefficient and both primitive classes

Write $P$ for the original degree-fourteen polynomial, so $C(z)=\sigma_E(z)^{90}P(x(z)^3)$ in terms of the reduced Weierstrass sigma function $\sigma_E$. For $\beta\in\mathcal O_K$ let $\psi_\beta(z)=\sigma_E(\beta z)/\sigma_E(z)^{N\beta}$, the CM division function with leading coefficient $\beta$. Since $N\alpha=N\bar\alpha$, we have
$$
 a(\bar\alpha z)=
 \frac{\psi_\alpha(z)^{90}P(x([\alpha]z)^3)}
      {\psi_{\bar\alpha}(z)^{90}P(x([\bar\alpha]z)^3)}.                \tag{2}
$$
The division functions and isogenies are defined over $K$. Formula (2) is an identity of meromorphic functions, including at the finitely many division points by continuation. Equation (1) follows immediately from the definitions.

First $C$ is transcendental over $\mathcal K$. Otherwise its lattice translates by a period lattice for its minimal polynomial would permute only finitely many meromorphic roots. A finite-index lattice would fix $C$, impossible for this nonconstant entire function on the plane.

Suppose next $Y$ algebraic over $\mathcal K(C)$. The resulting finite extension is preserved by $\sigma$ and $\sigma^{-1}$ by (1). Dividing its trace by its degree gives $B(C)\in\mathcal K(C)$ with $\sigma B(C)-B(C)=108C$. Take the coefficient of $X$ in the formal Laurent expansion of $B(X)\in\mathcal K(X)$ at $X=0$. Since $C$ is transcendental and $\sigma C=aC$, that coefficient $b\in\mathcal K$ satisfies $a\sigma b-b=108$. Thus $\sigma(bC)-bC=108C$. It follows that $bC-Y$ is constant: the only meromorphic germs invariant under $z\mapsto uz$ are the constants, by their Laurent series and the infinite order of $u$. The global meromorphic function $bC$ is therefore entire. Its section multiplier on a sublattice gives a bounded Gaussian-normalized absolute value and hence a bounded critical disk mean square.

This contradicts $\sigma(bC)-bC=108C$. Indeed $\|\sum_{j=0}^{m-1}\sigma^j C\|$ in the plane mean is bounded below by a positive constant times $\sqrt m$ by the [magnetic Gram bound](../notes/2026-12-10-concentrating-the-original-integral-double-difference-in-one-cm-direction.md), whereas a telescoping difference of the bounded-mean function $bC$ has norm at most twice its bound. This proves transcendence of $Y$ over $\mathcal K(C)$.

Finally, if $Z$ were algebraic over $\mathcal K(C,Y)$, the same normalized trace would give $B\in\mathcal K(C,Y)$ satisfying $\sigma B-B=Y+108C$. Treat $C,Y$ as independent variables. The derivation $\partial_Y$ over $\mathcal K(C)$ commutes with $\sigma$ because $\sigma Y=Y+108C$ and $\sigma$ preserves $\mathcal K(C)$. Hence $\sigma(\partial_YB)-\partial_YB=1$. On substituting the actual germs this is impossible: $\partial_YB$ is meromorphic at zero, and subtracting its Laurent series from its rotation gives zero constant coefficient. This proves the asserted algebraic independence.

## The actual old trace

Let $\Pi$ be the projection to the old degree-90 sections on $\Lambda$. For the commensurate rotation $\sigma^k C$, $k\ge0$, it is the average of the magnetic translates by $\Lambda/(\Lambda\cap u^{-k}\Lambda)$, a group of order $13^k$. Indeed those translates give a genuine action of the quotient on this vector: the old degree is even, and $C$ has trivial lattice sign. Averaging gives the orthogonal projection for the common-lattice plane mean. In the unitary frame the phase of $T_v f$ is the factor $\exp(-\pi i\,90[v,z])$ in the [oriented unary correspondence](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md). Thus the average is $13^{-k/2}T_{u^k}C$, with the *positive* square-root normalization of that correspondence. The unary formula (1) there applies to $\alpha^k$, which is prime to its conjugate and the old level, and gives
$$
       \Pi\sigma^k C=\left(\frac{w_C(\alpha)}{\alpha}\right)^kC
          =\xi^k C,\qquad \xi=-\lambda^{-1}.                          \tag{3}
$$
Here the [trace-fiber calculation on the physical sections](../notes/2026-12-10-the-single-coefficient-nine-cm-form-in-the-physical-first-moment-and-its-cubic-galois-projector.md) gives $w_C(\lambda)=-1$. Multiplying by $\epsilon=-\omega^2$ does not alter the ratio $w_C(\lambda)/\lambda$, since $W(\epsilon)=\epsilon U_{\epsilon^2}$ and $C$ is fixed by $\mu_6$. For negative $k$ the trace is $\bar\xi^{|k|}C$, either by using the conjugate prime and the old character or by taking adjoints of the averaging operator.

For $6\mid a,d$ let $P_{d,a}$ project to the Taylor indices $n\equiv a\bmod d$. The mean pairing of the projected vector with its $k$-th rotation, divided by $6v_0/d$, is $\xi^k$ for $k\ge0$ and $\bar\xi^{|k|}$ for $k<0$, by (3) and the exact sector identity in the [native congruence calculation](../notes/2026-12-10-the-gaussian-spectrum-on-each-native-congruence-class-of-the-original-hermite-indices.md). The probability measure with these moments is therefore
$$
       \frac{1-|\xi|^2}{|e^{i\theta}-\xi|^2}\,\frac{d\theta}{2\pi}.
$$
Its density relative to normalized Lebesgue measure at one equals
$$
                \frac{1-|\xi|^2}{|1-\xi|^2}
                      =\frac{12}{N(5+\omega)}=\frac47 .              \tag{4}
$$
In particular this number is unchanged on every simultaneous admissible native progression.

For $0<t<1$ the series $A_t=\sum_{k\ge1}k t^{k-1}\sigma^k C$ converges in the mean norm and on compact disks. Formula (3) gives $\Pi A_t=\xi(1-t\xi)^{-2}C$, where $\Pi$ acts in the mean-norm completion. Its scalar at $t=1$ by rational continuation is $-\lambda/(1+\lambda)^2$. The coefficients of $A_t$ tend on compact disks to those of $Z/108$ as $t\uparrow1$: on positive indices the geometric moment is $u^n/(1-tu^n)^2$, dominated for $t\ge1/2$ by twice $|1-u^n|^{-2}$, which has polynomial growth by the two-logarithm bound. For the quadratic norm, the Poisson density and (4) give
$$
   \lim_{t\uparrow1}(1-t)^3\,\frac{\|P_{d,a}A_t\|_{\rm mean}^2}
                                      {6v_0/d}
             =\frac14\frac47=\frac17 .                                \tag{5}
$$
Indeed $|1-te^{i\theta}|^{-4}$ has total normalized integral $(1+t^2)/(1-t^2)^3$. After division by this integral its mass concentrates at one. This uses $t<1$ in the mean completion before taking the limit. The limiting canonical primitive itself has divergent critical mean.

The old projection in (3) and its rational continuation return a scalar multiple of $C$. Applying an original local derivative after this return therefore retains the derivative of $C$. The nonzero constants (4) and (5) are values of the fixed complex spectral distribution. They do not evaluate the $p$-adic local derivative. Finally at every prime of good reduction away from 13, the geometric correspondence $u$ itself has infinite order on the elliptic isogeny function field: the specialization of CM endomorphisms is injective, and $(\alpha/\bar\alpha)^k\ne1$ for $k>0$. Its finite order on the residual tangent line alone does not give a finite-order action on that function field.


## 补证：Individual translates and the two unit coordinates

完整补证原稿见 [来源笔记](../notes/2026-12-10-individual-norm-thirteen-translates-and-two-integral-unit-coordinates-for-the-original-section.md)。以下保留全部证明正文。

# Individual norm-thirteen translates and two integral unit coordinates for the original section

Write $K=\mathbf Q(\delta)$ with $\delta^2=-3$, $\omega=(-1+\delta)/2$, $\lambda=4+\omega$, $\alpha=1+2\delta=-\omega^2\lambda$, and $u=\alpha/\bar\alpha$. On the marked $E_1=\mathbf C/\Lambda$, let $C=s_{225}$ in the rigidified, reduced additive frame of $\mathcal L=\mathcal O(90[O])$. Set $\sigma f(z)=f(uz)$ and $\xi=-1/\lambda$. The [actual old trace](../notes/2026-12-10-the-fixed-elliptic-difference-extension-and-the-exact-central-spectral-density-of-the-coefficient-225-section.md) gives $\Pi_0\sigma^j C=\xi^jC$ for $j\ge0$. We determine the other components and their integral coordinates at the original inert study prime.

## The full kernel and the new part at each depth

Put $\Lambda_j=\bar\alpha^j\Lambda=\Lambda\cap u^{-j}\Lambda$, and let $\Pi_i$ denote the average over $\Lambda_i/\Lambda_j$ on $\sigma^j C$, $0\le i\le j$. A translation is always a magnetic translation in the degree-90 reduced theta frame, denoted by $T_w$. It comes with its usual scalar in the holomorphic frame. Since $90$ is even, the two period lattices $\Lambda$ and $u^{-j}\Lambda$ have trivial sign separately. Conjugating the average by $\sigma^i$ carries $\bar\alpha^iv$ to $\alpha^iv$. Multiplication by $\alpha^i$ permutes $\Lambda/\bar\alpha^{j-i}\Lambda$. Consequently
$$
 \Pi_i\sigma^j C=\xi^{j-i}\sigma^i C,\qquad
 D_i=\sigma^i C-\xi\sigma^{i-1}C,\qquad
 \sigma^j C=\xi^j C+\sum_{i=1}^j \xi^{j-i}D_i.                 \tag{1}
$$
These are orthogonal increments for the common-lattice Gaussian mean. Indeed the averages are the orthogonal projections onto nested spaces. Each $D_i$ is orthogonal to the preceding space and has norm squared $(1-1/13)\|C\|^2$.

More precisely put $\Lambda'=u^{-j}\Lambda$. Its quotient by $\Lambda_j$ maps bijectively to $E[\alpha^j]$. For $w\in\Lambda'$ write $W=w\bmod\Lambda$. The action of $\Lambda/\Lambda_j$ on $T_w C$ is a character $\chi_w$. Its value is the degree-90 magnetic commutator with $w$. This gives all the characters, without multiplicity. Indeed the alternating area pairing on the full period lattice is perfect. Triviality of that commutator on $\Lambda$ would require $90w\in\Lambda$, hence $w\in\Lambda$ because $W$ has order a power of thirteen. Both quotients have order $13^j$. With $P_{\chi_w}$ the corresponding idempotent, one has
$$
                P_{\chi_w}\sigma^j C=\xi^jT_w C.                \tag{2}
$$
In fact $T_w$ fixes $\sigma^j C$. Commuting $T_w$ through $\Pi_0$ turns the trivial-character projection into $P_{\chi_w}$. Changing $w$ by an element of $\Lambda_j$ has no effect, since the two arguments then belong to the period lattice $\Lambda'$ of even degree and $\Lambda_j$ fixes $C$. Equations (1) and (2) give
$$
             D_j=\xi^j\sum_{W\in E[\alpha^j]\setminus E[\alpha^{j-1}]}T_w C.
                                                                    \tag{3}
$$
To check the index, a character is trivial on $\bar\alpha^{j-1}\Lambda$ exactly when $\alpha^{j-1}90w\in\Lambda$. This is equivalent to $\alpha^{j-1}W=0$.

For each $W$ the translation in (2) has an algebraic description that fixes its phase. On the cover $[\bar\alpha^j]$ choose the unique point $Q\in E[\alpha^j]$ with $[\bar\alpha^j]Q=W$. A lift of $Q$ to the complex plane is $w/\bar\alpha^j$. It therefore gives
$$
 [\bar\alpha^j]^*(T_w C)=G_Q\,[\bar\alpha^j]^*C .
$$
Here $G_Q$ is the inversion-symmetric odd-order lift of $Q$ in the theta group of the line of degree $90\cdot13^j$. The pullback formula follows by scaling the degree-90 magnetic multiplier by $N(\bar\alpha^j)$. In the analytic model the lift has odd order since an integral period has trivial sign, and inversion conjugates it to its inverse. These two requirements specify its algebraic normalization: changing a symmetric lift by a scalar permits only a sign, and odd order fixes that sign. The restriction to the cyclic isotropic subgroup splits by these lifts. Both isogenies and the rigidification are defined over $K$. In particular the values
$$
                         c_w=(T_w C)(0)
$$
are in $K(E[\alpha^j])$ and their Galois action agrees with that on $W$.

For $W\ne O$ these values are nonzero. The [six sigma factors of the original section](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) have arguments $3\delta,2\delta,2\delta,5,2+3\omega,2+3\bar\omega$. Their kernels only involve $2,3,5,7$. Away from a fixed finite set including these primes and $13$, all $c_w$ are units, uniformly in $j$. To see this, extend the fixed elliptic curve, rigidified line and section over the good model after clearing the fixed vertical divisor. Every nonzero point of $E[\alpha^j]$ has order a power of thirteen, coprime to the orders in the old horizontal zero support. Prime-to-residue-characteristic torsion specializes injectively. The translated point therefore misses that zero support in the special fiber. The odd-order theta lift extends integrally after passing to the unramified torsion field, since its kernel order and $2$ are invertible. Equivalently, it is the unique inversion-symmetric odd-order lift in the finite normalized theta group of the smooth model. The fiber of the pullback at zero keeps its original rigidification.

## The inertia-prime unit rows

Take a sufficiently large inert prime $p$ outside these fixed exceptions, with $r=p+1$, $g=(1+p\delta)/(1-p\delta)$, $T=\rho(g)-1$ and $e=r^{-1}\sum_{\varepsilon\in\mu_r}\rho(\varepsilon)$. Let $U=\sigma_E^{90}x^{45}$ be the fixed degree-90 formal unit frame. Write $eC=G_C(T)eU$ in the [integral rank-one module](../notes/2026-12-10-global-theta-sections-for-every-torsion-translated-weight-of-the-physical-ratio.md). Substitution of $eU$ for the original arithmetic reference is legitimate because both have value one at zero and the change of generator is a unit of augmentation one. Thus $G_C(0)=0$, and $G_C'(0)$ is the original derivative in that common normalization.

Put $B_w=T_w C/c_w$ for $W\ne O$. This is an integral formal section at the origin with value one. Indeed its pullback under $[\bar\alpha^j]$ in the preceding equation is integral after division by the unit $c_w$. The isogeny induces an isomorphism of the formal disks since $\bar\alpha$ is a $p$-unit. The pullback line is rigidified at zero; the formal magnetic transformation under this isogeny uses the same reduced frame. Alternatively, $(B_w/U)^{13^j}$ is a rational elliptic function, normalized to one at the origin. The exponent kills the flat character of $T_wC$. Its zero and pole sections stay away from the origin on the good model, so after this normalization it is in $1+t\mathcal O[[t]]$ for a formal parameter $t$. Its unique $13^j$-th root there gives the same integral germ.

After unramified scalar extension the integral cyclicity gives
$$
              eB_w=G_w(T)eU,\qquad G_w(T)\in\mathcal O[[T]]^\times,
                    \qquad G_w(0)=1.
$$
Thus every individual nonzero-kernel component has unit integral coordinate. In particular its $n$th physical coefficient divided by that of $U$ is $G_w(g^n-1)$, a unit, for every positive $r\mid n$. The denominator coefficient cannot vanish: cyclicity of the invariant jets would otherwise make the whole $n$th coefficient functional zero, whereas in characteristic zero its image on those jets is nonzero.

Write $b_p=\log_p(u)/\log_p(g)\in\mathbf Z_p$. The logarithms are on the norm-one group, whose principal part is generated by $g$; the prime-to-$p$ part acts trivially after $e$. Thus $\sigma$ acts there as $(1+T)^{b_p}$. Applying (3) gives an exact equality of full integral power series
$$
 \xi^j\sum_{W\in E[\alpha^j]\setminus E[\alpha^{j-1}]}c_wG_w(T)
   =(1+T)^{(j-1)b_p}\big((1+T)^{b_p}-\xi\big)G_C(T).            \tag{4}
$$
The multiplier has unit constant term, since $N(1+\lambda)=21$. Hence each complete new layer carries exactly the original principal ideal, while every single normalized term on the left is a unit. In the physical series, with $h_n(S)=n![z^n]S$, the scalar is $u^{(j-1)n}(u^n-\xi)$ on $h_n(C)$. This too is a $p$-unit whenever $r\mid n$.

## Two conjugate normalized translates

At $j=1$ the twelve nonzero points divide into two orbits of size six under $\mu_6$. Representative choice in (2) is compatible with rotation. The symmetric lifts are transported exactly, and $C(\varepsilon z)=C(z)$ gives $T_{\varepsilon w}C(z)=T_w C(\varepsilon^{-1}z)$. Thus $c_w$ and $G_w$ are separately constant on each orbit. Denote them by $c_\pm,G_\pm$. Evaluating (3) at zero yields $c_-=-c_+\ne0$. Equation (4) now reads
$$
 6\xi c_+\big(G_+(T)-G_-(T)\big)
              =\big((1+T)^{b_p}-\xi\big)G_C(T).
$$
In particular the whole inert derivative is recovered from the indicated two unit rows:
$$
 G_C'(0)=\frac{6\xi c_+}{1-\xi}
       \left(\frac{G_+'(0)}{G_+(0)}-\frac{G_-'(0)}{G_-(0)}\right).       \tag{5}
$$
This is an equality of the first logarithmic derivatives of the integral unit coordinates. Taking the ordinary elliptic logarithmic derivative of the pointwise quotient of the two sections would apply a different operation.

The pair of rotation orbits is defined over a fixed quadratic extension $L/K$. Indeed $K(E[\alpha])/K$ has Galois group $\mathbf F_{13}^{\times}$. The upper bound follows from CM and the lower bound from inertia at the prime where $E[\alpha]$ is connected: the other order-thirteen line is étale, and the determinant on inertia is the surjective mod-thirteen cyclotomic character. The subgroup $\mu_6$ is the square subgroup. Its fixed field is $L$, and its nontrivial automorphism interchanges the two orbits. Thus $c_+^2\in K^\times$ and each $c_+$ determines $L$. At an inert rational prime $p$ of good reduction for $E_1$ the Frobenius at $(p)$ acts on $E[\alpha]$ by $[-p]$, since the square of rational Frobenius is $[-p]$. If $(p/13)=-1$, the local extension above $K_p$ is consequently the unramified quadratic extension. Its nontrivial automorphism takes $G_+$ to $G_-$ coefficientwise; it fixes $g$, the tame projector and the original frame. Formula (5) is then an actual trace-zero projection of a single normalized torsion translate.

The two fixed nonzero masses make (5) different from the simultaneous mass-zero thirteen-test for the [degree-74 sections](R1564-fixed-rank-two-first-character-families-and-their-genuine-local-transfers.md). The nonzero masses by themselves give no inequality between the two logarithmic derivatives. Finiteness for infinitely many study primes still requires nonvanishing of their difference, or another bound on the original usual Selmer group.
