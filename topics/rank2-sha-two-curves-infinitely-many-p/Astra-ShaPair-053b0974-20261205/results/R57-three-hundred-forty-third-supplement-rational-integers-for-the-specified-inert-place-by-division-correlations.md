# A rational integer of polynomial size for the specified inert prime

R57 Supplement 343. Use the two original packets on \(E_d:y^2=x^3-d^2x\), \(d=137,219\). Take any sufficiently large inert study prime \(p\) outside the fixed old exclusions, put \(q=p^2,\ N=q-1\), and fix the actual Teichmüller character \(\omega\). Retain R321's real Gaussian generator \(P=-\Omega_d/p\) of \(E[p]\), its old test \(B\), and \(D_z=d/dz\), where \(dz=dx/(2y)\). In this note \(W=-x/y\), with simple poles at the two nonzero two-torsion points of abscissa \(\pm d\). For \(j=1,2\) put
\[
 X_j=N^{-1}\sum_{a\in\mathbf F_q^\times}\omega(a)^j(D_z^jB)([a]P).
\]
R309, R312 and R321 give \(k_j=v_p(\Lambda_{j+1})\ge s_d(p)=\dim_{\mathbf F_p}{\rm Sel}_p(E_d/\mathbf Q)\). Here \(v_p(p)=1\), and \(s_d(p)\) is even and at least two. In the original strict Honda coordinate \(t_1\) of \(P\), with \(z=b\ell(t)\), \(t_1^N=p\tau\), the precise comparisons are
\[
    X_j=t_1^{N-j}\Lambda_{j+1}/(f b^{j+1}M_j),\quad f=8d,\quad
              M_j=c^2-c^{j+1}\omega(c)^{-j}.
\]
All \(b,\tau,M_j\) are units. An infinite original usual primary implies
\[
        k_1,k_2\ge4,\qquad (M_1/M_2)\Lambda_3+32\Lambda_2\in p^5 O.
        \tag{1}
\]
The construction below recovers all these tests by ordinary rational integers of logarithmic height \(O(\log p)\) at the displayed precisions. It also describes the exact dependence on \(p\) of each fixed Gaussian multiplier in those integers.

## The actual integral correlations

In the Gaussian ground field put
\[
 T_{j,r}(p)=\sum_{b'\in\mathbf F_q^\times}
       (D_z^jB)([r b']P)\,W([b']P)^j,\qquad
 Y_j=\sum_{r\in\mathbf F_q^\times}\omega(r)^j T_{j,r}(p).
 \tag{2}
\]
The indexing of \(T\) is multiplicative. In particular the geometric points in its two factors have a prescribed common multiplier. The global CM Galois group over \(K=\mathbf Q(i)\) acts on \(P\) by multiplication and permutes the summands in \(T\). Both rational functions in (2) are defined over \(\mathbf Q\), as verified for \(D_z^jB\) in R321 from its complete marked packet. Thus \(T_{j,r}\in K,\ T_{j,r^p}=\overline{T_{j,r}}\), since \(P\) is real. Expanding the two finite sums gives
\[
       Y_j=(N X_j)V_j,\qquad
       V_j=\sum_{a\ne0}\omega(a)^{-j}W([a]P)^j.                 \tag{3}
\]
The opposite exponents cancel the full division Galois action. In fact \(Y_j\) belongs to \(H_j=\mathbf Q(\mu_{N/j})^{\langle p\rangle}\); the coefficient involution agrees with complex conjugation of the Gaussian inputs in (2). In particular its value at the chosen \(p\)-adic embedding lies in \(\mathbf Q_p\). This is an exact algebraic reading of the independent quadratic and cubic rows. It uses the full projection of \(W^j\) in each row.

There is a fixed positive integer \(C_d\) with \(C_d T_{j,r}(p)\in\mathbf Z[i]\) for both \(j\) and all the indicated \(r,p\). Here is the uniform integrality. Over a fixed number field all marked poles, with their designated orders, are sections on a good elliptic model after removing a fixed finite set. Both rational functions are regular integral sections off the finitely many horizontal poles after clearing fixed denominators. At any finite place away from \(p\), the specialization of a nonzero \(p\)-torsion point still has order \(p\) on a model of good reduction. Such a point avoids every marked pole, all of whose orders divide a fixed integer prime to large \(p\). This persists above the fixed excluded finite places after one fixed extension giving good reduction: \(E_d\) has potentially good reduction there, and a fixed power of the local uniformizer clears the vertical polar divisor of each fixed rational function. No change of model depends on \(r\), since the two evaluations use individual \(p\)-torsion points. At the study place both functions are integral at the formal origin: \(D_z^jB\) is regular there by the old zero-mass packet and \(W\) has a zero there. Taking a fixed rational multiple and descending the integral sum proves the assertion. We discard \(p\mid C_d\).

The power series \(W(P(t))=bt+O(t^5)\) has integral coefficients over the unramified Gaussian ring. Since \(t([a]P)=\omega(a)t_1\), projecting its \(j\)-th power eliminates every degree except \(j\bmod N\). The degree \(j\) coefficient is \(b^j\). The next permissible degree adds \(t_1^N=p\tau\). Consequently
\[
  V_j=N b^j t_1^j(1+p e_j),\qquad
  Y_j={N^2p\tau\over f b M_j}\Lambda_{j+1}(1+p e_j),
             \qquad e_j\in O.                                      \tag{4}
\]
Thus \(v_p(Y_j)=1+k_j\). When \(k_1,k_2\ge4\), (1)'s last congruence is equivalent to \(v_p(Y_2+32Y_1)\ge6\). Indeed the discarded \(pe_j\Lambda_{j+1}\) belong to \(p^5O\), and the remaining common scalar has valuation exactly one.

## Rational integers at every finite depth

For \(a\ge1\) and \(r\in\mathbf F_q^\times\) let \(c_{j,r,a}\) be the Gaussian integer representing \(\omega(r)^j\bmod p^a\) whose real and imaginary parts are in \([-(p^a-1)/2,(p^a-1)/2]\). This uses the original identification \(\mathbf Z[i]/p^a\simeq O/p^a\) coming from the study embedding. Centering gives \(c_{j,r^p,a}=\overline{c_{j,r,a}}\) exactly and \(|c_{j,r,a}|<p^a\). These coefficients are explicit without a local period. For example the unique lift of \(r\) as an \(N\)-th root of unity is found by Hensel lifting \(Z^N-1\) in the indicated quotient. Define
\[
             I_{j,a}(p)=\sum_{r\ne0}c_{j,r,a}\, C_dT_{j,r}(p).
                                                                    \tag{5}
\]
This is a rational integer by integrality and conjugate pairing. It is congruent to \(C_dY_j\) modulo \(p^a\) by (2). In fact the precision is **one higher**:
\[
                  I_{j,a}(p)\equiv C_dY_j\pmod {p^{a+1}}.          \tag{6}
\]
At the inert prime every nonzero torsion point in (2) is formal, \(D_z^jB\) is integral there, and \(W([b']P)\) has positive valuation. Each summand is strictly \(p\)-adically small. The sum lies in the unramified field \(K_{(p)}\), so \(C_dT_{j,r}\in p\mathbf Z[i]_{(p)}\), hence \(p\mid C_dT_{j,r}\) in \(\mathbf Z[i]\). This proves the extra digit in (6). The same statement holds for \(a+1\) and reduces compatibly to the one at \(a\).

In particular both absolute tests use \(a=4\). For either \(j\),
\[
 p^5\nmid I_{j,4}(p)\quad\Longleftrightarrow\quad k_j\le3.
 \tag{7}
\]
This condition implies \(\Sha(E_d/\mathbf Q)[p^\infty]=0\). The remaining fifth-order test uses \(a=5\): if both integers in (7) are divisible by \(p^5\) and
\[
            p^6\nmid I_{2,5}(p)+32 I_{1,5}(p),                     \tag{8}
\]
then the original usual primary is finite by (1). These are the original absolute and bilateral tests with no contribution from other primes over \(p\).

For size, the full complex \(p\)-torsion grid has spacing comparable to \(p^{-1}\). Every pole here has order dividing a fixed integer as a torsion point, and the nonzero grid stays at distance at least \(c/p\) from each pole. A disk of radius \(R\) meets \(O(1+p^2R^2)\) grid points. Thus a fixed meromorphic function with pole order at most one, two, or three has sum of absolute values on the grid respectively \(O(p^2),O(p^2\log p),O(p^3)\); this follows by dyadic shells starting at \(c/p\). The fixed function \(D_z^j B\) has at most order \(j+1\) poles and \(W^j\) at most order \(j\). The map \((r,b')\mapsto(rb',b')\) is a bijection of two copies of the nonzero grid. Applying these absolute bounds to (5) gives
\[
 |I_{1,a}(p)|\ll_d p^{a+4}\log p,\qquad
 |I_{2,a}(p)|\ll_d p^{a+5}\log p.                                  \tag{9}
\]
The estimate is uniform also in \(a\). The right sides permit nonzero multiples of the powers in (7),(8).

## Fixed Gaussian multipliers as the study prime varies

Let \(r_0\in\mathbf Z[i]\) be fixed and nonzero and take all sufficiently large \(p\nmid N(r_0)\). On the original curve consider the *fixed* rational function
\[
           A(z)=(D_z^j B)([r_0]z)\,W(z)^j .
\]
It is regular at the origin and \(A(O)=0\). Its poles lie at fixed torsion points, of order dividing some integer \(L\) depending only on \(r_0,d\); the preimages under \([r_0]\) of the primitive marked poles are disjoint from the two poles of \(W\), since \([r_0]\) takes two-torsion points into two-torsion. Thus all poles of \(A\) have order at most \(j+1\). In the square-lattice uniformization set \(\Phi_1(z)=\zeta(z)-\bar z/\mathcal A\), \(\Phi_2(z)=\wp(z)\), \(\Phi_3(z)=\wp'(z)\). Using the local parameter \(dz\), matching principal parts and summing the simple residues to zero gives
\[
            A(z)=A_0+\sum_{s}\sum_{h=1}^{j+1} a_{s,h}\Phi_h(z-s).
\]
The antiholomorphic terms cancel in the sum. The coefficients \(a_{s,h}\) are algebraic from local Laurent expansion (the leading terms of the three functions are \(z^{-1},z^{-2},-2z^{-3}\)); \(A_0\) is algebraic by evaluation at \(O\), since the completed zeta at a nonzero torsion point is algebraic. The latter also follows by applying a multiplication formula for \(\zeta\) at the torsion point.

For every positive integer \(p\), \(\sum_{t\in E[p]}\Phi_h(z+t)=p^h\Phi_h(pz)\). For \(h=1\) the two sides have the same poles and residues and identical antiholomorphic part. Their difference is elliptic and holomorphic, and oddness makes its constant zero. Differentiation gives the other two identities. Since the omitted \(O\) in (2) contributes \(A(O)=0\), we obtain the exact identity
\[
 T_{j,r_0\bmod p}(p)=p^2 A_0+
       \sum_s\sum_{h=1}^{j+1}p^h a_{s,h}\Phi_h(-p s).              \tag{10}
\]
For each reduced residue class of \(p\bmod L\) compatible with inert primes, this is a fixed polynomial in \(p\) of degree at most \(j+1\), with zero constant. Its coefficients belong to \(K\): infinitely many inert primes in every compatible class modulo \({\rm lcm}(4,L)\) give values in \(K\), which determine the coefficients by interpolation. Equivalently the fixed coefficients in (10) are Galois invariant over \(K\) after summing their full pole orbits. On \(p\equiv1\bmod L\) the polynomial also vanishes at \(p=1\) by \(A(O)=0\); on \(p\equiv-1\bmod L\) the expression is the former polynomial at \(-p\), by the parities of the \(\Phi_h\). The number of Gaussian multipliers involved in (5) grows with \(p\), and (10) holds with its own torsion modulus for each fixed multiplier. It gives no uniform cancellation bound for the complete moving sum. The remaining question is to bound the divisibility of the whole integer in (7) or (8) for infinitely many study primes.
