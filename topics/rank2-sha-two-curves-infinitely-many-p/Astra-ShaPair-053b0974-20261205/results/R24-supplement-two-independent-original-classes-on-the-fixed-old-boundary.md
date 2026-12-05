# R24 supplement. The two original Sczech jet classes on the full old cusp table

Keep the notation and the sign of the shifted Sczech cocycle in [R24](R24-three-integral-eisenstein-cocycle-sums-for-the-original-ordinary-test.md). Work on a fixed admissible residue class \(\pi\equiv\varrho\bmod N\), where \(N\) is a common integer killing all the poles in R24 for both original curves and both kernels. Take it divisible by \(8\cdot137\cdot219\), prime to the study prime. Write \(\Gamma=\Gamma(N)\subset\mathrm{SL}_2(\mathbf Z[i])\), and let \(P_\infty\) be its standard upper parabolic, consisting of \(U_t=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)\), \(t\in N\mathbf Z[i]\). For \(j=1,2\) let \(V_j\) be the homogeneous polynomials of degree \(j\) on rows \(w=(X_1,X_2)\), with left action \(\rho(g)F(w)=F(wg)\). Coefficients may be taken in the fixed number field of R24, enlarged to contain \(i\).

For each \(j\), the two full original residue lists define two linearly independent classes in
\[
 K_{\infty,j}=\ker\{H^1(\Gamma,V_j)\longrightarrow H^1(P_\infty,V_j)\}.
\]
They remain independent on the complete fixed collection of old cusp tori, and on its reduction at every sufficiently large prime. There is one explicit linear functional on \(K_{\infty,j}\) at each split study prime in this class. On the two original classes it gives exactly \(\alpha B_j^{-1}M_{j,d}\), with the same unit \(B_j\) for both curves, at the selected place. In particular these weighted functionals on the full boundary image recover the actual moments before truncation. No upper bound for their selected-place valuations follows here.

## The original normalized cocycles and their evaluation

For the poles \(X\) of \(u_j\) and \(Y\) of \(f_d\) let \(\xi_{XY}=(-\varrho Y,Y-X)\), with residues \(r_X,s_Y\) as in R24. Write \(\partial_w\) for the physical holomorphic directional derivative in the two marking variables and set
\[
 C_{d,j}(g)(w)=\sum_{X,Y}r_Xs_Y\,\partial_w^j\Phi(g;\xi_{XY}).
\]
For \(g\in\Gamma\) the markings are fixed. Thus R24's differentiable cocycle identity gives \(C(gh)=C(g)+\rho(g)C(h)\). It has uniformly bounded denominators in the fixed number field. For \(g=U_t\) the regular part of the triangular formula depends only on the first coordinate \(-\varrho Y\). The \(E_0\) part vanishes on its neighborhood. Hence \(\sum_X r_X=0\) gives \(C(U_t)=0\) as a polynomial. This puts the original class in \(K_{\infty,j}\).

Fix one matrix \(A_0\in\mathrm{SL}_2(\mathbf Z[i])\) reducing to \(\left(\begin{smallmatrix}1&0\\\varrho&1\end{smallmatrix}\right)\bmod N\). For each \(a\in\mathbf F_p^\times\) choose Gaussian lifts \(u,e\equiv1\bmod N\) with \(u\equiv a,\ e\equiv a^{-1}\bmod\pi\). Set
\[
 A_a=\begin{pmatrix}u&(ue-1)/\pi\\\pi&e\end{pmatrix},\qquad
 \gamma_a=A_aA_0^{-1}\in\Gamma,\qquad w_a=(\pi,-u).
\]
The identity \(w_aA_a=(0,-1)\) gives the same \(w_a\gamma_a=(0,-1)A_0^{-1}\) for all \(a\). For \([c]\in K_{\infty,j}\), choose a representative with \(c|_{P_\infty}=0\). Such a representative exists by the definition of restriction in cohomology. Define, using the selected \(p\)-adic embedding,
\[
 {\cal L}_{p,j}([c])=\frac1m\sum_{a\ne0}\omega(a)^{-j}c(\gamma_a)(w_a),
 \qquad m=p-1.                                                     \tag{A}
\]
Two normalized representatives differ by \(\rho(g)F-F\) with \(F\) fixed by \(P_\infty\). In characteristic zero the invariants are the multiples of \(X_1^j\), as is seen by translating \(X_2\) by \(tX_1\). Both \(F(w_a\gamma_a)\) and \(F(w_a)\) are constant in \(a\). Since \(m>j\), character orthogonality kills this difference. Formula (A) uses specified lifts; the identity below holds for every such choice.

The same derivative tensor for \(A_a=\gamma_a A_0\) differs from \(C_{d,j}(\gamma_a)(w_a)\) by the constant \(C_{d,j}(A_0)((0,-1)A_0^{-1})\), again killed by the weight. R24 (5), whose exact identity only needs \(u\equiv a\bmod\pi\) and the stated old congruences, gives the remaining term as
\(\pi^{-1}\sum_{T\in E[\pi]}(u_j([a]T)-c_j)D^jf_d(T)\).
The constant \(c_j\) also disappears under the exact character sum. With \(W_j=m^{-1}\sum_a\omega(a)^{-j}u_j\circ[a]\) on this kernel, we obtain
\[
 {\cal L}_{p,j}([C_{d,j}])
   =\frac1\pi\sum_{T\in E[\pi]} W_j(T)D^jf_d(T)
   =\alpha B_j^{-1}M_{j,d}.                                      \tag{B}
\]
The final step is [#84 R28 (2)–(3)](../../Astra-ShaPair-93e06dda-20261205/results/R28-two-fixed-kernels-for-the-full-original-ordinary-fourth-digit.md), using \(p=\pi\alpha\). No lift of the weight to a small Gaussian integer and no limiting process enter (B). Both \(M_{1,d},M_{2,d}\) are nonzero in characteristic zero by [R6, the three individual sums](R6-first-division-moment-formula.md), including its boundary \(L(1)\) argument for \(j=1\). The factors \(\alpha,B_j\) are units. It follows already from one sufficiently large split prime in this admissible branch that each original cocycle has nonzero cohomology class. Every primary old ray class under consideration contains such primes by the ray class prime theorem over \(\mathbf Q(i)\); rational inert primes have degree two and density zero among its prime ideals.

## Separation of the two classes

Take \(s\) a unit modulo the odd part of \(N\) with \(s\equiv1\bmod219\) and with \((Ns/137)=-1\). Such a choice exists since \(\mathbf Z[i]/137=\mathbf F_{137}\times\mathbf F_{137}\); take a nonsquare in one factor and \(1\) in the other. Require identity on the entire dyadic part and take \(1\) at any extra odd factors. Choose \(G\in\mathrm{SL}_2(\mathbf Z[i])\) with these dyadic data, and with the primitive row \((-\varrho,1)\) a left eigenvector of eigenvalue \(s\) on the odd part. Complete that row by \((-1,0)\), impose eigenvalue \(s^{-1}\) on the second row and lift the resulting determinant-one matrix. The reduction map is surjective here: over the finite quotient, diagonal matrices \({\rm diag}(s,s^{-1})\) are products of elementary matrices, whose entries lift.

Conjugation by \(G\) induces the linear cohomology automorphism \(c(\gamma)\mapsto\rho(G)c(G^{-1}\gamma G)\). For a single marked tensor \(c_\xi\), the cocycle identity gives
\[
 \rho(G)c_\xi(G^{-1}\gamma G)
 =c_{\xi G^{-1}}(\gamma)+(\rho(\gamma)-1)c_{\xi G^{-1}}(G).
\]
All first coordinates used for this identity are nonlattice: \(G\) fixes the dyadic data, scales the primitive odd component by a unit, and the intervening \(\Gamma\) elements fix the old markings. For the original marks, \(X\) is dyadic and the odd components of \(\xi_{XY}\) are \((-\varrho,1)Y_{\rm odd}\). Thus \(G^{-1}\) fixes \(X\) and the dyadic part of \(Y\) and replaces \(Y_{\rm odd}\) by \(s^{-1}Y_{\rm odd}\). In the explicit expansion of \(f_d\) in R24 the \(Y\)'s are \(-P_b\) and \(T_0-P_b\); this permutation multiplies their signed residue list by \((Ns/d)\), by the Jacobi weight of \(P_b\) in R6 (1). The two possible coincident-pole contributions obey the same transformation after addition. The second term of the displayed identity is a coboundary. Hence the nonzero original classes have eigenvalues \(-1\) and \(+1\), respectively, on the same cohomology space for \(d=137,219\). They are linearly independent.

## Reading the complete fixed boundary

The quotient \(M=\Gamma\backslash\mathbf H^3\) is an oriented, complete, nonelementary, finite-volume hyperbolic 3-manifold. The large principal level is torsion free, excludes \(-I\), and its inclusion in \(\mathrm{SL}_2(\mathbf C)\) gives the holonomy lift. A compact core has finitely many boundary tori. The theorem of Menal-Ferrer and Porti gives injectivity of restriction to their union for the \((n-1)\)-st symmetric power of any lift, for every \(n\ge2\). Apply it with \(n=j+1\). This includes the odd symmetric power \(j=1\). [P. Menal-Ferrer and J. Porti, *Twisted cohomology for hyperbolic three manifolds*, Osaka J. Math. 49 (2012), Theorem 0.1, pp. 741–742](https://arxiv.org/pdf/1001.2242)

Over the fixed coefficient number field the restriction map on \(H^1\) is therefore injective, and both boundary classes are independent. A finite triangulation of the compact core and its boundary, with their fixed integral local system, computes the restriction and both classes after inverting one integer. Clearing the finitely many nonzero matrix minors required in exact linear algebra for these complexes preserves the cohomology dimensions, restriction rank and rank of the two marked boundary columns modulo every prime outside a fixed finite set. Equivalently, a fixed left inverse on the image of restriction turns (A) into a linear functional of the complete fixed cusp table. A nonzero \(2\)-row minor of the two boundary columns is a unit outside finitely many primes.

The functional weights and the group elements \(\gamma_a\) in (A) still vary with \(p\). In fact both original evaluations in (B) are in \(\pi^2\) for every sufficiently large split prime by the two original zero moments in R6 (5), even though the two fixed boundary columns are independent after reduction. For the usual Tate–Shafarevich question the remaining task is to control the depth of the specified combination of these moving evaluations at infinitely many primes.
