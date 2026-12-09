# The anticyclotomic Mordell–Weil Pfaffian and the actual first-moment test at good ordinary primes

Let \(E=E_d:y^2=x^3-d^2x\), where \(d=137\) or \(219\), and \(K=\mathbf Q(i)\). Use \([i](x,y)=(-x,iy)\). Use the Poincaré line bundle rigidified on both axes under \(Q\mapsto\mathcal O_E([Q]-[0])\); equivalently the divisor local symbol convention is that of Mazur–Stein–Tate §2.3. Choose two independent \(P_1,P_2\in E(\mathbf Q)\). They give an \(\mathcal O_K\)-basis up to finite index of \(E(K)\): \(2Z=(Z+\bar Z)+i\{(Z-\bar Z)/i\}\) separates the two rational components of every \(Z\in E(K)\), and conjugation proves independence over \(K\).

Take a sufficiently large split rational prime \(p=\mathfrak p\bar{\mathfrak p}\) and the embedding \(K\hookrightarrow \mathbf Q_p\) at \(\mathfrak p\). Denote the image of \(i\) by \(i_p\). Let \(\kappa_{\mathfrak p}\) be the action on \(T_{\mathfrak p}E\), \(\rho=\log_p\kappa_{\mathfrak p}\), and \(h_\rho\) the quadratic height in Perrin-Riou, *Arithmétique des courbes elliptiques et théorie d'Iwasawa*, Mém. SMF 17 (1984), III.1. Use her normalized symmetric form \(B_\rho(P,Q)=(h_\rho(P+Q)-h_\rho(P)-h_\rho(Q))/2\). In the two slots of its \(\mathbf Z_p\)-linear extension take the CM idempotents \(e_\mathfrak p=(1+[i]/i_p)/2\), \(e_{\bar{\mathfrak p}}=1-e_\mathfrak p\). Put
\[
       M_{ij}=B_\rho(e_\mathfrak p P_i,e_{\bar{\mathfrak p}}P_j).
                                                               \tag{1}
\]
In particular these are the restrictions following Proposition 5 in §III.1.3, with the second index represented by the conjugate of \(e_\mathfrak pP_j\). Write \(\mathcal L_p\) for the \(\overline{\mathbf Q}\)-linear span in \(\mathbf C_p\) of \(1\), the logarithms of nonzero algebraic numbers with \(\log_p p=0\), and ordinary abelian logarithms on algebraic points evaluated by invariant algebraic differentials.

The four \(M_{ij}\) are linearly independent modulo \(\mathcal L_p\) over \(\overline{\mathbf Q}\). The assertion also holds jointly for all eight entries of the two original curves. In particular the restriction of the anticyclotomic height to the two Mordell–Weil components has determinant
\[
                    \det(M-M^{\rm t})=(M_{12}-M_{21})^2\ne0.   \tag{2}
\]
Our coordinate for the anticyclotomic character here is \(\log_p(\kappa_{\mathfrak p}/\kappa_{\mathfrak p}^{\,c})\), without division by a generator of its image. The corresponding cyclotomic block is \(M+M^{\rm t}\); (2) gives no value for its determinant. Moreover, at these same study primes one has the equivalence
\[
 \Sha(E_d/\mathbf Q)[p^\infty]\ \text{finite}
    \quad\Longleftrightarrow\quad
 D_{\lambda_d,p}=\Theta'_{\lambda_d}(0)\ne0,\qquad
     (\lambda_{137},\lambda_{219})=(a,c)                         \tag{3}
\]
in the ordinary normalization of R195. The extra implication here has a ground finiteness hypothesis. No supply of primes satisfying either side is assumed.

## A semiabelian logarithm of an actual ordinary local splitting

For each \(j=1,2\) take the two rigidified multiplicative extensions of \(E_K\) with dual classes \(P_j,iP_j\), and take all four in a fiber product over one \(E\). They descend to \(G/\mathbf Q\) with torus \(T=(\mathbf G_m\times T_{-1})^2\), where \(T_{-1}=\ker(N_{K/\mathbf Q}:\operatorname{Res}_{K/\mathbf Q}\mathbf G_m\to\mathbf G_m)\). Over \(K\) the two torus characters \(e_{j,+},e_{j,-}\) push this extension out to \(P_j,iP_j\). The character-to-dual-point map is Galois-equivariant and the identity on kernel and quotient has no nontrivial automorphism, since \(\operatorname{Hom}(E,T)=0\). This gives the descent. Since \(H^1(\mathbf Q,T)\) has exponent two, fix \(x_i\in G(\mathbf Q)\) above \(2P_i\). Outside a finite set of primes the fixed semiabelian group and points have good integral models with \(x_i\) integral, so that a multiple of each lift belongs to the formal group and \(\log_G x_i\) is defined.

Pullback on \(\operatorname{Pic}^0(E)\) by \([i]\) acts as \([-i]\) on dual points in the chosen convention. The unique extension endomorphism \(I\) above \([i]\) over \(K\) has \(I^*e_{j,+}=-e_{j,-}\), \(I^*e_{j,-}=e_{j,+}\). It satisfies \(I^2=[-1]\) and \(I^c=-I\). On invariant differentials over \(\mathbf Q\) define \(\eta_j\) as the unique \(-i\)-lift of \(d\log e_{j,+}-i\,d\log e_{j,-}\). Indeed the kernel of restriction to \(T\) is \(\omega(E)\), of eigenvalue \(+i\), and the projector \((1+iI^*)/2\) descends to \(\mathbf Q\).

We use the ordinary **canonical** local Poincaré splitting associated with \(\rho_v\), with the convention that its restriction to the fiber \(\mathbf G_m\) is \(\rho_v\). It is additive for each of the two extension laws. Over \(K_\mathfrak p\), composing with the two pushouts gives additive functions \(\Lambda_{j,+},\Lambda_{j,-}:G(K_\mathfrak p)\to\mathbf Q_p\). In its rational local coordinate the idelic character is
\[
 \rho_v(y)=\operatorname{ord}_v(y)\log_p(\varpi_v)
                         -{\bf1}_{v=\mathfrak p}\log_p y.          \tag{4}
\]
Here \(\varpi_v\) is a Gaussian generator for the prime ideal at \(v\), mapped into the selected completion; the unit ambiguity is killed by \(\log_p\). This is PR III.1.3 p.59 for \(F=K\). At \(\bar{\mathfrak p}\) it is unramified. In particular the differential on the chosen local multiplicative group is \(-d\log\).

We justify the action on the entire local splitting. In Mazur–Tate, *Canonical height pairings via biextensions*, Arithmetic and Geometry I (1983), the uniqueness of the ordinary trivialization of the toric formal completion is §5.11.1, for smooth connected models as in §5.10 and formal group of multiplicative type. Here both elliptic factors have good ordinary reduction over \(\mathbf Z_p\), so their formal completions become of multiplicative type; the toric-completion argument and its formal-origin variant in §1.9 apply. The distinguished \(\rho_v\)-splitting on **all** local points is characterized by that trivialization, pullback functoriality for a pair of morphisms being §1.10.3. This can also be seen by multiplying both abelian coordinates into their formal groups, evaluating the unique formal splitting there, and dividing by the two integer multipliers in the additive group \(\mathbf Q_p\). Adjustments on the central fiber obey the prescribed \(\rho_v\). On an integral open subgroup, \(\rho_v\) composed with the canonical formal trivialization is analytic. This remains true after fixing a possibly nonformal second argument by the same multiplication argument. This proves local analyticity of the additive functions used here at the identity of the first extension.

Apply §1.10.3 to the Poincaré isomorphism for \(([i],[i])\). It preserves both rigidifications and hence the extension laws. Its map with inputs \((z,-iP_j)\) has outputs \((iz,P_j)\); inversion in the second biextension law identifies the former extension with the inverse of the \(iP_j\)-extension as a central torsor. Similarly \((z,P_j)\) maps to \((iz,iP_j)\). These maps together induce \([i]\) on the quotient and exactly the indicated \(I^*\) on the two characters. Uniqueness of the lift makes them the previously defined \(I\) on the fiber product. Pullback of the actual splittings thus gives
\[
      I^*\Lambda_{j,+}=-\Lambda_{j,-},\qquad
      I^*\Lambda_{j,-}=\Lambda_{j,+}.
\]
There is no choice of a linear correction on the base in this functorial identity. The differential of \(\Lambda_{j,+}-i_p\Lambda_{j,-}\) is now \(-\eta_j\): by (4) it restricts to the prescribed opposite toric covector, and it has opposite eigenvalue under \(I^*\). For our integral \(x_i\), local additivity and multiplication into the formal group give
\[
       \Lambda_{j,+}(x_i)-i_p\Lambda_{j,-}(x_i)
                               =-\eta_j(\log_G x_i).                \tag{5}
\]

At every other finite place the canonical local splitting for an unramified \(\rho_v\) at an algebraic point has value in \(\mathbf Q\log_p(\varpi_v)\). For example multiply both coordinates into the identity components of the Néron models and evaluate the integral biextension trivialization: its valuation is integral, and undoing the multipliers introduces rational denominators. This is the unramified part of Mazur–Tate §§1.5,1.9, also Werner, *Local heights on abelian varieties and rigid analytic uniformization*, Doc. Math. 3 (1998), §2. It applies to the algebraic pushouts of our point over \(K\), including bad places. Only finitely many such terms are nonzero; the archimedean homomorphism vanishes. For the global multiplicatively rigidified height pairing \((\, ,\, )_{\rm MT,\rho}\), summing the splittings on these same global torsor points gives
\[
   (2P_i,P_j)_{\rm MT,\rho}-i_p(2P_i,iP_j)_{\rm MT,\rho}
                      \equiv -\eta_j(\log_G x_i)\pmod{\mathcal L_p}. \tag{6}
\]
Changing a lift changes (5) by a pure logarithm and leaves the actual global pairing unchanged by the product formula.

## Comparing the quadratic heights and their two idempotents

We check the actual canonical normalization rather than selecting a
complement to the Hodge filtration. PR III.1.2, pp.53--55, first defines a
formal sigma \(\sigma_v(z)\) and
\(\theta_v(z)=\Delta\,\sigma_v(z)^{12}\), with
\(z=L_v(t)\), \(t=-x/y\), and the chosen minimal Néron differential.
Her parameter \(s_2(L)\) is the regularized weight-two lattice sum. For
the square lattice of either original curve it is zero: multiplication by
\(i\) leaves the lattice and the regularization invariant and multiplies
each weight-two summand by \(-1\). This is also her explicit first example
on p.54. On our short Weierstrass model the resulting normalized odd formal
series satisfies
\[
                 -\partial_z^2\log\sigma_v(z)=x(z),\qquad
                 \sigma_v(z)=z+O(z^3).
\]
Her Lemma 2 makes its substitution in the Néron parameter integral.

Independently, Mazur--Stein--Tate (MST), *Computation of p-adic heights and
log convergence*, Thm.1.3 and (1.8)--(1.9), characterize the ordinary sigma
by its odd normalization and
\[
 -\partial_z^2\log\sigma_{\rm MT}=x+c,\qquad
 c=(a_1^2+4a_2-E_2(E,\omega))/12.
\]
Here \(a_1=a_2=0\). Katz's weight-two value is unchanged by the isomorphism
\([i]\) of the elliptic curve and scales by \(i^{-2}=-1\) when
\([i]^*\omega=i\omega\); thus it vanishes and \(c=0\). Both normalized
sigmas therefore agree as formal series. To check uniqueness directly,
their quotient is a series \(R(z)\) with constant term one and
\(\partial_z^2\log R=0\), hence \(R=\exp(az)\). The quotient of two odd
series is even, forcing \(a=0\). This argument uses the actual ordinary
CM splitting over \(K_\mathfrak p=\mathbf Q_p\). It introduces neither a
ramified-base extension of MST's theorem nor an arbitrary quadratic
\(p\)-adic correction.

PR's local function \(D_{L,v}\) is subsequently constructed from
\(\theta_v\) in Lemma 3, with the twelfth-root normalization and its
permitted root-of-unity ambiguity. Its algebraic discriminant factor
contributes only the logarithm of an algebraic number. We use \(D_{L,v}\)
for that local function, not as the printed name of PR's initial sigma.
Consequently the comparison of the actual quadratic heights has no
uncomputed coefficient multiplying two abelian logarithms.

PR III.1.3, pp.56--57, defines \(h_\rho(Z)\) at a multiple reducing suitably by \(1/12\) times \(\rho\) of an idele whose ramified-place component is \(D(Z)^{12}\); all remaining components enter through their valuations. Mazur–Stein–Tate §§2.5–2.7 instead give \(-\frac12(Z,Z)_{\rm MT,\rho}\) via the sum of \(\rho_v(\sigma_v(Z))\) at \(v\mid p\), minus unramified denominator terms. The \(\bar{\mathfrak p}\)-contribution in either definition only sees a valuation by (4). Thus the two quadratic forms coincide modulo \(\mathcal L_p\): the normalizing factor at \(\mathfrak p\) has algebraic input, and each remaining difference is a rational multiple of the logarithm of a Gaussian prime generator. Multiply \(Z\) by an integer placing it in both formal kernels at \(p\) and in the required Néron identity components elsewhere, then divide by the square of that integer. The argument applies also to the sums of the points in (6), so the polarization identity gives
\[
            B_\rho(U,V)\equiv-\tfrac12 (U,V)_{\rm MT,\rho}
                                           \pmod{\mathcal L_p}.     \tag{7}
\]
This comparison includes the normalization of both arguments. By PR III, Proposition 5, \(h_\rho(\alpha Z)=N(\alpha)h_\rho(Z)\) for \(\alpha\in\mathbf Z[i]\); hence \(B_\rho([i]U,V)=-B_\rho(U,[i]V)\). In particular (1) gives
\[
 \begin{split}
  M_{ij}&=\tfrac12\{B_\rho(P_i,P_j)+i_pB_\rho(P_i,iP_j)\},\\
  M_{ji}&=\tfrac12\{B_\rho(P_i,P_j)-i_pB_\rho(P_i,iP_j)\}.
 \end{split}                                                       \tag{8}
\]
This is the actual idempotent restriction. The form of PR's Lemma 6 normalized to have diagonal \(h_\rho(P)\) is twice this restriction. Combining (5)–(8), with \(x_i\) above **twice** \(P_i\), gives the exact congruence
\[
                         8M_{ji}\equiv\eta_j(\log_G x_i)
                                                   \pmod{\mathcal L_p}. \tag{9}
\]
The change to the conjugate one-place character sends the matrix to \(M^{\rm t}\): conjugation on \(E(K)\) transposes the two idempotent factors, the original \(P_i\) are rational, and the underlying bilinear form is symmetric. This is also the relation used in PR V, §5 (Conclusion), pp.118--119, following Proposition 18. Thus \(M-M^{\rm t}\) is precisely the indicated anticyclotomic matrix. On a rational diagonal \(B_\rho(P,iP)=0\) by CM adjunction and symmetry. Consequently the rank-one instance of (9) gives a nonzero one-place self-height and a nonzero cyclotomic rational self-height. The nonzero one-place self-height of a nontorsion point on a CM elliptic curve is Bertrand's theorem, quoted with this normalization in Agboola–Howard, Appendix, Thm. A.1. For a rational point the anticyclotomic self-height vanishes as it must.

## The hypothesis of the analytic subgroup theorem on the actual lifts

Here are the subgroup details for (9), including joint independence. Form the product \(G_0=G_{137}^2\times G_{219}^2\), one copy per \(x_i\) of each curve, and place the four chosen rational lifts in the single point \(x\). Its abelian quotient \(A_0=E_{137}^2\times E_{219}^2\) is geometrically isogenous to \(E_1^4\). The images of its four coordinates in \(E_1(\overline{\mathbf Q})\) are Gaussian-linearly independent up to torsion. To see this, identify each quadratic twist over \(\mathbf Q(\sqrt d)\); an automorphism fixing \(K\) that changes only \(\sqrt{137}\) separates the two blocks, and rationality over \(\mathbf Q\) gives Gaussian independence of the two original points in each block by conjugation as above. Since the endomorphism algebra of \(E_1\) is \(K\), any proper abelian subvariety of \(E_1^4\) is killed by a nonzero homomorphism to \(E_1\), by complete reducibility. Therefore every connected algebraic subgroup containing a nonzero multiple of the projection of \(x\) projects onto all of \(A_0\).

The geometric character map of the torus \(T_0\) in \(G_0\), of rank sixteen, is injective modulo torsion. In each distinct dual base factor it lists \(P_1,iP_1,P_2,iP_2\) of that curve, which have independent integer classes modulo torsion. If a connected subgroup of \(G_0\) surjecting onto \(A_0\) misses a torus direction, choose a nonzero character of \(T_0\) killing its connected torus kernel and multiply it to kill the finite component group of that kernel. In the pushout extension by that character the image of the subgroup maps isogenously onto \(A_0\). The extension then splits after that isogeny, so the associated dual point is torsion, contrary to the character map just verified. This shows the Zariski closure of the cyclic subgroup generated by \(x\) is \(G_0\), and the same holds after replacing \(x\) by a nonzero multiple.

For an alleged linear relation modulo \(\mathcal L_p\), append its finite list of pure logarithms as additional coordinates in a product \(P\) of additive groups, multiplicative groups, and abelian varieties; the constant \(1\) is the additive logarithm of \(1\). For the multiplicative inputs one can multiply by a rational power of \(p\) to valuation zero in \(\overline{\mathbf Q}_p\) without changing \(\log_p\). Denote the appended algebraic point by \(y\). The relation defines an algebraic hyperplane containing \(\log(x,y)\). The \(p\)-adic analytic subgroup theorem (Fuchs–Pham, *The p-adic analytic subgroup theorem revisited*, Thm.2.2) yields a connected algebraic subgroup \(H\) containing \((x,y)\), or a nonzero multiple, whose Lie algebra is contained in the hyperplane. The logarithm is nonzero since the projection of \(x\) has infinite order at a place of good reduction. Every input used here is in the finite-logarithm domain at the specified place. An abelian point lies in that domain by properness over a finite local extension and compactness. The rank conclusion above gives \(H\twoheadrightarrow G_0\).

For clarity \(H\) contains \(T_0\times0\), even if \(y\) includes points on abelian varieties isogenous to the two curves. Write \(P'\) for its connected image in \(P\). Goursat identifies \(G_0/\{g:(g,0)\in H\}\) with a quotient of \(P'\). Up to isogeny any connected subgroup of the product of an abelian variety and a split commutative affine group is a product of such factors: quotient the affine factor by its intersection with the subgroup and the remaining image is proper, so its projection to the residual affine factor is trivial. The same reasoning gives the assertion for quotients. On the other hand every homomorphism \(G_0\to\mathbf G_m\) is trivial by injectivity modulo torsion of the character map; a homomorphism to \(\mathbf G_a\) kills the torus and then the proper base. Hence the common quotient, up to isogeny, has zero affine part. The connected torus \(T_0\) has zero image in it. The hyperplane must vanish on \(\operatorname{Lie}(T_0)\times0\). On each independent torus pair this forces the coefficient of \(\eta_j\) to vanish by its prescribed nonzero toric restriction. All eight coefficients vanish, proving the independence claimed in (1) and hence (2). For the nonzero Pfaffian alone one needs only the two off-diagonal pairs. An isomorphism transposing the individual Poincaré fibers at \((P_1,P_2)\) and \((P_2,P_1)\) preserves the symmetric global pairing. It does not identify the two opposite-eigen sums of local splittings: their \(iP_j\) terms carry opposite signs, exactly as (8) shows.


## Distinguishing the ground Mordell–Weil block and the full Selmer height

Write \(n_K\) for the \(\mathbf Z_p\)-corank of \(\Sha(E/K)[\mathfrak p^\infty]\) and \(r_K\) for the \(\mathcal O_K\)-rank of \(E(K)\), here two. The usual Kummer sequence gives dimension \(r_K+n_K\) in each of the two ground Selmer components after tensoring the compact modules with \(\mathbf Q_p\). Conjugation interchanges them. The condition \(n_K=0\) is equivalent to the finiteness of \(\Sha(E/\mathbf Q)[p^\infty]\). Indeed extension to \(K/\mathbf Q\) identifies this group with the conjugation invariants in \(\Sha(E/K)[p^\infty]\), by restriction/corestriction on global and local cohomology since two is invertible. The latter group is the sum of its \(\mathfrak p,\bar{\mathfrak p}\) parts exchanged by conjugation. Projection of the invariants on either part is an isomorphism, with inverse \(z\mapsto z+\bar z\). These groups are cofinitely generated.

PR V, Thm.8, gives for the ordinary, one-prime Selmer characteristic series in any \(\mathbf Z_p\)-direction an augmentation order at least \(r_K+n_K\), with equality precisely when the full height in that direction is nondegenerate. Equivalently V, Thm.17 and §5 (pp.117--119) give its homogeneous degree-\((r_K+n_K)\) term in two directions by the full discriminant, up to a nonzero fixed-\(p\) factor. On the arithmetic base \(F=K\), the two Leopoldt hypotheses stated at the beginning of Chapter V, p.96, hold in the abelian-over-\(K\) case specified there: \(K(E[p^\infty])/K\) is abelian by the CM action. At our good ordinary \(p\) the two Euler factors displayed in V.8 are nonzero, since the relevant elliptic Frobenius numbers have complex absolute value \(\sqrt p\). The closed anticyclotomic direction spans the line of \(\log(\kappa_{\mathfrak p}/\kappa_{\mathfrak p}^{\,c})\), so changing a group generator scales this full height by a nonzero constant. Its restriction to the Mordell–Weil subspace is the matrix in (2). In particular when \(n_K=0\), (2) proves that the **whole** degree-two term in that direction is nonzero. When \(n_K>0\) the full matrix has additional rows and columns, and the degree-two term is zero by V.8. This proves that the anticyclotomic usual characteristic series has order two exactly when \(n_K=0\).

We spell out the passage to the fixed Katz character used by the two original rows. Put \(\psi=\psi_1m_d\) for the Grössencharacter of the actual \(E_d\): \(m_{137}=\chi_{137}\circ N\) and \(m_{219}=\chi_{-219}\circ N\) over \(K\). Its central sign is plus. Agboola–Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, Ann. Inst. Fourier 56 (2006), Thm.2.4.17(1)(c), identifies the true anticyclotomic \(X^*(D_\infty)\) characteristic ideal with the Katz twist \(\mu_{\mathfrak p^*}(D_\infty;\psi_{\mathfrak p^*})\). The twist multiplies a group-like element \(g\) by \(\psi_{\mathfrak p^*}(g)\), by their definition following Remark 2.1.3. Both the Katz CM type and the embedded avatar use the **same** place, so that Thm.2.1.1 (2.2) reads critical values of \(\epsilon^{-1}\) at zero when evaluated at the positive avatar \(\epsilon\). This is the R193 choice \(\epsilon=\psi\) at the origin, varying by the principal anticyclotomic ratio. Simultaneously exchanging both places interchanges the two Katz measures and sends the projected true Selmer module to its \(\iota\)-conjugate (AH Remark 2.1.3 and Lemma 1.2.1). It preserves the augmentation order. The opposite CM type evaluated at the unchanged avatar is a different branch.

One can take identical complex and ordinary periods in these Katz measures: AH Remark 2.1.2 identifies the underlying canonical Katz measure for the field, tame modulus and chosen place independently of the curve, and R193 uses the Bannai–Kobayashi construction of that measure. In particular an arbitrary scalar-valued interpolation at individual finite characters is not being substituted for its family. For an explicit normalization check, on the interpolating arithmetic weights \(\epsilon=\psi(z/\bar z)^t\) of type \((1+t,-t)\) and conductor prime to \(p\), the ordinary formulas in AH (2.2) and BK Thm.3.11 both have \(1-\epsilon(\mathfrak p)/p\) and deletion at \(\bar{\mathfrak p}\) from \(L(\epsilon^{-1},0)\). The archimedean factorial and the same square-lattice powers of the periods are the Katz ones in R193 (8). A Néron period change alters the normalized period ratio by a fixed scalar times an integral power, linear in \(t\), of the ratio of paired differential frames. For an isogenous CM model these are \(p\)-units at the sufficiently large primes in use. Removing their finite Teichmüller factors on a progression of index prime to \(p\) leaves a nowhere-zero analytic character times a nonzero scalar near \(t=0\). One may instead use the same auxiliary CM model and periods throughout. Enlarging the tame modulus to the fixed old \(S\) of R193 removes only the true unramified Euler factors \(1-\psi(\mathfrak l)^{-1}\nu(\mathfrak l)^{-1}\), where \(\nu\) is the varying angular character. At the origin each is nonzero since \(|\psi(\mathfrak l)^{-1}|_\infty=(N\mathfrak l)^{-1/2}\); a place of nontrivial inertia has no such factor. All these factors are units in the characteristic-zero local analytic ring at augmentation. Thus the order of \(K_{m_d}\) from R193 agrees with that of this usual anticyclotomic Selmer characteristic series. In the character variable the change from \(t\) to \(T=(1+p)^t-1\) has nonzero derivative.

Finally R195 (1) gives the actual ideal \((\Theta_a^2)=(K_{m_{137}}^\iota)\), respectively \((\Theta_c^2)=(K_{m_{219}})\), and proves zero mass of both targets. Hence \(\operatorname{ord}_T K_{m_d}=2\) if and only if \(\Theta_{\lambda_d}'(0)\ne0\). This proves (3) at every sufficiently large split study prime, with the original common vector, full finite type, and usual primary group. In R195's integer notation this is also equivalent to the existence of \(r\ge2\) with \(p^{r-1}\nmid S_{\lambda_d,r}\). The proof neither requires the derivative to be a unit nor bounds its valuation. In particular (2) holds at all primes under discussion **regardless** of whether the two-dimensional Mordell–Weil subspace exhausts the ground Selmer space. Producing infinitely many \(p\) where that exhaustion holds for either original curve is still required.

Primary references: Perrin-Riou, [MSMF 17 (1984)](https://www.numdam.org/issue/MSMF_1984_2_17__1_0.pdf), III.1 and V, §§2--5. Mazur–Tate, [*Canonical height pairings via biextensions*](https://doi.org/10.1007/978-1-4757-9284-3_9), §§1.5, 1.9, 1.10, 5.11. Mazur–Stein–Tate, [*Computation of p-adic heights and log convergence*](https://ems.press/content/book-chapter-files/27479?nt=1), Thm.1.3, §§2.2–2.7. Werner, [*Local heights on abelian varieties and rigid analytic uniformization*](https://doi.org/10.4171/dm/47), §2. Fuchs–Pham, [*The p-adic analytic subgroup theorem revisited*](https://arxiv.org/abs/1502.00768), Thm.2.2. Agboola–Howard, [*Anticyclotomic Iwasawa theory of CM elliptic curves*](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf), Lemma 1.2.1, Theorems 2.1.1, 2.4.17 and Appendix A. The original Bertrand chapter on the self-height is [*Propriétés arithmétiques de fonctions thêta à plusieurs variables*](https://doi.org/10.1007/BFb0099438), LNM 1068 (1984), pp.17–22; the rank-one statement quoted above is explicitly the form reproduced by Agboola–Howard. The independence and Pfaffian assertions here follow from (5)–(9) and the subgroup argument, without using a rank-two regulator as an external hypothesis.


## Root verification and the remaining arithmetic term

The root fetched and read the entire actual raw contribution
0b9138ea0a2d7ad0e0ea511a0a9c9dfaed97502a (25,759 UTF-8 bytes).
The sigma comparison above replaces its preliminary notation by the actual
printed PR sigma/theta construction and the direct square-lattice
calculation. The section references for the height, idempotents and final
two-variable matrix have also been corrected against the original pages.

The primary checks used the following exact scopes:

- PR III.1.2, pp.53--55: the formal sigma and theta, the explicit
  \(s_2=0\) example for \(\mathbf Q(i)\), and Lemmas 2--3.
  III.1.3, pp.56--59: the idelic quadratic height, its polarization,
  CM adjunction and the two idempotent restrictions.
- MST Thm.1.3, (1.8)--(1.9), and §§2.6--2.7: the same ordinary
  normalized sigma and the general idelic height formula.
- Mazur--Tate (1983), §§1.6,1.9--1.10.3,5.11.1--5.11.5:
  extension from formal neighborhoods, uniqueness and pullback
  functoriality of the canonical ordinary biextension splitting.
  The original scanned chapter was read at
  https://www.scribd.com/document/342397234/Arithmetic-and-Geometry-I-pdf ;
  the bibliographic primary reference is the DOI above.
- Fuchs--Pham, Theorem 2.2 of *The p-adic analytic subgroup theorem
  revisited*, p-Adic Numbers, Ultrametric Analysis and Applications
  7 (2015),143--156; the same statement is explicitly reproduced as
  Theorem 1.1 in their published *Some applications of the p-adic
  analytic subgroup theorem*, Glasnik Mat.51(71)(2016),335--343,
  https://hrcak.srce.hr/en/file/250856 . In particular the theorem
  places the given algebraic point in the subgroup, which is necessary
  for the full-torus argument here.
- PR Chapter V's stated hypotheses on p.96, Theorem 8 on pp.106--107,
  Theorem 17 on p.117, and the conclusion on pp.118--119.
  Agboola--Howard Theorem 2.1.1, Remarks 2.1.2--2.1.3,
  Lemma 1.2.1 and Theorem 2.4.17(1)(c) were checked with the same-place
  positive avatar and the actual usual module.

The scalar in (9) can also be verified without any height convention
shorthand. Let \(H(U,V)=(U,V)_{\rm MT,\rho}\). Then
\(B_\rho=-H/2\) modulo the pure-logarithm space.
Since the chosen algebraic lift lies above \(2P_i\), equation (6) has
left side \(2H(P_i,P_j)-2i_pH(P_i,iP_j)\).
After substituting for \(H\) and using (8), this is \(-8M_{ji}\).
Its right side is \(-\eta_j(\log_Gx_i)\). This gives exactly (9),
not the scalar attached to a differently normalized Hermitian form.

The analytic-subgroup argument uses only algebraic covectors on a fixed
semiabelian group and actual algebraic points in its logarithm domain.
It does not apply that theorem to a covector with an unspecified
\(p\)-adic coefficient from a chosen Hodge splitting. Nor does it assert
that symmetric Poincare fibers identify the two different \(iP_j\)
extensions: the transposition signs were retained in (8).

Finally the new equivalence (3) is not a finiteness theorem. The two
Mordell--Weil coordinates are a known subspace of the usual compact Selmer
space. When \(n_K>0\), the latter has additional rows and columns;
nondegeneracy of the displayed two-by-two block does not remove them.
The actual PR leading-term theorem detects this full dimension, and
forces the degree-two coefficient to be zero on that branch. No prime
has been declared successful from the Mordell--Weil Pfaffian alone.
Both original endpoints remain open.


A targeted priority check also reopened the published abstract of
Burungale--Disegni, AIF70(2020),2077--2101,
https://www.numdam.org/articles/10.5802/aif.3381/ .
Its stated input is root number minus and its output is generic cyclotomic
height nonvanishing along anticyclotomic towers, under additional hypotheses.
Only that published abstract and bibliographic scope were checked in this
additional lookup; its full proof is not being imported as an original
rank-two ground nonvanishing theorem. The Bertrand self-height statement
and the sign-minus appendix of Agboola--Howard retain their earlier scopes.
The proof above supplies the actual rank-two opposite-eigen pairing and
usual-module comparison explicitly.
