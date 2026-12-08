# The two Frobenius graphs of the moving theta divisor and its exceptional coefficient

Fix the R57.106 ray for the original product on $E=E_{219}$. Thus $q=13\bmod24$, $(73/q)=-1$, the Gaussian Frobenius on $E$ is $-\pi$, and the old quadratic signs of R57.106 hold. Write $\Phi$ for the $q$-power Frobenius. Put $d=219,\ J=\mathrm{Jac}(C),\ j(S)=[S-W],\ \Theta=j(C)$, with the curve, actual old points $R$, and graph isogeny $\psi:E^2\to J$ of R57.91–99. Write $F$ for the graph permutation $T_0\mapsto T_+\mapsto T_-\mapsto T_0$; its graph is $G=\ker\psi$. Use $L=\psi(E^2[2])$, $l_0,l_i,l_j,l_k=0,T_+,T_0,T_-$ in the coordinate $y-Fx$ on $L$. For each old point $R$ let $c(R)$ denote its original colour. The divisor of its factor in $H$ has coefficients $4\,1_{c(R)=s}-1$ on $\Theta+jR+l_s$. All the results below concern these complete divisors.

Set $\gamma=(1+\pi)/2,\ \zeta=-i\gamma,\ K_0=\ker[2i]$ on $J$. Here $[2i]$ descends to $J$; $\zeta$ is an integral endomorphism on $J$ and $[2i]\zeta=1-\Phi$. It is separable, $\ker\zeta$ is the odd part of $J(\mathbf F_q)$, and $K_0\simeq(\mathbf Z/4)^2$ is its rational dyadic part, with $2K_0=L$. On $K_0$ the endomorphism $\zeta$ is the odd scalar $b/2$, where $\pi=a+bi$. Fix $\lambda:L\to\{1,-1\}$ with kernel $\{0,T_-\}$. The four extensions $\theta$ of $\lambda$ to $K_0$ have order four. Write $\delta_\theta:J\to B_\theta=J/\ker\theta|_{K_0}$. In this notation the actual isogeny in R57.106 is $b_\theta=\delta_\theta\zeta$.

## The complete pullback of $\zeta_*\Theta$

Let $\widetilde C=[2i]^{-1}\Theta$ and $A:\widetilde C^2\to J$ be addition. This is a connected étale cover of $C$ of degree 16. Indeed the Abel map induces an isomorphism on geometric abelian fundamental groups away from the residue characteristic, in particular on the finite dyadic quotient defining the pullback. The same reasoning applies to the degree-64 cover by $2i\psi$ below. Put $D_q=\zeta_*\Theta$. This is a reduced irreducible curve with normalization $C$. Away from finitely many intersections of the distinct translates $\Theta+t,\ t\in\ker\zeta$, the restriction of $\zeta$ to $\Theta$ is one-to-one and unramified. These translates are distinct because the theta polarization is principal and its translation stabilizer is trivial. The same argument with the entire inverse image shows that the translation stabilizer of $D_q$ is also trivial.

For $u\in K_0$ put $m_u=\#\{S\in C(\mathbf F_q):\zeta jS=u\}$, and denote by $\Delta_u$ the graph $Y=u-X$. One has the following equality of effective Cartier divisors on the fixed surface:
$$
 A^*D_q=\Gamma_{-\Phi}+\Gamma_{-\Phi}^{\,t}
                  +\sum_{u\in K_0}m_u\Delta_u .                         \tag{1}
$$
To see the first two terms, apply $2i$ to $X+Y=\zeta jS$. On $C^{(2)}$ the resulting degree-two divisor represents $jS-\Phi jS$, hence the unordered pair is $\{S,\iota\Phi S\}$ off the canonical fibre. Its ordered pullback has the two indicated supports. Indeed for the first ordering $2iX=jS$ and therefore $\zeta jS=X-\Phi X$, which forces $Y=-\Phi X$ with the precise deck label. The other ordering gives the transpose. At a generic point of either support the ordered Abel map is étale: the two entries are distinct and noncanonical there. Since $D_q$ is reduced, both graph multiplicities are one. The only remaining curves in fibres of addition are the $\Delta_u$, lying over the canonical pair. The Abel map $C^{(2)}\to J$ is the blowup of zero for a genus-two curve. Equivalently the pullback of the maximal ideal at zero vanishes simply on its exceptional curve, as follows in the two distinct-point chart by the rank-one differential on the hyperelliptic antidiagonal. After the étale base change and ordering this holds at the generic point of every $\Delta_u$. Each branch of $D_q$ at $u$ is smooth of multiplicity one, since $\zeta$ is étale, and its branches come from precisely the $S$ counted by $m_u$: the condition $[2i]\zeta jS=0$ is $jS=\Phi jS$. This proves (1). In particular $\sum m_u=\#C(\mathbf F_q)=q+1+4a$, using the two elliptic isogeny factors of $J$.

For every old $R$ choose a point $Z_R$ in a fixed number field with $2iZ_R=jR$. Then $\zeta jR=Z_R-\Phi Z_R$, so the centre is fixed after prescribing the Frobenius in this one finite field. On $(\widetilde C+Z_R)\times(\widetilde C-\Phi Z_R)$, formula (1) for $D_q+\zeta jR$ has graphs $Y=-\Phi X$ and $X=-\Phi Y+Z_R-\Phi^2Z_R$, and exceptional sums $X+Y=u+Z_R-\Phi Z_R$. A further shift by an element of $K_0$ can be placed in the second coordinate in this formula. It is important to retain all $m_u$ before the old-colour projection.

## The exceptional part after applying the true colour

In the group algebra over $\mathbf Z[1/2]$ set $e_\lambda=\tfrac14\sum_{s\in L}\lambda(s)[s]$. Then
$$
 e_\lambda\sum_{u\in K_0}m_u[u]
              =a_q(E_*)\,e_\lambda,\qquad
                  E_*:y^2=x(x-1)(x+2).                                \tag{2}
$$
Here the coefficient is the actual trace of this fixed rational elliptic curve, with the displayed positive sign. The argument also gives the four genus-one quotients through which the old projected graphs themselves factor.

Use $\widehat C=(2i\psi)^{-1}j(C)\subset E^2$ and let $K_{64}=\ker(2i\psi)$. The fixed theta equation of R57.96 and R57.99 gives on this smooth complete curve
$$
             z=t_+([2i]U)=-t_-([2i]V),\qquad
                t_\pm=y/(x\mp d).
$$
Each leg is a degree-eight Galois cover of the $z$-line, with elementary abelian group generated by $E[2]$ acting by translations and the reflection $U\mapsto c_A-U$ or $V\mapsto c_B-V$, where $[2i]c_A=T_+$, $[2i]c_B=T_-$. The reflections commute with translations by two-torsion. Their four respective branch points are
$$
 \{\sqrt d(\pm\sqrt2\pm1)\},\qquad
 \{i\sqrt d(\pm\sqrt2\pm1)\}.
$$
For instance the ramification of $t_+$ is given by $t_+^4-6dt_+^2+d^2=0$, and the analogous quartic for $t_-$ has $+6d$. The sets are disjoint at these good primes. Consequently the two function fields are disjoint over the projective line, because a common subcover would be everywhere unramified geometrically. Their fibre product has group $V_z=(\mathbf Z/2)^6$ and is the given $\widehat C$. The point $(O,O)$ lies above infinity, unramified in both factors.

On the translation subgroup $K_2=E^2[2]$ put $\chi(x,y)=\lambda(y-Fx)$. On the first leg its kernel is generated by $T_+$, on the second by $T_-$. There are four extensions $\xi$ of $\chi$ to $V_z$. Each of their double quotients picks two branch points from each leg. Indeed above the four points of one leg the inertia generators are the four reflections labelled by the four translations. Changing the reflection sign complements the selected pair. The two selected points on the first leg are exchanged by the translation of the preimage of a ramification point by $T_+$ in the *label of the reflection*. More explicitly the reflection label of a ramification point $U$ is determined by $2U-c_A\in E[2]$. Adding $T_+$ to this label changes $[2i]U$ by $iT_+=T_-$; on $t_+$ this sends $z$ to $d/z$. Likewise on the second leg adding $T_-$ to the label sends $z$ to $-d/z$. These transformations establish the selected branch pairs without a labelling choice.

The actual four double covers, with signs independently chosen, therefore have equations
$$
 {\cal E}_{e,f}:\quad w^2=(z^2-2e\sqrt{2d}\,z+d)
                         (z^2-2fi\sqrt{2d}\,z-d),\qquad e,f\in\{1,-1\}.
                                                                        \tag{3}
$$
They are individually defined over $\mathbf F_q$. Indeed $i,\sqrt{2d}\in\mathbf F_q$, and Frobenius preserves each character: $\Phi c_A-c_A=-T_+$ and $\Phi c_B-c_B=-T_-$, using $1-\Phi=2\gamma$ and $\gamma=i\bmod2$. Both translations have character one. In particular the unramified rational point $(O,O)$ over infinity fixes the constant square class of the four covers, and we normalize $w/z^2\to+1$ at its image. This gives precisely the monic, untwisted equations (3).

Translations in $K_{64}/K_2$ are labelled by $(e_0,Fe_0)=(2iU,2iV)\in G$ and act simultaneously on $z$ in the two legs. They normalize $V_z$, and permute the four characters above $\chi$ simply transitively. For $e_0=T_+$ the map $z\mapsto-z$ swaps both signs; for $e_0=T_-$ it is $z\mapsto d/z$, fixing the first sign and swapping the second. This proves the transitivity assertion with the genuine graph gluing.

Take an auxiliary characteristic-zero étale coefficient field containing $i$, of residual characteristic different from $2,q$. The $\chi$-part of $H^1(\widehat C)$ is the sum of these four two-dimensional pieces, each the pullback of $H^1({\cal E}_{e,f})$; the invariant $H^1$ of the projective line is zero. The $\theta\psi$-part for any of the four $\theta$'s projects isomorphically to each individual piece. Explicitly extend a vector in one piece by its four translates, weighted with the inverse $\theta\psi$ multipliers. The stabilizer is precisely $K_2$, acting there by $\chi$, so this gives the inverse up to a factor four. This projection commutes with Frobenius: each individual piece is stable as just verified and $\Phi$ is the identity on $K_{64}/G=K_0$. Taking $G$-invariants identifies that same $\theta$-part with $H^1(\widetilde C)_\theta$. No uncomputed twist remains in these identifications.

Every $S$ counted by $m_u$ has 16 preimages fixed by $t_u\Phi$ on $\widetilde C$; conversely every such fixed point lies over one such $S$. Apply the fixed-point formula to this graph (its differential is zero) and take the $\theta$-weighted sum over $u$. The constant and top cohomologies contribute zero, and the sign in degree one gives
$$
          \sum_u\theta(u)m_u=-a_q({\cal E}_{+,+}).
$$
Using the inverse character convention gives the same value, since all four traces have just been identified. To compute the sign over $\mathbf Q$, put $z=\sqrt{2d}\,x,\ w=2d y$. The quartic becomes $x^4-2(1+i)x^3+4ix^2+(1-i)x-1/4$. Its binary quartic invariants are $I=-7,J=20i$. The Jacobian $Y^2=X^3-27IX-27J$ is $Y^2=X^3+189X-540i$; see [Fisher, §2](https://doi.org/10.1007/s40993-022-00376-z). Translating the abscissa and scaling by $3$ put $E_*$ into $Y^2=X^3-189X+540$, so the former equation is the quadratic twist by $i$. On the ray $q=5\bmod8$ this is the nontrivial twist. Thus the Fourier coefficient is $+a_q(E_*)$. The four characters are all the factors of $e_\lambda\mathbf Q(i)[K_0]$, which proves (2) over $\mathbf Z[1/2]$.

## Projecting the graphs and testing the original lines

For a geometric self-map $T$ on $\widehat C$ which carries deck transformations of $V_z$ to deck transformations by the automorphism $\alpha_T$, let $p_\xi:\widehat C\to{\cal E}_\xi$ be the actual quotient map. Suppose that $\chi$ is stable under $\alpha_T$ on $K_2$. The induced map $T_\xi:{\cal E}_{\xi\circ\alpha_T}\to{\cal E}_\xi$ is determined by $p_\xi T=T_\xi p_{\xi\circ\alpha_T}$. One has the following identity of correspondences, including for Frobenius:
$$
 \sum_{t\in K_2}\chi(t)\Gamma_{tT}
  =\tfrac14\sum_{\xi|_{K_2}=\chi}
 (p_{\xi\circ\alpha_T},p_\xi)^*
       \left(\Gamma_{T_\xi}-\Gamma_{\jmath_\xi T_\xi}\right),           \tag{4}
$$
where $\jmath_\xi$ is the nonidentity involution of the double cover. Indeed over the free locus the two pulled-back graphs on the right give $\sum_{v\in V_z}\xi(v)\Gamma_{vT}$. Both quotient maps are generically étale, so the generic multiplicities are one even for an inseparable $T_\xi$. The quotient maps are finite and no other divisorial components can occur. Summing over the four extensions gives (4). Taking transposes gives the corresponding identity on the second moving graph. The maps in this formula are quotient maps on marked curves, including their actions on the chosen points above infinity.

For application to (1), write $\ker(\delta_\theta)=\{0,T_-,\eta,\eta+T_-\}\subset K_0$. The part of $\delta_\theta^*\operatorname{div}(\mathrm{Nm}_{b_\theta}H)$ due to one original point $R$ is
$$
 2\lambda(c(R))\sum_{h=0,\eta}\sum_{s\in L}\lambda(s)\,
      t_{\zeta jR+h+s} D_q.                                            \tag{5}
$$
Indeed summing the coefficients $4\,1_{c(R)=s}-1$ at $s,s+T_-$ gives $2\lambda(c(R))\lambda(s)$, and $\zeta$ fixes $L$. On the addition surface $\widetilde C^2$, shifted by $\zeta jR$ on the target, the summand indexed by $h,s$ is obtained by translating the second coordinate of (1) by $h+s$. This is an automorphism of that same surface. Its exceptional part is thus $m_u\Delta_{u+h+s}$.

For the nonexceptional parts, pull back once further by $(\psi,\psi):\widehat C^2\to\widetilde C^2$. Lift $h$ to $\hat h\in K_{64}$. The four $s$'s together with the four lifts in $G$ are exactly the 16 translations $t\in K_2$ with weights $\chi(t)$. The first graphs are therefore (4) for $T=t_{\hat h}[-1]\Phi$. For the transpose graphs one may first transpose and move $t$ past $-\Phi$; $-\Phi$ acts identically on $K_2$. Every shift by $\hat h$, or by a lift of $u$, acts on $z$ by one of $z,-z,d/z,-d/z$, as verified above. These maps normalize the product deck group (they translate the independent elliptic legs) and preserve $\chi$ on $K_2$. Accordingly (4) also applies individually to the exceptional graphs with $T=t_{\hat h+\hat u}[-1]$. The identity (2) gives a simpler exact expression for their complete sum already on $\widetilde C^2$:
$$
 2\lambda(c(R))\,a_q(E_*)\sum_{h=0,\eta}\sum_{s\in L}\lambda(s)\Delta_{h+s}.
                                                                        \tag{6}
$$
In particular the dependence on $u$ has been evaluated before taking any intersection with a quaternionic row.

Here is the relation of the graph computation to the genuine moving row, including exceptional intersections. For $v=(1,1+i)^t$, let $A_\beta(T)=\psi(-i\beta vT)$ on $E$; also take the identity matrix in the denominator row of R57.106. For $\epsilon_+:E\to E^+=E/\langle T_+\rangle$ these are actual lifts of the row maps $E^+\to B_\theta$ by $\delta_\theta$. This follows from $\iota_\theta\epsilon_+(T)=\delta_\theta\psi(-ivT)$ for the marked embedding of R57.106 and the commutation of $\beta$ with the scalar $-i$ over $E^2$. The elliptic images are never contained in the translated $D_q$, whose normalization is $C$.

For each $\beta,R$ take the fibre product of $A_\beta:E\to J$ with $\widetilde C^2\to J,\ (X,Y)\mapsto X+Y+\zeta jR$. Use the normalized components dominating $E$, with their finite maps to $E$. The sum of their degrees over $E$ is 32: downstairs the ordered Abel map has degree two, while the two source dyadic covers and one target dyadic cover have degrees $16^2,16$. The elliptic image avoids the generic branch components, which, apart from finitely many contracted values, are étale inverse images of the diagonal Abel image $[2]\Theta$. Each irreducible component of such an inverse image maps finitely onto a curve of geometric genus two, so cannot contain the elliptic image. This also proves separability of this degree-32 base change at the generic point for inseparable parametrizations of the image. Properness of the addition surface extends the maps from the normalized dominant components above the contracted values, using the actual lifted tangents there.

Pull (5) to these curves and push their divisors to $E$. By the projection formula the resulting sum is **32 times the full pullback by $A_\beta$**, with its original local orders. The further finite pullback by $\epsilon_+$ has degree two. Thus the decomposition, tested by the same function $f_{4,\kappa}$ as in R57.106 and pulled back by $\epsilon_+$, gives the 64th power of its reported elliptic reading. The factors in (6) may be tested separately after a common generic translation of the test function. Over the formal neighbourhood of zero this avoids any intersection at the two marked test poles. In the product over all old $R$'s take the leading coefficient in that same parameter. Every weighted contribution before dividing by $a_q(E_*)$ is Frobenius-stable after summing the complete marked orbit. This applies also to nonlinear branches and to rows tangent at a marked point. Consequently, for any odd $m\mid q-1$ with $a_q(E_*)=0\bmod m$, the entire exceptional contribution is an $m$-th power in $\mathbf F_q^\times$. The remaining calculation of the angular reading uses the two nonexceptional graphs in (1), with (4) available after the separable fixed covers. Neither the degree-32 pullback nor the elliptic degree two costs odd precision.

The trace condition is compatible with the actual CM arithmetic conditions on the auxiliary prime. The curve $E_*$ is non-CM since its $j$-invariant $21952/9$ is not an algebraic integer. By [Serre's open image theorem](https://doi.org/10.1007/BF01405086) ([original text](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf)), for all sufficiently large $p$ its image modulo every $m=p^a$ is $\mathrm{GL}_2(\mathbf Z/m)$. The full torsion and point-division extensions of the Gaussian CM data, with the angular and fixed old ray fields, are solvable: over the Gaussian quadratic field the torsion image is abelian, point division introduces an abelian translation group, and fixed abelian rays have solvable normal closures here. More generally a further fixed finite field may be added after excluding the finitely many $p$ at most its degree: no composition factor from that fixed extension is $\mathrm{PSL}_2(\mathbf F_p)$.

For clarity the simultaneous prescription is on a single Frobenius. For $p>3$ the commutator subgroup of $\mathrm{GL}_2(\mathbf Z/m)$ is $\mathrm{SL}_2(\mathbf Z/m)$ and the latter is perfect, by elementary generators and the diagonal commutator using a unit $u$ with $u^2-1$ invertible. With only solvable auxiliary data this immediately puts the entire special linear group in the relative image. With a further fixed field of bounded degree the same follows: a nontrivial quotient of this perfect group must have $\mathrm{PSL}_2(\mathbf F_p)$ as a composition factor, since its congruence kernel is a $p$-group. Thus the old prescribed Frobenius, including the Gaussian and Kummer translations and the fixed centre orbit where prescribed, can be retained while choosing any matrix of the same determinant on $E_*[m]$. A companion matrix with trace zero and that determinant supplies (6) with zero coefficient modulo $m$; in fact any trace modulo $m$ can be prescribed. Chebotarev then gives a positive-density set for each fixed compatible packet. This removes the actual exceptional term from the original angular test on these packets. The evaluation of the two remaining graphs at the original marked elliptic points, and the proposed comparison with the Miller function of $P,Q$, are still open.

## The Frobenius chord on every original quaternionic row

There is also a direct evaluation of the intersections, which keeps the inseparable row rather than substituting its tangent. It applies before the optional trace-zero prescription. Write $w=\beta v=(k,l)=\delta(k_0,l_0)$ in Gaussian coordinates with primitive $(k_0,l_0)$; the identity row is included. A Gaussian prime dividing both entries divides $q$, by $\beta^\dagger\beta=q$ and primitivity of $v$. Since ${\rm N}k+{\rm N}l=3q$, up to units $\delta=1,\pi$, or $\bar\pi$. There is one exceptional row above each of the two Gaussian primes, by the sphere parametrization and its conjugate. Choose
$$
             f(U,V)=l_0U-k_0V,\qquad g(U,V)=uU+v'V,
                   \qquad uk_0+v'l_0=1 .
$$
These give unimodular coordinates on $E^2$.

Set $\Psi=\delta_\theta\psi$. For each shift $l_s$ choose a lift $\tilde s\in E^2[2]$. For $h\in\ker\Psi$ choose $\tau_{s,h}$ with $(1-\Phi)\tau_{s,h}=\tilde s+h$ in the dyadic torsion. These choices can be taken in $E^2[16]$, since $h\in E^2[4]$ and multiplication by $\gamma$ is a dyadic unit. Any two dyadic lifts differ by a point in $E^2[2]$ which preserves $\widehat C$. Take $\hat Z_R$ with $2i\psi\hat Z_R=jR$. For $W'\in\mathscr X_{R,s,h}=\widehat C+\hat Z_R+\tau_{s,h}$, the actual intersection on the $\beta$-row is the fibre product
$$
        f(W')\in E(\mathbf F_q),\qquad
        [\delta]T=i(1-\Phi)g(W').                                     \tag{7}
$$
Precisely, the incidence of $T$ and $S\in C$ before lifting is
$\Psi(-i\,\beta vT)=b_\theta(jS+jR+l_s)$. Lift $jS$ through $2i\psi$, use $[2i]\zeta=1-\Phi$, and allow the kernel of $\Psi$. This gives $-i\delta(k_0,l_0)T=(1-\Phi)W'$. Applying the two unimodular coordinates gives (7), and their inverse proves the converse. In this description the 64 choices of a lift of $jS$ give exactly 64 copies before pushforward, with their $h$-label changing as required. There is no second quotient by $\#\ker\Psi$. Equivalently this is a Cartesian pullback through the étale kernel of $2i\psi$, followed by the displayed unimodular change of coordinates. Inseparability in $[\delta]T$ is retained scheme-theoretically. None of the intersections is improper since a genus-two theta translate under separable isogeny has nonelliptic image, and $f$ has elliptic kernel. The signed contributions use the old coefficients $4\,1_{c(R)=s}-1$, the row powers $\lambda(l_{h(\beta)})$, and the additional identity row with power $-2a$. Taking $\epsilon_+(T)$ on these schemes thus evaluates the **128th power** of $f_{4,\kappa}(\operatorname{div}\mathcal A)$.

The resulting one-variable evaluation at every $W'$ has an explicit expression. On $E^+:Y^2=X^3-6dX^2+d^2X$ fix either of $\kappa=(-d,\pm2d\sqrt{-2d})$. Use the R57.106 normalization of $f_{4,\kappa}$ with divisor $4[\kappa]-4[O]$ and leading coefficient 1 at zero for parameter $-X/Y$. Moving the test point by $u_0=(1-\Phi)U_0$ with $U_0$ a formal variable near the origin is an invertible parameter change. For each fixed $W'$, (7) gives all $[\delta]$-preimages with their multiplicities. The norm of $f_{4,\kappa}\circ\epsilon_+$ along $[\delta]$ equals a constant times $f_{4,[\delta]\kappa}\circ\epsilon_+$: the odd-degree isogeny preserves the two-primary quotient kernel and its pushforward on the divisor is exactly the indicated one. Here $[\delta]$ descends to $E^+$ since $\delta\equiv1\bmod2$, and sends $\kappa$ to $-\kappa$ for either $\pi,\bar\pi$, since $-\pi=\Phi$ fixes $\kappa$ and $q\equiv1\bmod4$. The constant cancels at each $\beta$; the degree of $f:\mathscr X_{R,s,h}\to E$ is unchanged by these translations and the old weights sum to zero. It remains at each $W'$ to evaluate $f_{4,\kappa'}(U-\Phi U)$, where $\kappa'=[\delta]\kappa$ and $U=\epsilon_+(i\,g(W'))+[\delta]U_0$.

Let $g_{U,-\Phi U}(Z)$ be the affine chord through $U,-\Phi U$ divided by the vertical through their sum, with the coefficient of $Y(Z)$ in the numerator one. At generic $U$, Weil reciprocity and $f_{4,\kappa'} f_{4,-\kappa'}=(X+d)^4$ give
$$
 f_{4,\kappa'}(U-\Phi U)
   = f_{4,\kappa'}(U)^{\,1-q}\,
             (X(U)+d)^{4q}\,/\,g_{U,-\Phi U}(\kappa')^4 .              \tag{8}
$$
Indeed the chord divisor is $[U]+[-\Phi U]-[U-\Phi U]-[O]$; its leading coefficient at zero is $-1$, whose fourth power is one. The identity for $f_{4,\kappa'} f_{4,-\kappa'}$ follows immediately from the Weierstrass equation. On writing $t_c=(Y+Y(c))/(X+d)$, direct substitution gives
$$
 \frac{X(U)+d}{g_{U,-\Phi U}(\kappa')}
 =\frac{X(U)+d}{X(U)^q-X(U)}
                   \bigl(t_{\kappa'}(U)+t_{-\kappa'}(U)^q\bigr).        \tag{9}
$$
For example at $X=-d$ the product of the chord's evaluations on the two opposite sheets is determined by the three abscissas of the line intersection. Substituting its slope $-(Y^q+Y)/(X^q-X)$ gives (9); this is an identity of rational functions, so also determines its values at coalescent arguments by common specialization.

In (8) take the entire product over the Frobenius-stable old points, the $h$-labels and the geometric points of (7), with intersection multiplicities and the original powers. In the formal parameter $U_0$ all these products are defined over $\mathbf F_q$. The factor with exponent $1-q$ therefore has leading coefficient one, and the leading coefficient of the factor with exponent $q$ is unchanged when its $q$-th power is removed. Thus the fourth power of the complete product in (9), with the prescribed signs and a common leading-coefficient specialization, is the same true 128th-power reading. Forming the full rational product before specialization retains the tangencies, including the unique row divisible by $\pi$. This evaluates the raw Frobenius chord on the original sphere and supplies (2)–(6) for its exceptional contribution. The full remaining product has not been shown to equal the Miller evaluation attached to the independent points $P,Q$.


## Actual-object review

The root read the whole proof, including the translation centres on the two Frobenius graphs, the Cartier multiplicities at the contracted antidiagonals, the character projection with its factor $1/4$, and the two different finite pullbacks giving powers $64$ and $128$. The quartic invariants and the sign of the twist by $i$ were checked directly and against Fisher's published §2. The Serre input is the original open-image statement; the subsequent compatibility with the solvable CM and Kummer fields is the explicit perfect-group argument given here. The projected exceptional part is therefore genuinely removable in the original full angular reading. The two nonexceptional graphs and all their collision leading coefficients remain to be evaluated; no nonvanishing of the full product is claimed.
