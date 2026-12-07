# The rank-zero elliptic cross-localizations as residues of norm-one elements

Let $E=E_1:y^2=x^3-x$ and $K=\mathbf Q(i)$. Fix a sufficiently large odd study prime $p$, put $V=E[p]$, and use the actual division field $F=K(E[p])$ with its Weil pairing $e_p:V\times V\longrightarrow\mu_p$. In particular $\mu_p\subset F$. Fix complex conjugation $c$ in $G=\operatorname{Gal}(F/\mathbf Q)$, a primitive root $\zeta\in\mu_p$ and a nonzero $T_-\in V^{c=-1}$. All residue Frobenii below are arithmetic. We exclude $2$ and the fixed prime divisors of the torsion and the finite usual Sha of the analytic rank-zero curve $E_1$. Both splitting types of $p$ in $K$ are allowed.

Let $q$ range over good rational primes inert in $K$ with $p\parallel q+1$, and write $h_q=(q+1)/p$. This includes the marked auxiliary primes in the R57 bins, with their original extra conditions. For each $q$ choose a place $\mathfrak Q\mid q$ of $F$ with Frobenius $c$, and choose tame inertia $\tau_q$ with $\tau_q(q^{1/p})/q^{1/p}=\zeta$. These choices normalize a nonzero scalar at the supporting prime. Let $\kappa_q\in H^1(\mathbf Q,V)$ be the unique class usual away from $q$ with $\kappa_q(\tau_q)=T_-$. In fact it satisfies the order-$p$ Gaussian ring-class transverse condition at $q$. Write $P_q(x)=\operatorname{pr}_+x(\mathrm{Fr}_q)\in V^{c=+1}$ for the finite localization of a class unramified at $q$, where $\operatorname{pr}_+=(1+c)/2$. The projection removes the ambiguity of the local coboundary. Any other chosen generator of the same transverse Selmer line scales the formulas by its specified nonzero scalar.

For each $\ell$ there is a class $\beta_\ell\in F^\times/F^{\times p}$ with representatives satisfying $\beta_\ell^c=\beta_\ell^{-1}$ as an exact equality in $F^\times$. With any such representative and distinct $s,\ell$, there is the identity in $\mu_p(\mathbf F_{s^2})$
$$
 \left(\overline{\beta_\ell}\bmod\mathfrak S\right)^{h_s}
       = \overline{e_p(P_s(\kappa_\ell),T_-)^{-1}}\ .                    \tag{1}
$$
Here reduction on the right uses the same chosen $\mathfrak S$. Thus vanishing of the genuine finite coordinate is equivalent to membership in the subgroup of order $h_s$ of the norm-one circle. The left side is independent of the norm-one representative. One may compute the class from a finite system of virtual-unit and local Kummer equations described below. The class and the field in this statement depend on $p$.

**The normalized global class.** Write $\Delta=\operatorname{Gal}(F/K)$. For the square CM curve at a sufficiently large good prime, its image is the split Cartan $(\mathbf F_p^\times)^2$ or the nonsplit Cartan $\mathbf F_{p^2}^\times$, respectively. At a split $p$, the formal CM group at either of the two primes is Lubin–Tate and its inertia fills its own multiplicative residue group, acting trivially on the other axis. At inert $p$ the Lubin–Tate group at the unramified quadratic completion has full $\mathbf F_{p^2}^\times$ action on its first division. This gives the asserted images inside the CM Cartan. In either case $G$ is the Cartan together with $c$, of order prime to $p$. At an inert auxiliary $q$, the trace-zero good Frobenius has square $[-q]=1$ on $V$. The inert prime of $K$ thus splits completely in $F/K$. Each representative of the rational Frobenius conjugacy class in $G$ is an involution in the coset $\Delta c$. Such involutions are conjugate to $c$: in the split Cartan $c$ exchanges the coordinates and in the nonsplit Cartan it acts by the field involution. The equation $a c(a)=1$ gives $a=b/c(b)$ in both cases. This proves the asserted choice of place and gives $F_\mathfrak Q=\mathbf Q_{q^2}$, the unramified quadratic local field.

Since the usual Selmer group for $E[p]$ over $\mathbf Q$ vanishes and is self-dual, global duality identifies the group relaxed only at $q$ with the entire one-dimensional singular quotient at $q$. More explicitly, the kernel and cokernel of localization to this quotient are controlled by the usual Selmer group and its dual. At $q$, evaluation on $\tau_q$ identifies the singular quotient with $V^{c=-1}$ because $\mathrm{Fr}_q\tau_q\mathrm{Fr}_q^{-1}=\tau_q^q$ on tame inertia. The image of the relaxed group inside $H^1(\mathbf Q_q,V)$ is isotropic for the symmetric local Tate pairing: the other local images satisfy the usual self-dual conditions and the global sum of pairings is zero. The finite line is isotropic. The pure tame line is also isotropic, since its cocycles have values in the same one-dimensional minus line, whose Weil self-pairing is trivial. These are the two isotropic lines in the resulting nondegenerate hyperbolic plane over $\mathbf F_p$. Since the relaxed group maps onto the singular quotient it gives the pure tame line. This is the transverse line for the local Gaussian ring-class quotient. Over $F_{\mathfrak Q}$ its Kummer splitting field is $F_{\mathfrak Q}(q^{1/p})$: the local quotient is totally ramified, kills the rational uniformizer, and has degree $p$ with inversion by rational Frobenius. Equivalently the two Kummer directions are the classes of the uniformizer and of a residue unit, with opposite rational-conjugation characters; the uniformizer gives this dihedral totally ramified extension. This determines the class $\kappa_q$ as claimed. We use only the finite-module comparison in Mazur–Rubin, *Kolyvagin Systems*, Thm. 2.3.4 and the local Weil–Tate pairing.

**The full Kummer map.** Restriction to $F$ and Weil pairing identify
$$
 H^1(\mathbf Q,V)\ \simeq\
  \operatorname{Hom}_{\mathbf F_p,G}\left(V,F^\times/F^{\times p}\right).
                                                                            \tag{2}
$$
Indeed restriction identifies the left side with invariant homomorphisms from $G_F$ into the trivial $G_F$-module $V$ since $|G|$ is prime to $p$. For each $T\in V$ take the Kummer class of the character $g\longmapsto e_p(\kappa_\ell(g),T)$, $g\in G_F$. Perfectness and the fact that $F$ contains *all* $p$th roots of unity give the inverse to this construction on homomorphisms. Equivariance is precisely $\sigma\beta_{\ell,T}=\beta_{\ell,\sigma T}$; the action of $\sigma$ on $\mu_p$ is present in the Weil pairing. Define $\beta_\ell=\beta_{\ell,T_-}$. Thus $c\beta_\ell=\beta_\ell^{-1}$ as classes. If $b$ is any representative put $\gamma=b^{(p+1)/2}$. Then $\gamma/(c\gamma)$ represents that very class and has exact norm one for $F/F^{\langle c\rangle}$. At every chosen $\mathfrak S$, since $c$ fixes the place, its valuation is exactly zero. Its reduction has norm one to $\mathbf F_s$.

For $s\ne\ell$, $\kappa_\ell$ is unramified at $s$. On $G_{F_\mathfrak S}$ its unramified value is $\kappa_\ell(\mathrm{Fr}_s^2)=2P_s(\kappa_\ell)$. For an element of $F_\mathfrak S^\times$ represented by a unit $b$, the Kummer cocycle on arithmetic residue Frobenius reduces to $\bar b^{(s^2-1)/p}$. Applying this fact and (2) gives
$$
  \overline{e_p(2P_s(\kappa_\ell),T_-)}
      =(\bar\beta_\ell^{h_s})^{s-1}
      =(\bar\beta_\ell^{h_s})^{-2}.
$$
The last equality holds in $\mu_p$, since $s\equiv-1\pmod p$. Squaring is an automorphism there, proving (1) with its displayed inverse. The two Frobenius lines pair perfectly. If two norm-one representatives differ by $b^p$, then $b\cdot cb\in\mu_p$ is $c$-fixed and so equals one. Its reduction at $\mathfrak S$ has $(s+1)$st power one; the change in (1) is trivial.

**Arithmetic construction without evaluating a Heegner point.** In $F$ form the finite $\mathbf F_p$-space
$$
 U_{2p\ell}=\{b\in F^\times/F^{\times p}:
             v_w(b)=0\bmod p\text{ for }w\nmid2p\ell\}.
$$
It is computed from the units of the ring of $2p\ell$-integers and the $p$-torsion in its ideal class group, by sending a virtual unit to the class of the ideal with its prime-to-$2p\ell$ valuations divided by $p$. Work in $\operatorname{Hom}_{\mathbf F_p,G}(V,U_{2p\ell})$. At $2,p$ impose the actual usual local subspace: restrict $E(\mathbf Q_v)/p$ by local Kummer to $F_w$ and pair with each $T$ as in (2). These conditions can be imposed on local field classes, with a local point basis and division functions; local restriction is injective because the local extension degree is prime to $p$. At $\mathfrak L\mid\ell$ the transverse condition and normalization impose the classes $\ell^{a(T)}$ in $F_\mathfrak L^\times/F_\mathfrak L^{\times p}$, where $a(T)$ is defined by $e_p(T_-,T)=\zeta^{a(T)}$. Equivariance imposes all conjugate conditions. Elsewhere good reduction, and the absence of ramification of the division field, identify the usual local condition with the unramified one, exactly the displayed valuation condition. By (2) and the preceding global-duality argument this finite system has exactly one solution. Thus (1) also gives a rule specified by the fixed curve, its division field, the supporting prime and the normalization, without any choice of a Cassels pairing lift or an unspecified ordinary unit. For the original application an independently obtained nonzero generator of the same transverse line gives the same zero test.

**Valuations at the supporting primes.** For each $\delta\in\Delta$,
$$
       v_{\delta\mathfrak L}(\beta_\ell)
             \equiv a(\delta^{-1}T_-)\pmod p.                              \tag{3}
$$
Indeed at the base prime this is the tame Kummer valuation on the chosen generator, and the others follow by (2). At a different auxiliary prime every valuation is $0\bmod p$. In the nonsplit Cartan $\delta^{-1}T_-$ runs over the entire set of nonzero vectors of $V$. Consequently zero occurs $p-1$ times in (3) and each nonzero residue occurs $p$ times. In the split Cartan write $T_-=t(e-ce)$ in a basis of the two CM lines. The right side of (3) is a fixed nonzero scalar times $x^{-1}-y^{-1}$ as $(x,y)$ runs over $(\mathbf F_p^\times)^2$. Zero occurs $p-1$ times and each nonzero residue $p-2$ times. In particular these are nontrivial and independent supporting divisors as $\ell$ varies.

For a finite list of distinct supporting primes and nonzero exponents $b_\ell\in\mathbf F_p$, let $B$ be any representative in $F^\times$ of $\prod_\ell\beta_\ell^{b_\ell}$. Its absolute logarithmic Weil height satisfies
$$
 h(B)\ \ge\
 \begin{cases}
   \dfrac p8\displaystyle\sum_\ell\log\ell,&p\text{ inert in }K,\\[4pt]
   \dfrac{(p-2)(p+1)}{8(p-1)}
                 \displaystyle\sum_\ell\log\ell,&p\text{ split in }K .
 \end{cases}                                                              \tag{4}
$$
For each supporting prime the nonzero scaling $b_\ell$ permutes the nonzero residues in (3). The sum of the least absolute values of their representatives, once each, is $(p^2-1)/4$. Every prime of $F$ above $\ell$ has norm $\ell^2$, and $[F:\mathbf Q]=2|\Delta|$. Use $2h(B)\ge [F:\mathbf Q]^{-1}\sum_w |v_w(B)|\log Nw$ over these finite places. The multiplicities just computed give (4), independently of any $p$th-power adjustments.

For the dense R57 bins the exponents in the finite circle test are the actual small integers $h_s\le(X+1)/p$. The height in (4) is a lower bound on every representative of the corresponding global multiplicative class. These statements do not bound the proportion of pairs with nontrivial residue in (1), nor do they determine either original compatible $p$-adic scalar.

## Registered inputs and independent review

The intrinsic transverse classes and their actual usual conditions are those of the [third R57 supplement](R57-third-supplement-arbitrarily-large-zero-cross-localization-packets.md), published in commit `2198ac8761cc8784de6660a20091a496806652d7`. The rank-zero/whole-Sha input for the fixed curve $E_1$ is already explicitly registered in [R121](R121-vanishing-of-the-conductor-one-class-in-the-original-residual-quotients.md), blob `ccad1b7b85c2677c4cbce0d7fe5da7cfc362b492`. The actual marked small-prime groups are those of the [first R57 small-prime supplement](R57-supplement-two-small-auxiliary-primes-and-four-separate-mixed-moments.md). Root and global review independently read all of author blob `6dbe29e8e7721338b1162ec614d0747dd0f56bdf`, including the local transverse splitting field, the two Weil dualities, the arithmetic-Frobenius inverse in (1), both Cartan multiplicities and the exact constants in (4). This is a finite algebraic reading of the rank-zero companion's local coordinate; it does not prove that a nonzero pair occurs in the small packet, or identify that coordinate with either original compatible scalar.
