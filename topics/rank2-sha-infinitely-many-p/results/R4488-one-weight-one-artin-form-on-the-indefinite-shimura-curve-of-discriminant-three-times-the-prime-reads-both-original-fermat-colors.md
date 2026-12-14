# R4488 — One weight-one Artin form on the indefinite Shimura curve of discriminant three times the prime reads both original Fermat colors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-weight-one-artin-form-on-the-indefinite-shimura-curve-of-discriminant-three-times-the-prime-reads-both-original-fermat-colors.md)。以下保留全部证明正文。

# One weight-one Artin form on the indefinite Shimura curve of discriminant three times the prime reads both original Fermat colors

Let $K=\mathbf Q(\sqrt{-3})$, let $D$ be the conductor-$27$ CM character, $d=D/\sqrt N$, let $p$ be sufficiently large and inert, and choose the marked $\tau=[D\bmod p]$. Put $u=\tau/\bar\tau$ and $\chi=d\tau^{-1}$. For $q=19,37$ keep the original cubic ring-class character $\nu_q$ for which $L(1/2,d\nu_q)=0$. Set
$$
 t_q=\tfrac12v_p(\mathcal R_{q,p}(\rho^{-1})),
$$
including $+\infty$. These are the two original, possibly different, inverse Rubin valuations.

On the indefinite quaternion algebra $B'=(-3,p)_{\mathbf Q}$ take the weight-one transfer of ${\rm AI}_{K/\mathbf Q}\tau$, choosing the holomorphic line or its conjugate according to the CM orientation. There is a common vector $f$, spherical at both $19$ and $37$, and a common nonzero base CM period $D_*=\mathscr P_\chi(f)$. Take probability Haar measure on the compact adelic torus modulo the center and rational points, using the compatible characters in the period integral. At $q$ translate to one off-apartment neighbor $g_q$ of the spherical vertex, with determinant $q$. For $\zeta$ a primitive cubic root of unity put
$$
 B_{q,j}={3\over D_*}\int_{\nu_q(t)=\zeta^j} f(tg_q)\chi(t)\,dt\qquad(j\bmod3).
$$
These are algebraic normalized CM averages. All local and global normalizations in $D_*$ and in the integral are the same. Fix consistent Satake and reciprocity conventions so that the unnormalized degree-$q+1$ neighbor sum has eigenvalue $\sqrt q(\tau_\lambda+\tau_{\bar\lambda})$, where $\tau_\lambda=\tau(\lambda)$ for $\lambda\bar\lambda=q$. Write $d_\lambda=D(\lambda)/\sqrt q$. Then
$$
 s_q={\sqrt q(\tau_\lambda+\tau_{\bar\lambda})
               -\tau_\lambda d_\lambda^{-1}
               -\tau_{\bar\lambda}d_{\bar\lambda}^{-1}\over q-1},
 \qquad B_{q,j}=s_q+\zeta^{-2j} Z_q.                                  \tag{1}
$$
At the marked place $s_q$ is a unit for both $q$, and
$$
 v_p(Z_q)=v_p(B_{q,j}-B_{q,j'})=t_q\qquad(j\ne j').                    \tag{2}
$$
Each of the three actual averages is a unit at every sufficiently large inert prime. Infinitude of the whole usual $\Sha(F_q/\mathbf Q)[p^\infty]$ forces all three to equal the displayed $s_q$ modulo $p^2$. A difference of valuation one gives finiteness of that whole usual primary group. Both tests use one weight-one Artin eigenform and one base CM embedding on the same complex Shimura curve. Only the Hecke correspondence, cubic character and its three fiber averages vary with $q$. The curve and eigenform vary with $p$.

### Choice of quaternion algebra and test vector

Put $L_i=L_K(1/2,d\nu_q^i)$ and $M_i=L_K(1/2,du^{-1}\nu_q^i)$. The [two-row comparison](../notes/2026-12-14-two-integral-cm-torus-rows-recover-the-native-inverse-rubin-valuation-on-the-true-transfer-lattice-at-every-large-inert-prime.md) gives $L_0L_2M_0M_1\ne0$, $L_1=0$ and the marked comparison to $t_q$ with its primitive Euler factors. The two base-change factors for $({\rm AI}\,\tau,\chi\nu_q^c)$ are exactly $L_c,M_c$. The central characters cancel. Swapping the inducing and toric character changes the Hilbert symbol $(a,b)$ to $(a,-b)$ for $K=\mathbf Q(\sqrt a)$, by [Chan, Proposition 4.2](https://doi.org/10.1017/fms.2020.21). To apply this using a pair already known to have nonzero period at every prime in question, start on the definite algebra $(-3,-p)$ with the positive test for ${\rm AI}(\chi\nu_q)$ against $\tau\nu_q$. Its central factors are $L_2,M_0$. After interchange the data at every nonsplit place agree with $({\rm AI}\,\tau,\chi)$, since $\nu_q$ is trivial at these places and at infinity. At split places toric distinction always selects the split algebra. Thus the passive test is on $(-3,p)$, ramified at $3,p$ and split at infinity. The sign flip at $3,\infty$ follows equally from the local norm criterion for $-1$. The pair $({\rm AI}\,\tau,\chi)$ is independent of $q$.

Choose the local $\chi^{-1}$ lines on the compact torus modulo the center at $3,p$. They exist by the local criterion and have multiplicity one. At infinity use the weight-one line of opposite weight to $\chi$. The other local vectors are spherical. The Waldspurger formula gives $D_*\ne0$ since its two central factors are $L_0,M_0$. This constructs the common base without normalizing a moving integral Jacquet–Langlands lattice by a theta lift.

### The actual translates

For $c=0,1,2$ put $Z_{q,c}=\mathscr P_{\chi\nu_q^c}(\pi(g_q)f)/D_*$. Fourier inversion on the three bins gives $B_{q,j}=\sum_c \zeta^{-cj}Z_{q,c}$. The central factor $L_1=0$ gives $Z_{q,1}=0$ exactly. For $c=0$ the two horizontal neighbors contribute $\chi(\lambda)^{-1}$ and $\chi(\bar\lambda)^{-1}$ times the reference. The other $q-1$ neighbors form one orbit of the torus units, on which $\chi$ is trivial. The spherical Hecke relation therefore gives $Z_{q,0}=s_q$. At the marked embedding,
$$
        (q-1)s_q\equiv \sqrt q\,(a_q(F_1)-2)\pmod p .
$$
Here $\tau_\lambda$ reduces to $D(\lambda)$ and $D(\lambda)D(\bar\lambda)=q$. Neither $19$ nor $37$ is $1+3b^2$ with integral $b$, and a CM integer of norm $q$ and trace two would have the form $1+b\sqrt{-3}$. Thus the fixed integer $a_q(F_1)-2$ is nonzero for both conductors.

For $c=2$ the character at $q$ has conductor one. Write $\alpha=\tau_\lambda,\ \beta=\tau_{\bar\lambda}$ and $r=\alpha/\beta$ for the spherical Satake data. With the translated test, on nonzero torus valuation shells the spherical matrix coefficient is independent of the torus unit (the displacement is the valuation distance plus two) and the character averages to zero. On the unit shell one out of the $q-1$ residue classes fixes the translated vertex. The remaining classes have distance two and determinant of valuation zero. Their spherical coefficient is
$$
 \Phi_2={q(r+2+r^{-1})-(q+1)\over q(q+1)}.
$$
This follows by applying the spherical neighbor sum twice, removing the $q+1$ returns and dividing by the central character at the scalar uniformizer. With unit group of volume one the raw integral is $(1-\Phi_2)/(q-1)$. Multiplication by $L(1,\epsilon_{K,q})L(1,\pi_q,{\rm ad})/\zeta_q(2)$ gives $q/(q-1)^2$, since the ramified local central factor is one. The normalized passive spherical integral equals one. Elsewhere the normalized good factors equal one, and the bad and infinite tests agree. Thus the [toric identity of Cai–Shu–Tian, §2, (2-1)](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf) gives the full primitive formula
$$
       Z_q\overline{Z_q}={q\over(q-1)^2}\,{L_2M_2\over L_0M_0},
       \qquad Z_q=Z_{q,2}.                                             \tag{3}
$$
All common period and norm factors cancel in this same-vector comparison.


### The phase of the single surviving Fourier coefficient

There is also a linear real normalization. Its proof works simultaneously at the two correspondences. Write $\omega_\pi$ for the central character of $\pi={\rm AI}\,\tau$, also the central character of its transfer. Use $B'=K+Kj$ with $j^2=p$, $jt=\bar t j$. At every good finite place the usual maximal order $\mathcal O_K+\mathcal O_K j$ locally is maximal and $j$ fixes its spherical vertex. This follows from its discriminant away from $3p$ and $\mathrm{nrd}(j)=-p$. In a local split basis at $q$, $j$ acts by the matrix with rows $(0,p),(1,0)$; take the off-apartment neighbor with residue line $(1,1)$. Thus $j^{-1}g_qj=t_q^*g_qk$ with $t_q^*=(p,1)$ at $q$, trivial elsewhere, and $k$ in the good compact at $q$. To see the equality as a right coset, the actions give the same neighbor and the valuations of their determinants agree, so the difference is in $\mathrm{GL}_2(\mathbf Z_q)$. The prime $q$ valuation of $p$ is zero here.

For an adelic automorphic function put
$$
       {\cal J} f(x)=\omega_\pi(\mathrm{nrd}\,x)\,\overline{f(xj)}.
$$
The vectors ${\cal J}f$ and $f$ lie on the same line. Indeed the conjugate unitary cuspidal representation is the contragredient, whose twist by its original central character on reduced norms is the original representation, also after Jacquet–Langlands. At good finite places $j$ preserves the spherical vector up to a scalar. At $3,p$ the transformed torus line still has character $\chi^{-1}$: its value at $t$ is multiplied by $\omega_\pi(Nt)\chi(\bar t)=\chi(t)^{-1}$. This uses the central character condition on rational ideles. At infinity the same calculation applies to the selected weight-one line; the rational normalizer reverses its torus weight as does complex conjugation. All the specified local lines have multiplicity one. Global multiplicity one gives ${\cal J}f=\lambda f$.

In the period at $g$ use $tgj=j\bar t(j^{-1}gj)$, left invariance under rational $j$ and the substitution $t\mapsto\bar t$. With $\nu_q^c(\bar t)=\nu_q^{-c}(t)$ this gives
$$
 \lambda\,\mathscr P_{\chi\nu_q^c}(\pi(g) f)
 =\omega_\pi(\mathrm{nrd}\, g)\,
        \overline{\mathscr P_{\chi\nu_q^c}(\pi(j^{-1}gj) f)} .
$$
At the base $g=1,c=0$ it says $\lambda D_*=\overline{D_*}$. At $g_q$, the common torus translation $t_q^*$ changes its period by $(\chi\nu_q^c)(t_q^*)^{-1}$; $\chi$ is unramified on the split torus units at $q$. Consequently
$$
 Z_{q,c}=\omega_\pi(q)\,\nu_q^c(t_q^*)\,\overline{Z_{q,c}},
 \qquad s_q=\omega_\pi(q)\overline{s_q}.                               \tag{4}
$$
In particular $Z_q/\overline{Z_q}$ is a root of unity whenever $Z_q\ne0$, giving equality of the two valuations directly. Choose the unique $\xi_q\in\mu_3$ with $\xi_q^2=\nu_q^2(t_q^*)^{-1}$. Then $\xi_q Z_q/s_q$ is real and its square is exactly the right side of (3) divided by $s_q\overline{s_q}$. Switching the split basis or the cyclic origin changes only the displayed cubic phase.

### Algebraicity and the original valuation

Work on a common fine-level Shimura curve in characteristic zero. An algebraic weight-one eigenline subject to the specified finite compact conditions is defined up to scalar over $\overline{\mathbf Q}$ by the rationality of the Hecke correspondences and multiplicity one. The automorphic line here is the Hodge summand of the universal false elliptic abelian surface: over $K$ the quaternion algebra is a matrix algebra, and a primitive idempotent in its action gives the line. Only the characteristic-zero construction is needed. The ratio of two finite translates of the same section in a common Hodge frame is an algebraic modular function at a CM point. Changing from the geometric to the unitary slash action at $q$ can introduce the fixed $\sqrt q$, a unit at either marked place. Since $K$ has class number one, representatives for the torus integral can be taken in the finite compact units after removing principal ideles and the archimedean torus. The base vector transforms by $\chi^{-1}$ on those units at every place. The base period is consequently its nonzero CM value times the common measure and frame. The base value remains nonzero throughout the compact-unit orbit. The passage from the algebraic toric character $D\tau^{-1}$ to the unitary one $d\tau^{-1}$ has no finite norm factor on these compact-unit representatives. Their common infinite factor cancels against the base period. At the translated place the only geometric-to-unitary degree factor is a fixed power of $\sqrt q$, a unit at every place over $p$. On varying only the $q$ translate, all other compact-unit and archimedean factors cancel. The normalized sums above are finite linear combinations of such algebraic translate ratios with cubic-root weights. We use the CM reciprocity law on the actual indefinite curve, as in [Cornut–Vatsal, §3.2.4](https://webusers.imj-prg.fr/~christophe.cornut/papers/part2.pdf).

The primitive quotient on the right of (3) has valuation $2t_q$. Indeed the fixed $L_2/L_0$ ratio is an algebraic unit outside finitely many primes, and $M_2/M_0$ has the original marked valuation by (4) of the two-row comparison, including its verification that the restored old Euler factors have unit ratios. The root-of-unity phase in (4) gives equality of the two valuations on the common algebraic normalization and hence proves (2). If $M_2=0$, (3) gives $Z_q=0$ in characteristic zero. The three distinct cube roots have unit differences. The original rank gives $t_q\ge1$, and the original Rubin even-order criterion gives $t_q\ge2$ if the whole usual primary group is infinite. This proves the group assertions following (2). An upper bound on the order of these actual pairwise differences across study primes remains open.

There is a common external denominator for the actual two triples of averages. Let $Z^{\rm orb}_{\xi,1}$ be the primitive first-orbit Eisenstein sums with the common fixed CM differential in [the discriminant-three first-orbit theorem, §A common integral scale](../notes/2026-12-14-the-true-first-inert-fermat-orbit-on-the-fixed-definite-algebra-its-real-square-root-and-two-or-four-old-points-per-color.md), with $\xi=1,\nu_{19},\nu_{37}$. A fixed integer clears all their denominators, and $Z^{\rm orb}_{1,1}$ is independent of $q$. In that notation, if $D((a))=\epsilon(a)a$ and $\theta(a)=[a/\bar a]$, then
$$
 D((a))u((a))^{-1}
   =a\epsilon(a)^{-1}\theta(a)^{-1}
   =\overline{\Psi_1((a))}.
$$
Conjugating the ideal in the Hecke series therefore identifies $M_2/M_0$ with $Z^{\rm orb}_{\nu_q,1}/Z^{\rm orb}_{1,1}$ with primitive conductors. Combining (3)–(4) gives the exact square
$$
 [(q-1)Z_q Z^{\rm orb}_{1,1}]^2
 =q\,\omega_\pi(q)\nu_q^2(t_q^*)\,{L_2\over L_0}
             Z^{\rm orb}_{\nu_q,1}Z^{\rm orb}_{1,1}.                   \tag{5}
$$
The old ratio $L_2/L_0$ is fixed algebraic. After multiplying by one fixed integer the right side is integral at *every finite place*. An algebraic number whose square is integral is integral. The explicit $(q-1)s_q$ likewise has only fixed denominators: its varying Satake factors are roots of unity. Consequently a single fixed integer $C$ makes all six $C Z^{\rm orb}_{1,1}B_{q,j}$ algebraic integers, at every sufficiently large study prime. This supplies a common scale on genuine CM averages on the indefinite curve and the fixed old-curve first-orbit sums simultaneously; it gives no estimate on the resulting marked prime's share in their global norms.

The definite first-orbit bins on the discriminant-three algebra in the cited comparison have conjugate nontrivial Fourier directions and two equal unweighted class sums. The bins in (1) belong to the weight-one Artin form on the indefinite algebra of discriminant $3p$. Here one cubic direction vanishes in characteristic zero, and the other alone gives the marked ratio with $M_2$ in its numerator.
