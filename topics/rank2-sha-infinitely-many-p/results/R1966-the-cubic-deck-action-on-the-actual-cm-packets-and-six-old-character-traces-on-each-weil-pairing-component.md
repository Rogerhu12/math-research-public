# R1966 — The cubic deck action on the actual CM packets and six old character traces on each Weil pairing component

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-cubic-deck-action-on-the-actual-cm-packets-and-six-old-character-traces-on-each-weil-pairing-component.md)。以下保留全部证明正文。

# The cubic deck action on the actual CM packets and six old character traces on each Weil pairing component

Keep the notation of R1960, including
\[
 N=24300,\quad M_0=4\cdot24N,\quad
 \Gamma_0=G_{\mathbf Q(E[p],\mu_{M_0})},\quad
 D=\operatorname{diag}(a,b),\quad T_t=u(t)D.
\]
The determinant of \(D\) is one and its old difference valuations are \((3,1,0)\). We now restrict to \(4\mid t\). The source orders in R1960 then have old conductor at most \(2\cdot3\). This range admits a refinement on each single old Weil pairing component.

The refinement uses the actual complex multiplication automorphism of the target curve. The complete norm in R1960 remains valid without this additional argument. We do not infer a single-component statement from that complete norm alone.

## 1. Two deck transformations and their exact action on \(Y\)

Put
\[
                         S_2(z)=z+\tfrac12,\qquad
                         S_3(z)=z+\tfrac13.
\]
These normalize \(\Gamma_0(N)\). For \(S_3\), if
\(\gamma=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\)
belongs to \(\Gamma_0(N)\), then \(9\mid c\) and \(a\equiv d\bmod3\). Conjugating by \(S_3\) gives another integral matrix with lower-left entry divisible by \(N\). For \(S_2\) use \(4\mid c\) and \(a\equiv d\bmod2\).

They are deck transformations for the degeneracy maps forgetting the initial vertex,
\[
                              \beta_\ell(z)=\ell z.
\]
Their orders are two and three, respectively. The cubic transformation is defined over \(\mathbf Q(\zeta_3)\). Under a Galois element with cyclotomic character \(d\bmod3\), it changes to \(S_3^d\).

Let \(f_E\) be the normalized newform of \(E:y^2=x^3+225\). Its local factor at every prime dividing \(N\) is one. Thus its coefficients at even indices and at indices divisible by three are zero. Complex multiplication by \(\mathbf Q(\sqrt{-3})\) gives zero coefficients at indices congruent to two modulo three. The Fourier expansion gives
\[
                 f_E(z+\tfrac12)=-f_E(z),\qquad
                 f_E(z+\tfrac13)=\zeta_3 f_E(z).
\]
On \(E\), write \([\zeta_3]\) for \((x,y)\mapsto(\zeta_3x,y)\), whose pullback on the invariant differential multiplies by \(\zeta_3\). Comparing differentials and then the value at the cusp at infinity proves
\[
                 Y\circ S_2=-Y,\qquad
                 Y\circ S_3=[\zeta_3]Y.                            \tag{1}
\]
The cuspidal normalization removes the additive constants.

In the old depth-one fiber at two, the unique nonhorizontal point is \(S_2\) of the horizontal point. In the depth-one fiber at three, the two nonhorizontal points are \(S_3\) and \(S_3^2\) of the horizontal point. Their images are exactly
\[
                         [\zeta_3]Y_h,\quad[\zeta_3^2]Y_h.         \tag{2}
\]
Their sum is \(-Y_h\), as in R1960, and (2) gives their individual values.

## 2. Auxiliary degree changes the cubic exponent

Let \(n\) be a squarefree product of auxiliary primes prime to \(6N\). Match the auxiliary quotients and their transported old markings through the old transformations. Then
\[
 Y_n(S_2^\epsilon S_3^j x)
          =[-1]^\epsilon[\zeta_3^{\,jn}]Y_n(x),
             \qquad \epsilon\in\{0,1\},\quad j\in\mathbf Z/3.       \tag{3}
\]
The exponent \(jn\) is read modulo three.

At one auxiliary prime \(s\), the Hecke branch \(z\mapsto sz\) changes a translation by \(1/3\) into one by \(s/3\). For a branch \(z\mapsto(z+a)/s\), rewrite its translate as
\[
              (z+a')/s+k/3,\qquad k\equiv s^{-1}\pmod3.
\]
Since \(s^{-1}\equiv s\bmod3\), all branches have the same exponent after the corresponding permutation of their line labels. At two every auxiliary degree is odd. Iteration proves (3).

Equivalently, transport through the auxiliary isogeny conjugates the old cubic deck generator by the determinant \(n\bmod3\). In the present progression \(q,r\equiv-1\bmod3\), one auxiliary reverses the exponent and two preserve it.

The comparison of the auxiliary torus is \(F\)-linear. The same generator of each inert local ring class group is transported to itself. Formula (3) does not invert that generator. A change of line origin is a translation in its torsor. The exact zero sum, or the exact zero row and column sums, makes that translation harmless modulo \(pE\), with the explicit integer-lift correction of R1960.

## 3. The conductor-three extension and the pairing component

Let \(F\) be the ordinary CM field of a packet. It splits at two and three. Write \(c'\) for a conductor prime to three. Then
\[
                           H_{3c'}=H_{c'}(\zeta_3).                \tag{4}
\]
The local ring class degree is two. Restricting the quadratic character of \(\mathbf Q(\sqrt{-3})\) to \(F\) gives the norm character modulo three. It is trivial on conductor-three units and nontrivial on maximal split units modulo those units. Its class field is \(F(\zeta_3)\), giving the indicated subextension. Since \(F\) splits at three and \(H_{c'}/F\) is unramified there, this extension is nontrivial. The degrees give (4). This includes every auxiliary conductor in \(c'\).

At two the depth-one ring class extension has degree one, so \(H_{2c'}=H_{c'}\) for odd \(c'\). There is no old quadratic extension to select there.

Put
\[
 H_N=\{h\in\mathrm{GL}_2(\mathbf Z/M_0)\mid h_{21}\equiv0\bmod N\},
 \qquad Z_t=Z_{H_N}(T_t).
\]
For \(4\mid t\), its determinant image is
\[
 \det Z_t=
 \begin{cases}
  (\mathbf Z/M_0)^\times,&3\mid t,\\
  \{v\in(\mathbf Z/M_0)^\times\mid v\equiv1\bmod3\},&3\nmid t.
 \end{cases}                                                       \tag{5}
\]
Indeed, writing \(h=\left(\begin{smallmatrix}x&y\\z&w\end{smallmatrix}\right)\),
commutation gives
\[
 tbz=0,\qquad(a-b)z=0,\qquad(a-b)y=tb(x-w)\quad\bmod M_0.            \tag{6}
\]
At an old prime put \(d=\max(0,v_\ell(a-b)-v_\ell(t))\).
The lower-left term is sufficiently divisible that \(\det h\equiv x^2\bmod\ell^d\).
Conversely, realize any unit that is a square modulo \(\ell^d\) by setting \(z=0\), choosing \(xw\) equal to that unit with \(x\equiv w\bmod\ell^d\), and solving the last equation of (6). At two \(d\le1\), so this condition is empty. At three it is (5). At five \(d=0\).

For a fixed CM pair whose full bases meet the specified Weil pairing component, their number on that component is exactly
\[
                           b_t=\frac{|\ker(\det\mid Z_t)|}{2}.     \tag{7}
\]
It is independent of the CM class and is a unit at every study prime. All prime factors of the old group order are \(2,3,5\).

When \(3\nmid t\), the two nonhorizontal lifts over one horizontal class meet opposite determinant cosets modulo three. A fixed component selects one lift. The selected cubic exponent is constant across the horizontal class packet, as the following calculation shows.

Label the two nonhorizontal branches by \(\mathbf F_3^\times\). A split torus element \(\operatorname{diag}(u,v)\) acts on this label by \(u/v\), or its inverse under the other convention. Both equal \(uv\) in \(\mathbf F_3^\times\). A prime-to-old ideal isogeny of degree \(d\) therefore changes the branch label by \(d\bmod3\). It changes the ordered Weil pairing by the same factor, and conjugates the cubic deck transformation by that factor. Correcting the transported basis to the specified component with the nontrivial old conductor-three element changes both signs again.

Explicitly, choose a horizontal base class and a reference lift \(S_3^{j_0}x_h\). An ideal of norm \(d\) changes the exponent to \(j_0d\) and the determinant coset by \(d\). The old kernel correction required by the component multiplies both by the same element of \(\{\pm1\}\). The final exponent is thus one fixed \(j\in\{1,2\}\). This uses the same arithmetic Artin convention for ideal transport and cyclotomic action. Reversing both conventions gives the same conclusion.

When \(3\mid t\), set \(j=0\), and every component meets every horizontal class. At two the exponent
\[
                              \epsilon={\bf1}_{v_2(t)=2}
\]
is fixed by the depth table and gives no determinant restriction.

## 4. The original moment on one component

Each original packet contributes one complete horizontal class packet to a specified component, with constant factor \(b_t\). At every auxiliary degree \(n\), its point value is changed by
\[
                             [-1]^\epsilon[\zeta_3^{jn}].          \tag{8}
\]
The field in (4) contains this automorphism whenever \(j\ne0\). Thus, for compatible auxiliary origins, the original complete moment on that component is
\[
            P_{n,\mathrm{component}}
                 =b_t[-1]^\epsilon[\zeta_3^{jn}]P_n^{\mathrm{hor}}. \tag{9}
\]
This is an equality of elliptic points. It is not obtained by dividing a full norm by its degree. Different original origins change the expressions by the explicit elements of \(pE\) in R1960.

For the original signs already paid by the strict descent, horizontal divisibility by \(p\) proves divisibility of (9) in the original auxiliary ring class field. This multiplies an already divisible point by an actual target automorphism. It does not posit a new strict descent for a positive initial family.

In particular it preserves the positive one-factor input of R1935. It also preserves the genuine negative two-factor packet when that is the fixed-point input. For two auxiliaries \(n=qr\equiv1\bmod3\), the exponent in (8) is \(j\). For one auxiliary it is \(-j\).

## 5. Principal terms cancel for a fixed starting component

The passage to the actual cuspidal cohomology trace requires a separate check of the principal-series terms. Their cancellation can start on a single component, even though its change of variables visits another component.

Let the starting Weil pairing component be \(c\). For a rational stable \(q\)-line, the dual-edge correspondence sends
\[
                 (x,e,U)\longmapsto(x/U,\phi_U(e),U^\vee).        \tag{10}
\]
The new basis has component \(cq\). This is a bijection from all such edges starting in \(c\) to all such edges starting in \(cq\). Its inverse takes the dual isogeny and multiplies the resulting old basis by \(q^{-1}\). The latter scalar has determinant \(q^{-2}\), so the inverse lands in \(c\). Both isogenies transport \(\pi e=eT_t\), and the scalar commutes with \(T_t\). Hence the fixed-point condition is preserved.

In the principal coefficient, the Kummer entry at a stable line depends only on its rational quotient point. After (10) it depends only on the new source. The other factor is the antisymmetric difference \(\Delta\) of the two eigenvalue characters. Its sum over all stable lines at that source is zero. The two distinct eigenlines give opposite terms, and in the repeated-eigenvalue case the difference is already zero. The principal contribution from the original component is therefore zero.

The bijection need not end on the starting component. Its entire new edge set gives zero. No equality of the two component traces is used.

With a second auxiliary prime \(r\), also transport its frame and lines through the \(q\)-isogeny. The remaining angular factor and \(Y_r\) depend only on the new \(q\)-source and its \(r\)-line, independently of the new stable \(q\)-line. Conjugation equivariance handles the transported frame. The same cancellation applies, followed by the corresponding cancellation at \(r\).

## 6. Six character traces on one component

Let \(\mathcal H_{V,c}\) be the one-auxiliary cohomology on a fixed old pairing component. Under the bad-Selmer hypothesis of R1935, the packet calculation, the preceding principal cancellation, and its Kummer identity prove
\[
 [V]\operatorname{tr}
   \bigl(u_{T_t^{-1}}^*\gamma\mid\mathcal H_{V,c}\bigr)=0
        \quad\text{for every }4\mid t,\quad\gamma\in\Gamma_0.       \tag{11}
\]
Use the finite-ring fixed-point formula and Chebotarev exactly as there. No averaging over old components occurs. The two-auxiliary version retains the genuine negative two-factor qualification of Section 4.

Let \(U=\{u(t)\}\), \(U_4=\{u(4s)\}\), and \(U_{24}=\{u(24s)\}\).
Only the twenty-four characters of \(U/U_{24}\) contribute to a \(D\)-weighted trace. Over a splitting coefficient field write \(\chi_j(t)=\zeta_{24}^{jt}\).
Let \(\delta(\gamma)\) be the first-order Galois action with the old group action trivialized to be constant.

Fourier inversion in (11), using \(t=0,4,8,12,16,20\), gives
\[
 \boxed{\quad
 \sum_{\substack{0\le j<24\\j\equiv a\bmod6}}
   \operatorname{tr}\bigl(u_{D^{-1}}^*\delta(\gamma)
                             \mid(\mathcal H_c)_{\chi_j}\bigr)=0,
         \qquad a\in\mathbf Z/6,\quad\gamma\in\Gamma_0.
 \quad}                                                           \tag{12}
\]
This is the trace on each of the six character spaces of \(U_4/U_{24}\) in
\(\mathcal H_c^{U_{24}}\). Each retains the indicated four two-primary old characters. It does not separate those four individually.

## 7. The old character restrictions of the inertia operator

The local operator \(C\) of R1947 is constant on every \(U\)-orbit of supersingular full old markings, since \(Y\) is \(U\)-invariant. This action of \(U\) is free. A stabilizer would give an elliptic automorphism with the same action as \(u(t)\) on the full \(M_0\) torsion, hence trace congruent to two modulo \(M_0\). At a supersingular prime greater than three the possible traces are \(-2,-1,0,1,2\), and trace two forces the identity. Thus \(t=0\).

The cohomology fibers on a free orbit form a regular \(U\) representation tensored with one local fiber. The operator is multiplication by the same vector \(c_x\) on each copy. After taking \(U_{24}\) invariants and any of the twenty-four character projections, it is still multiplication by \(c_x\).

Consequently a supersingular point with \(c_x\ne0\), as supplied by the hypotheses in R1947, makes \(C\) nonzero on each of the six old spaces in (12). Old diagonal basis changes preserve \(Y\) and move between pairing components, so this holds on each component.

This concerns the old character projections. It does not assert a nonzero diagonal block in the decomposition into global residual Galois constituents. That additional assertion is what the isolated-block criterion of R1953 needs. A nonzero operator on an old character space may still have all its nonzero entries between different global constituents.

For the genuine two-auxiliary \(\mathcal M_r\), the six trace identities have the same applicable sign. Its nonzero old-character restriction needs its own local matrix input. No product of unrelated Kummer deformations is substituted for that input.
