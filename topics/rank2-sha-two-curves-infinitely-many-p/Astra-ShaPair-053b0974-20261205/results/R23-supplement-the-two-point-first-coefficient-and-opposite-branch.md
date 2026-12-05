# R23 supplement. The first coefficient of the two-point ratio and the opposite CM branch

This is a first-order comparison for [R23](R23-original-angular-order-from-two-fixed-old-cm-evaluations.md), commit c3149a37543e7c655c39865824cc2c490d7936ce, using the original form and angular word of [R18](R18-fixed-gaussian-definite-form-and-original-first-toric-residue.md). The element on its right remains the original full angular first moment. No new nonvanishing or success prime is asserted.

## Normalizations

Work on the R18 regular ray with the additional condition that the two residual arithmetic roots of its fixed \(\Pi\) at \(Q\) be distinct. In the notation for the original \(E_1\) roots this is \(r\notin\{1,-1,i,-i\}\). In the fixed good residue field \(k\) write \(a,b\) for the two roots of the \(\Pi\)-polynomial, with \(a\) the limiting \(U_Q\)-root of the R23 numerator packet and \(b\) the other root. Set \(\chi=\chi_{73}(Q)=-1\), so \(ab=Q\chi=\chi\) in \(k\). We use the unnormalized positive Hecke operator (the \(Q\) forward neighbors), and the simultaneous choice of Gaussian place and apartment axis in R23. In the quotient of the group algebra to \(A=k[h]/h^2\) write the original one-sided unit character as \(\nu(u)=1+h\ell(u)\). Thus evaluating the original \(H_Q\) at this angular character gives \(h m\), where \(m=\sum_w\ell(w)H_Q[w]\); relabeling the character inversely negates both derivatives. Write \(\Phi\) for exactly the R18 integral spherical-at-\(Q\) form. Choose a fixed reference form \(\Phi_3\) and fix the old dyadic operator \(D\) so that \(D\Phi_3=\Phi\) in the common definite realization of \(\Pi\). At 3 both are taken before the neighbor translate. Put \(X=1\), and \(Y=g_3\), with the distinguished \(Q\)-Iwahori edge implicit when these evaluate an edge form. The fixed scalar \(\Phi_3(1)\ne0\) follows from the old reference torus period at the trivial character (R23). Exclude its nonunit places.

With these normalizations the coefficient of \(h\) of the pointed ratio defined by R23 satisfies
\[
            [h]\,{\cal Z}
           =\frac{m}{(a+b)\,\Phi_3(1)}.                         \tag{1}
\]
The sign convention uses the action of a torus element \(\operatorname{diag}(w,1)\) on a reference off-axis line of slope 1 by multiplication by \(w\). A different initial off-axis line adds a constant to the logarithm and has no effect by the vanishing of the augmentation. The denominator \(a+b\) can vanish on this \(\chi=-1\) ray only if \(a=-b\) and \(a^2=1\), excluded. This formula uses the particular vector scalings at 2; scaling the numerator or reference changes the two sides in the prescribed manner.

## The two eigensections in one first-order space

Keep the R23 torus character \(\Omega_1=\eta(\theta^c)^{-1}\) and consider both \({\rm AI}(\rho\xi\theta)\) and \({\rm AI}(\rho\xi\theta^c)\). Their rational central character, all the fixed old types and their right \(K_0(Q)\)-type \(\vartheta(d)\) agree. Their limiting \(U_Q\)-eigenvalues are the respective unramified arithmetic inducing roots \(a,b\); the unramified branch swaps when the conductor is moved to the conjugate Gaussian prime. This follows from the unramified-branch geometric Kirillov newvector of R23, or from the \(Q\)-neighbor sum on the one-ramified-branch new line. For the companion, base change with the *same* \(\Omega_1\) gives the constant factor \(L(E_{219},1)=0\) and the other primitive factor \(L_K(1/2,\rho\tau_3\gamma^{-1})\). In particular Waldspurger gives zero for its torus period for every character. The unit types and the order-three-neighbor class count are the same as R23, so this is the identical old numerator *evaluation*, at the very same place \(Y\). It is zero for every normalization of this companion vector.

Twist both packets by the rational Dirichlet character \(\vartheta^{-1/2}\circ\det\). The square root is in the group of \(p\)-power characters. This leaves central character \(\chi_{73}\) fixed, replaces the two Gaussian inducing deformations by \(\gamma^{1/2},\gamma^{-1/2}\), and changes the common torus character to \(\eta\gamma^{1/2}\) (with the extra old \(\tau_3\) for the reference). The local \(\gamma\)'s at 2 and 3 are identically trivial. Thus the old dyadic map and both 3 types may be fixed throughout. At 73 the fixed right unit type is unchanged although unramified Hecke parameters can vary. Twisting multiplies a fixed point evaluation by a unit of augmentation one, immaterial for the derivative of its vanishing special value. The balanced compact type at \(Q\) is \(\nu(d/\sqrt{\det})\) on \(K_0(Q)\). The square roots here and below are on character values; no square root in \(\mathbb F_Q^\times\) has been chosen. The nonbacktracking double coset on this compact type is the twist of the one in R23, up to its normalization by the value on the translating uniformizer, a unit with augmentation one. Even changing that normalization will give zero added row contribution below.

Take the module of definite forms with the old finite right types, fixed central character, and this \(A\)-valued \(Q\)-Iwahori character. It is free over \(A\): there are finitely many double classes, and their finite-mod-center stabilizers have orders prime to the large study \(p\) (finite-order projective elements of a rational quaternion group have only the fixed possible orders). An old stabilizer obstruction with residual sign different from one kills its summand; on the remaining stabilizers the pro-\(p\) character is trivial, being of order prime to \(p\) there. The same observation applies to fixed type projectors after excluding their fixed denominators. These modules are reductions of the actual definite form spaces at the \(p\)-power characters. Choose a primitive integral eigenvector at each branch (the simultaneous one-dimensional Hecke system and all equations are over an unramified coefficient extension with \(\zeta_p\), as in R23). Its residual vector is nonzero. Below we show that its residual eigenspace has dimension one. This allows the normalizations used in the calculation by residue-field units. Reduction from the primitive character to \(A\) is the homomorphism \(\zeta_p\mapsto1+h\) over the good residue field. The fixed ordinary word \(H_Q\) and the R23 element \({\cal Z}\) have zero augmentation. Their coefficients in \(h\) equal those of the corresponding primitive-character reductions.

## Old vertices, edges and a fixed-level separator

Write \(s,t\) for source and target pullback from the old vertex space into the trivial-character edge space, \(W\) for reverse orientation and \(F\) for the positive nonbacktracking \(U_Q\) there. Arithmetic central right translation by \(Q\) acts by \(\chi\). Directly listing the outgoing edges, including the single reversed edge only in the complete star, gives
\[
 Ws=t,\quad Wt=\chi s,\quad W^2=\chi,\quad Fs=Qt,\quad
 Ft=tT_Q-\chi s,\quad F+W=t\,s^\dagger.                       \tag{2}
\]
Here \(s^\dagger\) is the unnormalized sum over the \(Q+1\) outgoing directions of the star; stabilizers are retained by counting directions before taking the quotient. Thus \(F^2-\chi=F(F+W)-(F+W)W\) has image in the two old pullbacks. For \(x=a,b\) put \(u_x=t\Phi-(\chi/x)s\Phi\); (2) gives \(Fu_x=xu_x\).

Identify the distinguished axis as the edge from \(O^2\) to \(Oe_1+QOe_2\). Choose the generator of the Gaussian ideal carrying this source to target. Its reduction mod 3 has norm \(Q\equiv1\pmod3\), hence lies in \(\ker(N_{\mathbb F_9/\mathbb F_3})=\mu_4\); multiplying by a Gaussian unit makes this generator \(1\bmod3\). It fixes the particular old 3 neighbor, including the determinant sign of its twisted compact. The remaining local parts are torus units at 73 and compact at the unmarked primes, and the old full toric line at 2. Left invariance gives, for any vertex form \(v\) of these old types,
\[
    \ell_Y s v=\ell_{Y,V}v,\qquad
    \ell_Y t v=\varepsilon\,\ell_{Y,V}v,\qquad \varepsilon\in\{1,-1\}.
                                                                  \tag{3}
\]
Here \(\ell_Y\) evaluates at the distinguished edge, while \(\ell_{Y,V}\) evaluates at its source vertex. The sign is the product of the fixed quadratic torus factors: R18 defines the quadratic character \(\eta((z))=(z\bmod\lambda_{73}/73)\), and Gaussian units are squares modulo 73. Thus this is an actual sign, not a choice of a square root of a Hecke eigenvalue. On the reference vertex and reference dyadic line the sign is the same: its extra torus character is \(\tau_3=\chi_{-3}\circ N\), with value \(\chi_{-3}(Q)=1\); the choice \(1\bmod3\) preserves also the spherical reference. Since \(L(E_{219},1)=0\), the old numerator point \(\ell_{Y,V}\Phi\) vanishes by its two-equal-term class count. In particular the values of \(\Phi\) on both apartment neighbors of this vertex vanish, and \(\ell_Y u_a=\ell_Y u_b=0\).

At the fixed old level choose a fixed polynomial \(e\) in Hecke operators prime to all old levels which projects onto the \(\Pi\) line. Indeed there are finitely many other characteristic-zero old systems, separated by multiplicity one, and finitely many operators distinguish them; polynomial interpolation after a fixed denominator yields this selector. Enlarge the finite exceptions for that denominator and the old eigenspace lattice. Exclude its fixed witness primes from \(Q\). Apply the same polynomial upstairs in the diamond deformation and write \(e(h)=e_0+h e_1,\ U(h)=F+hL\) in chosen bases. Away operators commute with \(U(h)\); at specialization they also commute with \(W,s,t,s^\dagger\), in the natural intertwining sense. By (2)–(3),
\[
 \ell_Ye_0(F+W)=0,\qquad\ell_Ye_0(F^2-\chi)=0.
\]
For \(x\ne x'\) the operator \(e_0(F^2-\chi)(F-x')/[(x^2-\chi)(x-x')]\) has image the single old \(x\)-line and acts on it by one. In fact its image is old, \(e_0\) selects the old \(\Pi\)-part and the last factor selects the simple root. Thus the actual residual eigenspace with these eigenvalues is that line, even in the full edge space. Both \(u_x\) are nonzero, since the reference \(\Phi_3\) axis evaluates to \((\varepsilon-\chi/x)\Phi_3(1)\ne0\), and the fixed dyadic transfer between the one-dimensional \(\Pi\) types is an integral isomorphism on this old isotypic component outside the fixed bad primes. No nonexistence of congruences at raised levels was needed.

## The differentiated projector, including all fixed Hecke terms

For either branch normalize its integral section to reduce to \(u_x\); let \(B_x\) be the linear numerator evaluation of that section. Changing the lift by a scalar \(1+ch\) leaves this number unchanged. Evaluation at a fixed adelic point is a single coordinate times a type scalar, so its coordinate derivative on \(u_x\) is zero by \(\ell_Yu_x=0\), in any local frame. We have \(B_b=0\) by the companion vanishing, while \(B_a\) is the numerator derivative before the factor 2.

Apply \(e(h)(U(h)^2-\chi)(U(h)-x')/[(x^2-\chi)(x-x')]\) to the chosen section. On it the result is a scalar multiple whose constant term is one; its scalar derivative times the base evaluation is zero. The specialization of this projector has zero \(\ell_Y\)-evaluation on the entire edge space. The product rule therefore gives
\[
 B_x=\ell_Ye_1u_x+(x^2-\chi)^{-1}\ell_Ye_0(F+x)Lu_x.
\]
Use \(\ell_Ye_0(F+W)=0\) and the differentiated commutation relation \(e_0Lu_x=Lu_x+(F-x)e_1u_x\). The exact identity
\((x^2-\chi)+(x-W)(F-x)=(x-W)(F+W)\) gives
\[
 B_x=\frac{1}{x^2-\chi}\ell_Y(x-W)
       \{Lu_x+(F+W)e_1u_x\}.                               \tag{4}
\]
All terms of the fixed away operators' derivatives, including components outside their original eigenline, occur here.

We describe a balanced coordinate system in which \(s^\dagger e_1s=0\) on all old vertex vectors. At each vertex identify the \(Q+1\) directions with \(\mathbb P^1(\mathbb F_Q)\). Put \(t_w=(w,1)\), \(t_\infty=(1,0)\) and write \(g t_w=\kappa_g(w)t_{gw}\). The transport of the right compact character is
\[
      q(g,w)=\nu(\det g)^{1/2}/\nu(\kappa_g(w)).
\]
The product of all the \(\kappa_g(w)\) is \(\det g\): it is a multiplicative character of \({\rm GL}_2(\mathbb F_Q)\), trivial on elementary unipotents (their orders are \(Q\), coprime to \(Q-1\)), and on a diagonal matrix with entries \(c,d\) it is \(cd^Q=cd\). Consequently \(\prod_w q(g,w)=\nu(\det g)^{(Q-1)/2}=1\) as \(p\mid(Q-1)/2\); in particular its logarithmic sum is zero. These formulas hold for any transport between two source-vertex charts. If a vertex has finite projective stabilizer \(\Gamma\), choose chart scales making the \(h\)-part of the \(\Gamma\)-action trivial, by averaging the additive cocycle \([h]q(g,w)\) over \(g\in\Gamma\). The scale function has zero sum over \(w\) because every term in that average does; scalar matrices have trivial balanced character. This handles vertex stabilizers without changing the zero-sum identity even for transports to different vertex charts.

Every fixed away Hecke correspondence can be enumerated first on vertices. Over each such step the induced map on its full \(Q\)-star is a projectivity with the preceding balanced transport (possibly its inverse, with the same zero sum). Additional fixed old-type matrices do not depend on the star direction. Thus \(s^\dagger T'_m s=0\) operatorially in these charts. The same is true for an away Hecke polynomial by the product rule, since each specialized factor separately commutes with the old pullbacks and their adjoints. Any scalar varying normalization of \(T_m\) under a global twist can equivalently be left outside that formula: it gives a polynomial in ordinary Hecke operators on \(s\Phi\), hence a multiple of \(\Phi\) after old pushdown, annihilated by \(\ell_{Y,V}\). In particular \(\ell_{Y,V}s^\dagger e_1s\Phi=0\).

Put \(d_x=(x\varepsilon-\chi)/(x^2-\chi)\). By (2)–(3), the contribution of \(e_1\) to \(B_x/d_x\) is
\(\ell_{Y,V}s^\dagger e_1t\Phi-(\chi/x)\ell_{Y,V}s^\dagger e_1s\Phi\).
The undetermined first summand, including the complete contribution of all off-eigenlines, is identical in the two branches; it disappears only on subtracting the two genuine equations. The second summand has just been evaluated. In the two \(L\)-terms of (4) the multiple of \(s\Phi\) vanishes: the source values at the two possible central vertices are both zero, so each summand of the differentiated transition applied there to \(s\Phi\) is zero. Writing \(A_0=\ell_Y L t\Phi,\ A_\infty=\ell_Y W L t\Phi\) now gives
\[
 \frac{B_a}{d_a}
  =\frac{(b-a)(\chi A_0-\varepsilon A_\infty)}
           {(a\varepsilon-\chi)(b\varepsilon-\chi)}.           \tag{5}
\]
This deduction used no identification of \(U'_Q\) with an integral old local test in the fixed representation.

## The two incoming directions of the same star

Translate the target of the distinguished edge to its source with the Gaussian element used for (3). In the lattice \(Oe_1+QOe_2\), the preceding vertex becomes the opposite direction 0 after this translation, since \(\operatorname{diag}(1,Q)^{-1}O^2\) is homothetic to \(QOe_1+Oe_2\). Unit factors in the chosen prime preserve these two axes. The ordinary reverse row has incoming axis \(\infty\) at the original source. Thus \(A_0,A_\infty\) involve the *same* outgoing star after translation; the old source factors are respectively \(\varepsilon,\chi\). These factors can also be read from \(\ell_Yt=\varepsilon\ell_{Y,V}\), \(\ell_YWt=\chi\ell_{Y,V}\) by applying the undifferentiated transitions to supported outgoing directions. Quadratic old factors and any unramified twists are independent of direction since the non-\(Q\) argument is unchanged up to the same fixed old type. A change in an incoming row trivialization multiplies its base row by one scalar; the associated extra derivative is zero since the undifferentiated sum is zero. Indeed the sum over the full star is \(T_Q\Phi(Y)=0\) and both apartment values vanish; omitting either axis leaves the same zero sum.

For explicit verification of the relative derivative, choose matrices \(k_w\) of determinant one with first column \(t_w\). In an outgoing edge chart \(g k_w=k_{gw}i\) has compact character \(q(g,w)\). In an incoming (reversed) chart the diagonal entries on its Iwahori are interchanged; hence its residual-balanced multiplier is \(q(g,v)^{-1}\). If \(C(v,w)\) is the nonbacktracking weight on an incoming direction \(v\) followed by outgoing direction \(w\ne v\), left covariance of the operator gives
\[
    C(gv,gw)=q(g,v)q(g,w)C(v,w).
\]
Since \({\rm GL}_2(\mathbb F_Q)\) is transitive on ordered distinct directions and
\(\det(t_{gv},t_{gw})=\det(g)\det(t_v,t_w)/(\kappa_g(v)\kappa_g(w))\), its kernel in these star charts is a common scalar times \(\nu(\det(t_v,t_w))\). The scalar has base value one by the positive \(U_Q\) convention. In global frames individual incoming and outgoing frame multipliers can occur. The outgoing multiplier for a given direction is the same in the two incoming rows and cancels in their difference; the derivative of an incoming multiplier has the vanishing row sum just proved. This computation may therefore be carried out in the local \(k_w\) charts even if the globally balanced charts in the preceding paragraph are different.

Taking the row \(v=0\) minus the row \(v=\infty\) on \(w\in\mathbb F_Q^\times\) gives the logarithm of \(\det(t_0,t_w)/\det(t_\infty,t_w)=-w\), equal to \(\ell(w)\). The two omitted apartment values of \(\Phi\) individually vanish. Restoring the old source factors therefore gives
\[
   \chi A_0-\varepsilon A_\infty
     =\chi\varepsilon\sum_{w\in\mathbb F_Q^\times}
           \ell(w)\Phi(Y\,g_{Q,w})
     =\tfrac12\chi\varepsilon m.                              \tag{6}
\]
Here \(g_{Q,w}\) carries the vertex to the neighbor of slope \(w\). For the last equality, recall the exact R18 class set \((\mathbb F_9^\times/\mathbb F_3^\times)\times\mathbb F_Q^\times\) modulo the global-unit subgroup of order two. Taking the four 3-representatives \((1+i)^j\), and multiplying on the left by \((1+i)^{-j}\), transfers their change into the angular variable by a power of \(i\), with the full old \(\eta\) factors canceled by the torus type. All four have the same sum because \(\ell(i)=0\); dividing by the global-unit multiplicity two gives exactly the factor two in \(m\). This is the same original word and old neighbor as in the four-square supplement of R18.

Since \(a^2-\chi=a(a-b)\), (5)–(6) give \(B_a=\varepsilon m/[2(a-\varepsilon)]\). To normalize back to \(Z=P_1/P_3\), take the R23 reference packet reducing to \(t\Phi_3-bs\Phi_3\), and apply its common fixed dyadic operator to obtain the primitive numerator section reducing to \(u_a\); at 3 retain its prescribed old neighbor. The reference has base value \((\varepsilon-b)\Phi_3(1)\), a unit. Its derivative does not enter the derivative of the ratio because its numerator base value vanishes. Its numerator is \(2B_a\) by the original class count. Finally
\[
   (a-\varepsilon)(\varepsilon-b)
     =-(ab-\varepsilon(a+b)+1)=\varepsilon(a+b)
\]
since \(ab=-1,\ \varepsilon^2=1\). This proves (1). All denominators in this proof are units on the stated non-scalar regular ray after a fixed finite set of study primes. In particular \(x^2-\chi=x(x-x')\) uses the distinct-root condition, and \(x\varepsilon-\chi\ne0\) uses \(x\ne\pm1\). We do not extend the argument by cancellation of these divisors on the scalar locus.

The directional \(U'_Q\) acts on a nonconstant compact-character extension; it was never asserted to belong to the ideal of tests on the fixed representation in #84 R26. The two companion rows cancel all common deformation terms and leave its *actual* original first moment. Formula (1) does not supply an independently controllable Kummer logarithm.

