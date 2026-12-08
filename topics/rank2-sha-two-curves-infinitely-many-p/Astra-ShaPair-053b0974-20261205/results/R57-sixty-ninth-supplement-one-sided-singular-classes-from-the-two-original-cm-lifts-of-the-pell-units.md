# One-sided singular classes from the actual two CM lifts of each Pell unit

Let $K=\mathbf Q(i)$, $k_0=\mathbf Q(\sqrt{-3})$, $F_3=\mathbf Q(\sqrt3)$ and $d=137,219$. Set $\lambda_{137}=\chi_{137},\lambda_{219}=\chi_{876}$, the two real characters. Use the short auxiliary progression of the 3312-point calculation: $q\equiv11\bmod12$, $\chi_{73}(q)=\chi_{137}(q)=-1$. Each such $q$ is inert in both CM fields and in both real Pell fields, and splits in $F_3$. In the short common groups $p\parallel q+1$, $p$ tends to infinity, and $J_q(\varepsilon_d)$ is a unit for each $d$. All old levels and excluded primes below are fixed.

First realize the two original Pell values on the Gaussian side using a modular unit with a complete degree-$q$ norm relation. For $T=K$ use the proper order of conductor $b=d$ and the primitive character $\gamma=\lambda_d|_{G_K}$. For $d=219$ its other expression is $\chi_{-219}|_{G_K}$, so the native conductor is odd. At each split prime of $b$ the two local ramified quadratic characters are nontrivial, at the inert prime $3$ for $b=219$ the quadratic residue norm character is nontrivial, and there is no conductor at $2$. Put $\varpi=3+2i$. For a marked class $C$ take the product $u_C$ of the values of $13^6\Delta(13z)/\Delta(z)$ on the two horizontal cyclic $13$-isogenies at $\varpi,\bar\varpi$. The real embeddings are as in R57.38. Then
$$
 \prod_C u_C^{\gamma(C)}=
 \begin{cases}
 \varepsilon_{137}^{384}=F_{137}(O)^{12},\\
 \varepsilon_{219}^{768}=F_{219}(O)^4 .
 \end{cases}                                                        \tag{1}
$$
Indeed $\gamma(\varpi)=\lambda_d(13)=-1$. The logarithm of the absolute value at each isogeny is the difference of $\log((\operatorname{Im}z)^6|\Delta(z)|)$ at its two endpoints. Each orientation contributes $24L'_{K}(0,\gamma)$ by the Epstein calculation on the primitive order in the 3312-point proof. At the conductor primes all nonunit terms vanish by the same nontrivial unit average, with only first conductor powers. The two orientations are exchanged by conjugation $C\mapsto C^{-1}$, so their complete signed product is positive. In the two cases the Hecke series is the product of the Dirichlet series for discriminants $(137,-548)$ or $(876,-219)$ respectively. The real class numbers $1,4$, the imaginary class numbers $8,4$ and the fundamental units of R57.38 give (1).

For $T=k_0$ instead use $b=137$ or $292$ and $u_C=3^6\Delta(3z)/\Delta(z)$ on the marked horizontal $3$-isogeny, with the two characters $\gamma=\lambda_d|_{G_{k_0}}$. The preceding 3312-point calculation gives the exponents $144$ and $384$, respectively. All four products are thus nonzero fixed positive powers of their respective Pell unit. In both fields the $u_C$ are integral units away from the fixed rational prime of the modular unit. Complex conjugation carries the data at $C$ to the data at $C^{-1}$.

Write $H=H_b(T)$ for the ring class field. The kernel for $H_{bq}/H$ is the projective residue unit group of order $q+1$: the old order has units $\{\pm1\}$ and $q$ is inert. It is totally ramified at all primes over $q$; its $p$-part introduces no ramification at any other finite place, by the local unit description of the two ray subgroups (at primes dividing $b$ their relative inertia has fixed prime-to-$p$ order). The prime $(q)$ splits in $H/T$, so $H_w=\mathbf Q_{q^2}$ at $q$. Put $e=(q+1)/p$ and let $L/H$ be the unique degree-$p$ subextension. Fix a generator $\sigma$ of $\operatorname{Gal}(L/H)$. For each $C$ take any child $C'$ of conductor $bq$ and set
$$
 y_C=N_{H_{bq}/L}(u_{C'}),\qquad v_C=y_C/u_C^e .
$$
All $q+1$ cyclic children are downward and the product of their modular units equals $u_C^{q+1}$. For each element of the product in the Gaussian case this is the same weight-zero multiplicative Hecke norm as in the 3312-point computation, now at level $13$, which again has just two cusps and the same leading-factor calculation. Thus $N_{L/H}v_C=1$. Choose $z_C\in L^\times$ with $\sigma z_C/z_C=v_C$. Define $b_C=N_{L/H}z_C$ in $H^\times/H^{\times p}$. This is independent of the Hilbert 90 solution and of the child since changing it replaces $v_C$ by a $\sigma$-translate. All choices here precede the singular valuation.

At a place $w$ above $q$, every one of the children reduces to the relative Frobenius quotient of the supersingular elliptic parent. Indeed the special fiber has only one subgroup scheme of rank $q$, namely the kernel of relative Frobenius. All old cyclic labels are prime to $q$, so pass by the same Frobenius; using both $13$-directions removes any ordering issue in the Gaussian product. The modular units have weight zero. Consequently
$$
 \overline v_C=\overline u_C^{e(q-1)}
                =\overline u_C^{(q^2-1)/p}\in\mu_p .
$$
Choose any uniformizer $\Pi$ of $L_w$ and use the primitive tame root $\overline{\sigma\Pi/\Pi}$. Reduction of the Hilbert 90 equation at this totally ramified place gives $\overline v_C=(\overline{\sigma\Pi/\Pi})^{\operatorname{ord}_{L_w}z_C}$. The residue degree in $L_w/H_w$ is one, so the exponent is precisely $\operatorname{ord}_w b_C\bmod p$. This gives the actual angular coefficient $J_q(u_C)$ with one generator unit independent of $C$. At places not above $q$ or the fixed bad prime of the modular unit all $v_C$ are units. The valuations of $z_C$ at conjugate primes then agree. In the unramified $p$-extension their norm valuations are multiples of $p$.

Take the complete signed sum of $\kappa_p(b_C)$ with weights $\gamma(C)$. The old group has order prime to $p$, so descent through $H/T$ gives a genuine class in $H^1(T,\mu_p\gamma)$, up to a fixed degree unit. Its singular valuation at $q$ is a unit by (1) or by its $k_0$ counterpart. Under complex conjugation $c\sigma c^{-1}=\sigma^{-1}$; a solution for $\sigma^{-1}(cz_C)/(cz_C)$ gives the solution $(\sigma^{-1}cz_C)^{-1}$ when the generator is put back to $\sigma$. The norm therefore inverts on conjugation and $c$ permutes the labels $C,C^{-1}$. Since $\lambda_d$ is even, the resulting rational class has coefficients
$$
       \mu_p\lambda_d\epsilon_T,\qquad
       \epsilon_T=\chi_{-4}\ (T=K),\quad\epsilon_T=\chi_{-3}\ (T=k_0).
                                                                    \tag{2}
$$
At the fixed prime $13$ in the Gaussian construction the character in (2) is unramified with value $-1$, so its rational singular quotient is zero. For $k_0$ at $3$ the character is ramified for $137$ and unramified with value $-1$ for $219$, giving the same conclusion. At the other old places, being unramified after the extension of fixed prime-to-$p$ degree implies the descended class is unramified. At $p$ the class comes from local units after that fixed prime-to-$p$ extension, so it satisfies the finite-flat Kummer condition. Thus $q$ is the only possible finite singular place away from $p$.

The characters in (2) agree on $G_{F_3}$ because their ratio is $\chi_{12}$. After restriction one obtains two global Kummer classes with the same coefficient module. Write $q\mathcal O_{F_3}=\mathfrak q_1\mathfrak q_2$. The singular local lines at each place have dimension one. Choose compatible frames at the two places using a lift of the nontrivial element of $\operatorname{Gal}(F_3/\mathbf Q)$. Up to the common choice of the second frame the two localization columns are $(a,a)$ and $(b,-b)$ with $a,b\in\mathbf F_p^\times$. Indeed each is descended from its rational character and those two extensions differ by the nontrivial character of this quadratic extension. Their determinant is a unit. Linear combinations of these actual two CM constructions give a global class singular at either prescribed one of $\mathfrak q_1,\mathfrak q_2$ and unramified at the other, with no other finite singular place away from $p$.

There is a strict obstruction to replacing this last class by an ordinary elliptic dual. For each of the two $E_d$ fix two independent rational nontorsion points $P_d,Q_d$. On all but $o(X/\log X)$ of the same short auxiliary primes at least one has nonzero image in $E_d(\mathbf F_q)/p$. Indeed $\#E_d(\mathbf F_q)=q+1$ at these inert Gaussian primes. If both have trivial $p$-part, they belong to a subgroup of size at most $h=(q+1)/p\le 2X^{1-\theta}$. The pigeonhole principle gives $aP_d+bQ_d=O$ in the residue group for some nonzero integer pair of sup norm at most $\lceil\sqrt h\rceil+1$. No such combination is zero in characteristic zero. Its $x$-coordinate denominator has logarithm $O_d(a^2+b^2+1)$ by the height pairing. Summing over the whole square of pairs gives $O_d(X^{2-2\theta})$, hence the asserted bound on exceptional primes in $[cX,X]$. Apply this to both curves before the common-$p$ grouping. At either split place of $F_3$ the chosen rational point has a nonzero finite local Kummer class on the original elliptic curve. It pairs perfectly with the singular line. A global $E_d[p]$ class having a primitive singular value at just that place and satisfying all other usual local conditions would contradict global Tate reciprocity paired with this rational point. The one-sided classes above belong to the multiplicative coefficient module (2); a proposed passage to $E_d[p]$ must account for a second local contribution or genuinely changed local conditions.

## The imaginary class numbers used above

For completeness the primitive positive reduced forms of discriminant $-548$ are
$$
 (1,0,137),\ (2,2,69),\ (3,-2,46),\ (3,2,46),\
 (6,-2,23),\ (6,2,23),\ (9,-8,17),\ (9,8,17).
$$
For discriminant $-219$ they are
$$
 (1,1,55),\ (3,3,19),\ (5,-1,11),\ (5,1,11).
$$
These lists are exhaustive by $0<a\le\sqrt{|D|/3}$, $-a\le b\le a\le c$, $b^2-4ac=D$, and $\gcd(a,b,c)=1$, taking $b\ge0$ on the boundary $|b|=a$ or $a=c$. They give the class numbers $8,4$ used in (1), independently of a table.

## The exact ordinary elliptic singular image over $F_3$

For these same primes, outside a fixed finite set and the exceptional auxiliary primes just counted, the obstruction has an exact form. Fix either original $d$ and let $\mathcal S=\{\mathfrak q_1,\mathfrak q_2\}$. Write $\operatorname{Sel}^{\mathcal S}_p(E_d/F_3)$ for classes with the usual Kummer condition at every place outside $\mathcal S$, and no local restriction at the two places in $\mathcal S$. Use compatible singular coordinates whose local Tate pairings with the two restrictions of the same rational point are identical. Then
$$
 \operatorname{im}\left(
 \operatorname{Sel}^{\mathcal S}_p(E_d/F_3)
 \longrightarrow
 H^1_{\mathrm{sing}}(F_{3,\mathfrak q_1},E_d[p])
 \oplus
 H^1_{\mathrm{sing}}(F_{3,\mathfrak q_2},E_d[p])
 \right)
       =\{(t,-t):t\in\mathbf F_p\}.                              \tag{3}
$$
In particular this image has dimension exactly one, not two.

Here is a proof retaining all local conditions. Restriction and the two quadratic idempotents, whose denominator is the unit $2$, identify the plus and minus parts of the usual Selmer group over $F_3$ with the usual Selmer groups of $E_d$ and its $\chi_{12}$-twist over $\mathbf Q$. The latter twist is $E_{411}$ for $d=137$ and is isomorphic to $E_{73}$ for $d=219$. R57.64 proves analytic rank zero for both companions and uses their resulting finite usual Tate--Shafarevich groups. Thus their $p$-Selmer groups vanish outside a fixed finite set of $p$. It follows that every usual Selmer class over $F_3$ is invariant under the quadratic automorphism. Its two finite local coordinates at the split prime $q$ are therefore equal.

Each of the finite and singular local spaces has dimension one: at $q$ the trace is zero and $q\equiv-1\bmod p$, so Frobenius on $E_d[p]$ has distinct eigenvalues $1,-1$. The rational point selected in the preceding height argument has a nonzero finite local coordinate. Consequently the localization of the entire usual Selmer group at the two places is exactly the diagonal finite line.

The finite Poitou--Tate sequence for the usual condition and the condition relaxed only at $\mathcal S$ is exact at the direct sum of singular quotients. The Weil pairing makes the original usual Selmer structure self-dual, since at every place its Kummer image is its exact local annihilator. Thus the image in (3) is the annihilator, under the sum of the two local Tate pairings, of that diagonal finite line. With the coherent coordinates just specified this annihilator is precisely the antidiagonal line, proving both containment and surjectivity in (3). Equivalently the rank-zero companion has zero usual dual Selmer group, so its one-prime relaxed singular map over $\mathbf Q$ is onto; restriction of such a companion class gives the same nonzero antidiagonal direction over $F_3$.

This calculation concerns first precision $p$, as appropriate to $p\parallel q+1$. It neither identifies the multiplicative coefficient module (2) with $E_d[p]$ nor turns its two independent singular columns into two ordinary elliptic columns. Any proposed actual elliptic construction must satisfy (3) or explicitly supply an additional contribution at a place where it changes the usual condition.
