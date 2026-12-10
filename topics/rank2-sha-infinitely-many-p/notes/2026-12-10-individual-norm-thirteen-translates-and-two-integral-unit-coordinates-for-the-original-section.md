# Individual norm-thirteen translates and two integral unit coordinates for the original section

Write $K=\mathbf Q(\delta)$ with $\delta^2=-3$, $\omega=(-1+\delta)/2$, $\lambda=4+\omega$, $\alpha=1+2\delta=-\omega^2\lambda$, and $u=\alpha/\bar\alpha$. On the marked $E_1=\mathbf C/\Lambda$, let $C=s_{225}$ in the rigidified, reduced additive frame of $\mathcal L=\mathcal O(90[O])$. Set $\sigma f(z)=f(uz)$ and $\xi=-1/\lambda$. The [actual old trace](2026-12-10-the-fixed-elliptic-difference-extension-and-the-exact-central-spectral-density-of-the-coefficient-225-section.md) gives $\Pi_0\sigma^j C=\xi^jC$ for $j\ge0$. We determine the other components and their integral coordinates at the original inert study prime.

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

For $W\ne O$ these values are nonzero. The [six sigma factors of the original section](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) have arguments $3\delta,2\delta,2\delta,5,2+3\omega,2+3\bar\omega$. Their kernels only involve $2,3,5,7$. Away from a fixed finite set including these primes and $13$, all $c_w$ are units, uniformly in $j$. To see this, extend the fixed elliptic curve, rigidified line and section over the good model after clearing the fixed vertical divisor. Every nonzero point of $E[\alpha^j]$ has order a power of thirteen, coprime to the orders in the old horizontal zero support. Prime-to-residue-characteristic torsion specializes injectively. The translated point therefore misses that zero support in the special fiber. The odd-order theta lift extends integrally after passing to the unramified torsion field, since its kernel order and $2$ are invertible. Equivalently, it is the unique inversion-symmetric odd-order lift in the finite normalized theta group of the smooth model. The fiber of the pullback at zero keeps its original rigidification.

## The inertia-prime unit rows

Take a sufficiently large inert prime $p$ outside these fixed exceptions, with $r=p+1$, $g=(1+p\delta)/(1-p\delta)$, $T=\rho(g)-1$ and $e=r^{-1}\sum_{\varepsilon\in\mu_r}\rho(\varepsilon)$. Let $U=\sigma_E^{90}x^{45}$ be the fixed degree-90 formal unit frame. Write $eC=G_C(T)eU$ in the [integral rank-one module](2026-12-10-global-theta-sections-for-every-torsion-translated-weight-of-the-physical-ratio.md). Substitution of $eU$ for the original arithmetic reference is legitimate because both have value one at zero and the change of generator is a unit of augmentation one. Thus $G_C(0)=0$, and $G_C'(0)$ is the original derivative in that common normalization.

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

The two fixed nonzero masses make (5) different from the simultaneous mass-zero thirteen-test for the [degree-74 sections](../results/R1564-fixed-rank-two-first-character-families-and-their-genuine-local-transfers.md). The nonzero masses by themselves give no inequality between the two logarithmic derivatives. Finiteness for infinitely many study primes still requires nonvanishing of their difference, or another bound on the original usual Selmer group.
