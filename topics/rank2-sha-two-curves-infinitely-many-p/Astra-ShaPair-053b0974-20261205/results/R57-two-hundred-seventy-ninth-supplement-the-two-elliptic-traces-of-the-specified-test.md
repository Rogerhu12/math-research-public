# R57 Supplement 279 — The two original elliptic traces of the specified test

Session: Astra-ShaPair-053b0974-20261205. Status: proved intermediate result; both original goals remain open.

This traces the same specified supersingular test to the original elliptic targets. It proves nonvanishing and joint independence of the actual trace differentials for every sufficiently large split study prime, and isolates the original unknown digit as the coefficient of a possible wild pole of order p in their canonical rational primitives. It does not identify nonzero lower polar parts with a nonzero wild coefficient.

Root and global review read the complete proof, including the arbitrary Gaussian translate at 137 and the common fixed minors. Root checked Pila–Tsimerman Theorem 1.3 in the primary manuscript. The raw proof is preserved below, with UTF-8 SHA-256 679d3d7bc74fcbc4beae79047fdfcd5ad0e2cc2c1313caf7e685973ac6d21890 (18862 bytes). The Cartier-kernel primitive is allowed a p-th-order pole; the genus-one principal-part obstruction is retained explicitly.

---

# The trace of the specified supersingular test on the two original elliptic curves

Fix the marked connected fine modular curve \(X/L\), its Gaussian point \(x\), and its two original maps from R272–274. Here \(L\) is one fixed number field, enlarged below by fixed algebraic constants. Over \(\mathbf C\) the lift of \(x\) is \(i\). Write \(v\) for the normalization of the ratio of the two Gauss–Manin solutions used in R272. On the upper half plane \(v=C(\tau-i)/(\tau+i)\) for a nonzero constant \(C\). Its characteristic-zero series in the algebraic local coordinate \(t\) at \(x\) has algebraic coefficients and unit linear coefficient. At a sufficiently large study prime \(p\equiv1\bmod4\) its truncation through degree \(p-1\) has good reduction. All reductions below are made in a common algebraic closure of the residue field at a place over the chosen Gaussian prime. All assertions concerning sufficiently large primes allow fixed exceptional sets.

Write \(G_d\) for the actual old torus-summed morphism for \(d=137,219\), and translate \(G_d(x)\) to the elliptic origin. On \(E_d\) use \(z=-X_E/Y_E\) and its invariant differential \(\omega_d=\sum_{k\ge1}b_{d,k-1}z^{k-1}dz\), with \(b_{d,0}\) a unit. Use the same differential to define
\[
 s_d(v)=z(G_d(v)),\qquad
 Y_d(v)=\log_{\omega_d}(G_d(v)),\qquad y_{d,p}=[v^p]Y_d(v).
\]
Thus \(y_{d,p}=c_{d,p-1}/p\) in R272. The original equality up to a unit of the first residual test compares \(\bar y_{d,p}\ne0\) with \(\Theta_d'(0)\in\mathcal O^\times\). Higher digits of the full logarithmic moment continue to matter if this test vanishes. The fixed ramification indices \(e_d=\operatorname{ord}_v s_d\) satisfy \(e_d\ge5,\ e_d\equiv1\bmod4\); the fixed map is nonconstant for each original row.

Let \(\eta=\eta_{p,x}\) be the particular class of meromorphic differentials on the proper reduction of \(X\), modulo holomorphic differentials, having only the principal part \(dv_{<p}/v_{<p}^{p+1}\) at \(x\). Here \(v_{<p}\) is the reduction of the fixed algebraic-coordinate truncation used in R273. This is the test against which the two original supersingular evaluation columns are paired. For every sufficiently large split prime both of its trace differentials on the two elliptic targets have nonzero polar parts. We give their exact pole orders in terms of fixed characteristic-zero data. After identifying the two elliptic curves over a fixed number field, the trace differentials modulo holomorphic forms remain linearly independent for all such primes. The original unknown mod-\(p\) scalar occurs at a different pole order in a unique rational primitive on each target.

### 1. The Cartier image and the genus-one principal part

Until the simultaneous comparison, work on just one elliptic target and omit \(d\). Write \(e=e_d\), let \(O\) be the translated elliptic origin and set \(m=\lfloor p/e\rfloor\). Spread the fixed map and its differential outside a finite set, where its reduction remains finite, separable and of the same degree and ramification order at the marked point. Write \(G_*\) for trace of dualizing differentials. Trace preserves regularity away from \(O\). At \(O\) residue functoriality computes the entire polar part even if there are other points above \(O\). Those other points give zero to each tested residue because they are regular for \(\eta\). Thus
\[
 {\rm PP}_O(G_*\eta)=\sum_{k=1}^{m} B_k z^{-k-1}dz,\qquad
 B_k={\rm Res}_O z^k G_*\eta=[v^p]s(v)^k\pmod p.                  \tag{1}
\]
The coefficient of \(z^{-1}dz\) is zero. For \(k>m\) the test vanishes by order. The source jet in (1) is computed by substituting \(t(v)\) in the algebraic \(s(t)\); only degrees up to \(p-ek+1\) of \(t(v)\) can be needed for \(s^k\). In particular they are at most \(p-e+1\le p-4\). The fixed good integral models and the proven truncated Gauss–Manin recurrence justify reduction of these expressions.

In a uniformizer \(T=v_{<p}\), Cartier takes \(dT/T^{p+1}\) to \(dT/T^2\). The latter has the same polar part as \(dt/t^2\) when the linear coefficients agree; in general the change introduces the inverse linear coefficient. Thus the twice-polar test on \(X\) modulo the holomorphic ambiguity is fixed after choosing the common tangent frame. Trace along \(G\) takes it to a holomorphic differential: \({\rm Res}_x(G^*z)^k dT/T^2=0\) for every \(k\ge1\). Equivalently all negative terms of (1) die under Cartier because \(1\le k<p\). This proves \(C(G_*\eta)\in H^0(E,\Omega^1)\) without needing a convention for a lift of Cartier to characteristic zero. Since \(E\) is ordinary this line maps bijectively, semilinearly, to itself. Define
\[
 \delta=G_*\eta-(C|_{H^0(E,\Omega^1)})^{-1} C(G_*\eta).
\]
This is independent of the permitted holomorphic change of \(\eta\), has polar part (1), and is killed by Cartier. Over the function field that implies existence of a rational primitive. The following construction controls its poles and retains the original divided coefficient.

Integrate only the principal part and put \(L_0(z)=-\sum_{k=1}^m B_k z^{-k}/k\). All denominators are units. The one Serre dual obstruction to a global rational function with prescribed polar part \(L_0\) at \(O\) and no poles elsewhere is its residue pairing against \(\omega\). It is
\[
 {\rm Res}_{O}L_0\omega
  =-\sum_{k=1}^m b_{k-1} B_k/k
  =-[v^p]\log_{\omega}(G(v))=-\bar y_p.                         \tag{2}
\]
In \(C(\omega)\) the constant coefficient in \(z\) is \(b_{p-1}^{1/p}\). It is nonzero because \(E\) is ordinary and a nonzero invariant differential has no zeros. Therefore the principal part
\[
         L_0(z)+\frac{\bar y_p}{b_{p-1}}\,z^{-p}                 \tag{3}
\]
has zero residue obstruction. The principal-part sequence for \(\mathcal O_E(pO)\) gives a rational function \(f\) with precisely (3) and no other poles, unique up to constants. Since \(d(z^{-p})=0\), the differential \(df\) has the required polar part; its holomorphic difference from \(\delta\) is killed by Cartier and hence is zero. Any other primitive of \(\delta\) with only a pole of order at most \(p\) at \(O\) differs by a \(p\)-th power. Its root has at most one simple pole, so is constant on the elliptic curve. This proves the claimed intrinsic uniqueness. The pole order of \(f\) is \(p\) if \(\bar y_p\ne0\), and is the largest \(k\) with \(B_k\ne0\) otherwise, provided such a \(k\) exists. The next section proves that it always exists for the two original maps when \(p\) is sufficiently large.

There is an independent calibration for the high-pole quotient. On the given Weierstrass model the second-kind differential \(X_E\omega\) has a double pole at \(O\), a nonzero leading coefficient there and zero residue. Its Cartier image is holomorphic and must vanish: its eigencharacter under \([i]\) is \(-i\) whereas the holomorphic line has character \(i\), and \(p\equiv1\bmod4\) fixes \(i\). Integrating its double pole gives a nonzero multiple of \(z^{-1}\), whose residue pairing with \(\omega\) is nonzero. Applying (3) to this polar part produces a primitive with an actual pole of exact order \(p\) for every good ordinary prime in question. The old test need not acquire that coefficient from this calibration.

### 2. Exact order of the trace on either original target

Choose once a root \(a\) of its nonzero leading coefficient, \(a^e=[v^e]s(v)\). Put \(s(v)=w(v)^e\), with \(w(v)=av+O(v^2)\), let \(V(w)\) be the inverse series, and write
\[
                    D(w)=w V'(w)/V(w)=\sum_{r\ge0} D_r w^r .
\]
All coefficients are algebraic over a fixed number field: the connection coefficients at the basepoint, the old map, the local coordinate and \(a\) are defined there. In characteristic zero a change of variable in a formal residue gives
\[
 D_r={\rm Res}_{w=0}w^{-r}\,\frac{dV}{V}
     =[v^r]\big(w(v)/v\big)^{-r} .                              \tag{4}
\]
Given any fixed \(r\ge0\) with \(r\equiv p\bmod e\), put \(k=(p-r)/e\) for large \(p\). Equation (1) and the Frobenius identity for power series through degree \(r<p\) give
\[
 B_k=[v^r]\big(w(v)/v\big)^{p-r}
                 \equiv a^p D_r \pmod p .                        \tag{5}
\]
Only a fixed finite jet must be integral when \(r\) is fixed. The scalar \(a^p\) is common to every such \(k\) for this row and is a unit.

For every class \(a_0\bmod e\), the sequence \(D_r\) with \(r\equiv a_0\bmod e\) has infinitely many nonzero terms. Here it is essential that \(s\) is the pullback of an **algebraic elliptic coordinate** by the genuine map. Let \(\zeta\) be a primitive \(e\)-th root. Write \(V_j=V(\zeta^jw)\) and let \(\tau_j\) be the inverse Cayley coordinate of \(V_j\) at \(i\). Then \(z(G(\tau_j))=w^e\), where the local \(z\) denotes the global rational parameter \(-X_E/Y_E\) on the target. The composite \(X\longrightarrow E\longrightarrow\mathbf P^1_z\) is finite. Thus \(j(\tau_j)\) is algebraic over \(\mathbf C(w)\) on every inverse branch and is nonconstant. The local inverse branch of \(E\to\mathbf P^1_z\) through its origin is common to all these sheets since \(z\) is a parameter there.

No two \(\tau_j\) are related as germs by a matrix in \({\rm GL}_2^+(\mathbf Q)\). A matrix relating two of them would fix \(i\), hence belong to the rational Gaussian torus up to scalar. In the Cayley coordinate its derivative is an element of \(\mathbf Q(i)\). The ratio of the two given linear terms is \(\zeta^{j'-j}\). As \(e\equiv1\bmod4\), the only \(e\)-th root of unity in \(\mathbf Q(i)\) is 1, which forces \(j'=j\). A modular polynomial relation between two of the nonconstant \(j\)-germs would yield a single such matrix on an open subdisc, hence an identity of germs by analytic continuation.

Apply Pila–Tsimerman, *Ax–Schanuel for the \(j\)-function*, Duke Math. J. 165 (2016), Th. 1.3, in the differential field of meromorphic germs, using one derivation \(d/dw\). The chain-rule and the third-order \(j\) equation hold; the nonconstant tuple has differential rank one. The theorem gives transcendence degree at least \(3e+1\) for the list of \(\tau_j,j(\tau_j),j'(\tau_j),j''(\tau_j)\). The \(j(\tau_j)\) are nonconstant algebraic over \(\mathbf C(w)\). Therefore the \(3e\) functions \(\tau_j,j'(\tau_j),j''(\tau_j)\) are algebraically independent over \(\mathbf C(w)^{\rm alg}\). A zero of \(j'\) at the basepoint does not make it the zero meromorphic germ. In the common complex Cayley frame,
\[
 \frac{w V'_j(w)}{V_j(w)}
  =\frac{2 i w\,(d/dw)j(\tau_j(w))}
          {(\tau_j(w)^2+1)\, j'(\tau_j(w))}.                    \tag{6}
\]
The numerator is nonzero and algebraic over \(\mathbf C(w)\). Hence no nonzero constant linear combination of the expressions (6) is algebraic over \(\mathbf C(w)\): regard it as a rational function of the independent \(j'(\tau_j)\) with coefficients in the field extended by the independent \(\tau_j\), and vary any one occurring \(j'\). In particular the Fourier filter \(e^{-1}\sum_j\zeta^{-j a_0} w V'_j/V_j\) cannot be a polynomial. This proves the assertion about the coefficients in that class. The fourfold rotation permits only \(4\mid r\); this is compatible with every residue class modulo the odd \(e\).

Let \(r_{a_0}\) be the least \(r\ge0\) in the class with \(D_r\ne0\). There are only finitely many such minima and only finitely many smaller coefficients to consider. For all sufficiently large good primes, the relevant nonzero coefficients are units and (5) holds simultaneously at all these indices. For class \(a_0=p\bmod e\) the largest possible \(k\) in (1) whose coefficient survives is exactly
\[
                  M_p=(p-r_{a_0})/e .                            \tag{7}
\]
Indeed every larger \(k\) in the allowed range would use a smaller \(r\) in the same class, and (5) kills its coefficient. This proves that the exact differential \(\delta\) has a pole of order \(M_p+1\) at \(O\) for every sufficiently large split prime. Thus the actual canonical primitive has degree **either \(M_p\) or \(p\)**, with the second value governed precisely by (2)–(3). In particular universal vanishing of the small-pole part on the original elliptic quotient is excluded.

### 3. Both traces on one elliptic curve

Fix algebraic isomorphisms \(E_{137},E_{219}\to E_1\) over a fixed number field, sending origins to origins, and use the same \(z\), differential and target \(O\) thereafter. A change of invariant differential by a fixed nonzero scalar multiplies its original divided coefficient by the same scalar; all comparisons above can use the transported scales. Trace of a differential is taken for each composed map. We show that the two exact differentials \(\delta_{137},\delta_{219}\) on this **same curve** are independent over the geometric residue field at all sufficiently large split primes.

If \(e_{137}\ne e_{219}\), their pole orders are different by (7) for large \(p\). If they agree, put \(e=e_{137}=e_{219}\). Consider all \(2e\) inverse sheets of the two marked maps together, with the same \(z=w^e\). There can be no modular relation between a sheet for 137 and a sheet for 219. As above, a possible matrix would be a rational Gaussian torus element \(\gamma\) fixing \(i\). It would identify the two composed maps as germs after precomposition of one with \(\gamma\): they have the same \(z\)-germ, lie over the same \(O\), and \(z\) is a local parameter at \(O\). This would identify the corresponding two characteristic-zero holomorphic pullback differentials up to fixed nonzero scale.

Here the precise 137 argument covers even a nonintegral \(\gamma\). In the integral Gaussian eigenbasis at \(\ell=137\), the 219 row is spherical. The 137 row contains the complete untwisted average over split torus units \(T_\ell^0\), as proved from the full old unit quotients in the revised R273. Translating this row by any \(\gamma_\ell^{\pm1}\) in the split torus preserves that invariance, regardless of its valuations. The \({\rm SL}_2(\mathbf Z_\ell)\)-invariants in its representation form one line on which \({\rm GL}_2(\mathbf Z_\ell)\) acts by the ramified quadratic determinant character. Its \(T_\ell^0\)-invariants vanish since the determinant of the torus units is surjective onto \(\mathbf Z_\ell^\times\). The \({\rm SL}_2(\mathbf Z_\ell)\) averaging idempotent commutes with \(T_\ell^0\), so it kills every such translate, while fixing the unshifted 219 row. We may put the torus translate on the 137 side by inverting \(\gamma\) if necessary. Rational precomposition on the upper half plane realizes that finite translate, up to a nonzero scalar in the weight-two differential and the common central action. Enlarge the common principal tame level to contain its stabilizer before computing the finite average. The integral determinant-one matrices act on the **same** connected component by strong approximation, as in R273. This contradiction excludes the putative cross-row modular relation. At all other finite places the local operations commute with the 137 trace. Both differential germs are nonzero on the component.

Pila–Tsimerman Th. 1.3 and the computation (6) for these \(2e\) sheets now show that for each residue class \(a_0\) the two filtered series \(\sum_{r\equiv a_0}D_{d,r}w^r\) are linearly independent over \(\mathbf C\); a nontrivial relation would yield a nontrivial constant linear combination of the \(2e\) expressions (6). Choose two fixed indices \(r_1,r_2\) in this class with nonzero coefficient determinant. Repeating this for the finitely many classes and applying (5) to the two rows gives
\[
 \det\!\left(B_{d,(p-r_i)/e}\right)_{d,i}
  \equiv (a_{137}a_{219})^p\det\!\left(D_{d,r_i}\right)_{d,i}
  \ne0                                                         \tag{8}
\]
for all sufficiently large split primes in the indicated class. The \(a_d\) are fixed algebraic nonzero linear coefficients of the chosen roots \(w_d(v)\). This proves independence even among the polar coefficients with \(k\ge p/e-O(1)\), for the same original \(\eta\) traced to the same \(E_1\). Adding holomorphic differentials does not change (8).

On the source itself the order-\(137\) local test can also be made on the specified \(\eta\). Take full level at 137 and at 73 on the common fine component. Write \(H={\rm SL}_2(\mathbf Z/137^a)\) for the resulting 137-deck group acting at this factor alone, \(h=|H|\), and \(d_X=\deg\omega_X^{\rm mod}\) for the modular Hodge degree. On the noncuspidal fiber of \(x\) this action is free: the level away from 137 already eliminates geometric automorphisms. Moreover \(d_X/h=\deg\omega_{X/H}^{\rm mod}>2\), since the quotient still has at least full level 73. One can always use this fixed fine component for the test: the marked point is lifted, its local parameter is pulled back through the étale map, and trace of the stipulated differential at that lift gives the same prescribed test modulo holomorphic ambiguity on the initial curve by residue functoriality. The \(h\) translates of \(\eta\) have their order-\(p+1\) poles at distinct ordinary points. A nonzero linear combination, even after adding a holomorphic differential, can vanish at no more than \(h(p+1)+2g(X)-2\) distinct supersingular points. There are \((p-1)d_X\) such geometric points. Consequently the single test's whole regular \(H\)-representation injects under restriction to supersingular points modulo restrictions of holomorphic forms for large \(p\). For primes not dividing \(h(h-1)\), each of the \(H\)-spherical and complementary averages has actual poles and survives. Deleting the zeros of both averaged differentials and both original holomorphic pullbacks leaves at least
\[
            (p-1)d_X-2h(p+1)-8(g(X)-1)
\]
supersingular points on which both matching local summands are nonzero; the Kodaira–Spencer and simple Hasse-derivative factors used in R273 are units there. The projectors are adjoint for the finite orbit sum with its transported modular fibers. This support bound specifies the amount of genuine pointwise input present before the two global sums.

Equations (7)–(8) concern the two target traces themselves. Their proved nonvanishing is in the range of orders at most \(p/e_d+1\). The only possible extra pole of their canonical primitive occurs at the strictly higher order \(p\), with coefficient given by (3). The two original principal-part obstructions may still vanish simultaneously. No inference that either original whole usual \(p\)-primary group is finite follows from the traced column ranks.

Primary source for the inverse-sheet argument. J. Pila and J. Tsimerman, *Ax–Schanuel for the \(j\)-function*, Duke Math. J. 165 (2016), 2587–2605, Th. 1.3 (accepted manuscript p. 3), https://doi.org/10.1215/00127094-3620005 . The modular formulas, prime-to-\(p\) old averages and the first original digit use R272–274 with their stated periods and good reduction hypotheses.
