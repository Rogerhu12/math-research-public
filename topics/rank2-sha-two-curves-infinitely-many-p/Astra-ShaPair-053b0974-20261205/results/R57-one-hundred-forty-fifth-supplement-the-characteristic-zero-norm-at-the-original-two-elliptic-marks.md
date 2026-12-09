# A characteristic-zero relative principal divisor at the original two elliptic marks and its surviving horizontal norm

**已证明的中间结论；两个原目标均未完成。**

Put $K=\mathbf Q(i)$, $d=219$, $E=E_d$, $D=iP$. We use $P,Q,S=Q+D,S'=Q-D$ and the coordinate Frobenius $\Phi=-\pi$ as in R57.128 and R57.144. Let $\mathcal M(t,X)$ be the original norm on $E\times E$ in R57.121. Its characteristic-zero version is obtained from the same integral Hamilton rows of norm $q$, the same dyadic markings, fixed isogenies and finite maps used to define the surface norm. In particular the row maps also act in characteristic zero. We write $\kappa=[-\pi]$ for the true CM endomorphism before reduction. At the chosen Gaussian prime $\mathfrak q$ it reduces to $\Phi$; at the conjugate prime its differential is a unit. The relation $\mathcal M(-t,X)=\mathcal M(t,X)^{-1}$ holds before reduction.

Use the entire normalized cover $Z$ of R57.121, with coordinates $R,U,T'$ and $g=\phi_1R$. If a finite cover is written componentwise, a norm below is the product of the field norms with their actual degrees. Recall the original equations

$$

 d s^2=3(r^2-1)(2r^2+1)(r^2+2),\qquad
 r_*=\tfrac{13}{5},\quad s_*=\tfrac{396}{125},

$$


$$

  k_0^2=2d^2(r-r_*)/(r+r_*),\quad x(U)=d+k_0,\quad
                 x(T')=1+k_0^2+4d^4/k_0^2 .

$$

Write $T_\pm=(\pm d,0)$ and $t_T=-x/y$ translated to $T$. The hyperelliptic involution on $R$, fixing $U,T'$, acts on $Z$; denote it by $j$. It negates both $\phi_1 R,\phi_2R$.

On a positive-density refinement of the R57.139 packet the following holds. For each $q$ choose an integral Gaussian multiplier $h_q$ as described below. Define the two actual rational functions

$$

 \Xi(z)=\frac{\mathcal M(\phi_2R,\ P+h_q(U-T_+))}
                    {\mathcal M(\phi_2R,\ P+\kappa h_q(U-T_+))},
 \qquad
 \Upsilon(v)=\operatorname{Nm}_{i\phi_1R:Z\to E}\Xi .                \tag{1}

$$

We treat both field norms and their reductions in their natural integral models outside a fixed finite set of primes. Over $K$, both values $\Upsilon(D),\Upsilon(-D)$ are one. In the chosen residue field they are, respectively, $L_q^{-64},L_q^{64}$ for the reduction of the entire rational function. At every other good finite place outside a fixed finite set independent of $q$, including the conjugate place over $q$, the two values of the reduced rational function are one. These last statements concern the marked points and require the specified choice of $h_q$; they are not an assertion about the whole divisor at unmarked points. The following gives the surviving horizontal unit. In particular, the generalized-Jacobian class of the reduced principal divisor using the two special markings cannot be obtained by discarding its horizontal limits through those markings.

## The two sets of eight sheets in each fibre

The map $i\phi_1R$ has degree sixteen. In its fibre over $D$ the mark with $r=r_*$, $R=(r_*,s_*)$, $\phi_2R=Q$ has $U=T_+$ and $T'=O$. There are two branches, each of ramification index four. This is exactly the R57.121 calculation: a parameter $s_0=t_{T_+}(U)$ gives order two for $k_0$, order four for $r-r_*$, and order two for $t_O(T')$. Both elliptic projections of $R$ are unramified there. The other point of the genus-two fibre has $r=-r_*,\ \phi_2R=-Q,\ U=O,\ T'=O$. It again gives two branches of index four, using the parameter $t_O(U)$. Over $-D$ the involution $j$ interchanges the signs of the two $\phi_2R$'s and leaves these $U$-coordinates and the branch parameters unchanged.

We take $h_q\equiv i\bmod2$. As $\kappa\equiv1\bmod2$, both multipliers send $T_+$ to $T_-$. Thus on the branches with $U=O$ the two graph centres are *identical* in characteristic zero at

$$

                    (t,X)=(\pm Q,P+T_-).

$$

These are regular units including all the original rows on the chosen residue packet. Here is the supplementary certificate. At $q_0=220018333$ use the R57.125 field, $I=185101044$, and $\theta=[(\pi^2-1)/3]$. The abscissa of $P+T_-$ is $193617193$. For each $t=Q,-Q$ and both signs of the two old $r$- and $k_0$-square roots, the two test bits $[\theta U\ne0]+2[\theta(t-\phi_2R)\ne0]$ are $3$. Every required $U,T'$-ordinate exists over $k_2$, with all denominators nonzero. To reproduce this with R57.125 or R57.139 arithmetic, take $X=P+(-d,0)$, set $r^2=(d-2x(X))/(d+x(X))$, $\phi_2R=(d-2x(X),2r y(X))$, and apply the two other displayed fibre equations and both square-root signs. The three-primary argument of R57.139 then places each lift in $k_6$ and excludes zero from every relevant dyadic translate, while $\Phi^6R_0=\jmath R_0$ excludes the old theta support. This is a finite Frobenius test at fixed algebraic points, so it persists on a positive-density refinement. In particular the characteristic-zero rows at these two fixed arguments are also units for each such $q$.



The finite test is on individual fixed division points, although the Hamilton product varies with $q$. More precisely, form over $K$ a normal field containing the two whole $g$-fibres over $P+T_-$ with their $U,T',V=\phi_2R$ coordinates, all the preimages
$[3]^{-1}U$, $[3]^{-1}(\pm Q-V)$, the group $E[3]$, and the old marked theta support and division data of R57.125. Enlarge the field by the fixed data defining the R57.139 packet. One may pass to its normal closure over $\mathbf Q$. Keep the Frobenius class of the displayed witness with its chosen Gaussian place and the corresponding old embedding. On this class all the required points are defined over the quadratic residue extension. The assertion that a point is not three-divisible there says exactly that the square of Frobenius has no fixed point in the indicated nine-element preimage. It is determined on this one finite field, including for the two possible signs of an ordinate. For every varying Hamilton row, its induced map on three-torsion is an invertible similitude. The nondivisible $U$ supplies an anisotropic Kummer coordinate from $(-3T',U)$; the column of $\delta_i(0,t-V)$ supplies an isotropic coordinate. Their sum cannot be zero. As in R57.125, this excludes the fixed two-torsion shifts; comparing the two old theta translates under sixth-power Frobenius then excludes their supports on the actual six-degree lifts. This is the uniform row argument. It does not require listing the infinitely many Hamilton rows in a fixed field. Chebotarev applies since the witness has the imposed action.

For a reproducible delta to the R57.139 finite-field computation, with the same $\mathbf F_{q_0^2}$ basis $w^2=2$, set $X=P+T_-$. For each $t=Q,-Q$ run the following operations (both signs are used even when only one square root was constructed):
```text
for r in square_roots((d - 2*x(X))/(d + x(X))):
    V = (d - 2*x(X), 2*r*y(X))
    for k0 in square_roots(2*d^2*(r - 13/5)/(r + 13/5)):
        Ux = d + k0
        Tx = 1 + k0^2 + 4*d^4/k0^2
        assert Ux and Tx have elliptic ordinates in the quadratic field
        output [theta(U) != O] + 2*[theta(t - V) != O]
```
Here $\theta=[56525788]+[46728036]i$ on the displayed model. In the order of the loops including both $t$'s the output is $3,3,3,3,3,3,3,3$; each of the eight ordinate tests gives true. Thus the assertion about this packet is stronger than the characteristic-zero nonvanishing of any fixed single row.

On the branches with $U=T_+$ in characteristic zero, the first parameter $t\mp Q$ of the surface has order four, whereas $X-P$ has order one for each graph. At the exceptional *internal* fibre of the surface, an internal parameter $s_{\rm in}$ has $X-P$ of order four. Both graphs consequently see the second scale at zero, since the order of $(t\mp Q)/s_{\rm in}^2$ is positive. Their leading values are the same. In characteristic zero no row kills the leading vector $\beta v$, and none of its Gaussian-rational directions is an old theta-root direction (the latter lie in the quadratic extension of $K$). All other fixed centres were the units of R57.121. Together with the other eight branches this proves the two characteristic-zero assertions.

At $\mathfrak q$ take $h_q$ separable in reduction. The numerator still has order one for $X-P$, the denominator has order $q$, while $t\mp Q$ still has order four. In a common branch parameter for the internal cover the respective orders of $s_{\rm in}$ and $t\mp Q$ are $1,16$ for the numerator, and $q,16$ for the denominator. Here $q>16$ and $q$ is prime to four. Thus the denominator sees the first scale at infinity, and the numerator the second scale at zero. The full sheet norm is the one in R57.121: both internal $T'$-branches, all nine lifts, and the original weight $4$ are unchanged. It gives $L_q^{-8}$ on each external branch over $R=(r_*,s_*)$, and $L_q^8$ at the opposite mark by inversion in the first argument. The external eight sheets over $U=O$ have value one by the fixed certificate. Taking the degree-sixteen norm gives exactly the two claimed values on $E$. For a finite map of curves the norm at a unit fibre multiplies its values with the actual ramification indices, and, for nonrational branches, takes residue-field norms. All these readings are units, so no choice of a branch uniformizer changes the answer.

The involution also gives $\Xi\circ j=\Xi^{-1}$ and $\Upsilon(-v)=\Upsilon(v)^{-1}$ as rational functions. At the fixed two-point modulus of R57.144 the new reduction has torus coordinate $L_q^{-128}$. Thus it is sixteen times the actual Lang-graph divisor class of that paper, in additive notation for the generalized Jacobian. This multiplicity is due to the specified full fibres and the two marked signs. The choice $h_q\bmod2=i$ in (1) serves to separate the two sets of sheets. It does not give the unweighted complete-grid evaluation of the different graph in R57.144.

## Protecting the other marked reductions

We give the choice of $h_q$. First omit a fixed finite set $S_0$ of places, independent of $q$. This includes the bad primes of the original fixed curves and marked maps (in particular those above $2,3,d$), and those where the smooth genus-two theta, fixed cover, parameters or fixed ramification indices just used do not extend with these properties. Such a set exists by spreading out the fixed finite diagrams. No new prime is placed in $S_0$ to account for a moving zero or pole of a Hamilton factor. Exclude $q$ in this fixed set. Take $\mathfrak r\notin S_0$ and use geometric residue fields for a branch computation. The following two facts treat a possible higher contact in the true theta pencil.

First, for $X_0=P$ and for $X_0=P+T_-$, the surface rational function has neither a zero component nor a pole component supported on $X=X_0$. This assertion also applies in good residue characteristic after taking out a constant vertical factor if necessary. In the original description, fix every point of the finite $g$-fibre and the finite three-division and old translates. As $t$ varies, each argument of the theta divisor describes a translate of an elliptic curve: $z\mapsto\psi(0,z)$ is nonconstant, as are its images under the fixed isogenies. Further isogenous preimages in a norm are still parametrized by elliptic curves. The support of each translate of the smooth irreducible genus-two theta curve contains none of them. In particular every factor has a nonzero finite generic restriction. Coincident or ramified points of a fixed $g$-fibre count with multiplicity. The resulting ratio is a nonzero rational function of $t$ on the whole axis. This is an assertion about the actual theta divisors, independent of a linear tangent approximation. Inseparability of an isogeny can multiply an intersection length, but does not change this noncontainment of the image in the theta support.

Second, fix $q$ for the following finite list, before choosing $h_q$. On $U=T_+$, with $X-P$ of order one, the characteristic-zero leading terms of the internal factors are obtained with $s_{\rm in}$ of order one and $t\mp Q$ of order sixteen after the common fourth-root parametrization. Each central direction is $\beta v$ or $v$, with $v=(1,1+i)^t$, in the coordinates of R57.121. The numerators and denominators of the actual old binary factors on these directions all give nonzero numbers, since $\beta$ is invertible and the old roots do not lie in $K$. The remaining noncentral theta evaluations on the internal sheets are nonzero too, by the original unit test after reduction at $\mathfrak q$. Include in an auxiliary set of primes all divisors of the leading coefficients of these numerator and denominator factors in integral local frames; include primes in their denominators as well. Use every fixed internal mark, reflected mark, and both branches. Where a factor has nonzero homogeneous degree, a unit rescaling of the tangent vector multiplies its nonzero leading coefficient by a unit power and does not enlarge the list. More explicitly, the displacement in the $v$ direction has order one, the displacement in $v^\perp$ has order two, and the external $t$-displacement has order sixteen. Thus in the separable case the leading form on the central branch is independent of the nonzero slope and of all its higher-order terms, apart from that common power of the slope. Taking all original factors before cancelling gives a finite list even if a different representation of the final rational function introduces removable base points.

On $U=O$ also include all divisors of the numerators and denominators of the fixed-argument factor values at $(\pm Q,P+T_-)$, using every actual internal sheet. These values vary with the chosen Hamilton system, but for this fixed $q$ they are characteristic-zero units at the chosen place by the preceding uniform packet argument. Each therefore has only finitely many prime divisors. For computations over a definition extension, include the primes under all the prime divisors in question, with the points and frames defined over that extension. Throw in $\bar{\mathfrak q}$, but keep the chosen $\mathfrak q$ for the exceptional reading, as already proved. In forming the protective integer away from $q$, include *both* places over a listed rational prime. This gives a finite auxiliary set $S(q)$, allowed to have unbounded size.

At each place in this auxiliary set we now justify making both graph restrictions have exactly the same leading coefficient. This step is useful at split primes where the order of a theta contact is not determined by a determinant. Work on the reduced good surface at $(t_0,X_0)$, $t_0=Q$ or $-Q$ and $X_0$ one of the two axis values above. Write its rational function as $A(a,b)/B(a,b)$ in the completed local ring, where $a,b$ are Néron parameters of $t-t_0,X-X_0$. The local ring is regular, and the axis $b=0$ has order zero in the rational function by the first fact. After dividing common powers of $b$, both $A(a,0)$ and $B(a,0)$ are nonzero. Let $c_0$ be the larger of their two (finite) orders in $a$. At every external branch, $a$ has order four; this is the same actual function in numerator and denominator graphs. If the inseparability order of each multiplier on the formal variable of $U$ exceeds $4c_0$, each substitution of $A$ and $B$ has the same order and leading coefficient as the substitution at $b=0$. The two surface graphs consequently have equal leading terms and their quotient has the regular value one. All higher-order theta curvature, including possible fourth-order or greater contact, is included in $c_0$; only its finiteness is needed. This argument works both when the axis ratio has a zero or pole at $t_0$ and when both original surface functions are indeterminate at the centre.

For $\ell$ in the auxiliary set away from $q$, a sufficiently high integer power of $\ell$ in $h_q$ gives the required inseparability at every place above $\ell$: multiplication by $\ell$ has zero differential and its formal order in characteristic $\ell$ is at least $\ell$. At $\bar{\mathfrak q}$ a sufficiently high power of $\bar\pi$ does the same; multiplying by $\kappa$ does not decrease formal order. There are only finitely many branches and choices of $X_0,t_0$ to accommodate. We may therefore take

$$

              h_q=i\,\bar\pi^{b_0}\!
                 \prod_{\ell\in S(q),\,\ell\ne q}\ell^{b_\ell},

$$

where the product is over *rational* primes away from $S_0$. All included integers are odd and $\bar\pi\equiv1\bmod2$. The residue of $h_q$ modulo $2$ is $i$, and its differential at the chosen $\mathfrak q$ is a unit. At any other good place outside the auxiliary set, both graphs are separable. On the $T_+$ branches the preceding nonzero leading-form check gives identical values, since the two displacements differ to first order by a unit scalar and the actual central functions have homogeneous degree zero. On the $O$ branches the regular fixed-argument evaluations agree. We have accounted for all good finite places, including those not on the study ray. There is no asserted height or size bound on $h_q$.

All reductions above use the rational functions themselves. After taking out a possible constant vertical power in a model for $\mathcal M$, both graph pullbacks have nonzero generic restriction on the residue curve, as is seen at the appropriate branches in the preceding computations. The removed power cancels in (1). The finite-flat determinant defining the norm commutes with this reduction at the generic point; equivalently one may compute after splitting the finite fibre, retaining the scheme lengths. Thus $\Xi$ and $\Upsilon$ have vertical order zero at the good primes in question.

## Horizontal factors in the marked rigidification

In the completion of the good model of $E$ at the section $D$, take a parameter $s=t_O(v-D)$ and work over the completed local valuation ring. By Weierstrass preparation in the regular completed ring, write

$$

                   \Upsilon(s)=u(s)\,A_D(s)/B_D(s),

$$

where $u$ is a formal unit and $A_D,B_D$ are monic distinguished polynomials, after removal of common factors. There is no vertical uniformizer power. The two polynomials retain exactly the horizontal zeros and poles whose reductions meet the chosen closed mark, with their multiplicities. At the generic section the value is one, so $u(0)=B_D(0)/A_D(0)$, with nonzero constants on both sides. At the special mark the actual reduced rational function has nonzero finite value; hence $\deg A_D=\deg B_D$. It follows that

$$

  \overline{\frac{\prod_{\rm poles} s_j}{\prod_{\rm zeros}s_j}}
  =\overline{\frac{B_D(0)}{A_D(0)}}=
  \begin{cases}L_q^{-64},&\mathfrak r=\mathfrak q,\\
                1,&\mathfrak r\notin S_0,\ \mathfrak r\ne\mathfrak q .
  \end{cases}

$$

The products are taken over complete horizontal factors, equivalently using their field norms and lengths. Their quotient is a unit even if both products separately have positive valuation. The two monic signs cancel by the degree equality. Transporting the parameter by $[-1]$ and using $\Upsilon(-v)=\Upsilon(v)^{-1}$ gives the inverse answer at $-D$. Changing a parameter by a formal unit leaves the displayed reduction unchanged, again by the equality of the two degrees. In particular the original jointly marked horizontal quotient is $L_q^{-128}$, and it is this horizontal correction that restores the generic rigidification when the divisor meets the modulus.

This construction gives a true characteristic-zero relative principal function at the original two marks and computes all its good marked specialization factors. The original target Kummer coordinate $-Y$ of R57.144 is a second class on this same generalized Jacobian. A bound of fixed exponent on the complete discrepancy would suffice for the arithmetic application on a positive-density packet. The marked horizontal norm calculated here has yet to be compared with that target coordinate, with the original exponents and fixed correction from R57.144. The separatedness of the integral generalized Jacobian with both sections retained does preserve the *complete* rigidification. Applied to the single generic principal function above, it incorporates the displayed horizontal correction and does not set its separate value to one.


## Reproduction and scope receipt

The supplementary exact checker is [r145-fixed-two-torsion-translated-fibres.mjs](../scripts/r145-fixed-two-torsion-translated-fibres.mjs). It has no external data input and uses the same fixed witness $q_0=220018333$, the quadratic basis $w^2=2$, and the old three-division endomorphism stated above. Run it with `node scripts/r145-fixed-two-torsion-translated-fibres.mjs` from this session directory. The root evaluated this exact arithmetic in the JavaScript runtime at 2026-12-09 01:02:54 UTC and obtained the stated translated abscissa and eight successful branch tests; the committed script asserts these values before printing its small summary. No generated data file is retained. This finite certificate establishes a compatible fixed Frobenius class, not the original horizontal nonvanishing.

The discussion of complete rigidification is consistent with Bruce W. Jordan, Kenneth A. Ribet and Anthony J. Scholl, *Modular curves and Néron models of generalized Jacobians*, Compositio Mathematica 160 (2024), 945–981, §1.6, Theorem 1.16 and the paragraph before Corollary 1.18, DOI [10.1112/S0010437X23007662](https://doi.org/10.1112/S0010437X23007662). The root read those parts of the published article. We do not use its separated quotient to discard the horizontal quotient computed here.
