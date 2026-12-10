# The second tame moment of the two actual Robert units at a Kolyvagin prime

Retain the split nonanomalous ordinary prime, the two CM components, the smoothing $s=91$, and the systems in [the calculation with two norms](2026-12-10-two-norm-conditions-isolate-a-single-prime-in-the-actual-robert-derivative.md). Fix $M=p^n$, write $A=\mathbf Z/M$, $T=T_{\mathfrak p}E$, $W=T^{-1}$, $\bar T=W(1)$, and use a subscript $n$ for reduction modulo $M$. Let $\lambda\mid q$ have degree one. This time require arithmetic Frobenius to be the identity on $E[p^{n+1}]$ and on the full ray field $K(90p^{n+1})$. Require $\pi$ to be an $M$th power and $\bar\pi$ to be primitive in $k_\lambda^\times/(k_\lambda^\times)^M$. Such primes exist. Over the abelian compositum of these fields, vanishing of a residual Kummer linear combination of $\pi,\bar\pi$ would imply its vanishing over $K$, by inflation-restriction and a central element acting nontrivially on $\mu_p$. The two independent valuations forbid this. Nakayama gives both radical coordinates at depth $n$. Chebotarev gives the primes, excluding the finite old support and $s$. In particular $\mu_M\subset K_\lambda$.

Put $F=F_\lambda\subset K(\lambda)$ of degree $M$, $H=\operatorname{Gal}(F/K)$, and $\lambda_0=\psi(\lambda)$ for the marked CM generator. This is the same totally ramified cyclic extension at $\lambda$ as in the two-norm calculation. Choose $\zeta\in\mu_M(K_\lambda)$ with residue $(\pi/\bar\pi)^{(q-1)/M}$ and a generator $\sigma\in H$ with tame multiplier $\zeta$. The tame multiplier means the residue of $\sigma(\varpi_F)/\varpi_F$ for a uniformizer of $F_w$ above $\lambda$. Set $D=\sum_{i=0}^{M-1}i\sigma^i$ and $N=\sum_i\sigma^i$.

The first genuine input is $k=k_{\lambda,0}\in\mathcal O_{F,S\lambda}^{\times}\otimes\mathbf Z_p$, obtained by dividing the $p$-only $\lambda$-Robert system by the anticyclotomic augmentation parameter before corestricting to $F$. Its norm is zero in additive notation. The second genuine input is $e=e_\lambda\bmod M\in H^1(G_{F,S\lambda},W_n)$, the full old-marked Robert system with its inverse elliptic twist. Its integral norm is $(1-\psi_p(\mathrm{Fr}_\lambda)^{-1}q^{-1})e_0$, which is zero modulo $M$ on this ray. Thus $D e$ is $H$-invariant. Since $F/K$ is a $p$-extension and the residual character of $W$ is nontrivial of prime-to-$p$ order, $H^0(F,W_n)=0$. Inflation-restriction gives a unique class
$$
 k_\lambda^W\in H^1(G_{K,S\lambda},W_n),\qquad
          \operatorname{res}_{F/K} k_\lambda^W=D e .
$$
Here $S$ consists of the old, $p$, and infinite places.

## Both derivatives and their first common moment

Choose $z\in F^\times\otimes\mathbf Z_p$ with $(\sigma-1)z=k$ by Hilbert 90. One may take $z$ to be an $S\lambda$-unit. Its divisor off $S\lambda$ is $H$-invariant, hence descends integrally to $K$ since all the primes there are unramified. Every such fractional divisor, also after tensoring with $\mathbf Z_p$, comes from a principal element off $S\lambda$, since $K$ has class number one. Subtract that element from $z$. The first descended class is $k_\lambda^u=-N_{F/K}z\bmod M$. It is independent of this choice. Its restriction is $Dk$, since $D(\sigma-1)=M-N$. The two-norm argument works on the present Frobenius ray too: it uses trivial action in the two pro-$p$ quotients at level $n$, and the specified Kummer coordinates at $\lambda$. In particular, with $c=-(s^2-1)L/6$ and $d=v_p(c)$ as there,
$$
             k_\lambda^u=-c[\lambda_0]\pmod {p^{n-d}}\qquad(n>d).
$$
Here $[\,]$ denotes a Kummer class.

Form the complete tame row in $H^2(G_{K,S\lambda},\bar T_n)[H]$,
$$
 B=\sum_{i=0}^{M-1}\sigma^i\operatorname{Cor}_{F/K}
                   (k\cup \sigma^i e).
$$
Since corestriction is invariant under $H$, this row is $(\sigma-1)C$, where $C=\sum_i\sigma^i\operatorname{Cor}(z\cup\sigma^ie)$. The augmentation and first moment of $B$ vanish: the first is a difference and the second equals $\operatorname{Cor}(z\cup N e)=0$ in the indicated coefficients. The second binomial moment is exactly
$$
 \sum_{i=0}^{M-1}\binom i2\operatorname{Cor}_{F/K}
                 (k\cup\sigma^i e)
                 =-k_\lambda^u\cup k_\lambda^W.                         \tag{1}
$$
To verify this, write $C_i=\operatorname{Cor}(z\cup\sigma^i e)$, so $B_i=C_{i-1}-C_i$. At the wraparound the discrepancy in the difference of the weights is $\binom M2$, zero in $A$ since $p$ is odd. The left side is therefore $\sum_i iC_i=\operatorname{Cor}(z\cup D e)$. Restriction of $k_\lambda^W$ and the projection formula give (1).

## The original finite value gives the singular value

The localization of $k_\lambda^W$ lies in $\operatorname{Hom}(H,W_n)$, inflated to $K_\lambda$. Indeed $W_n$ is locally trivial, and over $F_w$ the marked Robert input is an unramified Kummer class. The points have their prime-to-$q$ old and $p$ parts nonzero and the Robert unit is a local unit. Inertia acts trivially on this unramified class, whose $D$-multiple is zero since $M\mid\sum_i i$. Inflation-restriction over the local extension gives the assertion. In particular this local class annihilates local norms, including $k_\lambda^u$ under local reciprocity. Thus the right side of (1) vanishes in $H^2(K_\lambda,\bar T_n)$. The localization sequence lifts (1) from $H^2(G_{K,S},\bar T_n)$. Its lifts can differ by the image of $H^0(k_\lambda,W_n)$. The Poitou–Tate evaluations on strict classes that are locally zero at $\lambda$ agree for all those lifts.

More precisely, with the identified tame multiplier and arithmetic Frobenius, one has
$$
 k_\lambda^W(\sigma)=-e_0(\mathrm{Fr}_\lambda)\pmod M.                  \tag{2}
$$
Here $e_0$ uses the original $648$ old marks and its true twist. To see the integral factors, let $L=K(E[p^n])$ and let $u\in L^\times$ be the full old product at conductor $90p^n$. Let $u_\lambda\in (LF)^\times$ be the norm of the corresponding primitive product with new conductor $\lambda$. At this step the twist $w_n\in W(-1)/M$ is constant over $L$. In the unweighted construction $N_{LF/L}u_\lambda=(1-\mathrm{Fr}_\lambda^{-1})u=0$ in additive notation, because $\lambda$ splits completely in $L$. Choose $(\sigma-1)Z=u_\lambda$ by Hilbert 90. The class $-\operatorname{Cor}_{L/K}([N_{LF/L}Z]\otimes w_n)$ restricts to $D e$. This equality may first be checked in field cohomology. Its restriction is unramified outside $S\lambda$ and $F/K$ is unramified there, so the class itself is unramified there. Global uniqueness identifies it with $k_\lambda^W$.

The local ray of the element $\lambda_0$ is trivial in $H$ by global reciprocity, since $\lambda$ is the only ramified place and the other finite components of $\lambda_0$ are units. Thus $\lambda_0$ is a local norm. The degree-$M$ extension of $K_\lambda$ generated by an $M$th root of $\lambda_0$ is totally ramified and cyclic and its norm group also contains $\lambda_0$, since $M$ is odd. Both norm subgroups contain the $M$th powers of local units and have the same index $M$. Hence $F_w=K_\lambda(\lambda_0^{1/M})$. The tame multiplier of $\sigma$ on that root is $\zeta$.

At each place of $L$ above $\lambda$, all the primitive $\lambda$-lifts of a single marked point reduce to its unique inverse Frobenius reduction. Each base point contributes exactly $(q-1)/M$ such identical factors to the norm down to $LF$. One may do this before taking the old norm, since the full old ray and $p^n$ ray split at the prescribed prime. Thus $\overline{u_\lambda}=\overline u^{(q-1)/M}$, with the Frobenius reduction trivial on the base. Writing $\zeta$ also for its residue, $\overline{\sigma Z/Z}=\zeta^{v_w(Z)}$. The local ramified valuation of $N_{LF/L}Z$ equals $v_w(Z)$. Its negative Kummer class on $\sigma$ is therefore the negative of the finite Frobenius value of $[u]$, since that value on arithmetic Frobenius is precisely $\overline u^{(q-1)/M}$ in $\mu_M$. Tensor with $w_n$ and sum over the split primes using the transported twists in corestriction. This gives (2).

Formula (1) retains both derived factors and (2) recovers the original elliptic finite value with its sign. If the base value $e_0$ vanishes modulo $M$, the local singular value in (2) vanishes; the displayed calculation does not then determine the global $k_\lambda^W$. The complete row alone gives no uniform bound for the original usual Selmer group.