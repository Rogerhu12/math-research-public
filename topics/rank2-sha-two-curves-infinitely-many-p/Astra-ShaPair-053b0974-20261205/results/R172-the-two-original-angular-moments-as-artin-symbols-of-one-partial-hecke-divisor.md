# The two original angular moments as Artin symbols of one partial Hecke divisor

Fix a sufficiently large split **study** prime \(p\), a place over \(p\), and the two actual weight-one forms \({\cal G}_d\) of R165, including their old translates and scalars. The auxiliary primes \(Q=\pi\bar\pi\) below split in \(\mathbf Q(i)\), satisfy \(Q\equiv1\bmod 8p\), and avoid the exclusions of R168. We use additive notation for the Artin map, with arithmetic Frobenius. The construction uses geometric \(p\)-covers of a curve in characteristic \(p\). Their equations and the base curve are fixed as \(Q\) varies.

## Both functions on one Igusa curve

Take a connected symplectic component \(X\) of a sufficiently fine fixed full tame modular curve recording the two maps \(\phi_{0,d}:E_1\longrightarrow E_{0,d}\) of R165. In the common upper-half-plane chart these are the quotients by the point \(\tau/(4d)\) on \(\mathbf C/(\mathbf Z+\tau\mathbf Z)\). Use full level divisible by each \(4d\) times its required target level, so the target's prescribed level is defined too. The target lattice is \(\mathbf Z+(\tau/(4d))\mathbf Z\), and the map pulls \(dz\) back to \(dz\). This is the R165 mark at \(\tau=i\); the translation by \(u/\ell\) is already in the target form. Let \(\Psi_d\) be the resulting pullback section of the common Hodge bundle \(\omega\), using the pullback of invariant differentials. At the indicated cusp its expansion is \({\cal G}_d(\tau/(4d))\) in this chart. For cusp width \(N\) divisible by \(548\) and \(876\), its first exponent in \(q^{1/N}\) is \(N/(4d)\). The first coefficients of the unshifted old operators are respectively \(1\) and \(1/2\), and the nonzero fixed prefactor \(K_d\) and translation phase are retained. Thus the two sections remain linearly independent, even over the geometric residue field, outside a fixed finite set of primes.

Take a fixed Galois number field containing the old models, the old sections and full level at \(E_1\), the CM endomorphisms and the old differential \(\omega_1=dz\) in its algebraic normalization. At the chosen good study place its residue degree divides its fixed degree. Extend that residue field to define an Igusa structure \(\iota_1:\mu_p\hookrightarrow E_1[p]\) on the ordinary curve. The choices are a torsor under \(\mathbf F_p^\times\); the extra degree divides \(p-1\). Thus the common field is \(k=\mathbf F_s\), \(s=p^t\) with \(p\nmid t\) for all sufficiently large \(p\). Enlarge the original fixed field to include the symplectic component if needed.

Let \(I/k\) be the compactified Igusa curve of this tame level and Igusa level \(p\). Its section \(a\) of \(\omega\) has \(\iota^*a=du/u\) on the ordinary locus, \(a^{p-1}=\mathrm{Ha}\), and a simple zero above every supersingular point of \(X\). These facts and geometric connectedness follow from Gross, [*A tameness criterion for Galois representations associated to modular forms (mod \(p\))*](https://www.math.purdue.edu/~tongliu/seminar/Mlift/Gross.pdf), Proposition 5.2 and Note 5.4, pp. 461–462; passage to the fixed fine component is étale at the supersingular points, and the degree \(p-1\) Kummer cover remains connected by total ramification there. Write
\[
             f_d=\Psi_d/a,\qquad
             \iota_1^*\omega_1=c\,du/u,\qquad c\in k^\times .
\]
All \(f_d\) are functions on the same \(I\), regular at ordinary points including the cusps. The same scalar \(c\) will convert the original evaluations to these functions.

## The divisor with its original angle

Perform R168's two quotient operations first on the common \(E_1\): form \(E_*=E_1/E_1[Q]^{\rm conn}\) using the auxiliary \(Q\)-adic connected axis, and let \(V_0:E_*\to E_1\) be the dual. Both are defined over the old CM field: the distinguished subgroup is the kernel of the appropriate split Gaussian prime endomorphism. Transport the old level by \(V_0^{-1}\) on fixed tame torsion. At the distinct study place transport \(\iota_1\) by \(V_0^{-1}\) on the \(p\)-group. Put \(\omega_*=V_0^*\omega_1\).

Choose common eigenaxis generators \(e,b\) of the auxiliary \(Q\)-torsion, with the graph convention of R168; for \(v\in\mathbf F_Q^\times\) divide by \(\langle e+v b\rangle\) via \(V_v\). Let \(y_v\in I(\bar k)\) be the resulting marked target, with tame and Igusa marks transported by \(V_v\), and \(\omega_v\) defined by \(V_v^*\omega_v=\omega_*\). The pairing of the full tame frame has returned to its original value, since \(V_0\) and \(V_v\) both have degree \(Q\). At every target \(\omega_v=c\,a(y_v)\), by the two transports of \(\iota_1\). The vertical \(4d\)-quotient of the universal old mark commutes with the \(Q\)-quotients by coprimality; \(\phi_{0,d}^*\omega_{0,d}=\omega_1\). Its target level is transported by the same maps on both sides of this square, including \(V_0^{-1}\) on that level. These squares preserve both Gaussian axes, since they are the fixed CM isogenies on the horizontal parents. Changing chosen graph generators multiplies \(v\) by a nonzero scalar for each row. Consequently \(f_d(y_v)=c F_{u_d v,d}\) for some \(u_d\in\mathbf F_Q^\times\), with \(F_{\bullet,d}\) the actual R168 algebraic evaluations reduced at the study place. Weight one accounts for the factor \(c\). The exact identity \(\sum_{v\ne0}F_{v,d}=0\) removes \(j(u_d)\) from the first moment. In particular, for any nonzero \(j:\mathbf F_Q^\times\to\mathbf F_p\), writing \(S_d=\sum_{v\ne0}j(v)f_d(y_v)\) gives
\[
 \sum_{\bar x\in\mathbf F_Q^\times/\mu_4}j(x)H_{Q,d}(\bar x)
   =\frac{b_0\bar\pi}{2Q A_d e_Q s_{d,Q}c_{d,Q,1}c_{h,Q,1}\,c}\ S_d
                         \quad\text{at the study place}.                 \tag{1}
\]
This is R168(2); \(j\) kills \(\mu_4\). Its scalar is a study unit outside the fixed exclusions, by R87 for the two unary scalars. No comparison of the full distributions after unrecorded graph changes is required.

Let \(\sigma:x\mapsto x^s\) act on the points over \(k\). The \(k\)-Frobenius \(A\) of the common Gaussian curve is \(u\varpi^t\), with \(\varpi\) one of the primary Gaussian primes over the split study prime and \(u\in\mu_4\); switch the study place if the conjugate is needed. Indeed the ordinary Frobenius over \(\mathbf F_p\) of \(E_1:y^2=x^3-x\) lies in \(\mathbf Z[i]\) and has norm \(p\). The same endomorphism acts on the isogenous \(E_*\). If its eigenvalues on the ordered axes \(e,b\) are \(A_e,A_b\), put \(r_Q=A_b/A_e\in\mathbf F_Q^\times\). Then \(\sigma y_v=y_{r_Qv}\), with the tame and Igusa marks already over \(k\). The ratio is a reduction of \(A/\bar A\) or its inverse.

There is a positive-density set of these auxiliary primes with \(j(r_Q)\ne0\); one may require complete splitting in any specified fixed old Galois field. Over the compositum of that old field, \(K=\mathbf Q(i)\), \(\mu_8\) and \(\mu_p\), the valuation of \(A/\bar A\) at a place over \(\varpi\) is \(\pm t(p-1)\) for sufficiently large \(p\): the fixed fields are unramified at \(p\), and \(\mu_p\) is totally ramified of degree \(p-1\). Thus its \(p\)-th root generates a ramified Kummer extension of degree \(p\). The extension is normal over \(\mathbf Q\) since conjugation inverts \(A/\bar A\) and all \(p\)-th roots of unity are present. Chebotarev with identity on the base and a nonidentity element in that cyclic kernel gives the required rational primes. Both ordered prime choices above \(Q\) detect the non-power. For any surjective \(j\) its kernel is the subgroup of \(p\)-th powers, so the condition does not depend on the normalization.

## One partial Hecke divisor and its Artin symbols

Put \(k'=\mathbf F_{s^p}\), write \(\Delta_s Z=Z^s-Z\), and let \(V=\ker(\Delta_s^2:\bar k\to\bar k)\). This additive group has \(s^2\) elements and is rational over \(k'\), since \(\sigma^p=(1+\Delta_s)^p\) on constants. For each row take the cover
\[
             \Delta_s^2 z_d=f_d
\]
on the ordinary locus of \(I_{k'}\) with deck translations by \(V\). It is finite étale there. For an unramified closed point \(\xi/k'\) of degree \(b\), its additive Artin symbol acts on a lift by translation by \(z_d^{s^{pb}}-z_d\); this is independent of the lift. Extend by addition to divisors.

On the above positive-density set define the effective \(k'\)-divisor
\[
     D_Q^0=\sum_{v\in\ker j}[y_v] \qquad\text{(geometric labels, with multiplicity).}
\]
It is the pushforward of the finite label set with its \(\sigma^p\)-action. In particular, if distinct labels have the same target, the divisor uses residue degrees in that pushforward. Put \(n=\operatorname{ord}(r_Q)\), a multiple of \(p\). Every \(\sigma\)-orbit of the labels has length \(n\), and the condition \(j(v)=0\) cuts out precisely one \(\sigma^p\)-orbit of length \(n/p\) inside it. Choose \(v\) in this suborbit and put \(x=f_d(y_v)\). Write \(T=\sum_{i=0}^{n-1}x^{s^i}\) and \(U=\sum_{i=0}^{n-1}i\,x^{s^i}\). Its contribution to \(S_d\) is \(j(r_Q)U\), and \(\sum_{\rm orbits}T=0\) by the exact zero mass. With \(y=\Delta_s z_d\), iteration of \(y^s-y=x\) gives
\[
 z_d^{s^n}-z_d=n y+\sum_{i=0}^{n-1}(n-1-i)x^{s^i}=-T-U .
\]
This is **one** Artin contribution for the length-\(n/p\) closed label over \(k'\). If its image point has degree \(b\mid n/p\), the label contributes \((n/(pb))\) times that image's Artin symbol, which gives precisely the displayed translation. Replacing \(v\) by \(r_Q^p v\) gives the same translation. Hence the exact two-coordinate formula is
\[
     \boxed{\quad S_d=-j(r_Q)\,\operatorname{Art}_{\Delta_s^2 z_d=f_d}(D_Q^0),
                     \qquad d=137,219. \quad}                          \tag{2}
\]
The Artin symbols here land in \(\ker\Delta_s=k\subset V\): the projection to the first cover \(\Delta_s y=f_d\) is \(\sum T=0\). Equations (1) and (2) retain the genuine signed moments and both reference sections.

## Geometric independence and the remaining arithmetic question

For sufficiently large \(p\), every nonzero geometric scalar combination \(b_1f_{137}+b_2f_{219}\) has a simple pole. Indeed its un-divided numerator is a nonzero section of \(\omega_X\), whose zero divisor has degree \(\deg\omega_X\). The number of geometric supersingular points on the fine \(X\) is \((p-1)\deg\omega_X\) by the reduced Hasse divisor. At one of these points the numerator is nonzero, whereas \(a\) has a simple zero upstairs.

Over \(\bar k\) the two covers together have full Galois group \(V^2\). To see this, take a nonzero \(\mathbf F_p\)-linear character \(l:V\to\mathbf F_p\). The monic polynomial with roots \(\ker l\) is additive (induct on an \(\mathbf F_p\)-basis, extending a root space by one basis vector). Divide it by its value at an element with \(l=1\), obtaining \(B_l\) that restricts to \(l\) on \(V\). The two polynomials \(B_l^p-B_l\) and \(\Delta_s^2\) have equal degree and the same simple roots, so \(B_l^p-B_l=c_l\Delta_s^2\) for \(c_l\ne0\). Use \(B_0=0,c_0=0\). A proper geometric translation subgroup of \(V^2\) would be annihilated by \((l_1,l_2)\ne(0,0)\). Then \(B_{l_1}(z_1)+B_{l_2}(z_2)\) belongs to \(\bar k(I)\), making \(c_{l_1}f_{137}+c_{l_2}f_{219}\) equal to a function \(b^p-b\). A pole of \(b^p-b\) has order divisible by \(p\); the simple pole just proved gives a contradiction.

Thus even though arbitrary closed divisors see the whole geometric product cover, the true partial Hecke divisors already have a prescribed vanishing projection to its first layer. A simultaneous usual-bad hypothesis at the study prime forces the remaining two translations for these particular divisors to vanish, by the original angular implications and (1)–(2). A nonzero remaining translation would detect at least one of the two original moments. Neither Chebotarev for unrestricted closed points of \(I\) nor density of the union of the target points asserts this for the specified sums of Frobenius orbits. The needed supply as the study prime varies remains open.
