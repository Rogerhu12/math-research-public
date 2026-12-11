# R1995 — A single mixed Hecke trace at degree 263 detects the full one-prime class over discriminant minus 119

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-single-mixed-hecke-trace-at-degree-263-detects-the-full-one-prime-class-over-discriminant-minus-119.md)。以下保留全部证明正文。

# A single mixed Hecke trace at degree 263 detects the full one-prime class over discriminant minus 119

Use the genuine linear two-auxiliary module of R1950, with primes \(q,r\) and the inertia insertion \(\mathcal M_r\) at \(q\). Keep the full centers \(A_q,A_r\), the direct sum of old pairing components at \(M=2N\), \(N=24300\), and the point map \(Y\). The convention for \(R(h)\) is the pullback by change of old basis. The Hecke correspondence is the natural one used in R1990. All displayed nonvanishing assertions refer to the original finite coefficient modules, with no projection to a residue field at \(r\).

Put
\[
 F=\mathbf Q(\sqrt{-119}),\quad
 \alpha=12+\sqrt{-119},\quad
 \delta=\alpha/\bar\alpha,\quad
 \mathrm N\alpha=263,\quad
                         \operatorname{Tr}\alpha=24 .
\]
The integer \(263\) is prime, as is checked at \(2,3,5,7,11,13\). The fundamental discriminant \(-119\) is one modulo eight, three and five. Choose one ordered split embedding at each old prime. Write \(D\) for the diagonal old matrix with entries the ordered images of \(\alpha\) modulo \(M\), and set \(h=D^{-1}\). This fixes one horizontal cyclic marking at every CM class of the maximal order of \(F\).

Fix an original study prime \(p>11\), excluding \(17,263\) and the fixed exceptions of the point descent. Let \(r\) be an original auxiliary prime inert in \(F\), with
\[
              r\equiv-1\bmod120p,\qquad p\parallel r+1 .
\]
Use the positive one-factor class \(\kappa_r\) over \(F\) of R1885 for this particular complete horizontal packet. Let \(q\ne r\) satisfy the same auxiliary conditions and be inert in \(F\). All prime choices are away from the indicated discriminants, levels and \(263\).

Take any of the norm-one prime-to-\(p\) inertia eigenprojections \(e_a\) of R1990 at \(q\), nonzero on a chosen local factor of \(A_q\). Define the actual vector-valued trace
\[
        \mathcal J_{q,r,a}=
     \operatorname{tr}_{A_q\otimes A_r}
       \bigl(e_a\mathcal M_r R(h) T_{263}\bigr).                 \tag{1}
\]
The following conditions on \(q\) are additional in the exact nonvanishing criterion:
\[
              q\equiv7\bmod16,\qquad
    \delta\bmod q\text{ is an eighth power in }
                   \ker(\mathbf F_{q^2}^\times
                                      \longrightarrow\mathbf F_q^\times).
                                                                  \tag{2}
\]

We prove that, for these \(q\), (1) is nonzero on the indicated local factor at \(q\), with \(A_r\) kept whole, exactly when the finite localization of \(\kappa_r\) at \(q\) is nonzero. We also prove that if \(\kappa_r\ne0\), there are infinitely many \(q\) satisfying the simultaneous conditions and giving nonzero (1). Conversely one nonzero (1) suffices to prove \(\kappa_r\ne0\). The existence of such \(r\) for infinitely many study primes is not assumed to be known.

## 1. Exactly two oriented endomorphism orbits

A diagonal term of \(R(h)T_{263}\) at a supersingular marked source at \(q\) is a degree-\(263\) endomorphism \(\beta\) satisfying
\[
                             \beta e=eD
\]
on the old basis, as in R1990. The trace of \(\beta\) is congruent to \(24\bmod M\), and its absolute value is at most \(2\sqrt{263}\). Since \(M=48600\), the trace is exactly 24. The characteristic discriminant is \(24^2-4\cdot263=4(-119)\), so \(\beta\) generates the specified field and its generated order has conductor two.

The two old diagonal entries are odd. Thus \((\beta-1)/2\) is integral as an endomorphism, because \(\beta-1\) kills the full two-torsion. It also preserves the cyclic \(N\)-marking, by division of the old basis condition at precision \(2N\). The generated maximal order is therefore contained in the marked order. Equality follows. At the old primes the basis condition selects exactly the chosen split eigenline for the first entry of \(D\). At two the root difference has valuation one, and the extra factor two in \(M\) gives the required precision for the order-four line. At three and five the difference is a unit.

The complete orbit argument of Sections 2–4 of R1990 applies with the endomorphism retained in the tuple. There are precisely two possible characteristic-zero types for \(\beta\), corresponding to \(\alpha\) and \(\bar\alpha\). In each type the maximal-order ideal classes, with their designated old orientation, give one full orbit. Each tuple lifts to one of these two by the same endomorphism lifting argument. The two reductions are disjoint as tuples because the action on the tangent space distinguishes the two roots at \(q\). Indeed \(q\) is inert in \(F\) and is prime to the characteristic discriminant. The ideal action is free on tuples retaining \(\beta\), even if two unmarked reductions agree.

The two tuples above corresponding classes are paired by sending the cyclic marking through \(w_N\) and using the transported conjugate endomorphism. Taking the dual old marking swaps the two eigendirections, and conjugating the endomorphism restores the ordered eigenvalues required by \(D\). At two the marked order is maximal and the path is horizontal, so a full ordered eigenbasis modulo eight can again be chosen. Both complete orbits contribute the same number
\[
                         b_D=|Z_{H_N}(D)|/2
\]
of old bases per tuple, a unit at the study prime. Here \(H_N\) is the stabilizer of the cyclic marking as in R1988. There is no component restriction.

## 2. The actual angular scalar at the second auxiliary

For this section write \(T=\mathbf F_{r^2}^\times\) in its multiplication action on the reference \(r\)-plane. Identify the \(r\)-torsion of the first oriented packet with this plane, compatibly with its CM field. Let \(g\) denote the nonsplit element acting on the coefficient column in a closed branch of type \(\alpha\). In the two dual frame conventions it is multiplication by \(\alpha\) or by \(\alpha^{-1}\). Use the same convention throughout. In either case \(g\) has nonzero trace and is noncentral because \(r\nmid24\cdot263\cdot119\).

Let \(\mathcal L\) be the original nonzero additive logarithm on \(T/\mathbf F_r^\times\). For a list \(v=(v_U)\) with zero sum on the \(r\)-lines put
\[
       L_g(v)=\operatorname{tr}_{A_r}
                             \bigl(\Phi_r(v)\rho_r(g)\bigr).
\]
This functional is \(T\)-invariant by the equivariance of \(\Phi_r\). The lines form a torsor for the cyclic group \(T/\mathbf F_r^\times\). The invariant functionals on its augmentation kernel are precisely the multiples of the logarithm. Indeed, on differences of indicators an invariant functional is a homomorphism on the cyclic group, by adding successive differences. Since \(p\mid r+1\), these form a one-dimensional space over \(k\). Thus there is a coefficient \(\lambda_g\in A_r\) with
\[
          L_g(v)=\lambda_g\sum_U\mathcal L(U/U_0)v_U .
                                                                  \tag{3}
\]
The origin \(U_0\) is arbitrary. The formula also holds with the vector coefficients in (1).

We need and prove the full-center assertion
\[
                            \lambda_g\ne0.                        \tag{4}
\]
Choose \(\xi\) corresponding to \(g^{-1}\) in the indicated torus. Take \(v=e_U-e_{U_0}\) with the corresponding oriented logarithm nonzero. In the notation of R1926 the identity-coefficient form \(\tau\) on the group algebra gives
\[
     \Lambda\bigl(a_\xi L_g(v)\bigr)=
               \tau\bigl(e_* R_\xi(U,U_0)[g]\bigr).
\]
In fact this is the change-of-parameter identity of R1926 followed by its matrix trace formula. Each distinct-character principal contribution on the right is zero. Formula (7) of R1924 expresses the difference of the two line operators in such a block by Borel character projectors. The common central term cancels. Every remaining projector is supported on a line stabilizer, which cannot contain \(g^{-1}\). In the odd central projector the negative class does not meet the class of \(g^{-1}\), since the trace is nonzero. The right side is consequently one half of the chosen nonzero logarithm in the orientation of \(\xi\). This proves (4). It does not claim that \(\lambda_g\) is a unit on every residue field of \(A_r\).

Under the conjugate endomorphism the functional changes sign:
\[
                             L_{g^r}(v)=-L_g(v).
                                                                  \tag{5}
\]
Indeed the nontrivial field automorphism carries \(g\) to \(g^r\), acts by inversion on the line torsor up to translation, and conjugates the column action. Equation (3) gives (5) by equivariance. A common reversal of the frame convention changes the initial orientation without changing (4) or the relative sign (5).

## 3. The two signs and the remaining complete point

On the first orbit, choose compatible line origins by ideal transport. Let
\[
                 P_r=\sum_{\mathfrak a,U}
                   L_{\mathfrak a}(U)
                        Y\bigl(y_{\mathfrak a}/U\bigr)
                                                   \in E(H_r)     \tag{6}
\]
where \(H_r\) is the ring class field of \(F\) of conductor \(r\), \(y_{\mathfrak a}\) ranges through the marked maximal-order classes, and \(L_{\mathfrak a}\) are integer lifts of a fixed \(\mathbf F_p\)-valued logarithm. One can absorb the common scalar relating this logarithm to \(\mathcal L\) into \(\lambda_g\). We use the same symbol for that nonzero multiple. The exact line sums vanish since \(a_r(E)=0\). Thus (6) represents the original one-factor derivative modulo \(p\), up to a fixed choice of generator, and its Kummer class is the restriction of \(\kappa_r\).

At the supersingular prime \(q\), the point list in \(\mathcal M_r\) is precisely
\[
          \left([(q+1)/p]\,
                  Y\bigl((\overline y_{\mathfrak a}/U)^{(q)}\bigr)
                                                     \right)_U .
\]
The displayed quotient is the transported \(r\)-line after the relative \(q\)-Frobenius. Thus (3) sums these lists to
\[
                \lambda_g\otimes
                     [(q+1)/p]\,\mathrm{Fr}_q\overline P_r .
                                                                  \tag{7}
\]
A change by \(p\) times any of the individual quotient points in the chosen lifts contributes zero here. This follows also from the scalar \(q^2\)-Frobenius on the supersingular target and the cyclic markings.

In the second orbit use the \(w_N\) transport of the same \(r\)-lines and frame. The original parametrization changes by \(-1\), because \(Yw_N=-Y\), and the transported conjugate endomorphism changes (3) by the other minus sign of (5). The value in (7) is unchanged. Replacing the original point by a product of two Kummer coordinates would not have this calculation.

Write \(H_x^{(q)}\) here for the one-auxiliary local module at \(q\) of R1947, without the additional \(r\)-column. The superscript in this notation labels the auxiliary, rather than a Frobenius translate. Let \(b_\alpha\) and \(b_{\bar\alpha}\) be the actions on this module of the two endomorphisms, using the local frame transport as in R1990. The second module is identified with the first by the prime-to-\(q\) old Fricke isogeny. On the completed supersingular neighborhood the \(r\)-level is étale and the coefficient is the indicated ordered \(r\)-column. Its closed branch action is precisely the one used in (3). Taking the two traces on the tensor factors, and transporting the local \(q\)-modules through the ideal isogenies of each orbit, proves
\[
 \boxed{\quad
 \mathcal J_{q,r,a}
       = b_D\,\operatorname{tr}_{A_q}
             \bigl(e_a(b_\alpha+b_{\bar\alpha})\mid H_x^{(q)}\bigr)
         \ \otimes\lambda_g\otimes
                      [(q+1)/p]\,\mathrm{Fr}_q\overline P_r .
       \quad}                                                    \tag{8}
\]
In (8) the ideal isogenies may be chosen prime to \(r\) as well, so their transported frames realize precisely the logarithm convention in (6). The constant factors are the actual old basis count and the original two column traces.

## 4. Why the sum of the two disc maps is a unit on each indicated line

Work over a finite splitting field \(k\). On each local factor of \(A_q\), the module \(H_x^{(q)}\) is free of rank two. A nonzero \(e_a\) on it has rank one. Indeed the prime-to-\(p\) norm-one inertia generator has \(a^2\ne1\) on every occurring eigenvalue by R1990 (3). The two eigenvalues \(a,a^{-1}\) occur with equal rank. Conjugation by Frobenius at \(q\) raises that generator to the \(q\)-power or its inverse convention, in both cases inverting it. Frobenius is \(A_q\)-linear on the undeformed cohomology and all the local modules have the same joint center and inertia action by R1947. This proves the rank assertion after using projectivity of an idempotent summand over a local ring.

The two prime-to-\(q\) disc maps commute with \(A_q\) and with inertia. They are isomorphisms and hence act by scalar units on this line. Their ratio is the action of \(\delta\) or its inverse from the automorphisms of the framed height-two formal group. In fact in the common framing through the old isogeny both endomorphisms act through the same embedding of \(\mathcal O_{F,q}\). One is \(\alpha\) and the other is \(\bar\alpha\). The changes of old basis only restore the old labels. They have no action on the framed height-two module. Composition of the deformation isomorphisms is functorial, including the ordered Drinfeld basis, giving the asserted ratio.

Under (2) the two-part of \(q+1\) is exactly eight. The residue of \(\delta\) has odd order. For every positive integer \(j\) it has a \(2^j\)-th root in its own residue subgroup, which lifts by Hensel's lemma to a \(2^j\)-th root of \(\delta\) in \(\mathcal O_{F,q}^{\times}\). This entire unit group acts by changes of framing on the same deformation problem. Its image on the finite coefficient module is a finite abelian group, so the image of \(\delta\) has odd order. This argument does not require any calculation of the image of the principal units.

The ratio therefore cannot reduce to \(-1\) on the rank-one summand in odd characteristic. It follows that
\[
       \operatorname{tr}_{A_q}
             \bigl(e_a(b_\alpha+b_{\bar\alpha})\mid H_x^{(q)}\bigr)
\]
is a unit on every local factor where \(e_a\) acts nontrivially.

## 5. Reading the actual localization

At the inert prime \(q\) of \(F\), the ideal \((q)\) is principal in the order of conductor \(r\). Thus arithmetic \(q^2\)-Frobenius fixes \(H_r\) at our chosen place. It acts as \([-q]\) on the reduction of \(E\) since \(a_q(E)=0\), and hence trivially on \(E[p]\). The class is finite there. The usual Kummer evaluation of (6) on arithmetic Frobenius gives
\[
                 \kappa_r(\mathrm{Fr}_{q^2})
                        =-[(q+1)/p]\,\overline P_r .              \tag{9}
\]
Indeed one takes a \(p\)-division of \(P_r\), reduces at the good prime, and applies \([-q]-1\). Specialization on \(p\)-torsion is an isomorphism. Since \(q^2\)-Frobenius acts trivially on \(E[p]\), the evaluation of the unramified class has no coboundary ambiguity.

Equations (8) and (9) show that one nonzero (1) implies \(\kappa_r\ne0\), even without (2). Under (2), Section 4 and (4) imply the exact equivalence on the indicated \(q\)-factor,
\[
       \mathcal J_{q,r,a}\ne0
                \quad\Longleftrightarrow\quad
                          \operatorname{loc}_{q,f}\kappa_r\ne0.    \tag{10}
\]
Here the last vector in (8) is minus the \(q\)-Frobenius transport of (9). The tensor is over the field \(k\) in the three displayed factors, so a nonzero full-center element at \(r\) suffices. Passing to an arbitrary residue field at \(r\) has not been used.

## 6. Simultaneous choice of the first auxiliary

Suppose \(\kappa_r\ne0\). The positive sign identifies this with a nonzero class in \(H^1(\mathbf Q,E[p])\) by restriction to \(F\), as \(p\) is odd. Write
\[
 K_0=\mathbf Q(E[p],\mu_{120},F),\qquad
 K_1=K_0(\mu_{16},\Delta),\qquad \Delta^8=\delta .
\]
These are Galois extensions of \(\mathbf Q\). The conjugates of \(\delta\) are \(\delta,\delta^{-1}\), and \(\mu_8\subset K_0\). The degrees are prime to \(p\) since the CM residual image lies in the normalizer of a Cartan. Also \(\mu_p\subset K_0\).

We can prescribe the action of complex conjugation \(c\) on \(K_0\), the seventh power on \(\mu_{16}\), and \(\Delta\mapsto\Delta^{-1}\). To see the first compatibility, the field \(\mathbf Q(E[p],\mu_{15},F)\) is tame at two. The curve has tame inertia there by its conductor exponent two and the absence of inertia invariants at this additive place. The field \(F\) splits at two. Every nontrivial subfield of \(\mathbf Q(\mu_{16})\) is wildly ramified at two, so the tame field has trivial intersection with it. The seventh power agrees with \(c\) on \(\mu_8\). For the second compatibility use a place over \((\alpha)\) of \(F\). The extension \(K_0(\mu_{16})/F\) is unramified there, since \(263\) is good and \(p\ne263\). The valuation of \(\delta\) there is one. Thus \(X^8-\delta\) is Eisenstein, giving the full degree eight and permitting this choice for \(\Delta\).

Set \(K_2=K_1(\mu_{p^2})\). The last extra degree is \(p\), so one can further prescribe the action \(-1-p\bmod p^2\) on \(\mu_{p^2}\), agreeing on \(\mu_p\). The restriction of the class to \(G_{K_1}\) is a nonzero homomorphism by the prime-to-\(p\) degree. Its image is all of \(E[p]\) by the original irreducibility. The restriction to \(G_{K_2}\) still has image all of \(E[p]\). Indeed it is a stable subspace, and a zero restriction would make the preceding surjection factor through a group of order \(p\).

Choose a lift \(\sigma\) of the prescribed automorphism and a cocycle \(z\) representing the rational class. Varying the lift by \(G_{K_2}\) allows arbitrary values of \(z(\sigma)\). Since \(c\) has a one-dimensional positive eigenspace, the lift can be chosen with
\[
                       z(\sigma^2)=(1+c)z(\sigma)\ne0 .
\]
Apply Chebotarev to the finite normal quotient recording the specified fields and this cocycle, choosing places with the indicated arithmetic Frobenius. This gives infinitely many \(q\ne r\) inert in \(F\) and the CM field of \(E\), with \(q\equiv-1\bmod120p\), \(p\parallel q+1\), and \(q\equiv7\bmod16\). The reduction of \(\Delta\) has \(q\)-power equal to its inverse, so it belongs to the norm-one group and supplies the eighth root in (2). The square of this Frobenius gives the required nonzero localization in (10).

Consequently for this fixed \(p,r\), nonvanishing of the original positive one-factor class is equivalent to nonvanishing of the single-degree mixed trace for infinitely many first auxiliaries. The class itself, if nonzero, implies \(\Sha(E/\mathbf Q)[p]=0\) by R1885. The Hecke operator in (1) has a decomposition into actual Galois operators with a diamond by the full-level Eichler–Shimura relation of R1990. We have not identified Frobenius at \(263\) with the prescribed reflection coset of R1988. The implication for the Selmer group here is through (9) and the one-factor class. The computation does not establish existence of a nonzero class for infinitely many \(p\).
