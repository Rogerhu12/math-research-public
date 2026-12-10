# Exact integral leading coefficient of the ground signed Rubin function at inert primes

R57 Supplement 362. Let \(p\) be any sufficiently large inert prime and take either original \(E\). Keep the conventions and signed modules of R358 and R361. Let \(T=\gamma-1\) for a topological generator of the anticyclotomic group, and take the positive-line Rubin function \(\mathscr L_E\) in the actual R306 integral basis, so that its principal ideal is the characteristic ideal of \(X_-\) (up to inversion if the transpose convention is used). Write \(H_p\) for the integral pairing of R357 and R360 on the chosen saturated rational basis, \(\nu=v_p H_p(P_1,P_2)\). Then, with \(v_p(0)=+\infty\) and infinite length allowed,
\[
 v_p\!\left(\frac{\mathscr L_E''(0)}
                     {2 H_p(P_1,P_2)^2}\right)
         =\operatorname{length}_{\mathbf Z_p}
                            \mathrm{Sha}(E/\mathbf Q)[p^\infty].          \tag{1}
\]
We identify the two coefficient realizations in the fixed \(p\)-adic embedding. The quotient is integral and is a unit if and only if the original \(\mathrm{Sha}[p]\) is zero. At a nonzero derivative this gives the entire primary order, not merely a finiteness test. We do not fix a unit factor between numerical generators. In particular the statement is unchanged by the allowed changes of the signed local basis, integral group generator or inversion of group variables, since the constant and linear coefficients are zero.

## A specialization with both duality errors zero

Let \(\kappa=\langle\psi^c/\psi\rangle\) on \(\Gamma\), \(t_m=(p+1)p^{m-1}\), and specialize the compact induced family of R361 at \(\xi_m=\kappa^{t_m}\). This gives exactly the central companion of R353. Indeed \(\kappa\) factors through the anticyclotomic quotient; the wild image of \(\psi\) is the full \(1+p\mathcal O\) by Lubin–Tate. On it the logarithm of \(\kappa\) is \(z\mapsto\bar z-z\) applied to the logarithm of \(\psi\), so its image is \(p\mathcal O^{c=-1}\) and
\[
         v_p(\xi_m(\gamma)-1)=m.
\]
The minus line is the usual integral local axis at the original representation: at the trivial character the discrete signed condition contains the Kummer image, by the signed definition with \(\omega^-_0=T\); both are divisible lines by R361. Their annihilators therefore agree. The two primitive isotropic lines of R361 specialize integrally with unchanged residual axes. On the positive-sign central companion the usual axis is the lift of this same residual line by R353. Uniqueness of the lift identifies the minus condition exactly. Thus
\[
          X_-/(\gamma-\xi_m(\gamma))X_-
               \simeq (\mathcal O\otimes_{\mathbf Z_p} B_{1,m})^\vee       \tag{2}
\]
in the transpose convention of R361. One may invert the value on the left in the other convention. The dual uses the unramified trace form, and (2) concerns full finite groups. We use the notation \(B_{1,m}\) of R360. In particular the right side is finite for every \(m\), with no assumption on the original elliptic primary.

Fix one such \(m\) and abbreviate \(\xi=\xi_m,\ a=\xi(\gamma)\). Write \(A_\xi=(P/\mathcal O)(\psi\xi^{-1})\) over \(K\), \(P=\operatorname{Frac}(\mathcal O)\), and take \(S\) to consist of the study prime, old bad primes and infinity. Let \(J_\xi\) be the quotient of the full degree-one local group at the study prime by its discrete minus line. Then
\[
 H^1(G_{K,S},A_\xi)\ \longrightarrow J_\xi\quad\text{is onto},
 \qquad H^2(G_{K,S},A_\xi)=0.                                      \tag{3}
\]
To see this, its compact Tate dual over \(K\) has the conjugate character \(\psi^c\xi\) (with the trace dual of \(\mathcal O\)). Conjugating over the field, with coefficients fixed, carries the dual condition to the original one by R361. Its compact Selmer group is zero: the rational group vanishes since the discrete group is finite by (2), and the integral group injects into the rational one by vanishing of global discrete invariants. More explicitly, the kernel of the map from a rational Selmer group to the discrete group lies in the image of the finitely generated integral global cohomology. A nonzero rational line cannot have finite image modulo such a lattice. The integral and rational conditions are propagated, as used in R361. At old places local cohomology is zero, and the group with ramification restricted to \(S\) already imposes unramified conditions elsewhere.

Poitou–Tate with these annihilating conditions sends the cokernel of the localization in (3) into the dual of that zero compact Selmer group, and the kernel of degree-two localization is a quotient of the same zero group. Equivalently use the exact row with full global \(H^1\), the direct sum of local quotients, the dual of the compact Selmer kernel, global \(H^2\), and the local \(H^2\)'s, obtained by direct limit of finite Poitou–Tate and inverse limit on the dual side. In this limit the compact local preimages are exactly the annihilators by local Tate duality, and inverse systems of finite groups have no derived-limit error. The local degree-two groups vanish by duality and the nontrivial inertia at the study and old places. This proves (3).

## No hidden finite submodule

Write \(D_\infty\) for the anticyclotomic extension, \(W=(P/\mathcal O)(\psi)\), and set
\[
    Z=H^1(G_{D_\infty,S},W),\qquad
    J=H^1(D_{\infty,p},W)/H^1_-(D_{\infty,p},W),\qquad
    S_-^\infty=\ker(Z\longrightarrow J).
\]
Use field actions on discrete groups, and put \(f=\gamma-a\). The invariant part after twisting by \(\xi^{-1}\) is the kernel of \(f\). Hochschild–Serre on the global extension gives
\[
 Z[f]=H^1(G_{K,S},A_\xi),\qquad
 Z/fZ=0.
\]
Indeed there are no invariants of \(W\) over the tower by the tame scalar. Moreover \(H^1(\Gamma,Z(\xi^{-1}))\) is \(Z/fZ\) and injects into the zero global \(H^2\) of (3), as \(\Gamma\) has \(p\)-cohomological dimension one. At the study prime \(J[f]=J_\xi\) exactly: the corresponding full cohomology identification follows by the same invariant vanishing, and passing to the quotient commutes with taking \(f\)-kernels because the discrete signed line is dual to a free compact quotient, so multiplication by \(f\) on it is surjective.

For \(s\in S_-^\infty\) lift it to \(z\in Z\) with \(fz=s\). Its localization belongs to \(J[f]\). By (3) it equals the localization of an element \(z_0\in Z[f]\). Then \(z-z_0\) is a lift inside \(S_-^\infty\). This proves \(f S_-^\infty=S_-^\infty\); dualizing proves that \(f\) is regular on \(X_-\) in the transpose convention. In particular \(X_-\) has no nonzero finite submodule, since \(f\) belongs to the maximal ideal and acts nilpotently on each finite submodule.

## A determinant with no length correction

Let \(N=X_-\) and take a finite surjection \(\Lambda^r\to N\) with kernel \(U\). Reducing modulo \(f\) is still exact on the left by regularity. Thus \(U/fU\) is a submodule of \(\mathcal O^r\) with finite quotient by (2), and is free of rank \(r\). Lifting a basis gives a surjection \(\Lambda^r\to U\) by Nakayama. Since \(U\) has rank \(r\) and the source is torsion free, the map is an isomorphism. This gives a square presentation of \(X_-\). By Smith form at every height-one prime its determinant generates the characteristic ideal; here \(\mathcal O[[T]]\) is factorial. Equivalently the determinant can be used for the zeroth Fitting ideal integrally, including its specializations at every \(m\). The signed main conjecture as applied in R306, R358 and R361 therefore gives
\[
           v_p(\mathscr L_E(z_m))
           =\operatorname{length}_{\mathcal O}
                  (\mathcal O\otimes_{\mathbf Z_p}B_{1,m})
           =\log_p\# B_{1,m},                                           \tag{4}
\]
where \(z_m=\xi_m(\gamma)-1\) or \(\xi_m(\gamma)^{-1}-1\) according to the single fixed variable convention for the characteristic generator. In either case \(v_p z_m=m\). Integral generator changes contribute units at every point.

Write \(\mathscr L_E=T^b U(T)\) with \(U(0)\ne0\). For all large \(m\) the valuation on the left in (4) is \(bm+v_p U(0)\), by continuity. If the original primary is finite its right side is \(2m+h+2\nu\) by R360, where \(h\) is its length. Thus \(b=2\) and \(v_p U(0)=h+2\nu\), proving (1). If the original primary is infinite, the right side is at least \(4m\), so \(b\ge4\), again proving (1) with the stated convention.

By R361 we may also take an integral generator \(G_E\) of the square-root ideal, so \(\mathscr L_E=u G_E^2\) for a unit power series \(u\). It follows without assuming finiteness that
\[
             G_E'(0)/H_p(P_1,P_2)\in\mathcal O,\qquad
        2v_p\big(G_E'(0)/H_p(P_1,P_2)\big)
             =\operatorname{length}_{\mathbf Z_p}\mathrm{Sha}[p^\infty].
\]
For the two original curves the two denominators are nonzero by R357; this statement at a fixed prime does not prove that either numerator is nonzero at infinitely many primes. In particular it does not follow simply from the joint linear independence of the Mordell–Weil height values.
