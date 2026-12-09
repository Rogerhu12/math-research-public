# A local comparison with the actual donor class and a two-place global lifting problem

Let \(K=\mathbf Q(i)\). Use \(E_j:y^2=x^3-j^2x\), the two pairs of integers \((d,b)=(137,411),(219,73)\), and the actual rank-zero donor classes of R247. Use a sufficiently large split study prime. Whenever an actual BSV class is used, impose all the hypotheses of R247: in particular \(p\equiv1\bmod12\) and an allowed auxiliary \(t\) with \((t/p)=-1\), with the two regular weight-one stabilizations and their specified sign choices. The module and ordinary Bockstein assertions about a single target, before comparison with an actual BSV class, apply under the ordinary split hypotheses of R243–248. Write \(R=\widehat{\mathbf Z_p[[\Gamma]]_{(T)}}=\mathbf Q_p[[T]]\), where \(\Gamma\) is the anticyclotomic \(\mathbf Z_p\)-quotient of \(G_K\) and \(T=\gamma-1\). Finite coefficient extensions of \(\mathbf Q_p\) in R247 can be made in every module in an equation; they preserve its elementary exponents, solvability and dimensions after scalar extension. We fix such a common field and the indicated \(T\)-orientation. All integrality assertions in this note are at \((T)\).

On the BSV ray the donor representation in R247 on the two rows is
\[
 V_b(T)=\operatorname{Ind}_{K}^{\mathbf Q}(\psi_1^c\chi_b\Xi_T),
 \qquad \Xi_T((z))=[z/\bar z],
\]
in its unitary-component convention at the old primes and its actual weight-two Galois normalization. Here \(\chi_j\) denotes the rational quadratic twisting character restricted to \(G_K\). Indeed \(\psi'^c\epsilon=\psi_1^c\chi_b\) for R247's respective \(\epsilon=e_{137}^{-1},e_{73}\), yielding \(b=411,73\). Define \(V_d(T)\) by the same displayed induction with \(d\) in place of \(b\). This last representation is the independently defined single-component Shapiro family of R248. If the full BSV quartet is used, its reflected companion can carry \(T^\iota=(1+T)^{-1}-1\). We retain the donor's actual variable and choose the Shapiro convention on the target, as permitted by R248. Inversion takes each augmentation ideal \((T)^j\) to itself; this choice makes no identification of the two full BSV summands over the identity on \(R\).

Write \(X_d=H_f^2(V_d(T))\) for the completed usual degree-two group, identified with the module of R244 and R248 in this convention. Write \(H_s=H^1_{\mathrm{rel}}(\mathbf Q,V_s(T))\) for \(s=b,d\), where at \(p\) both local lines are allowed, and all conditions away from \(p\) are the unchanged ones. Let
\[
 h_d=\operatorname{ord}_T\Theta_d-1,\qquad
 \zeta_b=Z_d/T\in H_b .
\]
The subscript on \(\Theta_d\) indicates the original row, equivalently the corresponding \(\lambda\) of R195. R247 gives \(H_b\) free of rank one, a singular localization isomorphism at \(p\), and \(\zeta_b=T^{h_d}u_b e_b\) for each choice of basis \(e_b\), where \(u_b\in R^\times\). R243–244 identify \(h_d=0\) with finiteness of the full usual \(p\)-primary group of \(E_d/\mathbf Q\). In particular a nonzero specialization of \(\zeta_b\) is not assumed.

## The two full local lines and the Poitou–Tate map

At \(p\) the induced representation decomposes as its ordinary \(J^+\) and opposite \(J^-\) characters. Their centered specializations are respectively the formal and étale characters. The whole local cohomology is
\[
             H^1(\mathbf Q_p,V_s(T))=L_s^+\oplus L_s^-,
        \qquad L_s^\pm=H^1(\mathbf Q_p,J_s^\pm).
\]
Each summand is free of rank one and reduces to the corresponding ground line. Indeed the residual characteristic-zero \(H^0,H^2\) of each character vanish since the unit Frobenius root is not one and the two characters are Tate dual. Local duality, base change and the degree-one Euler characteristic give the assertion for the completed germs, equivalently by representing the perfect local complex over the DVR and reducing modulo \(T\). The usual local condition is \(L_s^+\); at the center this is the Kummer line and the singular quotient is the étale line. R248 checked the complete local error terms, with usual Kummer at every finite layer. Since \(p\equiv1\bmod12\), the twist by \(3\) is trivial over \(\mathbf Q_p\). A fixed local square root, compatibly on both summands, therefore identifies \(J_b^\pm\) with \(J_d^\pm\) on the full \(T\)-family. A different choice of sign changes the resulting maps by a unit. Put \(B=L_b^-=L_d^-\) under this identification.

For the target use the exact cohomology sequence for replacing its local condition at \(p\) by the full complex. Its connecting map is
\[
         B\xrightarrow{\delta_d} H_f^2(V_d(T))=X_d,\qquad
         \ker\delta_d=\operatorname{pr}_{-}\operatorname{loc}_p H_d. \tag{1}
\]
Here \(H_f^1(V_d(T))=0\). To check it, the ordinary complex is self-dual by the perfect wedge pairing in R248. Over the fraction field its \(H_f^2\) is zero by torsion, and degree-one cohomology is dual to degree two, so its rank is zero. At the center \(H_f^0(V_d(0))=0\), since the ground representation has no invariants. The sequence for multiplication by \(T\) gives \(H_f^1(V_d(T))[T]=0\); hence this torsion module vanishes. This proves injectivity of singular localization on \(H_d\). The right side of (1) is a full-rank sublattice of \(B\), as \(X_d\) is torsion. The relative group is consequently free of rank one.

The whole relaxed localization is pure \(L_d^-\). To see this without asserting a global lift of a quaternionic vector, use (3) of R248 on the actual induced representation. The local cup form on \(H^1(\mathbf Q_p,V_d(T))\) is **symmetric**: sign \(-1\) from degree one and sign \(-1\) from the alternating coefficient pairing cancel. The pairing is zero on each individual line, the cross-pairing is perfect by local duality and the local freeness just proved, and 2 is invertible. The self-cup of a relaxed global class has local invariant zero at \(p\): its sum of local invariants is zero by reciprocity, and each other contribution vanishes by the self-orthogonal local condition. If its coordinates in \(L_d^+,L_d^-\) are \(x,y\), this says \(2\langle x,y\rangle=0\). A nonzero global class has \(y\ne0\) by the injection in (1), so \(x=0\) over the DVR. This argument also applies to \(H_b\) with R247's singular localization isomorphism. Thus equality of the singular localizations in (1) is equality of the *full* local vectors.

There is a uniquely defined integer \(k_d\) such that \(\operatorname{loc}_p H_d=T^{k_d}B\) in the full plane. Put \(\Phi_d=\delta_d\circ\operatorname{loc}_p:H_b\to X_d\). One has
\[
       k_d=1\quad(h_d=0),\qquad 1\le k_d\le h_d\quad(h_d>0).     \tag{2}
\]
We check both bounds, including the use of an actual Mordell–Weil value. Modulo \(T\) the triangle giving (1) becomes the analogous triangle for the ground representation. Hence, composing with the Mordell–Weil reading of \(X_d/TX_d\), the value on a local generator is, up to the fixed sign of the boundary, its local Tate pairing with the localization of each ground Kummer class. The singular generator is nonzero modulo \(T\). At least one ground non-torsion \(P\in E_d(\mathbf Q)\) has nonzero local Kummer class in the formal line; in fact each such point does, by the logarithm on an open subgroup of \(E_d(\mathbf Q_p)\). Pairing a generator of the opposite line with this nonzero vector gives a nonzero scalar. Equivalently this is the pairing of the local logarithm of \(P\) with the dual exponential of the singular generator. It proves \(k_d\ge1\) without specifying a scalar relating the periods of two different curves. If \(h_d=0\), R244 gives \(X_d=(R/T)^2\), so \(k_d=1\). If \(h_d>0\), R248 gives \(T^{h_d}C_d=0\); it also kills both length-one Mordell–Weil factors. Thus \(T^{h_d}X_d=0\) and \(k_d\le h_d\).

It follows that \(\Phi_d(\zeta_b)\ne0\) if and only if \(\Sha(E_d/\mathbf Q)[p^\infty]\) is finite. When \(h_d>0\), its image vanishes in the entire \(X_d\); when \(h_d=0\), its Mordell–Weil reading is nonzero. In terms of global classes this is the following alternative:
\[
 \exists\, y_d\in H_d:\ 
    \operatorname{loc}_p y_d=\operatorname{loc}_p\zeta_b
 \quad\Longleftrightarrow\quad
              \Sha(E_d/\mathbf Q)[p^\infty]\ \text{is infinite}.     \tag{3}
\]
Such a class is unique. In a primitive basis of \(H_d\) it has order \(h_d-k_d\) in \(T\). The two groups in (3) have different global coefficients, and it is their localizations that are compared through the specified local quadratic isomorphism.

## The primitive target class and the first ordinary Bockstein

 Let \(r\) be a generator of \(H_d\) and \(r_0\) its specialization. Multiplication by \(T\) in the relaxed complex injects \(H_d/TH_d\) into the ground relaxed cohomology. Since \(k_d\ge1\) and the full localization is in \(L_d^-\), the nonzero \(r_0\) is strict at \(p\). Put \(S_0=H_f^1(V_d(0))\). Poitou–Tate duality and base change identify \(S_0=(X_d/TX_d)^*\); \(H_f^3\) vanishes at the center by absence of global invariants of the dual, and the same vanishing holds over \(R\). Since \(H_f^1(V_d(T))=0\), the boundary for multiplication by \(T\) identifies \(S_0\) with \(X_d[T]\). The first ordinary Bockstein \(d_1\) is this boundary followed by \(X_d[T]\to X_d/TX_d\). Its pairing on \(S_0\) is skew: dualize the sequence \(0\to R/T\xrightarrow{T}R/T^2\to R/T\to0\) through the alternating coefficient pairing or use Nekovář, 10.7.9, 11.8.1–2, for the identity involution. Thus \(\ker d_1\) annihilates its image under the ground duality. R244 proves that the restriction of this image to the Mordell–Weil space \(W\) surjects onto \(W^*\). It follows that \(W\cap\ker d_1=0\). This argument uses the restriction map on actual ground Selmer groups; it does not identify two height formulas by convention.

If \(k_d\ge2\), the reduction of \(r\) modulo \(T^2\) has zero negative localization. It is an ordinary lift of \(r_0\), so \(d_1r_0=0\). In this case the actual primitive \(r_0\) therefore gives a nonzero line in the ground rational Tate–Shafarevich quotient. Indeed it lies in the ordinary descent filtration at every level \(j\le k_d\); its exact depth can exceed \(k_d\). If \(k_d=1\), the same boundary in the local-condition triangle computes \(d_1r_0\), up to the sign chosen for that triangle, as \(\delta_{d,0}((\operatorname{loc}_p r/T)|_0)\). Its evaluation on a ground Kummer point \(P\) is the local pairing of that generator with \(\operatorname{loc}_p P\), so it is nonzero for non-torsion \(P\). Thus \(k_d>1\) is incompatible with actual membership of the primitive \(r_0\) in \(W\); no such membership follows from that of a nonprimitive specialization.

## The actual target diagonal class

On the regular BSV ray specified above, take the positive first family with the inverse finite character \(\epsilon^{-1}\) in the marked equations of R247 §§1–3. Its selected \((-++)\) summand has inducing character \(\psi^{\prime c}\epsilon^{-1}\Xi_T=\psi_1^c\chi_d\Xi_T\). In particular its central representation is exactly \(V_p(E_d)\). The class uses the positive family for the opposite old character, not the negative first family for the original one. Write \(Z_E\in H_d\) for this actual global class. The two marked comparison equations and the full local Coleman isomorphism give \(\operatorname{ord}_T(\operatorname{loc}_p Z_E)=h_d+1\); the inverse variable has that same order and all comparison factors are units in \(R\). Thus
\[
       \operatorname{ord}_T(Z_E;H_d)=h_d+1-k_d .
\]
If \(h_d=0\), then \(k_d=1\) and \(Z_E(0)\ne0\); if \(h_d>0\), then \(k_d\le h_d\) and \(Z_E(0)=0\). In the first case the ground usual Selmer equals its Mordell–Weil subspace after rationalizing, and in the second case the specialized class is zero. In both cases it lies in the strict Mordell–Weil line. Relative to a rational basis \(P_1,P_2\), that line is generated by \((\log_E P_2)P_1-(\log_E P_1)P_2\). The individual inclusions do not establish the nonzero scalar multiplying this vector for infinitely many study primes. On the matching local ray one has \(Z_E/T=u(T)y_d\) whenever (3) has a solution, with \(u(T)\) a unit. Its unit may involve \(\Theta_\lambda(T^\iota)/\Theta_\lambda(T)\); it has not been identified with a fixed algebraic scalar.

For clarity, the marked interpolation of the target and donor gives the same vanishing order on their own local Coleman coordinates. At the target the old character is inverted and the coordinate can be composed with \(T^\iota\). The predecessor, old normalization and study Euler factors in R247 are units at this point. In particular both coordinates are basis isomorphisms of the full rank-one local module over \(R\); equality of the orders follows before any quotient of the two power series is formed. At \(T=0\) the local Artin orientation affects only units. This proof does not extend the actual BSV construction to the ordinary branch \(p\equiv5\bmod12\), on which the projective weight-one characters \(t\) and \(\chi_{-3}t\) cannot both have the regular inert sign in this construction.

## Fixed good auxiliary primes at the augmentation

Fix one prime \(q\nmid p\,2\cdot3\cdot73\cdot137\). At the ground specialization the two Frobenius eigenvalues of the good weight-two elliptic representation have complex absolute value \(\sqrt q\). Neither is \(1\) or \(q\). The unramified local cohomology has degree-one quotient by \(\operatorname{Frob}_q-1\), and its singular line or plane is the invariant space on the Tate twist by \(-1\). Both groups vanish over characteristic zero. Equivalently the whole local Galois complex is acyclic by unramified inflation–restriction and local duality. In the completed family \(V_d(T)\) the local complex is perfect, the center is acyclic, and derived Nakayama gives the same conclusion over \(R\). This also holds after adjoining finitely many such fixed good auxiliary primes one at a time. Thus replacing a usual condition there by the full local condition supplies no new factor in (1) at the augmentation. Finite-flat auxiliary conditions on varying \(q\) at finite \(p^n\) can carry information whose characteristic-zero specialization has vanished; this fixed-prime argument supplies no uniform passage from such classes to a primitive global \(r\).

## One two-place problem for both original curves

Now also require the study prime to split completely in
\[
             L=K(\sqrt3,\sqrt{10001}),\qquad 10001=73\cdot137 .
\]
Retain the R247 condition \((t/p)=-1\). One may, for example, fix \(t=89\), the first auxiliary choice of R247. Its square class is independent of \(-1,3,10001\) since it is ramified at 89. Thus Chebotarev gives the fixed density \(1/16\) for completely split \(L\) and \((89/p)=-1\); both opposite marked positive-family classes are regular there, after deleting the fixed finite exceptional set. Write \(\Delta=\operatorname{Gal}(L/K)\), let \(\alpha,\beta\) be the characters for \(\sqrt3,\sqrt{10001}\), and start with the \(K\)-character \(\vartheta=\psi_1^c\chi_{137}\Xi_T\). The quartet \(\vartheta,\vartheta\alpha,\vartheta\beta,\vartheta\alpha\beta\) gives the curves \(137,411,73,219\), respectively. This uses \(137\cdot10001=137^2\cdot73\). The restriction of all four coefficients to \(G_L\) is the same. The extension has degree four over \(K\) prime to \(p\) and is disjoint over \(K\) from the anticyclotomic tower. Each of the two places of \(K\) over \(p\) splits into four places of \(L\). Let \(\mathfrak v\) be the one at which the retained compact character \(\vartheta\) specializes to the étale local line, and put \(\bar{\mathfrak v}\) for its conjugate. Fix one prime of \(L\) above \(\mathfrak v\), label its translates by \(g\in\Delta\), and fix relative identifications by translating this base choice. In particular, in the Shapiro identification of the semilocal group the copies of \(B\) are transported by the action on \(\vartheta\); the formulas below do not assert that all local coordinates obtained from arbitrary independent frames agree.

Take the global \(H^1\) over \(L\) of \(\vartheta|_{G_L}\) with unchanged usual conditions away from \(p\), relaxed at \(p\). Finite restriction and the four character idempotents of \(\Delta\) identify it with the direct sum of the four relaxed modules above: this follows from Shapiro, or from exactness of \(\Delta\)-invariants and the local restriction/corestriction identities with 4 invertible. Its localized image at all four places above \(\bar{\mathfrak v}\) is zero, by purity. At the other four places, Fourier coordinates indexed by \(1,\alpha,\beta,\alpha\beta\) have images, in order,
\[
                         T^{k_{137}}B,\quad B,\quad B,\quad T^{k_{219}}B. \tag{4}
\]
A vector with coefficients \(z_\chi\) has values \(\sum_\chi \chi(g)z_\chi\) on the four places; the inverse uses \(1/4\). Formula (4) includes the full global conditions, not only the local vector space.

Let \(A=\operatorname{loc}_p\zeta_{411}\) and \(B'=\operatorname{loc}_p\zeta_{73}\), with the actual R247 classes and the same transports. There is a single prescribed semilocal vector
\[
               y(g)=(1+\alpha(g))(A+\beta(g)B'),\quad g\in\Delta, \tag{5}
\]
with zero vector at every place over \(\bar{\mathfrak v}\). Its only possibly nonzero entries are \(2(A+B')\) and \(2(A-B')\) at the two places with \(\alpha(g)=1\). By finite Fourier inversion, its four coefficients are \(A,A,B',B'\). The second and third are already realized by the actual donor classes. Its first and fourth are globally realized precisely under the respective conditions (3). Consequently
\[
 \begin{split}
 &y\ \text{is the full localization at }p\text{ of one global class over }L
     \text{ having the prescribed away-from-}p\text{ conditions}\\
 &\hspace{1cm}\Longleftrightarrow\
 \Sha(E_{137}/\mathbf Q)[p^\infty]\ \text{and}\
 \Sha(E_{219}/\mathbf Q)[p^\infty]\ \text{are both infinite}.
 \end{split}                                                        \tag{6}
\]
The global lift, if it exists, is unique by the injectivity on the four individual relaxed lines. Formula (6) gives the original disjunctive finiteness problem as non-solvability of a single inhomogeneous localization problem for a fixed field and fixed set of twists, with \(p\)-dependent \(R\), places and two donor values. Independent unit scalings of the actual rows or a change of compatible quadratic frames leave solvability unchanged.

There is also a one-place formulation for *simultaneous* finiteness. Within the same relaxed module, impose strict zero localization at all eight places above \(p\) except the one labelled by \(1\). The full local image at this place is \(T^{\max(k_{137},k_{219})}B\): the four Fourier components of a vector supported only there are all its value divided by 4. The intersection of the two principal locally generated donor lattices \(RA\) and \(RB'\) is \(T^{\max(h_{137},h_{219})}B\). If both targets have finite primary groups then \(h_{137}=h_{219}=0\) and both \(k\)'s equal one; the intersection is not contained in the one-place image. If one or both targets have infinite primary group, (2) implies \(\max h_d\ge\max k_d\), so the intersection is contained in that image. These assertions concern submodules of one named local line and do not imply a bound on the number of generators of either residual module.

Restriction of the R239 ground class still lands in the Mordell–Weil Kummer subgroup, and its local scalar includes the auxiliary factor \(s_\ell\). The existence of the nonzero boundary on the *normalized* donor line in (1) does not evaluate it on the actual donor \(\zeta_b\) at any unbounded set of study primes. In (6), non-solvability for infinitely many such \(p\) remains to be proved.

## Primary and scope check

The Bockstein uses the actual local-condition and multiplication-by-\(T\) triangles of R244/248, with identity-involution self-duality. See Nekovář, *Selmer complexes*, §§10.7.9 and 11.8.1–2, https://www.numdam.org/item/AST_2006__310__R1_0.pdf#page=341 . No unverified equality of height normalizations is imported. Only R247's regular geometric ray is used for BSV classes. The target Shapiro convention keeps the donor variable; the reflected BSV summand is not identified over the identity on \(R\). Both residual modules remain those of the original usual groups. Non-solvability in (6) for infinitely many study primes remains unproved.
