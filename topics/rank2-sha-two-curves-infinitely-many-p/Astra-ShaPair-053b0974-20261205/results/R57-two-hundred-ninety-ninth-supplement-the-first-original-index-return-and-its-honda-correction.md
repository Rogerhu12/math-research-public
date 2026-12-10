# An identity-marked return to the original tame index and its integral change to the Honda coordinate

Let \(d=137,219,\ E=E_d:y^2=x^3-Dx,\ D=d^2,\ K=\mathbf Q(i)\), with \(\omega=dx/(2y)=dz\) in the complex uniformization \(\mathbf C/\Omega_d\mathbf Z[i]\), \(\Omega_d>0\). Fix \(T=(0,0)\), \(f=8d\), and take \(c\) through every unit of \(\mathbf Z[i]/f\). Write \(Q_c=[c]Q_1,\ Q_1=\Omega_d/f\bmod\Lambda,\ \varepsilon(c)=\psi_d((c))/c,\ a_c=\bar\varepsilon(c)/(4f)\), \(e_Q=\zeta(Q)-\bar Q/(\Omega_d^2/\pi)\), and \(v_c=e_{T-Q_c}\). All old points, normalized zeta values and Gaussian weights used below are algebraic. For instance, with the invariant differential on this actual curve, the zeta addition law and \([f-1]Q=-Q\) give \(e_Q\) by rational chord slopes and division by \(f\). This construction also proves Galois equivariance over \(K\). The two original functions are
\[
 L_Q=e_Q+\frac{y-y(Q)}{x-x(Q)},\qquad
 B_a=\sum_c a_c L_{Q_c},\qquad B_{\bar a}=\sum_c\bar a_c L_{Q_c}.
\]
The weights in both rows sum to zero, which removes their poles at the identity. In particular \(B_a(O)=0\) is the original \(L(E_d,1)=0\) identity. For the conjugate row the same constant vanishes by quartic symmetry. At every inert prime \(p\ge7,\ p\nmid 2d\), the functions and differentials have integral expansions at the identity. In characteristic \(p\), the Cartier operator satisfies
\(C(B_a\omega)=B_{\bar a}\omega\) and \(C(B_{\bar a}\omega)=B_a\omega\). To see it, multiply a single \(L_Q\omega\) by \(f\). It has the divisor residues of the logarithmic derivative of a torsion function with divisor \(f[-Q]-f[O]\). The completed-zeta normalization gives equality with this logarithmic derivative: the quotient of the corresponding sigma expressions is fixed under both period translations, by the period correction in \(E^*\) and \(fQ=0\). Alternatively sum the zeta addition formula for the \(f\) translates. Such a logarithmic differential is fixed by Cartier. The Gaussian weights are transported by the inverse \(p\)-Frobenius, which is conjugation on \(\mathbf F_{p^2}\).

Use the actual rational primitive \(r\) on the special fiber from 6d21 R1, with \(dr=\omega,\ r(O)=0,\ [i]^*r=ir,\ r(-Q_c)=v_c^p/u\) and sole pole at \(T\), of order \(p\). Here
\[
 u=D\binom{(p-1)/2}{(p-3)/4}(-D)^{(p-3)/4}\in\mathbf F_p^\times .
\]
Let \(b^*_n=[r^n]B_a\) at \(O\) and \(q=p^2\). The index \(2q-1\) is \(1\bmod(q-1)\). It is the first index \(2mp-1,\ m>0\), to return to \(1\bmod(q-1)\), since \(m\equiv p\bmod((q-1)/2)\). In particular it differs from the established moving cubic index \(2p-1\).

## A nonzero return for both original curves on the same prime set

If \(s\) is the action of the arithmetic Frobenius on the fixed old Galois field at the chosen place, put
\[
 S_{d,s}=\sum_c\bar a_c\, x(sQ_c)v_c .
\]
Then, at all the good places under consideration,
\[
 b^*_{2q-2}=-u^{-1}(S_{d,s}\bmod w)^p. \tag{1}
\]
Indeed \(x=r^{-2}+O(r^2)\), hence \(x^q=r^{-2q}+O(r^{2q})\). The differential \(r x^q B_a\omega\) has residue \(b^*_{2q-2}\) at \(O\) and has no pole at \(T\), since \(x\) vanishes there to order two. Its residues at \(-Q_c\) sum to \(u^{-1}\sum a_c x(Q_c)^{p^2}v_c^p\). Reducing \(x(sQ_c)\) gives \(x(Q_c)^p\). The global residue theorem proves (1) without any lower coefficient. More generally the same proof with \(x^{p^{2j+2}}\) replaces \(2q-2\) by \(2p^{2j+2}-2\) and \(s\) by \(s^{2j+1}\).

Take \(\beta=5+4i\), \(N\beta=41\), and \(L=K(E_{137}[8\cdot137],E_{219}[8\cdot219])\), Galois over \(\mathbf Q\). Let \(s=\operatorname{Fr}_{(\beta)}c_\infty\) where \(c_\infty\) is complex conjugation for the real-period basis. The prime \(\beta\) is dyadically primary. Its quadratic twist is \(-1\) for each \(d\), because \((41/137)=(41/3)(41/73)=-1\). Thus \(sQ_c=[-\beta\bar c]Q_1\); the minus sign disappears in \(x\). The determinants on the roots of unity of the combined conductor are \(-41\) for \(s\), by the Weil pairing. Chebotarev supplies a positive natural density of rational primes with Frobenius conjugate to \(s\), for each of which a place has Frobenius exactly \(s\). They satisfy \(p\equiv-41\bmod\operatorname{lcm}(8\cdot137,8\cdot219)\), so \(p\equiv7\bmod8\) and \((137/p)=(219/p)=-1\). The congruence of the two characters uses their rational discriminants, including the negative fundamental discriminant for the CM evaluation of 219. This is the actual ray of the original two PGL period tests. For this \(s\), \(s^2\) acts as the rational scalar \(41\) on both old packets, so the same nonzero \(b^*\)-value recurs in (1) for every \(j\) divisible by the order of \(41\) modulo the common conductor.

To certify \(S_{d,s}\ne0\) in characteristic zero it suffices to evaluate
\(\sum_c\varepsilon(c)\,x([\beta\bar c]P)e_{T-[c]P}/(4f)\) at one primitive Gaussian basis \(P\) in good reduction. The orientation deserves care. Write \(P=[h]\bar Q_1\) here with \(\bar Q_1\) denoting *reduction* of the real-period basis, and \(h\) a unit modulo \(f\). Replacing \(P\) by \([v]P,\ v\in\mu_4\), multiplies the mixed sum by \(v^{-3}\), since \(iT=T\). Choose \(v\) so that \(\varepsilon(vh)=1\). CM reciprocity identifies \([vh]Q_1\) with a \(G_K\)-conjugate of \(Q_1\): for representatives prime to the conductor the actual image is multiplication by \(\varepsilon(b)b\), and choosing residue \(b=vh\) realizes \(vh\). Galois acts simultaneously on the two fixed endomorphism labels \([\beta\bar c]\) and \([c]\), and fixes all the weights. Thus nonzero at the arbitrary test basis certifies the stated \(S_{d,s}\). There is no assumption that complex conjugation acts as coordinate conjugation at the numerical test basis.

| \(d\) | test \(\ell\) | \(i\bmod\ell\) | primitive \(P\) | summands | \(4fS(P)\) | \(S(P)\) |
|---|---:|---:|---|---:|---:|---:|
| 137 | 1,201,217 | 1,200,121 | (3,954561) | 591,872 | 1,008,194 | 34,754 |
| 219 | 12,278,017 | 12,274,513 | (630270,10802675) | 1,327,104 | 12,100,723 | 3,668,663 |

The original Python calculation verifies primality, Gaussian primitivity by every prime divisor of \(f\), the old quadratic and dyadic characters, and the complete finite sums. Its formula \(v_Q=-e_Q-y(Q)/x(Q)\) uses the addition law with \(T\). An independent calculation quotients the summands by the free four-element associate action. It uses directly \(T-[a+ib]P=[f/2-a]P+i[f/2-b]P\), since \(T\) is the unique nonzero \((1+i)\)-torsion point. It computes each axis \(e_A\) from the binary addition chain for \((\operatorname{ord}(A)-1)A=-A\), and then computes \(e_{T-Q}\) by one addition on the two axes. Both methods return the same three last entries in each row. Since \(S_{d,s}\) is fixed and nonzero, deleting the finitely many primes dividing its denominators or its norm suffices for (1) to be nonzero for both targets.

## Change to the actual tame Gaussian coordinate

The preceding \(r\) diagonalizes the four Gaussian units. To calculate the original faithful \(\mathbf F_{q}^{\times}\) component, take the normalized strict integral Honda coordinate \(Z\) of the actual Lubin–Tate group with uniformizer \(-p\), log
\[
 l_H(Z)=\sum_{j\ge0}(-p)^{-j}Z^{q^j}.
\]
For clarity, the integrality used here is the Lubin–Tate strict isomorphism over the integers of \(K_p\) between formal modules for the *same* uniformizer. The square of Frobenius on the supersingular \(E_d/\mathbf F_p\) is \([-p]\); the integral \(w=x^{-1/2}=z+O(z^5)\) has rational coefficients. Thus \([-p]_E(w)\equiv w^q\bmod p\) and \(E\) supplies precisely this Lubin–Tate group. The displayed Honda logarithm gives a Lubin–Tate group for \(-p\) by the functional equation lemma; equivalently one may use the degree-\(q\) Lubin–Tate polynomial \(-pX+X^q\) through degree \(2q-2\), whose logarithm coefficient at \(q\) differs from \(-1/p\) by an element of \(p^{q-2}\mathcal O\). The strict isomorphism identifies \(l_H(Z)=z\) and \([\xi]^*Z=\xi Z\) for every Teichmüller \(\xi\). Because each noninitial term of \(l'_H\) is divisible by \(p\), \(dZ=\omega\) on the special formal fiber. Consequently \([Z^{2q-2}]B_a\) is a coefficient of the true \(\chi^1\) projection of \(B_a\omega\): the differential contributes the extra character \(+1\).

Use the characteristic-zero second-kind germ
\[
 \zeta_T(z)=\zeta(T+z)-\zeta(T),\quad
 h=[z^{p-1}](-x(T+z)),\quad H_T(z)=\zeta_T(z)-h z^p/p .
\]
All its Taylor coefficients through \(2p-1\) are integral after this subtraction. In fact \(z(w)=\int (1-Dw^4)^{-1/2}dw\) is integral through that range: the only possibly problematic degree \(p\) is absent by the quartic character. Also \(x_T=x(T+z)=-D w^2\). The residue formula for \(h\) gives \(h\equiv D 4^{-m}\binom{2m}{m}D^m\equiv u\bmod p\), with \(m=(p-3)/4\), since \(\binom{(p-1)/2}{m}\equiv(-1)^m 4^{-m}\binom{2m}{m}\). Define the following *original old-weight* truncated coefficient at the same study prime:
\[
 M_{d,p}=\big[[z^{2p-1}]\, H_T(z) B_{\bar a}(z)\big]_w .
\]
No unregularized degree-\(p\) denominator occurs in it. Then the exact transfer is
\[
 \boxed{\ [Z^{2q-2}]B_a=-u^{-1}\big([S_{d,s}]_w+M_{d,p}\big)^p .\ } \tag{2}
\]

Here is a proof retaining the integrality lost by a formal additive change of variable in characteristic zero. On smooth local integral lifts of functions let \(Vf=(\delta^pf)/p\bmod p\), where \(\delta=d/dz\) is the invariant derivation. Supersingularity gives \(\delta^p=0\) on the residue function field, since its invariant differential has Hasse invariant zero. Thus \(V\) is independent of the lift. It commutes with \(\delta\). Since \(\delta r=1\), \(Vr\) has derivative zero. Its only pole is at \(T\), of order at most \(2p\). In an invariant linear parameter at \(T\), \(r\) has leading term \(w_T^{-p}/u\), from the leading term of the defining \(P_p\) in 6d21 R1. Applying \(\delta^p/p\) to that term gives leading coefficient \(1/u\) in degree \(-2p\), by Wilson's theorem. All subsequent arguments here are on the perfect residue field. The \(p\)-th root of \(Vr\) therefore has sole pole of order two at \(T\), hence lies in the span of \(1,x_T\). Its constant vanishes by \([i]^*Vr=i^{1-p}Vr=-Vr\). This gives \(Vr=x_T^p/u\).

In the Honda logarithm, \(\delta^p z=0\) shows that \(VZ\) agrees with \(\delta^p(Z^q)/p^2\bmod p\) through degree \(p(2p-2)\); all further logarithm terms start far past that cutoff even after \(p\) differentiations. In the derivative of \(Z^q\), an intermediate partition into \(k\) derivatives, \(1<k<p\), has the factor \(p\) besides \((q)_k\), which is already divisible by \(p^2\). The \(k=1\) term vanishes mod \(p\) after division by \(p^2\), since \(\delta^p Z\equiv0\). The term with \(k=p\) and all first derivatives has \((q)_p/p^2\equiv-1\); consequently \(VZ=-Z^{q-p}\) to the claimed precision. The identical multinomial argument gives \(V(g^p)=-(\delta g)^p\) for any integral \(g\).

Write \(Z=r+\Phi(r)^p\) on the special formal fiber. It is possible because their differentials agree. Their linear terms coincide, and the quartic symmetry \(Z(ir)=iZ(r)\) forces \(\Phi\) to start in degree at least three. Applying \(V\) yields through degree \(2p-2\)
\[
 \delta\Phi=x_T/u+Z^{p-1}=x_T/u+r^{p-1}.
\]
When \(V\) is applied to the equality of residue functions, arbitrary integral coefficient lifts give the same answer; its product rule contributes no cross term for a sum. The normalized variables \(r,z\) agree to order \(2p-1\): their derivatives agree and the only ambiguous \(p\)-th power at this depth would be degree \(p\), excluded by the quartic symmetry. The derivative of \(-H_T/u\) reduces to the same \(x_T/u+z^{p-1}\). Both series vanish at the origin. Hence \(\Phi=-H_T/u+c_0 r^p\bmod r^{2p}\) for some scalar \(c_0\).

Finally \(Z^{-2q}=r^{-2q}\) up to a regular function since \(Z/r=1+O(r^2)\) and \(q\) is a Frobenius power. In the residue computing \([Z^{2q-2}]B_a\), replace \(Z^{-2q+1}\) by \(Zr^{-2q}\). Subtracting the \(r\)-coefficient leaves
\[
 \operatorname{res}_O\big[(r^{-2p}\Phi)^p B_a\omega\big]
       = \big([r^{2p-1}]\Phi B_{\bar a}\big)^p .
\]
This is the ordinary Cartier residue identity, applied to the complete original logarithmic row. The uncertainty \(c_0r^p\) drops out since \([r^{p-1}]B_{\bar a}=B_a(O)^p=0\). Substitute (1) and the displayed expression for \(\Phi\) to obtain (2). The characteristic-zero mixed coefficient in (2) is explicitly regularized. In particular (1) supplies a fixed nonzero inhomogeneous term in (2) on the Chebotarev subray. Identifying just the exponent of a term in the rational primitive with a tame component would drop \(M_{d,p}\). Neither that term alone nor recurrence of (1) at larger exponents bounds the class group component or the whole usual Selmer group. The nonvanishing of the toric period in the PGL calculation would require a further arithmetic comparison.

## Registration and complete certificate

Registered as R57 Supplement 299. The actual rational primitive and full torsion-residue identity are credited to session 6d21b4e7, R1; the distinct cubic central values are those of [Supplement 294](R57-two-hundred-ninety-fourth-supplement-the-first-marked-moment-and-its-exact-cubic-values.md). The complete mathematical draft is 12,819 UTF-8 bytes, SHA256 31a01a3b9b5c58aa85fe62250d4c7cf4ca8c3927097f9c783c0a0d22e1ac54a5. Root and both independent mathematical reviewers read it in full, including the integral change of coordinate. The original complete Python and associate-quotient JavaScript calculations had both run successfully; root separately reran the latter.

The attached [portable full-orbit JavaScript certificate](../scripts/verify-original-index-return-portable.js) is also complete and independently executable with Node, using no external package. Root constructed and executed this version while the native terminal was unavailable. It visits all 591,872 and 1,327,104 Gaussian unit labels, without quotienting by associates, and returned exactly the two rows above. Its SHA256 is 76477e19b2c7c1b7ea1b294d75402c3657254093b74900d4fb1baed7a7fa9fce. Field products are bounded below the exact integer limit of the runtime, every inverse is a power modulo the certified prime, Gaussian primitivity checks every ideal prime of the full modulus, and each completed zeta value is obtained from its torsion addition chain. The character is the unique primary associate times the quadratic norm character, preserving all four Gaussian phases.

These computations certify fixed algebraic nonzero quantities, not new study-prime Sha tests. The original-index coefficient in the actual Honda parameter retains the displayed moving correction. No cancellation exclusion or original infinite-prime finiteness is asserted.

The original [Python full-orbit program](../scripts/verify-original-index-return.py) and [independent associate-quotient JavaScript program](../scripts/verify-original-index-return-independent.js) are now also attached after native recovery. Their exact pre-interruption SHA256 values, ea169ab3aa4a09366bc32552c093a574b5fa111f96e9a08029c05e61a57b75c1 and 7df344eddc35e18e056e5d50ae6bac9a69aea124c0fb8aef40f2e7538edd02ef, were checked before copying. No arithmetic claim was changed by restoring those files.
