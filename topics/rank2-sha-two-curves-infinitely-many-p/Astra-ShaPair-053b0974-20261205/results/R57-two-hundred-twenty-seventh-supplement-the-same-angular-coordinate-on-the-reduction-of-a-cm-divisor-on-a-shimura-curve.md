# The same angular coordinate on the reduction of a CM divisor on a Shimura curve

Write \(D=({-1,-3})_{\mathbf Q}\) for the definite algebra of discriminant three with the order and old level of R199. Work with the unreflected original characters \(\theta a,\theta c\). Fix \(l=5\bmod12,\ p>3,\ m=p^e\mid l-1\), and the same \(J:\mathbf F_l^\times\to\mathbf Z/m\). The two different imaginary quadratic fields here are \(K=\mathbf Q(i)\), supplying the two split horizontal tests \(D_\lambda\) of R224, and \(F=\mathbf Q(\sqrt{-3})\), supplying a pair of smooth unramified-quadratic CM points on every vertex. Write \(v\) for the original R199 integer vector and \(a=a_l(E')\). Let \(X_l\) be the Shimura curve for the indefinite rational quaternion algebra \(B_l\) of discriminant \(3l\). Use the maximal compact at the division place \(l\), the original old level at \(S\) via the away-\(l\) isomorphism with \(D\), and maximal compacts at the remaining places. We use projectively fine level. One may take a fixed normal projective principal congruence refinement at 73 so that all stabilizers act trivially on the tree only in the center, pull back the original functions, and push or average the marked divisors with the fixed covering degree. Equivalently take this refinement in the initial R199 model, keeping volume one on each original torus coset. Multiplicities and any fixed degree normalization are used on both sides. All denominators thereby introduced are fixed before choosing the study prime.

**The integral model and its marks.** The integral Čerednik–Drinfeld theorem at maximal level at \(l\) identifies the completion over the integers of the maximal unramified extension with the quotient of the formal Drinfeld half-plane, height coordinate \(\mathbf Z\), and old finite coordinates by \(D^\times(\mathbf Q)\). A rational quaternion acts on the half-plane by its split matrix, on height by the valuation of its reduced norm (changing both action conventions replaces height by its negative), and on old coordinates by left multiplication. The descent datum translates height by one accompanied by Frobenius on coefficients. These statements are the adelic integral uniformization with descent in Y. Mieda, *Introduction to p-adic uniformization of Shimura curves*, Theorem 3.4, Corollary 3.7 and Theorem 4.4, https://www.ms.u-tokyo.ac.jp/~mieda/pdf/p-adic-uniformization.pdf ; for the interchange of invariants and arbitrary away compact see Kudla–Rapoport, *New cases of p-adic uniformization*, introduction (1.1), https://www.math.uni-bonn.de/people/rapoport/myalggeom/preprints/Newcasespadic_mr_122813.pdf .

Here is the explicit quotient relevant to the calculation. At the maximal root lattice the vertex labels are the old definite set \(Y=\mathcal O^\times\backslash G\) of R199, since its maximal order has class number one. The rational scalar \(l\) fixes its projective lattice and old projective labels and shifts height by two. The two remaining heights give vertices \(Y_+\) and \(Y_-\). Passing to an adjacent root lattice, then returning it to the standard one with a generator of its norm-\(l\) ideal, left translates its label by \(\beta_e^{-1}\) and flips height parity. Thus the edges from \(y_+\) to \((y_e)_-\) are precisely the \(l+1\) original ideal branches with image directions \(w_e\). Orient all geometric edges from plus to minus. Identifying the two copies of \(Y\) gives the edge involution \(W\) sending \((y,e)\) to \((y_e,\bar e)\). Relative Frobenius exchanges the two copies of \(Y\), and therefore acts as \(-W\) on oriented cycles. Fixed central arithmetic components, if the old level is disconnected, are included before dividing out by this involution.

On each vertex take the two points \(z_1^2+3z_2^2=0\) in the root coordinates. Their lifts to the Drinfeld half-plane are the two fixed points of \(j\) with \(j^2=-3\). The nontrivial projective order units either centralize or negate \(j\), so the pair is well defined and is counted with both geometric branches. Since \((-3/l)=-1\) the reductions are conjugate smooth points on that vertex, distinct from all the rational nodes. These are actual CM points for \(F\): in the \(p\)-adic description of Heegner divisors they are the two fixed points of the quadratic subalgebra of the rational definite quaternion, corresponding on the indefinite side to the CM pair for the same quadratic field and the chosen away-level orbit. See Beneish, Darmon, Gehrmann and Roset, *The Gross–Kohnen–Zagier theorem via p-adic uniformization*, Theorem 2.3, Lemma 2.4 and Proposition 2.5, https://www.math.mcgill.ca/darmon/pub/Articles/Research/85.BDGR/BDGR.pdf . There is also an intrinsic optimality check at the root order: an optimal embedding of \(\mathcal O_F=\mathbf Z[\omega]\) has to send its primitive cube root to an actual order-three unit in \(\mathcal O\). The twelve units are \(\mathbf Z[\omega]^\times\) and \(i\mathbf Z[\omega]^\times\); all six in the latter coset square to \(-1\). The only possibilities are \(\omega,\omega^2\), giving precisely the pair fixed by \(j\). At coarse level the projective unit \(i\) interchanges them; the fine labeled charts have both geometric branches with their original multiplicities. Passing to the old level labels specifies individual prime-to-\(l\) structures by equivariance. At \(l\) the stabilizer in \(F_l^\times\) contains \(\mathcal O_{F_l}^\times\) and the central rational uniformizer. The latter point concerns the action on the two-valued height parity: its norm has even valuation. At the finite old positions a single fixed principal unit group of \(F\) fixes every one of this finite set of structures (the labels have representatives among old units). CM reciprocity therefore places all these points in one fixed finite Galois extension \(F_*/\mathbf Q\), for example a normal closure of the ray field of \(F\) of a sufficiently large fixed old modulus. The level at \(l\) introduces no new conductor. Locally at \(l\) the labeled pairs are already defined over the unramified quadratic extension; taking both branches, descent interchanges height but preserves the unordered pair. This description refers to \(F\). The field \(K\), split at \(l\), instead supplies rational boundary directions on the half-plane.

For \(\tau=\pm1\) assign \(v^\tau(x)=v_y\) at \(x=y_+\), \(v^\tau(x)=\tau v_y\) at \(x=y_-\). Let \(V_\tau\) be the sum of the two CM points on each vertex, each with coefficient \(v^\tau(x)\), and let \(\mathcal C_x\) denote the geometric rational component at \(x\). The valence operator sends \(v^\tau\) to \(\tau a v^\tau\). Put \(b_\tau=l+1-\tau a\). The integral line bundle
\[
 \mathcal L_\tau=\mathcal O\left(b_\tau\overline{V_\tau}
                              +2\sum_x v^\tau(x)\mathcal C_x\right)
 \tag{1}
\]
has degree zero on every component: the two horizontal branches contribute \(2b_\tau v^\tau(x)\) and the net effect of the vertical coefficients is \(2(\tau a-l-1)v^\tau(x)\). In particular \(V_\tau\) itself has total degree zero on each connected generic component, by summing and using \(b_\tau\ne0\). Equation (1) represents the canonical identity-component specialization of \(b_\tau[V_\tau]\). This is a multiplicative character calculation on the special torus of the Jacobian, using the full multidegree-zero correction.

**The node frames.** Write \(r(z)=z_1^2+3z_2^2\). At the rational point \(w_d\) on one component choose \(w_d+tV_d\) with \(\det(w_d,V_d)=1\). At the opposite branch choose the corresponding \(w_{\bar d}+t'V_{\bar d}\). For the split transport \(M=M_{\beta_d}^\#\) of determinant \(l\), write \(Mw_d=lA\), \(MV_d=B\), \(B=\sigma_d w_{\bar d}\bmod l\). Then \(\det(A,B)=1\), and the node's leading smoothing unit is
\[
       tt'/l=-\sigma_d^{-2}\quad\hbox{in the residue field of the node}.       \tag{2}
\]
Indeed the source-to-target projective ratio in the new frame is that of the transverse and parallel coordinates of \(lA+tB\). Representatives may first be chosen with \(B=\sigma_d w_{\bar d}\) exactly (both primitive); changing either lift by an \(l\)-multiple does not change the leading unit on the annulus. The transverse coefficient of \(A\) is \(-1/\sigma_d\). The parallel coefficient of \(B\) is \(\sigma_d\), giving (2). The relation \(\sigma_{\bar d}=-\sigma_d\bmod l\) follows from the inverse adjugate calculation, up to the allowed order-unit frame change; the formulas below are unchanged by those changes. One can calculate using an exactly compatible choice of lifts for each geometric node. The symmetric class
\[
 A_d=Jr(w_d)+Jr(w_{\bar d})+2J\sigma_d
\]
and the symmetric local kernel \(L(c,d)=J(\det(w_c,w_d)^2/(r(w_c)r(w_d)))\) off the diagonal, \(L(d,d)=J(12)\), are precisely R222's actual quantities.

On component \(x\), before evaluating at its node \(d\), its rational function with the full horizontal and vertical restriction divisor is
\[
 F_x(z)=r(z)^{b_\tau v^\tau_x}\prod_{c}
       \det(w_c,z)^{2(v^\tau_{x_c}-v^\tau_x)} .                         \tag{3}
\]
The total degree is zero; any scalar normalization on this component will cancel in an integral cycle. Taking the leading coefficient at the node uses \(\det(w_d,w_d+tV_d)=t\). Write \(m_x=2v^\tau_x,\ u_d=-1/\sigma_d^2\). In the smoothing \(tt'=l u_d\) the common local generator of the vertical line is \(t^{-m_{x_d}}(t')^{-m_x}\). Thus the ratio of the trivialization from the source to that at the target, in the convention target divided by source, has angular value
\[
  J{\rm lc}_d F_x-J{\rm lc}_{\bar d}F_{x_d}
                      +(m_{x_d}-m_x)J u_d.                            \tag{4}
\]
Indeed the source normalized section restricts at the node to \(u_d^{m_x}/{\rm lc}_d F_x\) times the common local generator, and the target value is \(u_d^{m_{x_d}}/{\rm lc}_{\bar d}F_{x_d}\). Higher terms in the smoothing are units with the same residue and do not affect (4).

**The evaluation on an actual character of the geometric torus.** Let \(C(y,d)\) be an integral cycle of the oriented bipartite graph. Its sums at both ends are zero, using the actual edge multiplicities. Suppose \(WC=sC,\ s=\pm1\). Write \(k_d=Jr(w_d)\),
\[
 (K_Lv)(y,d)=\sum_c v_{y_c}L(c,d),\qquad
 (A v^{\mathrm{end}})(y,d)=A_dv_{y_d}.
\]
The diagonal convention in \(L\) is included. The sum of a column of \(L\) is constant: multiplication by \(\mathbf F_{l^2}^\times/\mathbf F_l^\times\) in the two-dimensional norm form \(r\) acts transitively on directions, scales \(r\) by its determinant, and preserves the quotient defining \(L\). In a sum against \(C\), any function just of the source vertex or just of the target vertex vanishes. R222's formula of the full refined edge test therefore gives
\[
       h(C)=\langle C,K_L v-2 A v^{\mathrm{end}}\rangle.              \tag{5}
\]
This does not require a stationary distribution on only a chosen open subset of the edges.

At a plus vertex \(x=y_+\) use \(2J\det(w_c,w_d)=L(c,d)+k_c+k_d\) for \(c\ne d\) in (3). After summation against \(C\), the \(k_c\)-sum over all \(c\) is a function only of \(y\); its removed diagonal is \((v_y-\tau v_{y_d})k_d\). The coefficient on the other \(k_d\) is \(b_\tau v_y+\tau(a v_y-v_{y_d})-l v_y=v_y-\tau v_{y_d}\). The diagonal exclusion from \(L\) contributes a constant times \(v_y-\tau v_{y_d}\), and the column sum times \(v_y\) is a vertex term. Consequently
\[
 \left\langle C,J{\rm lc}\,F_+\right\rangle
 =\tau\langle C,K_Lv\rangle+
             2\langle C,(v_y-\tau v_{y_d})k_d\rangle.                 \tag{6}
\]
At the minus end the same formula is scaled by \(\tau\) and reversed. If \(\tau=-s\), the difference of these two leading coefficients is twice (6). The last term in (4) contributes \(4(v_y-\tau v_{y_d})J\sigma_d\). The function \(k_d-k_{\bar d}\) is reversal-odd; the product \(C(y,d)(v_y-\tau v_{y_d})\) is reversal-even. In the full sum we may therefore replace \(k_d+J\sigma_d\) by \(A_d/2\). Since \(A_d\) is reversal-even and \(s=-\tau\), the \(A_d\) contribution is \(-4\tau\langle C,A v^{\mathrm{end}}\rangle\). This gives the complete identity
\[
 J\!\left(C\big({\rm red}(\mathcal L_\tau)\big)\right)
       = 2\tau\,h(C)\quad(\tau=-s), \qquad
 J\!\left(C\big({\rm red}(\mathcal L_\tau)\big)\right)=0\quad(\tau=s). \tag{7}
\]
The second identity follows without choosing symmetric projective frames. Interchange the two sheets, keeping the common root-coordinate charts; this exchanges the two component functions, and reverses the gluing direction. It sends the class to its \(\tau\)-multiple and acts by \(-W\) on the integral graph character. Equivalently geometric Frobenius has these actions since the unordered two roots are conjugate. Evaluation therefore has negative eigenvalue for \(\tau=s\), giving zero after the odd \(J\) on rational units (\(l=1\bmod m\)). Formula (7) is a formula in the split special torus of a totally degenerate Jacobian: the normalization components are projective lines, so a line bundle of multidegree zero is specified by gluing constants modulo one scalar per vertex, and each integral graph cycle is its character. Evaluation is the product of the ratios (4) with the integral edge coefficients. The two depth-one smooth CM marks and the crossing constant are kept even on the two distinguished Gaussian horizontal edges.

**A fixed projector retaining the original digit.** On the fixed space of definite vertices, good Hecke operators away from \(S\) are commuting self-adjoint integral operators with finitely many characters. The trivial-central-character cuspidal packet of \(E'\) has rational eigenvalues; distinct global packets are distinguished by good eigenvalues (strong multiplicity one). Thus there is a single rational finite sum of good Hecke correspondences \(e_0\) acting as identity on the entire \(E'\) old packet and as zero on its complement, including the norm characters. Indeed for each other character take an index separating it from \(f'\), use the minimal polynomial of its eigenvalue at that index (no rational \(a_n(f')\) can be a proper conjugate root), normalize its value at \(a_n(f')\) to one, and multiply the polynomials. The good Hecke multiplication law re-expands the result as a fixed finite sum of \(T_n\); alternatively group terms by conjugacy classes from the outset. Its denominator is one fixed integer \(M\). Take \(p\nmid 2M\) and \(l\) outside the support of the correspondence.

For the horizontal cycle \(D_\lambda\) of R224, the sum at its source is zero on each label (one plus and one minus). The other end projects by R224's identity \(WD_\lambda=\kappa_\lambda D_\lambda^+\) to twice the real \(\chi_\lambda\)-weighted torus table. Its pairing against every vector in the \(f'\)-packet is zero. In fact it is the real part of the actual toric period, by class number one and compact torus integration at the marked old level; on the \(f'\) representation Waldspurger has a central factor of \(E_{137}\) or \(E_{219}\), both zero. This is the original vanishing, also for every old degeneracy vector. It does not use a vanishing of a period at level \(l\). The good Hecke operators commute with both end maps, and the projector is self-adjoint. Hence
\[
             C_{\lambda,s}=M e_0(1+sW)D_\lambda
\]
is a genuine integral graph cycle of sign \(s\). At the same time \(e_0\) acts by **one** on the \(a_n\)-row. Put \(U^0_\lambda=\prod_n U_\lambda(n)^{[T_n](Me_0)}\) and \(V^0_\lambda=\prod_n V_\lambda(n)^{[T_n](Me_0)}\), fixed norm-one and positive-rational numbers respectively; here \(V_\lambda(n)\) is the finite real test of R224, distinct from the Heegner divisor \(V_\tau\). Set \(z^0_{\lambda,l}=\sum_n [T_n]e_0\,Z_l(n)\in\mathbf Z/m\) with the permitted denominator. Addition of the two R224 transport identities gives
\[
 h(C_{\lambda,s})=2M(d_{\lambda,l}+s z^0_{\lambda,l})
       -(a+2s)\big(JU_\lambda^0+s\kappa_\lambda JV_\lambda^0\big).\tag{8}
\]
On requiring \(U^0_\lambda,V^0_\lambda\) to split to \(p^e\)-th powers for both \(\lambda\), equations (7)–(8) thus give
\[
  \sum_{s=\pm1}(-s)\,J\!\left(C_{\lambda,s}
                     ({\rm red}(\mathcal L_{-s}))\right)=8M d_{\lambda,l}. \tag{9}
\]
These four fixed splitting conditions are compatible with every original generic Gaussian \(l\)-ray under discussion by the scalar-action Kummer/ray disjointness in R224. One may also retain the actual four fixed Kummer corrections from (8) without imposing these conditions, at every good \(l\). Both sides of (9) refer to the same auxiliary prime \(l\) and study modulus. The two individual terms on the left come from opposite signed CM divisors on the same Shimura curve; the unknown fixed-level coefficient \(z^0_{\lambda,l}\) cancels with opposite signs.

**Simultaneous nondivisibility of the two Heegner classes.** For every sufficiently large study prime \(p\) there is a positive-density set of auxiliary \(l=5\bmod12,\ l=1\bmod p\), generic for the two original curves, for which the two classes \([V_+],[V_-]\) are independent in \(\mathrm{Pic}^0(X_l)(F_*)/p\). Here \(\mathrm{Pic}^0\) includes all geometric components with their descent; passing to a fixed field defining the original components is harmless. The curve varies with \(l\). We establish this assertion on the integral compact type where the component group can actually interfere.

At the old division place 3, put \(J_3=\mathcal O_{D,3}^\times,\ J_3^1=1+\mathfrak P_{D,3}\). We can and do use level normal in the old maximal unit groups. On the original representation the right \(J_3\)-type consists of \(\eta,\eta^{-1}\), the two genuine quartic characters of \(J_3/J_3^1\mathbf Z_3^\times=\mathbf F_9^\times/\mathbf F_3^\times\). The rational projector \(e_3\) to their sum is integral away from a fixed finite set (use the actual finite compact quotient at refined old level). The construction of \(V_\tau\) from the vertex vector is right-equivariant at 3: a right level translate moves the label, the unordered root pair is unchanged in that root chart, and changing a lift of the label uses only an order unit preserving the pair. Consequently \(e_3[V_\tau]=[V_\tau]\) in groups localized away from its fixed denominator. This projector also acts on the full geometric dual graph and Jacobian. The deck transformations at 3 are defined over the canonical base (on the entire Shimura curve, allowing permutation of its connected components), commute with the Hecke action away from 3, and are equivariant for the component-group specialization. The fixed vertex space of this type contains only genuine cuspidal spectra with the same entire 3-adic representation. Indeed no norm character contains the quartic type. The index-two subgroup \(\mathbf Q_3^\times J_3\) has the unique central-trivial extension of the particular unit character; conjugation by \(j\) interchanges its two characters. Its induction to the whole local division group is irreducible and is the unique possible local representation by Frobenius reciprocity. Under local Jacquet–Langlands and local–global compatibility at 3, the attached weight-two Galois representation has one inertia element \(u\) with eigenvalues \(i,-i\) and a Frobenius interchanging them, simultaneously on this entire finite list. These facts are exactly the 3-place argument of R211 in its section ‘A completed test at a fixed probe and its prime coefficients.’ Here the fixed list is the list on the vertex space; its size is independent of \(p,l\).

On a semistable split graph with all edge thicknesses one, Raynaud's formula for the geometric component group is the degree-zero vertex lattice modulo the graph Laplacian on each connected component. See Jordan–Ribet–Scholl, *Modular curves and Néron models of generalized Jacobians*, §1.3, equations (1.3.1)–(1.3.2), and Corollary 1.20 for the reduced graph description, https://doi.org/10.1112/S0010437X23007662 . It follows as well directly by identifying the multidegree of a vertical component with its intersection row; the normalized components are projective lines and multiplicities are one. In the two sheets the Laplacian is
\[
 \begin{pmatrix}(l+1)I&-T_l\\-T_l&(l+1)I\end{pmatrix}.
\]
For the fine old level there are no edge stabilizer denominators; alternatively use the fixed, projectively free refinement as above. On the \(e_3\)-type the two eigenblocks are \(l+1\mp T_l\) after inverting 2. If all the fixed cusp eigenvalues at \(l\) avoid both \(2,-2\bmod p\) in a common residual field, these two determinants are \(p\)-units since \(l=1\bmod p\). Therefore the **entire geometric** component group on this type has no \(p\)-primary part, even after an unramified extension. No restriction on the many newforms of level \(l\) is needed to compute these determinants.

We give the simultaneous prime supply, including the compatibility of this condition with the true nonzero period. Choose the above inertia \(u\) as a tame generator with primitive quartic value in the type at 3. It belongs to \(G_K\), has cyclotomic determinant one at \(p\ne3\), and has \(\chi_{-3}(u)=-1\): in the original inducing character \(\theta^2=\chi_{-3}\circ N\) and \(\theta(u)=\pm i\). Thus it gives the correct old \(5\bmod12\) coset. On the good \(E_1[p]\) it acts trivially because \(E_1\) has good reduction at 3. Every fixed \(e_3\)-cusp trace takes the value zero on \(u\). We now vary in a tame inertia direction at the study prime, retaining this abelian ray but ensuring the actual Gaussian \(\pi_l\) is generic.

Here only the mod-\(p\) assertion is needed. For the finite joint residual image of all fixed vertex cusp representations and \(E_1[p]\), tame Raynaud weights at good \(p\) are either \(\{1,\omega\}\) or \(\{\omega_2,\omega_2^p\}\). Use the same tame cyclic lift through the image of inertia as in R214: quotient the image by its wild \(p\)-subgroup and choose a prime-to-\(p\) cyclic complement. Its order divides \(p^2-1\) after allowing the common fundamental character, and its eigenvalues are the indicated weights even if the residual representation at \(p\) is not semisimple on wild inertia. In particular in the ordinary case \(t(s)\) for \(s\in\mathbf F_{p}^\times\) has weights \(s^2,1\); in the supersingular case it is scalar \(s\) there. On \(s\in\ker(N:\mathbf F_{p^2}^\times\to\mathbf F_p^\times)\) the ordinary restriction is trivial and the other has weights \(s,s^{-1}\). These are consequences of good reduction, weight two and trivial nebentype; compare Raynaud, *Schémas en groupes de type \((p,\ldots,p)\)*, Bull. Soc. Math. France 102 (1974), Theorem 3.4.3 and Corollary 3.4.4, as used with fixed tame old level in R214.

If \(p\) is inert in \(K\), multiply \(u\) by \(t(s)\) for \(s\) in this norm-one group. The traces on all the fixed cusp forms are Laurent polynomials of degrees between \(-1\) and \(1\) in \(s\), or constants, with value zero at 1. None of these polynomials is identically \(2\) or \(-2\). The determinant remains one. On \(E_1[p]\) the Gaussian eigenvalues are \(s,s^{-1}\), so exclude \(s=\pm1\). If \(p\) splits, multiply \(u\) by \(t(s)c\,t(s)^{-1}c^{-1}\) for \(s\in\mathbf F_p^\times\) and a fixed complex conjugation \(c\). On each ordinary form multiplication of the diagonal matrices with the fixed involution and its inverse gives trace with only frequencies \(0,2,-2\); on each supersingular form the commutator is trivial. Again the initial traces are zero. On \(E_1[p]\), whose two ordinary Gaussian lines are interchanged by \(c\), the commutator is diagonal with entries \(s^2,s^{-2}\). Exclude \(s^2=\pm1\). The commutator is trivial in every abelian quotient. In the inert case the determinant-one element of \(p\)-inertia acts trivially on all the old abelian characters at \(2,3\), which are unramified there. Each forbidden cusp-trace value excludes at most four parameters unless it is never attained. The number of fixed traces is independent of \(p\). For \(p\) sufficiently large one therefore obtains a common residual class \(g\) with all the required trace avoidances, \(\chi_{-4}(g)=1,\chi_{-3}(g)=-1,\omega(g)=1\), and Gaussian study eigenvalues different from \(1,-1\).

Use R224 to choose an integral Hecke relation \(L=\sum c_nT_n\) killing the *whole* old vertex and fixed scalar trace spaces, with the valuation columns of \(U_a[L],U_c[L]\) independent outside \(Sp\). Let \(E/\mathbf Q\) be the finite Galois field of this fixed residual trace list, \(E_1[p]\), \(K,\mu_p\) and the two old sign fields. It is unramified at the fresh prime pairs in R224. In \(E^\times/E^{\times p}\) the two norm-one columns remain independent even modulo the rational radicals \(V_a[L],V_c[L]\): at two primes over opposite Gaussian primes the valuations of each rational radical coincide (the primes are unramified), whereas the norm-one valuations have opposite signs. Subtracting and using the nonsingular two-column minor proves the assertion. Choose any extension of \(g\) to the field containing the \(p\)-th roots of the rational radicals. It acts trivially on \(K,\mu_p\), so the \(J V_\lambda[L]\) are defined. Kummer theory now allows both \(J U_\lambda[L]\) to be prescribed arbitrarily even with this lift fixed. Choose them to avoid \(+\kappa_\lambda J V_\lambda[L]\) and \(-\kappa_\lambda J V_\lambda[L]\) for each row regardless of the orientation sign \(\kappa_\lambda=\pm1\). Chebotarev and exclusion of the finite support give a positive-density set of rational \(l\) with the required oriented degree-one choices. For both signs and both rows the exact signed period
\[
 h\big(L(1+sW)D_\lambda\big)
 =-(a+2s)\big(JU_\lambda[L]+s\kappa_\lambda JV_\lambda[L]\big)
\]
is nonzero modulo \(p\) by R224. These are true integral harmonic cycles because \(L\) kills both vertex boundaries. In particular (7) supplies a nonzero torus coordinate of each \({\rm red}(\mathcal L_\tau)\) in its own sign. In contrast to (9), the \(a_n d_{\lambda,l}\) term has canceled on these particular detecting cycles.

For completeness, suppose \([V_\tau]\) were divisible by \(p\) in the global Jacobian over \(F_*\). At a place above \(l\) its putative division point may first be projected to the \(e_3\)-type after multiplication by the fixed denominator of \(e_3\), a \(p\)-unit. The component of this division point multiplied by \(b_\tau\) then has order dividing \(p\) because its \(p\)-multiple is in the identity component by (1). The calculated \(e_3\) component group has no \(p\)-torsion. Thus this multiple of the division point itself reduces to the identity component. Increase the unramified residue field to include \(\mathbf F_{l^2}\) if necessary; its degree over \(\mathbf F_l\) divides a fixed integer depending only on \(F_*\). The reduction of \(\mathcal L_\tau\) would be a \(p\)-th power up to a prime-to-\(p\) multiple in this split torus. Any element of \(\mathbf F_l^\times\) with nonzero \(J\) remains a non-\(p\)-th power in such a finite residue extension for \(p\) larger than the fixed degree, by the finite-field norm. Equation (7) contradicts that conclusion. More generally in a linear combination of the two points clear both \(b_\tau\) simultaneously, which are \(p\)-units on this ray, and use both \(W\)-signs. Each detecting character annihilates the other sign by (7); a nonzero coefficient contradicts \(p\)-divisibility in the same fashion. This proves the independence assertion.

Their nondivisibility can also be read in the torsion-free Mordell–Weil quotient for all sufficiently large \(p\). In fact \(J_l(F_*)[p]\) has no vector of this fixed \(e_3\)-type for those \(p\). In characteristic zero, the Galois representations in \(H^1\) of the Shimura curve are the two-dimensional representations of its weight-two Jacquet–Langlands constituents, counted with the appropriate invariant-vector multiplicities. Restricting with \(e_3\) retains precisely the tame quartic type at 3. At 3 each of their semisimplified residual representations is irreducible even locally: the two distinct residual quartic inertia characters are interchanged by Frobenius, by local–global compatibility away from \(p\) (Carayol, *Sur les représentations l-adiques associées aux formes modulaires de Hilbert*, Théorème A, §0.7, https://www.numdam.org/article/ASENS_1986_4_19_3_409_0.pdf ). The same constituents give the semisimplification of the residual lattice in \(J_l[p]\), independently of the varying congruence denominators. If an \(F_*\)-rational torsion vector on this type existed, the \(\mathbf F_p\)-span of its rational Galois translates would factor through the fixed finite group \(\operatorname{Gal}(F_*/\mathbf Q)\). After extending residual scalars each simple subquotient would so factor, whereas all the indicated two-dimensional constituents have determinant \(\omega^{\pm1}\) of order \(p-1\), exceeding the order of that group. Prime-to-\(p\) torsion is divisible by \(p\). If a linear combination of the two points is divisible by \(p\) modulo torsion, applying the fixed \(e_3\) projector up to its prime-to-\(p\) denominator therefore shows actual divisibility up to a prime-to-\(p\) multiple on this type, already excluded. This last argument makes no residual irreducibility assumption at the new prime \(l\).

The auxiliary Heegner nondivisibility above does not fix the coordinates on the two specified cycles \(C_{\lambda,s}\), whose signed sum reads the original \(d_{\lambda,l}\) in (9). It concerns a varying Jacobian with an actual different imaginary quadratic field of CM points. In particular the familiar inert-in-\(K\) Jochnowitz congruence does not identify its general torus character with the required one at this split Gaussian measuring prime.

The accompanying script checks the node identity separately from the spectral and Galois arguments. It uses the true maximal definite order with projective principal level at 5, giving twenty old vertices. At \(l=101\) it computes all 2040 directed edges, the actual return index and its smoothing unit, and every same-endpoint two-edge difference and both of its \(W\)-symmetrizations. It uses a nonspectral test vector and hence the general vertexwise degree \((l+1)v_y-\tau\sum_e v_{y_e}\) in (3); this tests (4)–(7) without assuming one eigenvalue artificially. The 40560 sign and cycle checks include 19176 nonzero torus readings modulo 25. This finite verification concerns the gluing normalization, not the prime supply or the rank statement.



## Root review: the geometric model, specialization, and the original coordinate

The root read the full actual package
\(\texttt{5af547886949aa7e30932140238d8bdd6554679f}\)
(36,446 bytes), including the 30,455-byte proof and the
4,087-byte script. Direct primary checks cover Mieda,
Definition 3.3, Theorem 3.4, Corollary 3.7 and Theorem 4.4;
the local CM-divisor description and Lemma 2.4/Proposition
2.5 in Beneish--Darmon--Gehrmann--Roset; Jordan--Ribet--Scholl
sections 1.2--1.3; and Carayol's Theorem A in section 0.7.
The finite gluing computation is the one already recorded,
and is not rerun.

The two-copy graph is obtained from the integral
uniformization with its height and descent datum.
The scalar \(l\) changes height by two and acts trivially
on the projective old labels. Descent changes the parity.
With every edge oriented from the plus copy to the minus
copy, this gives the action \(-W\) on characters. Reversing
the chosen height convention changes neither this parity
description nor the signed identities. A projectively free,
fixed old refinement removes edge stabilizer denominators;
its covering degree is excluded from the coefficient primes.

The smooth marks come from \(F=\mathbf Q(\sqrt{-3})\).
Their being the two actual optimal CM branches is checked
by the order-three units, not inferred from the fact that
a quadratic equation has two points on each component.
Their prime-to-\(l\) level structures range over a fixed
finite set, and the maximal level at \(l\) introduces no
CM conductor. This explains the fixed field \(F_*\).
The Gaussian field \(K\), split at this \(l\), instead
supplies the two rational horizontal directions and is
not the field of these smooth CM points.

The reduction used in (7) is that of the multidegree-zero
line bundle (1). In particular both the factor \(b_\tau\)
and the vertical divisor are necessary. At a node the
leading smoothing unit is \(-\sigma_d^{-2}\). Substitution
into the two trivializations gives (4); the complete
cycle sum gives (7). Dropping this unit or using the
untransported marked branches would lose the \(A_d\) terms
and would not recover the R224 test. The finite script
uses the real two-sheet graph and a nonspectral vertex
vector to check this normalization; its nonzero counts
do not verify the prime-supply argument.

For the ordinary Jacobian, the graph and component
statements used here are directly those of
Jordan--Ribet--Scholl section 1.3, equations (1.3.1)--(1.3.2),
with all multiplicities and thicknesses one. Section 1.2
identifies the torus characters with integral graph cycles
and their values with products of gluing constants.
The generalized-Jacobian Corollary 1.20 is compatible
background; no additional marked modulus is inserted
into the Jacobian used in this proof.

The fixed rational projector \(e_0\) is a projector on
the old **vertex space**. Both boundary maps commute
with its good Hecke correspondences. The old target
toric functional vanishes on the entire original
\(E'\)-packet, which makes \(Me_0(1+sW)D_\lambda\)
an actual integral cycle. Its action on the original
\(a_n\)-row is one, so this construction retains the
\(d_{\lambda,l}\) term. It is not asserted that \(e_0\)
is an idempotent on all the varying \(l\)-new Jacobian
or cycle spaces. Formula (9) cancels the two unknown
\(Z_l\) terms only after adding the two signed readings
and retaining or prescribing the four fixed Kummer
corrections.

The separate nondivisibility statement uses primes where
the whole fixed quartic vertex spectrum avoids
\(\pm2\) modulo \(p\). On that type the geometric
component-group Laplacian is invertible over
\(\mathbf Z_p\); the argument is not being made at a
level-raising prime where this determinant vanishes.
The Chebotarev prescription keeps this residual condition,
the generic Gaussian ray and the independent fresh
Kummer columns in one finite Galois extension. A putative
division point can then be tested in the identity torus.
The residue extension needed for \(F_*\) has bounded
degree, prime to sufficiently large \(p\), so its norm
does not erase the nontrivial residue class.

Finally, the torsion-free assertion uses the entire
fixed quartic local type at 3. Its two residual inertia
characters remain distinct and Frobenius interchanges
them. Carayol's actual local compatibility therefore
excludes one-dimensional residual constituents on this
type. A constituent factoring through the fixed Galois
group of \(F_*\) cannot have cyclotomic determinant of
order \(p-1\) for sufficiently large \(p\). This argument
does not impose residual irreducibility at the variable
new prime \(l\).

The auxiliary Heegner classes detected in this way are
independent, but their detecting cycles include an old
annihilator that kills the original \(d_{\lambda,l}\).
The specified cycles in (9) retain that coordinate and
are different. Nondivisibility of a point in the full
torus, or nondegeneracy of a pairing on its whole
character lattice, does not by itself force either
of those specified readings to be nonzero. The
original usual-Sha infinitude question remains open.

The previously registered R84/R86 already establish their own CM-node and
period-lift interfaces. The new construction here uses the discriminant-3l
algebra, both F=Q(sqrt(-3)) optimal branches at each vertex, the two original
unreflected discriminant-three rows, the fixed vertex projector retaining
the original d-coordinate, and the full quartic-type component calculation.
It does not claim that general node gluing or CM-divisor reduction is new.
