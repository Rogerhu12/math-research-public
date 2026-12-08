# R57, thirtieth supplement: a fixed-weight modular trace of the two original tame angles

Let $d=137$ or $219$. Write $E=E_d$, $\omega_d=dx/(2y)$ in the chosen original model, and $K=\mathbf Q(i)$. The old labels, poles and differential are those of the [fixed positive rational function](R57-eleventh-supplement-the-fixed-rational-function-for-the-original-two-tame-primes.md). Write $W_d(O)$ for its unnormalized two-angle reading on the native curve as in the [forward two-isogeny projector](R57-twenty-fourth-supplement-the-forward-two-isogeny-projector-for-the-original-mixed-angular-reading.md). In particular, with the native primitive conductor generator $f_d$, the normalized positive numerator in those conventions is $W_d(O)/(2f_ds\ell)$. If using the common-model convention in the [common Robert formula](R57-twelfth-supplement-both-original-tame-moments-on-the-same-robert-function.md), transport the fixed differential first, including its stated square-root factor. No donor or Jacobian is used in the trace below.

Let $p>3$ be good outside a fixed finite set, $a\ge1$, $m=p^a$. Allow either splitting type of $p$ in $K$. Let $s,\ell$ be distinct original good primes on the signed ray $-1\bmod1244$ with $p^a\mid(s+1,\ell+1)$. They are inert in $K$. Use the given two original angular maps $J_q:(\mathcal O/q)^\times/\mathbf F_q^\times\to\mathbf Z/m$ for $q=s,\ell$, with their respective generators and Artin convention. Each may come from a maximal $p$-power angle of a different order by reduction. The reading uses all nonzero torsion points, with zero weight at the origin. Put $b_q=v_p(q+1)$. The trace multiplier is the integer
$$
 u_{s,\ell}=\frac{(s+1)(\ell+1)}{p^{b_s+b_\ell}}\in\mathbf Z_p^\times .                 \tag{1}
$$

**The fixed old test.** Choose $M=4d$, or a fixed multiple carrying the same markings, prime to the auxiliaries. Work on the compact fine full-level curve, choosing a determinant component. Fix an $\mathcal O/M$-generator of $E[M]$, writing the basis as $(P_M,[i]P_M)$. It encodes the actual primitive old generator and old divisor by their given coordinates; a unit change of basis requires the same change of coordinates. Write $x_0$ for this specific marked point over a fixed number field $L_0$ containing its torsion coordinates and $i$. In the identification of coordinates with $\mathcal O/M$ the deck matrix $I$ is multiplication by $i$. Thus the automorphism of the old marked datum that relates its image under the deck change to itself is $[i]$, or its inverse for the inverse deck convention. This automorphism is unique because the full marking is fine.

Write $\omega$ for the Hodge bundle, $E_4$ and $E_6$ for the usual normalized forms and $D_0=(E_6=0)$ on this fixed curve. In characteristic zero, and at every good characteristic $p>3$ prime to $M$, this is the reduced finite divisor of marked curves of invariant $j=1728$. Indeed $c_6$ is a simple local parameter at the locus with $c_4\ne0,c_6=0$ in the moduli stack, as is also seen from the short Weierstrass presentation. Full prime-to-characteristic level is étale there. The constant term of $E_6$ at the standard Tate cusp is one; cusp changes and rescalings preserve nonvanishing. Also $E_4$ is invertible on this divisor as a section of $\omega^4$.

Choose once a modular form $B_0\in M_{11}(X(M),L_0)$ whose restriction $B_0/E_4^3$ on $D_0$ is $\omega_d^{-1}$ at $x_0$ and zero off that single old point. Here $\omega_d^{-1}$ is a tensor in the inverse Hodge fibre; multiplying a weight-one section by it gives the scalar in the original Néron frame. Enlarge $L_0$ once if needed to split the old divisor. The restriction is surjective by the exact sequence for multiplication by $E_6$ and $H^1(\omega^5)=0$. In fact the canonical line of a compact fine modular curve is $\omega^2(-\mathrm{cusps})$ by Kodaira–Spencer, so this vanishing follows from Serre duality and the positive degree of $\omega$. Clear or exclude the finite denominator primes of this one chosen form and its fixed model. The equality of restrictions, including the zero values, then persists integrally. All choices and excluded primes in this step are independent of $p^a,s,\ell$. Choices of the lift $B_0$ with the same restriction are interchangeable.

**The actual angular section descends.** Use $X=X(Ms\ell)$ with the specified level-$M$ component and compatible symplectic determinants at $s,\ell$. All constructions can be made after an unramified extension of the coefficient DVR at $p$ containing the required levels and residue points; equivalently work over $R_a=W(\overline{\mathbf F}_p)/p^a$ after choosing the old embedding and excluding its finitely many ramified primes. Write $\mathcal A$ for the weight-one section on $X$ with the unaltered old divisor coefficients $w_d(T)$ and the two original angular weights. On a marked complex curve it is the sum of
$$
 w_d(T)J_s(X_s)J_\ell(X_\ell)\,E_1^*(T+X_s+X_\ell)
$$
over the old supported points $T$ and the two punctured full groups, with respect to the given differential. Choose centered integer representatives in this computation. The formula is the completed zeta expansion of the original logarithmic derivative evaluated at the origin; any additive constant is killed by each complete centered angular sum. In the native frame at the original marked curve it gives $W_d(O)$ modulo $m$. These are the usual level torsion weight-one Eisenstein sections. Their Tate expansions have no denominator at a varying good $p$: the terms with horizontal nonzero torsion use $(1-\zeta)^{-1}$ at roots of unity of order dividing the prime-to-$p$ level; the other constant terms have denominators dividing twice that level. The sections extend at every cusp and on the good full-level model by their standard algebraic torsion Eisenstein construction, equivalently by the integral $q$-expansion principle from the characteristic-zero sections. The mutually coprime supports keep every argument away from zero. Fixed differential conventions are as in the original rational formula.

Let $H_q$ be the full $p$-Sylow in the norm-one torus $(\mathcal O/q)^1\subset\mathrm{SL}_2(\mathbf F_q)$, of order $p^{b_q}$, and $H=H_s\times H_\ell$. A torus frame change replaces its angular weight by $J_q+c$ modulo $m$, with a constant depending on the action convention. The term with this angle omitted and its punctured grid retained is identically zero modulo $m$ as a *section on the entire curve*. More precisely it is
$$
 (q\chi_{-4}(q)-1)\,\mathcal A_{\rm remaining}=-(q+1)\mathcal A_{\rm remaining}.       \tag{2}
$$
For the full $E[q]$ grid the distribution is $\sum_{U\in E[q]}E_1^*(Z+U)=qE_1^*(qZ)$, by summing the lattice cosets in the Kronecker series and continuing (the weight-one factor is $q$). Subtract the $U=0$ term. Reindex the remaining old and auxiliary torsion by $[q]$. Rational units preserve every old odd quadratic norm sign and the remaining projective angle, while the signed dyadic order-four coefficient changes by $\chi_{-4}(q)=-1$. This proves (2) in characteristic zero on every marked complex curve and hence in the integral model before reduction. It proves invariance successively at both primes modulo $m$ even when $b_s,b_\ell$ differ.

The action of $H$ is free on the compact curve. A nontrivial $p$-element cannot be realized by an automorphism of an elliptic curve for $p>3$. At a cusp any nontrivial coordinate in $H_q$ would have to preserve the rational line of the cusp at $q$. A nontrivial $p$-element of this nonsplit torus preserves no such line (a scalar in the norm-one torus could only be $\pm1$). Thus $X\to Y=X/H$ is a finite étale torsor also in residual characteristic $p$, and the smooth proper quotient has the descended Hodge line and cusps. Descent of $\mathcal A$ over $R_a$ is by faithful flatness, with no averaging or division by $|H|$. We keep its name on $Y$. Fixed-component degree of $Y\to X(M)$ is $|\mathrm{SL}_2(\mathbf F_s)||\mathrm{SL}_2(\mathbf F_\ell)|/|H|$, prime to $p$. The frame deck map $I$ acts simultaneously at the old level and both auxiliary primes, commutes with $H$ and acts on $Y$.

**A trace in weights twelve and twenty-four.** Let $D$ on $Y$ be its divisor $E_6=0$. It is the pullback of $D_0$ and is finite étale over the good coefficient ring, without cusps. For $k=12,24$ put
$$
 C_k=M_k(Y,R_a)\big/E_6 M_{k-6}(Y,R_a).
$$
Restriction gives $C_k=H^0(D,\omega^k)$. To see this over $R_a$, Kodaira–Spencer and Serre duality as above give $H^1(\omega^6)=H^1(\omega^{18})=0$ on every geometric special fibre. Étale descent of the logarithmic Kodaira–Spencer identity is valid here also at the cusps, since the covering by the group $H$ is unramified there. Cohomology and base change, or induction in $a$, gives the asserted surjectivity and exactness over $R_a$. Multiplication by $E_4^3$ is thus an isomorphism $C_{12}\to C_{24}$. Pull back $B_0$ from the old curve. The product $B_0\mathcal A$ has weight twelve and therefore defines another map between the same modules. With the deck action on $C_{12}$ define the ordinary matrix trace
$$
 \operatorname{Tr}_{C_{12}}\left(I\circ M_{E_4^3}^{-1}\circ M_{B_0\mathcal A}\right)
       = u_{s,\ell}\,W_d(O)\pmod {p^a}.                               \tag{3}
$$

Indeed over a splitting unramified base the module consists of the individual Hodge fibres on $D$. An orbit of size greater than one contributes zero to the trace of a diagonal multiplication followed by its permutation. If a point of $Y$ is fixed by $I$, a lift satisfies $Ih\,x=x$ for some $h\in H$. Since $I$ commutes with $h$ and $I^4=1$, $h^4$ fixes $x$. Freeness and odd order force $h=1$. Conversely $I$-fixed lifts descend. Among the fixed points only those above the specified old $x_0$ contribute to (3). The unique old automorphism fixes the global orientation: an auxiliary frame must intertwine its specified multiplication by $i$ with the *same* $[i]$ on $E[q]$. At fixed determinant these frames form a torsor for $(\mathcal O/q)^1$, so there are exactly $q+1$ for each $q$. There is no extra division by four here, since the old marked object is rigid. The quotient by the two free Sylows leaves precisely (1) such points. On every one of them the action on $\omega^{12}$ is one, since either convention for $[i]$ gives a fourth root raised to the twelfth power. All contributing evaluations equal $W_d(O)$: two compatible frames differ by torus multiplication, its angular shifts disappear by (2), and the old test and its differential have not moved. This proves (3) on every component containing the chosen original marking and compatible determinants. The trace is unchanged by extension of its coefficient ring.

The matrices in (3) can be formed from fixed-weight modular forms, their cusp expansions, multiplication, the level deck action and the quotient by $E_6$. The old interpolation is done once. In particular the variable input in the multiplication is the true two-angle section, and (1) is invertible at every allowed precision. This gives a fixed-weight arithmetic computation of the selected CM coordinate. It supplies no lower bound on this particular matrix trace as the study and auxiliary primes vary.

## Appendix: cusp residues for the fixed-weight trace of the two original angles

Equations (1)–(6) in this appendix are numbered locally.

Keep the two native curves, their differentials, the old signed coefficients $w_d(T)$, the point $x_0$ on the fine curve $X(M)$, and both original angle maps $J_s,J_\ell$ of the [fixed-weight trace](R57-thirtieth-supplement-a-fixed-weight-modular-trace-of-the-two-original-tame-angles.md). Write $n=s\ell$, $m=p^a$, and $W=W_d(O)$ for the native unnormalized reading. Thus the associated positive numerator there is $W/(2f_dn)$. We give a cusp-expansion computation of that same trace. All fixed old data below can be chosen in a single number field $L_0$ containing $i$, the old markings, the required old Tate parameters and the split old $j=1728$ divisor. Exclude its finitely many denominator and ramified study primes. For the single arithmetic cusp formulation assume also that $s,\ell$ are unramified in $L_0$; this removes a fixed finite set of auxiliaries. Without this last assumption one sums over the geometric cusps as below.

**The old sections.** Fix one old cusp $c_0$ of width $w_0$, with its Tate frame. Write $D_0=(E_6=0)$ and choose the following two weakly holomorphic old sections, regular away from $c_0$ even at the other cusps.

- The section $\beta$ of weight $-1$ is $\omega_d^{-1}$ at $x_0$, vanishes on the rest of $D_0$, and vanishes at every cusp different from $c_0$.
- The weight-two section $a_0$ vanishes on $D_0$. At each cusp $c\ne c_0$ it equals $1/6+O(q_{\rm Tate})$ in the frame $du/u$, with $q_{\rm Tate}$ the parameter of the Tate elliptic curve. This is a prescription on the first $w_c$ coefficients in an old parameter of width $w_c$.

Fix those old cusp frames over $L_0$. The jets prescribed are compatible with inversion of the Tate frame since the weight is two. Twist each old line bundle by $k[c_0]$ for sufficiently large fixed $k$. After subtracting the above finite interpolation scheme the degree exceeds $2g(X(M))-2$, so restriction is surjective. One can prescribe the nonzero coefficient of the highest chosen pole at $c_0$ as well by increasing $k$. Choose exact pole orders $k_\beta,k_0>0$ and spread the two sections, their principal coefficients, and their prescribed jets over the old integers with a fixed denominator inverted. All these data are independent of $p^a,s,\ell$.

**The torus quotient and its CM fibres.** Over the chosen old determinant component take ALL auxiliary determinant components $X$ at $n$, with basis $(P_1,P_2)$ of $E[n]$ obtained from the two actual Gaussian coordinate bases by CRT. Write $T'=(\mathbb Z[i]/n)^\times$ acting on these bases, $T^1=\ker N\subset T'$, and $Y=X/T'$. Geometrically one may choose a single auxiliary determinant component and divide by $T^1$. At interior points the old marking kills all automorphisms. Above any old cusp the relative inertia at $q\mid n$ consists of upper unipotents in a suitable basis: the $w_c$-th translation generates the inertia and $w_c$ is prime to $n$. No nonidentity unipotent belongs to the nonsplit torus. A cusp stabilizer on a determinant component must preserve its determinant. These observations prove that $X\to Y$ is a finite étale torsor for the constant group, including at residue characteristic $p$. In particular it preserves cusp width and the local Hodge frame. This use of all components avoids imposing a choice of auxiliary Weil roots on the arithmetic quotient.

On $X$ form the weight-one section $\mathcal A=\sum w_d(T)J_s(X_s)J_\ell(X_\ell)E_1^*(T+X_s+X_\ell)$, using all nonzero auxiliary points. A torus element adds a constant to its corresponding angle. The punctured sum with that angle removed is precisely $-(q+1)$ times the section on the remaining level by (2) of the fixed-weight trace: include zero, use $\sum_{U\in E[q]}E_1^*(Z+U)=qE_1^*(qZ)$, apply the old sign $\chi_{-4}(q)=-1$, and subtract the zero term. Rational scalars preserve the other projective angle. This is an identity of sections on every component. Thus $\mathcal A$ descends modulo $m$ to $Y$ by faithfully flat descent. No division by a group order enters.

In the short Weierstrass model attached to a differential $\omega$ write $x(P)$ as a weight-two quantity. For $P,Q$ belonging to the chosen basis put
$$
 L(P,Q)=\prod_{\substack{b\in(E[n]\setminus\{0\})/\{\pm1\}\\b\ne\{\pm Q\}}}
 \frac{a_0-x(P)-x(b)}{x(Q)-x(b)},\qquad
 \Lambda=\prod_{h\in T'}h^*\!\left(L(P_1,P_2)L(P_2,-P_1)\right).
 \tag{1}
$$
Each ratio has weight zero. The points in its denominator are distinct modulo sign on every smooth fibre, since $n$ is invertible, so $x(Q)-x(b)$ trivializes $\omega^2$ on the interior. Consequently the only possible poles in (1) lie at cusps, integrally as well. The descended $\Lambda$ needs no division. On the pullback $D$ of $D_0$, $a_0=0$ and the original short CM equation has $x(iP)=-x(P)$; this identity holds at all the marked $j=1728$ points in their corresponding short frames. One factor $L(P,Q)$ is exactly the indicator of $Q=\pm iP$: the omitted pair is the only possible surviving term in polynomial interpolation on the distinct $x$-coordinates. Both factors in (1) give that same indicator. Since $P,Q$ form one $n$-basis, the sign here is a single sign simultaneously at $s$ and $\ell$. This subset is $T'$-stable (a conjugate-linear frame remains conjugate-linear under multiplication). The norm is therefore that same indicator on $D$ over the full integral base; the divisor $D$ is étale there.

Above $x_0$ precisely two points of $Y$ satisfy this condition. In unrestricted determinant frames the two torsors consist of the invertible Gaussian-linear and Gaussian-conjugate-linear frames. On a fixed determinant component each has $(s+1)(\ell+1)$ elements, and $T^1$ acts simply transitively on each. At the first point $\beta\mathcal A=W$. To compare the second point, at each auxiliary use $z\mapsto v_q\bar z$, with $Nv_q=-1$ to preserve determinant if needed. Each $J_q$ changes to $-J_q+c_q$, and the terms with a missing angle vanish modulo $m$ by the exact face identity. The two minus signs multiply to $+1$. The old marking and $\omega_d$ are unchanged. Thus $\beta\mathcal A=W$ there also.

**Removing the other old cusps.** On a Tate branch write $Q_{\rm Tate}=z^w$ with $w=nw_c$, after fixing a compatible cusp parameter. An $n$-torsion point has multiplicative coordinate $\zeta_n^b Q_{\rm Tate}^{e/n}$. For its class modulo sign choose the representative $0\le r=\min(e,n-e)\le(n-1)/2$. For two different nonzero classes modulo sign one has
$$
 \operatorname{ord}_z(x(P)-x(B))=\frac{w}{n}\min(r(P),r(B)). \tag{2}
$$
In the $du/u$ frame the short $x$-coordinate is
$$
 x(u)=\frac1{12}+\sum_{k\in\mathbb Z}\frac{uQ_{\rm Tate}^k}{(1-uQ_{\rm Tate}^k)^2}
          -2\sum_{k\ge1}\frac{k Q_{\rm Tate}^k}{1-Q_{\rm Tate}^k}.
$$
For positive $r$ its difference from $1/12$ starts with $\zeta_n^b z^{wr/n}$; for $r=0$ it starts with $\zeta_n^b/(1-\zeta_n^b)^2$. For equal positive $r$ take the indicated representatives; their leading coefficients are distinct. For two distinct horizontal classes use $u/(1-u)^2-v/(1-v)^2=(u-v)(1-uv)/((1-u)^2(1-v)^2)$. In all cases (2) has a unit leading coefficient at $p$, since distinct prime-to-$p$ roots remain distinct.

At a cusp not above $c_0$, $a_0=1/6+O(Q_{\rm Tate})$. Each numerator in $L(P,Q)$ has order at least $(w/n)\min(r(P),r(b))$. Write $S(t)=\sum_{b}\min(t,r(b))$ over all nonzero sign pairs. Bound the two $L$ factors in (1) using (2). Their $S(r(P_1))-S(r(P_2))$ terms cancel, and the two exclusions give
$$
 \operatorname{ord}_z\!\left(L(P_1,P_2)L(P_2,-P_1)\right)
 \ \ge\ (w/n)|r(P_1)-r(P_2)|.
$$
This holds separately for every translate. Thus $\Lambda$ is regular there, and $\beta$ makes the product $\beta\mathcal A\Lambda$ vanish.

**The residue and finite computation.** The differential
$$
 \eta=\tfrac12 d\log(j-1728)
     =-\frac{E_4^2}{2E_6}\frac{dQ_{\rm Tate}}{Q_{\rm Tate}}
$$
has residue one along $D$ because $j-1728=E_6^2/\Delta$, and has only simple poles at cusps otherwise. The Tate identity follows from the Ramanujan differential equations, or from $Q_{\rm Tate}(dj/dQ_{\rm Tate})=-E_4^2E_6/\Delta$. Apply the residue theorem to $\beta\mathcal A\Lambda\eta$ on the compact $Y$ over the coefficient ring modulo $m$. It can equivalently be applied in characteristic zero using a lift of $\mathcal A$ after allowing a fixed cusp pole divisor: choose a sufficiently large twist of $\omega$ supported at the cusps for this curve, lift by $H^1=0$, and reduce on each punctured formal disk. Higher polar coefficients of the lift that vanish modulo $m$ contribute zero modulo $m$. The interior sum is exactly $2W$; the preceding regularity kills every other old cusp. Thus
$$
 4W=nw_0\sum_{c\mid c_0}
       \operatorname{CT}_{z_c}
       \left(\beta_c\mathcal A_c\Lambda_c\, E_4(z_c^{nw_0})^2/E_6(z_c^{nw_0})\right)
       \pmod m . \tag{3}
$$
The sum in (3) is over geometric cusps of $Y$, with no covering-degree factor. The widths are unchanged on $X\to Y$, and equal $nw_0$ over $c_0$.

In fact the geometric cusps in (3) are a single arithmetic orbit under the stated fixed-field hypothesis. At each $q\mid n$, a cusp on the single determinant component over the fixed old cusp is indexed by its nonzero row of vertical exponents in $\mathbb F_q^2$: the horizontal row is determined up to the upper unipotents from cusp inertia. Write the row in the dual Gaussian basis. The group $T^1_q$ acts freely on the fibres of its nonzero Gaussian norm, which gives the index $\mathbb F_q^\times$ after quotienting. A Galois action $\zeta_q\mapsto\zeta_q^v$ multiplies the horizontal row by $v$ without changing the vertical row (a change of variable in the cusp parameter adds a multiple of the vertical row). Correct its determinant to the chosen component by a torus multiplier of norm $v^{-1}$; this multiplies the vertical norm index by $v^{-1}$. Both primes can be treated independently. Because $L_0$ is unramified at $s,\ell$, it has trivial intersection with $\mathbb Q(\zeta_n)$: an intersecting subfield is abelian over $\mathbb Q$ and unramified at both primes, hence everywhere unramified at finite primes, hence trivial. The parameters for $c_0$ are already defined over $L_0$. Thus the sum is the full trace from $L_0(\zeta_n)$ of the single indicated constant term (equivalently the trace from the base-changed finite étale algebra at $p$). This assertion does not require any one chosen prime above $p$ to have full residue degree.

To compute $\mathcal A_c$, for each of its actual marked terms use $u=\xi Q_{\rm Tate}^{v}$, $0\le v<1$, for the SUM of the three marked torsion points. Its coefficient in the Tate frame is
$$
 E_{1,\rm Tate}^*(u)=
 u\partial_u\log\!\left((1-u)\prod_{j\ge1}
   \frac{(1-Q_{\rm Tate}^j u)(1-Q_{\rm Tate}^j/u)}{(1-Q_{\rm Tate}^j)^2}\right)
   -\tfrac12+v.
$$
This is the completed, periodic zeta normalization (the logarithmic derivative changes by $-1$ under $u\mapsto Q_{\rm Tate}u$); the trigonometric term is $(u+1)/(2(u-1))$ at $v=0$. Multiply by the unchanged $w_d(T)J_s(X_s)J_\ell(X_\ell)$ and sum. The Tate $E_4,E_6$ have constant term one and respective higher coefficients $240\sigma_3(j),-504\sigma_5(j)$. All these expansions and (2) use only units for denominator inversion at $p$.

For an explicit cutoff put $N_0=(n^2-3)/2$, $w=nw_0$ and
$$
 K=\left\lceil nk_\beta+2|T'|N_0(nk_0+w/2)\right\rceil .
$$
At a cusp above $c_0$ each numerator of (1) has order exactly $-nk_0$, with the fixed old principal coefficient as a unit; each possible denominator has order between zero and $w/2$ and unit leading coefficient by (2). $\beta$ has pole order $nk_\beta$ and $\mathcal A,E_4^2/E_6$ are regular. It suffices to know each regular factor, or each Laurent factor after extracting its displayed leading monomial, modulo $z^{K+1}$. Equivalently the input Tate expansions through raw degree $K+w+nk_0+nk_\beta+1$ suffice before multiplication and inversion. There is no division by $p$ or by a torus order. Every root-of-unity monomial in a cyclotomic expression for the resulting coefficient can be traced by $c_n(j)=c_s(j)c_\ell(j)$, where $c_q(j)=q-1$ for $q\mid j$ and $-1$ otherwise. Roots of unity in old coefficients stay fixed. The unit leading factors of (1) and the fact that each of these individual Ramanujan sums is a $p$-unit leave open cancellation in the specified constant term and its trace.

**The first coefficient distinguishing the two independent local orientations.** At the arithmetic cusp choose $P_{x+iy}$ represented by $u=\zeta_n^y Q_{\rm Tate}^{x/n}$ and let $t=Q_{\rm Tate}^{1/n}$. Changes of determinant are allowed in its construction on $X$. Denote the matrix of level multiplication by $i$ by $J$. Put $\kappa=-1\bmod s,\ +1\bmod\ell$. The cyclotomic involution $\sigma:\zeta_n\mapsto\zeta_n^\kappa$ fixes all old coefficients and may be taken to fix the formal parameter $z$. It sends $J$ to $\kappa J$ on the Tate basis. It changes $\mathcal A$ to $-\mathcal A\bmod m$, by conjugation of the $s$-label alone. Simultaneous conjugation sends both angles to their negatives and fixes $\mathcal A$ and $\Lambda$. Thus only $(\Lambda_J-\Lambda_{\kappa J})/2$ contributes to the arithmetic trace. This is an assertion about the specified two angular weights.

Here is the leading term of this difference at $c_0$. Define $F_n(X)=\prod_{b\in(E[n]\setminus 0)/\pm}(X-x(b))$. Let $Z$ range through the points whose two local vectors at $s,\ell$ are both nonzero; write $N$ for their number. Multiplication by $h\in T'$ moves the first basis vector simply transitively through this set, with second vector $JZ$. Expanding (1) gives exactly
$$
 \Lambda_J =
 \left(\prod_Z \frac{F_n(a_0-x(Z))}{F_n'(x(Z))}\right)^2
 \left(\prod_Z (a_0-x(Z)-x(JZ))\right)^{-2}.                  \tag{4}
$$
The first product is independent of the level orientation. Set $h=1/a_0$ and $X_J=\prod_Z(1-h(x(Z)+x(JZ)))$. The linear coefficient of $X_J$ is independent of $J$. By the quadratic elementary-symmetric identity the difference of the $h^2$ coefficients of $X_J$ and $X_{\kappa J}$ is
$$
 -\sum_Z\big(x(Z)x(JZ)-x(Z)x(\kappa JZ)\big).
$$
The coefficients at $t^0$ in these polynomials in $h$ agree at every degree. At $t=0$, $x(Z)$ is $1/12$ except when the vertical coordinate is zero. The exceptional sets for $Z$ and $JZ$ (or $\kappa JZ$) are disjoint for these primitive $Z$, and the horizontal exceptions in each set run through all primitive horizontal points.

Write $f(u)=u/(1-u)^2$. To find the $t^1$ coefficient in the displayed sum subtract from every $x$ its common constant series $1/12-2\sum_{j\ge1}jQ_{\rm Tate}^j/(1-Q_{\rm Tate}^j)$; this leaves the difference unchanged. Two nonhorizontal factors have product of positive orders at least two. When $Z$ is horizontal and $\kappa JZ$ has vertical exponent $\pm1$, the only two terms have $Z$-label $\pm i\kappa$, each with product coefficient $f(\zeta_n^\kappa)$. When $\kappa JZ$ is horizontal and $Z$ has vertical exponent $\pm1$, the two terms have labels $\pm1$, with the same coefficient. These four contributions for $\kappa=1$ give $4 f(\zeta_n)$. Formula (4) consequently yields, writing $h=h_*z^{nk_0}+\cdots$, the first nonzero coefficient
$$
 \frac{\Lambda_J-\Lambda_{\kappa J}}{\Lambda_J}
 = 8 h_*^2\big(f(\zeta_n)-f(\zeta_n^\kappa)\big)
             z^{2nk_0+w_0}+O(z^{2nk_0+w_0+1}).                  \tag{5}
$$
Indeed the terms of $h$-degree at least three in the relative difference have $t$-order at least one as well. The coefficient in (5) is a unit: $h_*$ is an old unit away from the fixed exclusions, and the difference formula in (2) applies to the two distinct sign classes of $\zeta_n$ and $\zeta_n^\kappa$. Thus the specific norm in (3) genuinely distinguishes the two local orientations already at its first such coefficient. The constant term required by (3) involves higher coefficients, the old factor and the original signed angular section.

**The first term paired with the true angles.** For this calculation take $M=4d$, an old full-level cusp, and $w_0=M$. Write its old Tate argument for $T$ as $\zeta_M^{u_T}Q_{\rm Tate}^{v_T/M}$. Choose compatible primitive roots $\zeta_q=\zeta_n^{n/q}$. At the auxiliary Tate cusp just used define
$$
 B_{d,n}=-2\sum_{v_T=n^{-1}\bmod M} w_d(T)\zeta_M^{u_T},\qquad
 X_q=\sum_{e\bmod q}J_q(1+ie)\zeta_q^{\, (M n/q)^{-1}e}\quad(q=s,\ell).
$$
The inverses preceding $e$ are modulo $q$. One has $[z^0]\mathcal A=0$ and $[z]\mathcal A=B_{d,n}X_sX_\ell$ modulo $m$. In fact all horizontal auxiliary points have weight $J_q(i)=0$. In a nonzero vertical row, summing over the horizontal coordinate gives zero because $J_q(1+ie)$ changes sign under $e\mapsto-e$. The constant term of the Tate logarithmic derivative in such a row depends only on the total vertical coordinate. Its possible exceptional value when the latter is zero requires all three vertical coordinates zero by CRT. For exponent one the two contributions are the first terms $-u$ and $Q_{\rm Tate}/u$ from the product formula. Negating all three marked points interchanges them and changes $w_d$ by $-1$ while preserving each projective angle. For the positive vertical exponent the CRT condition is $v_T=n^{-1}\bmod M$ and the auxiliary vertical exponents are $(M n/q)^{-1}\bmod q$. Reindex their independent horizontal coordinates to obtain the asserted coefficient. This computation permits zero old slices; it does not require a nonvanishing assumption on $B_{d,n}$.

Pairing this coefficient with (5) gives the following exact arithmetic expression in the two original projective logarithms:
$$
 \operatorname{Tr}_{L_0(\zeta_n)/L_0}
 \big[X_sX_\ell(f(\zeta_n)-f(\zeta_n^\kappa))\big]
 =
 \sum_{j=0}^{n-1}j(n-j)\,J_s(1+iMj) J_\ell(1+iMj)
 \pmod m .                                                        \tag{6}
$$
Indeed $\sigma$ negates $X_s$ and fixes $X_\ell$. The left side is twice the trace with $f(\zeta_n)$ alone. For $D>1$ and $0\le b<D$, one has
$$
 \sum_{r=1}^{D-1} f(\zeta_D^r)\zeta_D^{rb}
   =b(D-b)/2-(D^2-1)/12 .
$$
The second difference in $b$ follows from $(u+u^{-1}-2)f(u)=1$; the constant follows since its average over $b$ is zero. The identity also gives zero at $D=1$. Möbius inversion over $D\mid n$ restricts to primitive $n$-th roots in the trace. Terms depending on one local coordinate alone die by the separate odd angular sums, as does the constant. The surviving exponent $j$ satisfies $Mj\equiv e_q\bmod q$ for both independently summed slopes. This proves (6), with no Gauss factors divided out.

More explicitly put $T=2|T'|N_0nk_0+2\sum_Z\operatorname{ord}_z F_n'(x(Z))$ and let $\lambda_*$ be the leading coefficient of $\Lambda_J$ at order $-T$. The symmetric products in (4) show that $\lambda_*$ is fixed by this local cyclotomic Galois group, since at leading order each numerator uses only the old principal coefficient and the denominator product uses all primitive $Z$. It is a $p$-unit by (2). If $\beta_*$ is the old leading coefficient of $\beta$ in the same parameter, the coefficient in the trace of the full integrand of (3) at its first possible order
$$
 e_0=-nk_\beta-T+2nk_0+M+1
$$
is $4\beta_*\lambda_* h_*^2 B_{d,n}$ times the right side of (6). The factor four incorporates projection onto the $\sigma$-anti-invariant part. All lower coefficients vanish after the trace. This statement uses the Galois-compatible formal parameter at the indicated Tate representative. One has $e_0<0$: $T\ge2|T'|N_0nk_0$, and for the allowed $n$ this exceeds $2nk_0+M+1$. In this construction $\beta$ must have a pole, by its negative degree and nonzero marked value; $a_0$ must also have one, since it is nonzero and its zero divisor contains $D_0$ of degree $6\deg\omega$. Changing their allowed old principal parts cannot place the exponent $e_0$ at zero. Formula (6) evaluates the first possible signed coefficient. The original scalar in (3) requires the coefficient at exponent zero.
