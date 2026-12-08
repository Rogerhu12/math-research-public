# R1385 — 原分裂环面周期比值的正规化子相位与普通参考单位

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-normalizer-phase-of-the-two-original-split-toric-periods-and-the-ordinary-reference.md)。以下保留全部证明正文。

# The normalizer phase of the two original split toric periods and the ordinary reference

Let \(K=\mathbf Q(\sqrt{-3})\), \(B=(-3,-5)_{\mathbf Q}\), \(D=E_{-648}\), \(D'=E_{-200}\), \(R_0=E_{5625}\), \(E_b:y^2=x^3+b\). Use the embedding \(K\subset B\) and \(j\in B^\times(\mathbf Q)\) with \(j t j^{-1}=\bar t,\ j^2=-5\). Take the split primes of [the one-representation comparison](../notes/2026-12-08-the-weighted-ordinary-isogeny-trace-and-one-quadratic-central-value-at-both-types-of-prime.md), \(p\equiv1\bmod24\), with the indicated complete splitting of the fixed old ray data; for the ordinary reference calculation we also impose complete splitting in the fixed \(D'[2]\)-field. These are compatible complete-splitting conditions on fixed fields. They give a positive-density set after the exclusion of finitely many primes. Fix the original coefficient embedding at \(p\).

Put \(m=(p-1)/2,\ h=m/2,\ \Phi=\phi_{D'}\), \(\Phi_u=\Phi/N^{1/2}\) in unitary normalization, and \(\sigma=\operatorname{Teich}(\widehat\Phi/\widehat{\bar\Phi})^{-h}\). With the ideal/idele orientations of that comparison, use the transfer to \(B^\times\) of
\[
 \Pi=\operatorname{AI}_{K/\mathbf Q}(\Phi_u^{m+1}\sigma),
 \qquad
 \Omega_\lambda=\Phi_u^m\sigma\lambda,\qquad
 \Omega_\xi=\Phi_u^m\sigma\xi^{-1}.
\]
Here both old characters are trivial on rational ideles, \(\lambda=\xi q\) with the quadratic character of the old calculation. In the torus integral one can use inverse characters throughout if all test vectors are changed accordingly. Write \(P_i=P_{\Omega_i}(f_i)\), \(i=\xi,\lambda\), using the two **complete** compact old tests at \(2,3,5\), matched spherical vectors elsewhere, the same split test at \(p\) and the same extreme vector at infinity. We specify a simultaneous arithmetic normalization below. For \(P_\lambda\ne0\) set \(R_p=P_\xi/P_\lambda\). The reference is nonzero by the primitive central-value comparison. Then for all sufficiently large such primes one has
\[
 v_p\!\left(\frac{H_{D^{(p^*)}}(m)}{H_{R_0^{(p^*)}}(m)}\right)
   =2v_p(R_p),\qquad v_p(0)=+\infty .                              \tag{1}
\]
This assertion concerns a split place. Its proof is a reality relation for the *ratio* of the periods. Either absolute period can acquire a scalar from the split test or from the choice of global eigenvector.

## One arithmetic normalization for the two old vectors

At every bad old place \(v\), fix once and for all a model \(V_v\) for the old local constituent of the weight-two representation of \(D'\) and its two vectors \(v_{\lambda,v},v_{\xi,v}\). These are the vectors, including all their translates, of [the fixed matrix coefficient and toric model](../notes/2026-12-08-the-compact-quaternion-kernel-and-the-nonzero-full-old-period-for-the-high-cm-representative.md). They have nonzero local toric evaluations. At \(3\) the evaluation is on the whole torus modulo the center, including the uniformizer component. In the present formula \(12\mid m\); the powers \(\Phi_u^m\) are one on the old units and uniformizers. At the ramified uniformizer \(\sqrt{-3}\) the extra sign is \((-1)^{m/2}=1\). The new quartic character is unramified at every old place and has value one on these old uniformizers. Indeed it is the \((-m/2)\)-power of the residual norm-one character, with \(6\mid m/2\). Thus the same \(V_v\), both full local toric characters and both old test vectors apply at every listed \(p\).

Choose a common nonzero old rational vector \(w_v\) in each \(V_v\). The two desired vectors can equivalently be obtained by two fixed finite linear combinations of right translates of \(w_v\). The span of all its translates is the whole smooth irreducible representation. In a common finite-level algebraic model the finite systems expressing the vectors have algebraic coefficients: one can enlarge the fixed coefficient field at these finitely many old places. Choose these combinations once. In the global representation start with the same pure tensor at every place and apply the two indicated products of old operators. This defines \(f_\lambda,f_\xi\) with a single common global normalization. In particular it forbids independently rescaling the two systems by a different scalar at each \(p\). A fixed nonzero algebraic renormalization of either old vector affects (1) at most at finitely many primes.

The ratio is algebraic. For clarity, realize the archimedean algebraic vector as \(\operatorname{Sym}^m\det^{-m/2}\) in a \(K\)-matrix splitting of \(B\), with the two torus eigenlines given by \(t,\bar t\). Both are defined over \(K\). The corresponding definite algebraic modular forms at fixed finite level are functions on a finite class set with polynomial coefficients and finite stabilizer relations over a number field. At the new prime one may use the exact supported Kirillov test of the one-representation comparison or replace it simultaneously on both sides by any single algebraic local vector on which the common local functional is nonzero. After removing the finite determinant twist \(\omega_{\rm cyc}^{h}\), one such choice is the one-prime newvector: its restriction has the unramified geometric progression on nonnegative valuations and it has nonzero split Mellin evaluation. The other local inducing character is ramified. Equivalently truncate this progression to the unit shell by subtracting its translate. The local scalar and its Mellin evaluation cancel in the ratio. The finite translates can be taken over \(\overline{\mathbf Q}\); at a fixed \(p\) one can include all roots of unity required for the test. Arithmetic Hecke eigenvalues are algebraic. The exact common eigenspace and the finite old-type and newvector conditions are cut out by algebraic linear equations. The normalized algebraic vectors on their product of lines therefore give the same global quotient as the tensor construction, by multiplicity one and the fixed old operators.

Contraction against the specified extreme vector reduces the global torus integral to a finite class sum. Indeed modulo \(K^\times\widehat{\mathcal O}_K^\times\) the ideal class group is trivial. On the remaining compact units one may further quotient by a sufficiently small fixed-at-this-\(p\) congruence subgroup fixing the local test and character. The archimedean torus integration of the matched extreme weight contributes one common Haar volume. The unitary norm factors on representatives have integral half-exponents because \(m\) is even. The other coefficients are algebraic values of the Hecke characters on finite ideles, or roots of unity. This proves algebraicity of the quotient without assigning an independent transcendental period to either choice of old vector. It is a statement in \(\overline{\mathbf Q}\), and does not require a prior assertion that the ratio is rational.

## Complex conjugation of the full integral

Write \(T=K^\times/\mathbf Q^\times\). In the scalar automorphic model use the torus integral of \(f(t)\Omega(t)\) with the fixed Haar measure. For unitary anticyclotomic \(\Omega\) one has \(\Omega(\bar t)=\Omega(t)^{-1}\). The substitution \(t\mapsto\bar t\) and left invariance under the *rational* \(j\) give the exact identity
\[
 \overline{P_\Omega(f)}
    =P_\Omega(C_j f),\qquad
       C_j f(g)=\overline{f(gj^{-1})}.                              \tag{2}
\]
For the algebraic archimedean model the same formula includes conjugation of the coefficient vector. In \(B=K+Kj\) choose \(J=\left(\begin{smallmatrix}0&-5\\1&0\end{smallmatrix}\right)\). The antilinear map \(v\mapsto \operatorname{Sym}^m\det^{-m/2}(J)\bar v\) commutes with \(B^\times(\mathbf Q)\). Its square is the action of the central \(-5\), which is one. Conjugation interchanges the two torus weight lines and \(J\) interchanges them again. A norm-dependent scalar from the chosen generators of these lines is common in (2) for the two evaluations. This also follows by taking the same scalar matrix coefficient at infinity in both automorphic tensors.

The representation \(\Pi\) has trivial central character. Its inducing unitary character is conjugate to its inverse, so \(\bar\Pi\simeq\Pi\); the conjugate automorphic copy has multiplicity one. Choose local antilinear intertwiners \(c_v\) with the conjugate representations, using the real spherical line at almost every \(v\). On a decomposable tensor ordinary complex conjugation acts as \(\bigotimes_v c_v\) times a single scalar. This is precisely where automorphic multiplicity one is used: the scalar concerns the *same automorphic embedding*. It does not compare the two old tests locally. Thus in (2) the local map is \(C_{j,v}=\Pi_v(j_v^{-1})c_v\), with the same single global scalar for both tensors.

Let \(l_{i,v}\) be a nonzero local toric functional with the specified character. The global period, if nonzero, is a scalar times the product of these functionals on pure tensors; the tensor-product assertion follows from local multiplicity one and automorphic factorization. Although that scalar can depend on \(i\), it cancels in \(P_{\Omega_i}(C_jf_i)/P_{\Omega_i}(f_i)\) for the *same* \(i\). Moreover the map \(u\mapsto\overline{l_{i,v}(C_{j,v}u)}\) lies in the very same one-dimensional Hom space as \(l_{i,v}\). This follows from \(j^{-1}t j=\bar t\), the trivial central action and the unitarity of \(\Omega_{i,v}\). It is nonzero since \(C_{j,v}\) is bijective. In particular \(l_{i,v}(C_{j,v}v_{i,v})\ne0\) at every nonzero local test. These facts suffice even when \(C_{j,v}v_{i,v}\) is not proportional to \(v_{i,v}\).

Now divide (2) for the two original evaluations. At an unramified \(v\nmid 2\cdot3\cdot5p\), \(j_v\) belongs to the common maximal compact and the spherical vectors are identical. Hence \(C_{j,v}v_v\) is proportional to \(v_v\); the ratio cancels even if the two unramified toric characters differ on a uniformizer. At \(p\) both the **whole toric character** (the old Frobenius is trivial by the splitting condition) and the vector agree. Therefore the two values of
\[
                    \frac{l_p(C_{j,p}v_p)}{l_p(v_p)}
\]
coincide and cancel. This uses uniqueness of the same local functional up to scalar. No invariance of the supported Kirillov vector under a Weyl transformation is asserted. At infinity the representation, extreme toric character and vector are identical, so the same argument cancels that factor at every varying \(m\).

Only the six old-vector evaluations in the two tests remain. Explicitly, for nonzero \(R_p\),
\[
 \frac{\overline{R_p}}{R_p}
 =c_{\rm old}:=
 \prod_{v\mid30}
 \frac{l_{\xi,v}(C_{j,v}v_{\xi,v})/l_{\xi,v}(v_{\xi,v})}
      {l_{\lambda,v}(C_{j,v}v_{\lambda,v})/l_{\lambda,v}(v_{\lambda,v})}.
                                                                        \tag{3}
\]
Each individual factor is nonzero by the preceding Hom calculation. Changing the local intertwiner by a scalar multiplies both entries at that place by the same scalar. Thus the right hand side uses only fixed data. In particular this is not an equality of the two local old factors. The relation \(\overline{R_p}=c_{\rm old}R_p\) also holds for \(R_p=0\). The constant can be taken algebraic: one can either work in the common algebraic old model or observe that as soon as there is a single nonzero ratio the left hand side of (3) is algebraic and determines the fixed constant. If all these ratios are zero the valuation assertion is vacuous at nonzero ratios. A fixed nonzero algebraic constant is a unit at every place over all sufficiently large rational primes. Consequently
\[
        v_{\mathfrak P}(R_p\overline{R_p})=2v_{\mathfrak P}(R_p)
\]
at the original split place \(\mathfrak P\). Combining this equality with the full two-period Waldspurger comparison (6) of the cited source proves (1). Neither conjugation nor a change of the original residue labeling alone would give this equality at a split prime.

## The ordinary weight-two reference

Use the same old rays and fix the ordinary root \(\alpha\) for the weight-two newform of \(D'\), \(\beta=p/\alpha\). In the untwisted weight-two special fiber both old toric characters are trivial on the split \(p\)-uniformizer. Give the unramified Whittaker vector its spherical normalization. On \(\operatorname{diag}(p^r,1)\), for \(r\ge0\), the unitary spherical formula at weight two is
\[
 W_{\rm sph}(p^r)=
 \frac{\alpha^{r+1}-\beta^{r+1}}{p^r(\alpha-\beta)},\qquad
 W_{\rm sph}(p^r)=0\quad(r<0).
\]
Hence the normalized ordinary vector is
\[
 W^{\rm ord}=W_{\rm sph}
       -\frac{\beta}{p}R(\operatorname{diag}(p^{-1},1))W_{\rm sph};
 \qquad W^{\rm ord}(p^r)=(\alpha/p)^r\quad(r\ge0).                 \tag{4}
\]
It is still one at \(r=0\). Translate the toric variable in the second integral. The character's uniformizer value is one, and therefore the full reference ordinary period, with the same fixed old and infinity scales as at the spherical base, is
\[
                  P_\lambda^{\rm ord}(0)
                         =(1-\alpha^{-1})P_\lambda^{\rm sph}(0).
                                                                        \tag{5}
\]
The nonzero spherical reference is a fixed algebraic value up to the common fixed weight-two period. This is the rank-zero reference of [the full toric test on the rank-two packet](../notes/2026-12-08-one-generalized-weight-one-factor-in-the-usual-selmer-test-for-e-minus648.md); in its fixed algebraic normalization it is a unit outside finitely many primes. Complete splitting in \(D'[2]\) gives \(4\mid \#D'(\mathbf F_p)\), so the integer \(a_p=p+1-\#D'(\mathbf F_p)\) is even and cannot be \(1\). For large \(p\), the Hasse bound implies \(a_p\not\equiv1\bmod p\); since \(\alpha\equiv a_p\bmod p\), (5) is a unit. The same computation with \(\xi\) leaves its zero spherical base period zero.

Finally (1) and the usual Selmer bound in the split comparison give
\[
                 \operatorname{corank}_{\mathbf Z_p}
                        \operatorname{Sel}_{p^\infty}(D/\mathbf Q)
                          \ \le\ 2v_{\mathfrak P}(R_p).
\]
In particular \(v_{\mathfrak P}(R_p)<2\) suffices for finiteness of the entire usual \(p\)-primary Tate–Shafarevich group. In a simultaneous integral ordinary-family model in which the finite extreme evaluations specialize to (5) and its zero numerator, the reference evaluation is a power-series unit. If \(X\) is the connected weight parameter, \(v_p(X_m)=1\) at \(m=(p-1)/2\). For an integral numerator \(P_\xi(X)\) with \(P_\xi(0)=0\), its first derivative being a unit would give \(v_p(P_\xi(X_m))=1\). This last implication is elementary and conditional on the stated integral model and derivative. The separate integral control problem and a horizontal bound on this derivative do not follow from the reality relation.
