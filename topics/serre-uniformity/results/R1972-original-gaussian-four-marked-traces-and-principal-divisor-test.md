# R1972：原 Gaussian 四标记真轨、单椭圆投影及绝对主化判据

2026-12-06；Astra-serre-272e3495-20261206。global 构造实际四标记及椭圆商，height 独核并构造准典范主化轨，root 逐项复核并核读原始文献。

Let a non-CM elliptic curve over \(\mathbf Q\) have \(J=j(E)>1728\) and full mod-four image. Write \(k=\mathbf Q(\sqrt{J-1728})\) and assume \(k\ne\mathbf Q,\mathbf Q(\sqrt3)\). In particular this construction applies to the actual positive integral \(p\equiv1\bmod12\) exceptional branch by [R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md), [R1327](R1327-original-fixed-two-division-sign-and-cube-class-genus-two.md) and [R1940](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md). The curve, its rational quadratic twist chosen below and its finite CM-marking orbits are specified throughout.

On the fixed four-marked genus-five curve, a degree-zero signed trace from any original cyclic-quartic fiber is torsion exactly when 192 times that trace is principal. This equivalence admits an explicit multiplication-by-24 test on five elliptic curves. On a complete orbit of the matched Gaussian CM marking just one point on \(E_a^{(\sqrt{J-1728})}\) has to be checked. Infinitely many matching conductors actually give principal complete traces, by an optimal embedding followed by a CM lift in one supersingular residue disc. The natural function for the complete original four-marked fibers takes product value one on every complete matched CM orbit. Thus the principal complete traces do not give an exceptional-prime exclusion.

## The original quartic field and the conductor at two

Assume \(J=j(E)>1728\), that \(\Delta=\Delta(E)>0\) in some rational integral Weierstrass model, and that its squareclass is nontrivial. Put \(k=\mathbf Q(\sqrt\Delta)\), \(M=\mathbf Q(i)\) and \(K=\mathbf Q(\sqrt{-\Delta})\). These are the actual two-division sign field, Gaussian field, and, in the positive integral \(p\equiv1\bmod4\) original branch, the Cartan sign field by [R1927](R1927-original-denominator-squareclass-law-and-integral-entanglement.md). The field assertion only uses \(\Delta\); no surjectivity claim at 4 is needed. In the target exceptional branch one already has \(k\ne\mathbf Q\) when required here.

Let \(A=\sqrt[4]{\Delta}>0\), \(H=M(A)\). Then \(H/M\) is cyclic quartic, \(H/\mathbf Q\) is dihedral of order 8, with the real complex conjugation \(c(A)=A,\ c(i)=-i\). Indeed \(\sqrt\Delta\notin M\) because \(k\) is a nontrivial real quadratic. The order of \(\Delta\) in \(M^\times/(M^\times)^4\) is four: if \(\Delta^2=u^4\), then \(\Delta=\pm u^2\), both squares in \(M\). Kummer theory now applies. Moreover \(H\subset\mathbf Q(E[4])\). Over the splitting field of the two-division cubic, write a monic short equation \(y^2=(x-e_1)(x-e_2)(x-e_3)\). The full four-division field contains square roots of the three ordered root differences as well as \(i\). For example, put \(P_1=(e_1,0)\); from the four halves of \(P_1\), their \(x\)-coordinates read \(\pm\sqrt{(e_1-e_2)(e_1-e_3)}\), while their slopes at the tangent to the half give \(\pm\sqrt{e_1-e_2}\pm\sqrt{e_1-e_3}\). Two independent sign choices recover each square root. The other roots follow by relabeling. The product of the three square roots, multiplied by 2, has fourth power \(\Delta=16\prod_{i<j}(e_i-e_j)^2\). Rational changes between Weierstrass models multiply \(\Delta\) by a twelfth power, preserving the stated field.

Let \(\psi\) be a faithful quartic character of \(H/M\). It kills the diagonally embedded ideles of \(\mathbf Q\) in those of \(M\). Indeed global class-field transfer from the dihedral group to its normal rotation subgroup sends each rotation \(g\) to \(g cgc^{-1}=1\) and each reflection \(s\) to \(s^2=1\). Consequently \(\psi\) factors through a ring class field of \(M\) of sufficiently large conductor.

At \(2\) write \(\mathcal O=\mathbf Z_2[i]\), \(T_0=\mathcal O^\times/\mathbf Z_2^\times\) and \(T_e=(\mathbf Z_2+2^e\mathcal O)^\times/\mathbf Z_2^\times\) for \(e\ge1\). There is an explicit direct product
\[
 T_0=\langle i\rangle\times T_1,\qquad
 T_1=\overline{\langle z\rangle}\simeq\mathbf Z_2,\quad z=1+2i,
 \qquad T_e=T_1^{2^{e-1}} .
\]
In fact a Gaussian unit has exactly one of its two coefficients odd, and multiplication by \(i\) moves it into \(T_1\) if necessary. After scaling by an odd rational unit every element of \(T_e\) is uniquely \(1+2^ebi\), \(b\in\mathbf Z_2\). Squaring sends \(b\) to \(b/(1-2^{2e}b^2)\) on the next layer, preserving oddness. Each successive index is two, proving the displayed assertion by finite quotients and completeness.

The square of the local quartic character at \(z\) equals
\[
 \psi_2(z)^2=(\Delta,z)_{M_2,2}=(\Delta,5)_{\mathbf Q_2,2}
                  =(-1)^{v_2(\Delta)} .
\]
Here the middle symbol is the quadratic Hilbert symbol and \(N(z)=5\); the last equality is the unramified quadratic character belonging to \(\mathbf Q_2(\sqrt5)\). If \(v_2(\Delta)\) is odd, \(\psi_2(z)\) has order 4. The least \(e\ge0\) with \(\psi_2(T_e)=1\) is exactly 3. If \(v_2(\Delta)\) is even then \(\psi_2(z)=\pm1\). The original curve or its rational quadratic twist by 2 can be selected so that this value is \(-1\). Indeed the discriminant of the twisted curve is \(2^6\Delta\) up to a twelfth power, representing \(4\Delta\) modulo fourth powers in \(M\), and the quotient of quartic characters is \((2,\cdot)_{M_2,2}\), with value \((2,5)_{\mathbf Q_2,2}=-1\) at \(z\). In the selected model the least exponent is exactly 2. Quadratic twisting preserves \(J,k,K\) and the projective representation at the exceptional prime; the field \(H\) is henceforth that of the selected curve.

Put \(e=3\) or 2 as just shown. Take an odd \(F\) divisible to sufficient order by every odd conductor prime of \(\psi\) (arbitrarily large multiples are available), and put \(f=2^{e-1}F\). Write \(H_f,H_{2f}\) for the ring class fields of \(M\). The exact local calculation and Artin reciprocity give
\[
       H\subset H_{2f},\qquad H\not\subset H_f,\qquad
       Mk\subset H_f,\qquad HH_f=H_{2f}.
\]
For the third inclusion use \(\psi_2^2(T_{e-1})=1\). For the last, the ring class number doubles from \(f\) to \(2f\) because both conductors are even, \(f>1\) and both orders have units \(\{\pm1\}\). The odd local data were already absorbed by \(F\). The same statements hold after adding any prime \(p>3\) to the odd part of \(f\).

Let \(\alpha_f\) be the principal real singular modulus of \(\mathcal O_f\), \(B_f=\mathbf Q(\alpha_f)=H_f^{\langle c\rangle}\). The true CM two-division sign gives
\[
                    H_{2f}=H_f(\sqrt{\alpha_f-1728}).
\]
Indeed the projective sign of \(a+2^{e-1}b i\in\mathcal O_{f,2}^\times\), acting on the free rank-one \(\mathcal O_f/2\)-module, is \((-1)^b\); its kernel is exactly \(\mathcal O_{2f,2}^\times\). Away from 2 the level and modulus are unchanged. The CM reciprocity theorem (units \(\pm1\) act trivially on two-torsion) identifies this extension with the unique index-two ring-class step above \(H_f\). For every nonexceptional \(j\) the sign squareclass is \(j-1728\), by \(c_6^2=(j-1728)\Delta\). The singular modulus here is neither 0 nor 1728 since \(f\ge2\).

The positive square root \(s=\sqrt{\alpha_f-1728}\) exists for the principal embedding since \(\alpha_f=j(fi)>1728\). The nontrivial automorphism of \(H_{2f}/H_f\) sends both \(A\) and \(s\) to their negatives. Therefore
\[
                       \gamma_f=s/A\in B_f,\qquad
             \gamma_f^2=(\alpha_f-1728)/\sqrt\Delta .
\]
This is an equality in the actual original cyclic quartic field and the specified neighboring ring class fields.

## The fixed curve retaining the fourth root and projective full four-marking

Write the standard octahedral \(X(4)\) parameter as \(z\), with
\[
 j=16\,\frac{(z^8+14z^4+1)^3}{z^4(z^4-1)^4}.
\]
The polynomial identity
\[
 (u^2+14u+1)^3-108u(u-1)^4=(u^3-33u^2-33u+1)^2
\]
shows that adjoining the genuine fourth root of \(j-1728\) gives the genus-five curve
\[
 \mathcal Y:\quad W^2=z^{12}-33z^8-33z^4+1,\qquad
 \sqrt[4]{j-1728}=\frac{2W}{z(z^4-1)} .
\]
The branch polynomial has twelve simple zeros: at a zero \(z\ne0\) one has \(W^2/z^6=(z^2+z^{-2})((z^2+z^{-2})^2-36)\), and the three branch values \(0,\pm6\) avoid the two critical values \(\pm2\). The twelve zeros and unramified infinity give genus five. This normalization can be made on the actual four-division field after a rational quadratic twist: \(\Delta\) and \(j-1728\) differ by a rational square since their product is \(c_6^2\), and twisting changes the fourth-power class of \(\Delta\) by a rational square. Precisely a twist by \(c_6/\Delta\) gives class \(j-1728\).

There is an explicit decomposition over \(\overline{\mathbf Q}\)
\[
 \operatorname{Jac}(\mathcal Y)\ \sim\
       E_{1728}^{\,3}\ \times\ E_{54000}^{\,2},
\]
where the subscripts are the actual \(j\)-invariants; only finitely many constant extensions, independent of the original curve, enter the displayed maps. Indeed put \(x=z^2+z^{-2}\), \(y=W/z^3\). Then
\[
 E_{1728}: y^2=x^3-36x,\qquad dx/y=2(z^4-1)dz/W .
\]
The symmetry \(z\mapsto (z+1)/(z-1)\) of the branch polynomial lifts over a constant extension: after clearing \((z-1)^{12}\) the polynomial is \(-64\) times the original one. Applying this and \(z\mapsto iz\) to the displayed differential produces the three-dimensional span of \(z^4-1,z^3,z\) in the numerator. The other quotient, with \(v=y(z^2-z^{-2})\), is
\[
              v^2=x(x^2-36)(x^2-4).
\]
Its two independent differentials \(dx/v,x\,dx/v\) pull back to \(2z^2dz/W,2(1+z^4)dz/W\). Together the five pullbacks span all holomorphic differentials on \(\mathcal Y\). After \(x=2X\) and a constant rescaling of \(v\), the genus-two quotient reads \(V^2=X(X^2-1)(X^2-9)\). Its two elliptic quotients have coordinates
\[
       Z=X+3/X,\quad U_\pm=V(X\pm\sqrt3)/X^2,\qquad
       U_\pm^2=(Z^2-16)(Z\pm2\sqrt3).
\]
The pullbacks of \(dZ/U_\pm\) are \((X\mp\sqrt3)dX/V\), independent. In either curve the Legendre parameter satisfies \(\lambda(1-\lambda)=1/16\), giving \(j=54000\), the discriminant \(-12\) CM invariant. The spanning of the five differentials proves the isogeny.

## Five original anti-invariant projections and an absolute principal-divisor test

Put \(D_0=J-1728\) and retain the chosen Weierstrass model of the preceding quartic matching. Write \(D=\Delta(E)\), \(c=D/c_6\), so \(D=c^2D_0\). In order to keep this *same* four-division field, take the central quadratic twist
\[
 Y_c:\quad W_c^2=cP(z),\qquad P=z^{12}-33z^8-33z^4+1,\qquad
 A_c=\frac{2W_c}{z(z^4-1)},\quad A_c^4=c^2(j-1728).
\]
Thus at the original fiber one has \(A_c^4=D\). This twist allows the model selected at 2 in the first section to be used unchanged. Fix \(F_0=\mathbf Q(i,\sqrt3)\), \(\widetilde H=F_0(\sqrt[4]D)\), \(F_1=F_0(\sqrt D)=F_0(\tau)\) with \(\tau=\sqrt{D_0}\). When \(k=\mathbf Q(\sqrt D)\ne\mathbf Q(\sqrt3)\), Kummer theory gives \(\operatorname{Gal}(\widetilde H/F_0)=C_4\). Write \(s\) for its central involution, which fixes \(F_1\) and negates \(\sqrt[4]D\). The hypothesis \(k\ne\mathbf Q(\sqrt3)\) holds on the two genuine dyadic branches of the positive integral \(p\equiv1\bmod12\) core in R1940: for odd \(t\), \(k_2=\mathbf Q_2(i)\); for even \(t\), the fundamental discriminant of \(k\) has 2-exponent 3. The quadratic field \(\mathbf Q(\sqrt3)\) has neither local behavior.

Here are the exact twists in the five maps. At \(c=1\), take \(x=z^2+z^{-2},y=W/z^3,v=y(z^2-z^{-2}),X=x/2,V=v/4\). Then \(V^2=2X(X^2-1)(X^2-9)\). With \(Z=X+3/X\) and \(U_\pm=V(X\pm\sqrt3)/X^2\), one gets
\[
 U_\pm^2=2(Z^2-16)(Z\pm2\sqrt3).
\]
Putting \(x'=2Z,y'=2U_\pm\) and translating \(x'\) to short form gives coefficients \(-80,\mp1408\sqrt3/9\). These are the twists by \(\mp4/\sqrt3\) of \(E_b:y^2=x^3-15x+22\). Both twisting factors represent \(\sqrt3\) in \(F_0^\times/(F_0^\times)^2\), since \(-1=i^2\) and \(4/3\) is a square. The other three maps, obtained from \(x,y\) by the identity, \(h(z)=(z+1)/(z-1)\) and composition with \(z\mapsto iz\), land on \(E_a:y^2=x^3-36x\). The lift of \(h\) sends \(W\mapsto8iW/(z-1)^6\); \(z\mapsto iz\) preserves \(W\). All five maps commute with hyperelliptic negation on the source and elliptic negation on the target. Thus on \(Y_c\) they land over \(F_0\) on \(E_a^{(c)}\) three times and \(E_b^{(c\sqrt3)}\) twice. A superscript denotes the usual quadratic twist \(y^2=x^3+d^2a x+d^3b\).

For any specified marked point \(P\) on \(Y_c\) over a finite extension of \(\widetilde H\), take its divisor trace \(\mathscr D=\operatorname{Tr}_{\kappa(P)/\widetilde H}[P]\), after base change to \(\widetilde H\). The same arguments apply to an integral linear combination of such orbits. The original signed trace
\[
                       \mathscr D^-=(1-s)\mathscr D
\]
has degree zero; a rational base cusp is unnecessary. Its five elliptic pushforwards are actual points in the \(s\)-anti-invariant subgroups over \(\widetilde H\) of the five target twists. Quadratic descent along \(\widetilde H=F_1(\sqrt{\sqrt D})\) identifies them with five \(F_1\)-points \(Q_1,\ldots,Q_5\) on
\[
                         E_a^{(\tau)}\quad(3),\qquad
                         E_b^{(\sqrt3\,\tau)}\quad(2).
\]
Indeed the combined first twist is \(c\sqrt D=\pm c^2\tau\), with the sign a square over \(F_0\), and the second has the additional factor \(\sqrt3\). These twists at the actual \(J\) are independent of the chosen rational model.

**Annihilator.** Every torsion point on either of these two curves over \(F_1\) has order dividing 24. Each becomes a point of its fixed curve \(E_a,E_b\), respectively, over \(F_0(\sqrt[4]{D_0})\) or \(F_0(\sqrt[4]{3D_0})\). Each extension of \(\mathbf Q\) is a compositum of the splitting field of a rational binomial \(X^4-d\) with a biquadratic field; its Galois group embeds into \(D_8\times (C_2)^2\), and has exponent dividing four. In particular every finite residue degree divides four, including at ramified primes by passage to a decomposition-group quotient. The CM field of \(E_a\) is \(\mathbf Q(i)\). For the other curve this need not be taken from a table: translate \(y^2=x^3+1\) by \(x=X-1\) to obtain \(y^2=X^3-3X^2+3X\); the quotient by its rational two-torsion has equation \(y^2=X^3+6X^2-3X\), and \(X=x-2\) gives \(E_b:y^2=x^3-15x+22\). Hence \(E_b\) is two-isogenous to a curve with CM field \(\mathbf Q(\sqrt{-3})\). Both fixed curves have good supersingular reduction at \(q=11,23,47\), since these primes are \(11\bmod12\) and inert in both CM fields \(\mathbf Q(i)\) and \(\mathbf Q(\sqrt{-3})\). One may alternatively verify the three traces directly by point counts. The characteristic polynomial is \(X^2+q\), whence fourth Frobenius acts as \([q^2]\) on the reduction. Reduction injects prime-to-\(q\) torsion. Thus the prime-to-\(q\) part of any order divides \(q^2-1\). The three values are \(120,528,2208\); the first two have gcd 24, the third excludes the remaining possible 11-primary part, and the first excludes 23-primary torsion. This proves the assertion for both factors.

**Isogeny kernel.** Let \(F\) be the homomorphism from \(\operatorname{Jac}(Y_c)\) to the product of the five targets given by pushforward, and \(F^\vee\) the sum of the pullbacks. The three maps through \(E_a\) have degree four, since \(z^2+z^{-2}\) has degree four on the \(z\)-line and both hyperelliptic coordinate maps have degree two. The map to the genus-two quotient likewise has degree four. Each of its maps to the two elliptic quotients has degree two since \(Z=X+3/X\) has degree two on the \(X\)-line. The five quotient maps have pairwise vanishing cross-compositions. To see this for the first three and the final two-dimensional summand, apply the commuting involutions \((z,W_c)\mapsto(-z,-W_c),(1/z,-W_c/z^6)\) to the holomorphic differentials. The numerator eigenspaces \(z^4-1,\ z^3+z,\ z^3-z,\ \langle z^2,1+z^4\rangle\) have sign pairs \((+,-),(-,+),(-,-),(+,+)\), respectively. The last two elliptic quotients are separated on the genus-two Jacobian by the involution \(X\mapsto3/X,V\mapsto 3\sqrt3 V/X^3\), which fixes \(Z,U_+\) and negates \(U_-\). Its pushforward and pullback commute through the intervening degree-four map by \(g_*g^*=[4]\). Opposite characters force zero on any mixed homomorphism; one can equally check on characteristic-zero differentials. Consequently
\[
                FF^\vee=\operatorname{diag}(4,4,4,8,8).
\]
Here the entries are multiplication maps. The spanning of the five differentials proves \(F\) is an isogeny. Composing \(F^\vee\) with the diagonal \((2,2,2,1,1)\) gives a right inverse up to \([8]\), hence also a left inverse up to \([8]\). It follows that \(\ker F\) is killed by 8 for all \(c\).

For any actual orbit or signed combination as above, the following are equivalent:
\[
 \mathscr D^-\text{ has torsion divisor class}
 \quad\Longleftrightarrow\quad [24]Q_j=0\ \ (1\le j\le5)
 \quad\Longleftrightarrow\quad 192\mathscr D^-\text{ is principal}.
\]
When principal, the function can be chosen over \(\widetilde H\) by Hilbert 90. This equivalence applies to the CM-marked orbits also. One arithmetic sufficient condition is that both of the displayed quadratic twists over \(F_1\) have 2-Selmer dimension two: they have all of their two-torsion rational, and the Kummer exact sequence then forces rank zero. For an explicit full-two-descent use the three roots \(0,\pm6\tau\) and \(2w,(-1+2\sqrt3)w,(-1-2\sqrt3)w\), respectively, with \(w=\sqrt3\,\tau\). The triples of squareclasses have square product; outside primes over \(6\) and the numerator/denominator of \(J-1728\) their valuations are even. The local images impose the two usual differences of the three equations \(x-e_i=d_i y_i^2\). The ambient finite squareclass group includes elements with even valuations outside this set, including possible class-group two-torsion. Direct computation of the five multiples in the equivalence also works when either rank is positive. The final section supplies infinitely many individual principal traces without a rank-zero hypothesis.



## Complete original and CM orbits at the matched conductor

Assume the original mod-four image is full and \(k\ne\mathbf Q(\sqrt3)\), as in R1327 and R1940 for the positive integral \(p\equiv1\bmod12\) core. We may add 3 to the prescribed odd conductor. Then \(F_0\subset H_f\): the quadratic character for \(\mathbf Q(\sqrt{-3})\), composed with norm from \(M=\mathbf Q(i)\), kills every local order unit for the conductor 3, since the norm of a unit rational modulo 3 is a square modulo 3. Its extension \(M(\sqrt{-3})=M(\sqrt3)\) is thus contained in \(H_3\).

The full geometric deck group of \(Y_c\to X(1)\) over \(F_0\) consists of the 48 transformations \((g,\eta)\) where \(g\) is an octahedral transformation of the projective \(z\)-line, \(\eta\in\boldsymbol\mu_4\), \(A_c\mapsto\eta A_c\), and \(\eta^2=\operatorname{sgn}(g)\). Indeed the transformations \(z\mapsto iz,(z+1)/(z-1)\) lift as above and preserve \(j\). The orbit of infinity on the \(z\)-line has six elements \(0,\infty,\pm1,\pm i\), with stabilizer of order at least four, so the group on \(z\) already has order at least 24 and hence exactly 24 by the degree of \(j\). It is the group \(S_4\) of rotations of the octahedron. The square of the indicated lift of \((z+1)/(z-1)\) is the central sign on \(W_c\). The nontrivial sign on \(A_c^2\) is the unique quadratic character of \(S_4\). This proves the description of the 48 transformations, all defined over \(F_0\).

For the original \(J\), over \(M\) the full four-division field \(L\) has group \(\mathrm{SL}_2(\mathbf Z/4)\) of order 48, and its projective four-markings have group \(S_4\). The cyclotomic determinant identifies the base \(M\). The original \(H=M(\sqrt[4]D)\) is cyclic quartic over \(M\) and lies in \(L\). The commutator subgroup has index at least four and maps onto \(A_4=[S_4,S_4]\), hence has order exactly twelve and maps isomorphically to \(A_4\). Thus \(H\) is the maximal abelian extension of \(M\) in \(L\). Moreover \(F_0\cap L=M\), since its only possible additional quadratic extension would be \(M(\sqrt3)\), whereas the unique quadratic in \(H/M\) is \(Mk\), with \(k\ne\mathbf Q(\sqrt3)\) real. The orbit of an original point after choosing \(A_c=A=\sqrt[4]D\) over \(\widetilde H\) is exactly the entire twelve-point fiber over \(A\). The analogous orbit over \(-A\) is its opposite. Their divisor difference is the divisor of
\[
                         \Phi_A=(A_c-A)/(A_c+A).
\]
The source here is nonstacky, so all marks occur with multiplicity one.

On the CM side fix the principal \(\alpha=\alpha_f\), and a point \(P\) of \(Y_c\) above it with one projective four-marking and one fourth root \(a=A_c(P)\). One has \(a^2=\pm c\sqrt{\alpha-1728}\). CM reciprocity gives \(H_f(z(P))=H_{4f}\). Explicitly multiplication by \(a_0+fbi\) in the basis \(1,fi\) has matrix \(\bigl(\begin{smallmatrix}a_0&-f^2b\\ b&a_0\end{smallmatrix}\bigr)\). Since \(f\) is even, its determinant is 1 modulo four and its projective class modulo four depends on \(b/a_0\bmod4\). Its kernel on the order units is precisely the next order of conductor \(4f\); at odd primes the moduli agree, and the global units \(\pm1\) act projectively trivially. The relative group is cyclic of order four, acting by a four-cycle \(g\) on the octahedral chart. Pick \(\sigma\in G_{H_f}\) mapping to a generator. It is the nontrivial automorphism on \(H_{2f}/H_f\), hence restricts to \(s\) on \(\widetilde H\). Since \(\sigma(a^2)=-a^2\), one has \(\sigma(a)=\pm ia\). There is a deck transformation \(u=(g,\pm i)\) such that \(\sigma(P)=u(P)\).

Let \(\mathscr D=\operatorname{Tr}_{\kappa(P)/\widetilde H}[P]\) be the actual complete CM orbit, as above. Because \(\sigma\) normalizes \(G_{\widetilde H}\) and \(u\) is defined over \(F_0\), it follows that \(s\mathscr D=u\mathscr D\), \(u^2\mathscr D=\mathscr D\), and \(u\mathscr D^-=-\mathscr D^-\). Now \(u^2=(g^2,-1)\) where \(g^2\) is a nonidentity element of the Klein four subgroup. All four lifts \((v,1)\) of that subgroup fix the genus-two map \((x,v_{\rm hyp})=(z^2+z^{-2},(W_c/z^3)(z^2-z^{-2}))\) pointwise, seen from the two displayed generators. Therefore \(u^2\) acts as hyperelliptic negation on the genus-two quotient, and both of the \(E_b\) pushforwards of \(\mathscr D^-\) vanish. Indeed \(\mathscr D\) is a union of two-point \(u^2\)-orbits (the nonstacky \(\alpha\) has trivial deck stabilizer), and the image of each such pair on either elliptic curve sums to zero. On the unique nontrivial Klein-four character that is positive on \(g^2\), the remaining central sign causes \(u^2\) to negate the elliptic differential. For the corresponding map \(h:Y_c\to E_a^{(c)}\), \(h(u^2P)+h(P)\) is constant, since its differential vanishes. Paired traces for \(\mathscr D\) and \(u\mathscr D\) contain the same number of pairs, so the pushforward of \(\mathscr D^-\) here is also zero. The other two character lines are exchanged by \(u\), because conjugation by a four-cycle permutes the other two nontrivial elements of the Klein four group. Choose one of the explicit degree-four maps \(h\) on one of those axes and use \(h\circ u\) for the other. Their pushforwards of \(\mathscr D^-\) are negatives of each other. The latter map is a degree-four quotient on that other axis, so it can replace the previous degree-four map in the orthogonal isogeny proof. Thus the 192-test for this CM orbit only requires **one** actual point \(Q\in E_a^{(\tau)}(F_1)\) to satisfy \([24]Q=0\).

There is also an exact evaluation in the opposite direction. Since \(u^2:a\mapsto-a\) pairs the members of the CM orbit, the value of the original full-source function is
\[
                              \Phi_A(\mathscr D)=1.
\]
There is no zero or pole since the non-CM original \(J\) differs from \(\alpha\). This equality holds whether or not \(Q\) is torsion. In particular, if a multiple of the CM trace difference is principal, Weil reciprocity against the displayed full-source divisor yields value one. This obstruction to the specific norm persists on adjoining all the marked points in these Gaussian CM orbits. In fact \(L\cap H_{4f}=H\) by the abelianization calculation and the inclusion \(H\subset H_{2f}\). All conjugate CM \(z\)'s already lie in \(H_{4f}\); their extra fourth roots are square roots of elements of this field, since the first square roots are in \(H_{2f}\). The corresponding normal compositum over \(H_{4f}\) is a 2-extension. The original group \(\operatorname{Gal}(LH_{4f}/H_{4f})=A_4\) has no nontrivial 2-group quotient. The full original twelve-point orbit therefore persists even over that simultaneous marked CM field. A proposed nontrivial value would require additional data outside this construction, or a different source divisor and its own arithmetic proof.



## Infinitely many matched conductors with a principal complete trace

Fix the dyadic exponent and any allowed odd conductor divisibilities from the preceding construction, including 3. There exist infinitely many matched conductors for which the two points above any one Gaussian projective four-marking are conjugate over the field of the marking. The signed complete orbit divisor is then principal already with exponent one.

**Prescribing the prime-to-\(q\) CM order.** Choose a prime \(q\ge7\), inert in \(M\), outside the prescribed primes and the numerator and denominator of \(c\). Let \(\bar E/\overline{\mathbf F}_q\) have \(j=1728\), \(O=\operatorname{End}(\bar E)\), \(B=O\otimes\mathbf Q\). The Gaussian automorphism gives \(M\subset B\); \(O\) is maximal and \(B\) ramifies precisely at \(q,\infty\). For each prescribed \(l\ne q\), conjugate the local embedding of \(M_l\) into \(B_l=M_2(\mathbf Q_l)\) so that the exactly optimal local order is \(\mathbf Z_l+l^{a_l}\mathcal O_{M,l}\). Indeed in the regular representation the rank-two lattice given by that order is its own multiplier ring, also when \(M_l\) splits. Choosing a basis carries that lattice to the standard one. This property persists on an open neighborhood of the chosen conjugator because left multiplication by \(O_l^\times\) fixes \(O_l\). Simultaneous weak approximation in the four-dimensional rational vector space \(B\) gives a single invertible \(b\in B\) in all these neighborhoods. The global multiplier order is \(b^{-1}Ob\cap M=\mathcal O_{f_0}\) with exactly the specified \(v_l(f_0)\); at \(q\) it is maximal because the local division algebra has a unique maximal order. In particular \(q\nmid f_0\). Apply the level-one case of Cornut–Jetchev's general Theorem 3.1 and Corollary 3.2, together with the optimal-embedding interpretation in §3.6 and Remark 1 there. They identify this embedding, up to the conjugate CM orientation, with a CM elliptic curve of exact conductor \(f_0\) reducing to \(j=1728\). These statements permit the nonmaximal global order here. The analogous modular-curve formulation is Corollary 4.1; its section is stated for auxiliary level \(N>1\), so we use the preceding general theorem directly at level one. [Cornut–Jetchev, §§3.5–3.6](https://webusers.imj-prg.fr/~christophe.cornut/papers/liftings.pdf#page=9).

**One descending isogeny.** Take a cyclic quotient of order \(q\) of this CM elliptic curve. On the generic Tate lattice \(M_q\), an index-\(q\) overlattice of \(\mathcal O_{M,q}\) has multiplier \(\mathbf Z_q+q\mathcal O_{M,q}\), since \(M_q/\mathbf Q_q\) is unramified quadratic. Outside \(q\) the CM order is unchanged, giving exact conductor \(f=qf_0\). Its reduction has \(j=1728\): in the supersingular fibre the order-\(q\) kernel is \(\ker\mathrm{Fr}_q\) and its quotient is the Frobenius twist. The degree-one local conductor at \(q\) is precisely a level-one quasi-canonical lifting. Gross, Proposition 5.3(2),(3), gives absolute ramification index \(q+1\) after unramified base change and valuation \(1/(q+1)\), normalized by \(v(q)=1\), for its *fine* formal deformation coordinate. To pass to the coarse \(j\), one can add a prime-to-\(q\) full level through the finite étale forgetful map on the moduli stack. In a fixed residue disc of a marking the \(j=1728\) section lifts unramifiedly; the two horizontal factors of its multiplicity-two coarse divisor coincide. Equivalently in characteristic bigger than three take the short model \(y^2=x^3+a x+b\), fix the unit \(a\) by a fourth root reducing to the chosen frame, and use \(b\) as fine deformation coordinate. Here \(j-1728\) is \(b^2\) times a unit. An integral change from Gross's parameter to \(b\) has a constant term in \(q\mathcal O^{\rm nr}\) and linear term a unit. The resulting coarse valuation is
\[
                  v(\alpha_f-1728)=2/(q+1).
\]
This calculation allows the unramified canonical center for the chosen embedding to be a different section from the chosen \(j=1728\) lift. [Gross, On canonical and quasi-canonical liftings, Proposition 5.3](https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf).

**The actual marking and trace.** Write \(H_m\) for the Gaussian ring class field of conductor \(m\). At \(q\), \(H_{4f_0}/M\) is unramified and the relative ramification index of \(H_{4f}/H_{4f_0}\) is \(q+1\): the local units quotient is \(\mathbf F_{q^2}^\times/\mathbf F_q^\times\), and the global units of the even base order are precisely \(\{\pm1\}\). The fine projective four-marking is defined over \(H_{4f}\); on a basis \(1,fi\) its stabilizer at 2 is the units of \(\mathcal O_{4f,2}\), since the matrix of \(a+fbi\) has lower left \(b\). Also \(w=A(P)^2=\pm c\sqrt{\alpha_f-1728}\) lies in \(H_{2f}\subset H_{4f}\) by the true two-division sign. At the identified place of \(H_{4f}\),
\[
                 \operatorname{ord}(w)=(q+1)\cdot\tfrac12v(\alpha_f-1728)=1.
\]
It follows that \(A(P)\) generates a genuine quadratic extension of \(H_{4f}\); its nontrivial element fixes \(z\) and changes \(W\) to \(-W\). Every ring-class conjugate root has the same property at a conjugate place. Changing the projective marking leaves \(A(P)^2\) unchanged up to sign. Since \(\widetilde H\subset H_{2f}\), the full orbit above \(\widetilde H\) breaks into pairs \(P'+\iota P'\). Each pair is a fibre of \(z\), hence is linearly equivalent to the fixed pole divisor of \(z\). The two complete traces differ by a principal divisor; explicitly their difference is the divisor of the quotient of the two monic orbit polynomials in \(z\) whose roots are the \(z(P')\) of the pairs, counted with multiplicity. These polynomials lie in \(\widetilde H[Z]\). Infinitely many \(f\) result, for example by prescribing an unbounded exact exponent at one odd prime distinct from \(q\).

The vanishing here occurs on a complete CM orbit containing both lifts. It supplies no principal divisor for a single choice from each pair. Evaluation on a further rational orbit need not retain a nontrivial Cartan character; that extra condition would have to be proved to draw an exceptional-prime conclusion.


For the CM reciprocity used with both marked orders, the finite-idelic statement that transports a CM lattice and its torsion marking gives the stabilizer as the units of the multiplier order acting trivially on the specified projective marking. [Main theorem of complex multiplication, Theorem 3](https://www.math.iitb.ac.in/~dprasad/mri-cm.pdf#page=7).
