# R1996 — Two cubic twists alternate on the self-CM orbit and the exact parity of the nontorsion old sums

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md)。以下保留全部证明正文。

# Two cubic twists alternate on the self-CM orbit and the exact parity of the nontorsion old sums

Put
\[
  K=\mathbf Q(\lambda),\quad \lambda=\sqrt{-3},\quad
  \zeta=(\lambda-1)/2,\quad u=\sqrt[3]{3}>0,\qquad
  E_m:\ y^2=x^3+m^2 .
\]
Here \(\lambda\) has positive imaginary part. Use three curves
\[
       X=E_5,\qquad A=E_{15},\qquad B=E_{45}.
\]
Thus \(A\) is the original target \(y^2=x^3+225\). We use \(X\) for the source parametrization. Write \(A_1=A,\ A_2=B\), and define
\[
             t_i:X\longrightarrow A_i,\qquad
                  (x,y)\longmapsto(u^{2i}x,3^i y),\quad i=1,2.
                                                                  \tag{1}
\]
Both are isomorphisms over \(K(u)\). The automorphism \([\zeta]\) on each curve is \((x,y)\mapsto(\zeta x,y)\).

We prove the following statements.

* There is an old marked CM packet of conductor \(90\) in the CM field of \(A\), at the actual level \(2700\) of \(X\). After the full old torus sum with the isomorphism (1) inside the sum, its individual auxiliary-line values are zero for one parity and nontorsion for all sufficiently large auxiliary products of the other parity. The nonzero parity for \(A\) is odd, and for \(B\) it is even.
* The true finite–singular recursion over \(K\) exchanges \(A\) and \(B\). It compares their full two-dimensional local spaces by an explicit isomorphism. The sign argument for a different auxiliary imaginary quadratic field is unnecessary.
* Write \(d=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)\). On this orbit the complete derived classes with \(j\) auxiliary factors vanish for \(B\) if \(j<d\), and for \(A\) if \(j<d-1\). In particular if \(d\ge4\), a nonzero one-factor \(A\) class or a nonzero two-factor \(B\) class is impossible.

Here and throughout \(p>11\) is sufficiently large, avoiding only fixed exceptions. The auxiliary primes are distinct primes \(\ell\equiv-1\bmod120p\), and \(n\) denotes their squarefree product. They are inert in \(K\). The argument also permits \(p^2\mid\ell+1\). Where a new auxiliary is chosen by Chebotarev we may require \(p\parallel \ell+1\).

The non-torsion assertion is before the auxiliary logarithm sum. We will give an exact expression for the full derivative using those same values. It still requires a nonvanishing argument after summing them.

## 1. Conductors and the local obstruction at the untwisted source

Let \(\mathcal O_c=\mathbf Z+c\mathcal O_K\), \(H_c\) its ring class field, and fix \(c=90\). The cubic character \(\Omega\) of \(K(u)/K\) records the action on \(u\) by cube roots of unity. It is anticyclotomic. It is unramified outside three, and at three its conductor ideal is \((9)\). Indeed in the local cubic extension \(K_3(u)\), normalized to have value group \(\mathbf Z\), the values of \(u,\lambda\) are \(2,3\). The element \(\lambda/u\) is a uniformizer. Its difference with either nonidentity conjugate has valuation \(1+3=4\). This gives the single ramification break three and character conductor exponent four over \(K_3\). The character is trivial on the rational ideles, by conjugation and its odd order. It therefore factors through \(\operatorname{Pic}(\mathcal O_9)\), and
\[
                                  K(u)\subset H_9\subset H_c.
\]
Conductor exponents of orders below refer to rational primes. In particular this character has order-conductor depth exactly two at three.

The conductor of \(X\) is \(2^2 3^3 5^2=2700\). At two and five the number \(3\) is a local cube, so (1) identifies the curves locally with the original one. At three the integral change \(x\mapsto x-1\) gives constant coefficient \(24\), of valuation one. This is type II in Tate's algorithm, with minimal discriminant valuation three, and hence conductor exponent three. Write \(Y':X_0(2700)\to X\) for a rational modular parametrization multiplied to kill every cusp. The power of this multiplier need only be fixed.

We explain why this choice of curve and twist has local tests on the split quaternion algebra. Let \(\pi'\) be the automorphic representation attached to \(X\). The two CM characters of \(X\) over \(K\) are conjugate. Multiplying by \(\Omega\) or \(\Omega^{-1}\) and inducing the two resulting characters to \(\mathbf Q\) gives the two representations of \(A,B\), in either order. This follows immediately from (1) on the two CM eigenspaces. In particular the root number of the Rankin product is \(w(A)w(B)\). At two and five the local signs are unchanged. At three \(A,B\) have respectively signs \(-1,+1\). For example the two valuations of the constant coefficient are \(2,4\), both remaining units being \(1\bmod3\), in Lemma 3.1.1 of A. Várilly-Alvarado, [thesis, Section 3.1.1](https://math.rice.edu/~av15/Files/VarillyAlvaradoThesis.pdf). Thus \(w(A)w(B)=-1\).

We use the local Saito–Tunnell dichotomy and its product of signs, in the conventions of W. Zhang, [*The Birch–Swinnerton-Dyer conjecture and Heegner points*, Section 2.2](https://math.mit.edu/~wz2113/math/online/CDM2013%20final.pdf). In particular the number of places at which a split-algebra torus functional fails has parity given by the global root number. The factors \(\eta_v(-1)\) in the criterion have product one. At infinity the weight-two discrete series has no trivial torus weight. Away from three all finite places have the split-algebra sign. In the tensor-induction description the local products of the signs of \(A,B\) are \(+1\), and \(K\) is unramified or split there. Hence the torus functional on \(\pi'_3\) for either of the two cubic characters exists and has dimension one. At the old inert places two and five the local character is trivial.

In contrast, for the original parametrization to \(A\) and the trivial old character of \(K\), the induced product is the square of \(L(A,s)\) by CM self-twist. All places except three and infinity again have the split-algebra sign. The global sign is now positive, so the local torus functional at three is zero. This obstruction concerns the full local torus. In particular one cannot simply assert a test by replacing the quadratic field of a horizontal packet by \(K\).

## 2. Genuine old chains, with no level increase in the point map

Represent a local cyclic marking of order \(\ell^e\) by its oriented nonbacktracking path of length \(e\). The local newvector translates are indexed by these paths up to simultaneous homothety. We use the endpoint newness identity that for any fixed subpath obtained by forgetting an endpoint, the sum of the vectors over its nonbacktracking extensions is zero. Indeed the sum is invariant under the stabilizer of that shorter path, which has no invariants by the conductor. The same identity holds for the cusp-killed maps since it holds for their differentials and every constant is determined at a cusp.

At two and five choose the middle vertex at the unique maximal-order vertex for the unramified quadratic field. Its neighbors are the projective lines over \(\mathbf F_\ell\). We show that some ordered pair of distinct neighbors has nonzero projection onto the whole nonsplit torus invariants. At this middle vertex the module of paths is a quotient of the permutation module on ordered distinct rational lines. Over \(\mathbf C\) the latter has character
\[
        \mathbf C[\mathrm{GL}_2(\mathbf F_\ell)/T_{\rm ns}]
                               +2\,\mathrm{St}_\ell,              \tag{2}
\]
where \(T_{\rm ns}\) is a nonsplit torus. To check the identity compare fixed ordered rational pairs with fixed nonrational lines of \(\mathbf P^1(\mathbf F_{\ell^2})\). The difference of the two characters is \(2\ell,0,2,-2\) on scalars, nonscalar Jordan elements, split regular elements and nonsplit regular elements, respectively. This is \(2\,\mathrm{St}_\ell\). Endpoint newness kills the two coordinate subspaces, whose sum is \(1+2\,\mathrm{St}_\ell\), since their intersection is just the constants. The remaining image is nonzero because it contains a newvector translate. Each simple constituent there admits a nonsplit torus invariant by (2) and Frobenius reciprocity. Thus at least one actual path has nonzero average. The unit torus acts through this finite group and is the full local torus modulo the center at these two primes.

At three the ramified torus has a central edge, whose two endpoints have depth zero. An off-edge vertex has depth its distance to the edge. The stabilizer of a vertex of depth \(a\), modulo rational scalars in the unit action, is the units of the local order of conductor \(3^a\). This also follows by writing its lattice up to torus multiplication as \(\mathbf Z_3+3^a\mathcal O_{K,3}\). The stabilizer of both endpoints is given by the larger of the two depths \(b\). A cubic projection of the chosen character is zero for \(b<2\). If \(b>2\), a path of length three has a unique deeper endpoint. Indeed equal depths on one side give even distance, and equal depths \(b\) on opposite sides give distance \(2b+1\). The edge inward from this deeper endpoint leads to depth \(b-1\). The depth-\((b-1)\) units stabilize the shorter path, act transitively on the three allowed outward choices, and are in the kernel of the character. Transitivity follows from the index three between the two nested unit stabilizers. Averaging first over them gives zero by endpoint newness.

A nonzero torus functional from Section 1 is nonzero on some newvector translate, since these span the irreducible representation. We have proved that its path has \(b=2\). Up to reversal, which acts by the local Fricke scalar on the original newvector, the only possibilities are
\[
                      (2,1,0,0),\qquad (2,1,0,1).              \tag{3}
\]
Indeed from a depth-two endpoint the first two edges must be inward to reach any vertex of smaller depth after the three steps. At the central vertex one can cross the central edge or choose either of the other two outward branches. The torus acts transitively on the initial vertices of depth two, so a fixed initial vertex suffices with these three choices. The same path can be used for both conjugate cubic characters. For example, on the finite collection of translates used in this test the two character projections of a vector arising from the rational map are conjugate. Equivalently the unitary representation with trivial central character is self-contragredient and its invariant new line has a real structure. Normalizing the antilinear intertwiner on that line, it fixes every translate of the newvector and interchanges the projections.

Together these choices give a genuine old marking. At each place its torus-unit stabilizer is the local unit group of the order of the larger endpoint depth. The full marked order is \(\mathcal O_{90}\). For a squarefree product \(n\) of our auxiliary primes, adding any one line at each auxiliary changes the marked order to \(\mathcal O_{90n}\). Here the original source is maximal at each auxiliary and every line is downward for an inert prime. By CM reciprocity this gives the actual full orbit over \(H_{90n}\). In particular the extra cubic units of the maximal order do not divide any of the successive auxiliary degrees, because \(\mathcal O_{90}^{\times}=\{1,-1\}\).

## 3. The full old sum and its component

Use the oriented reference lattice with basis \((-\lambda,1)\), equivalently the complex parameter \(-1/\lambda\) with standard basis \((1,-1/\lambda)\). The matrix for multiplication by \(a+b\lambda\) is
\[
                  m(a+b\lambda)=
                           \begin{pmatrix}a&-b\\3b&a\end{pmatrix}.
\]
Write \(g\) for a finite old change of lattice and basis giving the paths of Section 2, with first column specifying the cyclic subgroup. We use the same right lattice convention as in Sections 4–5 of R1978. The notation \(zg\) for a point of sufficiently deep old full level means that the Tate lattices are changed by these matrices and the resulting cyclic marking is taken. A finite number of such maps are morphisms at a single fixed old full level. Indeed after a common integral scalar at each of the old primes, the changed lattice is given by a finite subgroup quotient and a choice of transported old generators. Its data depend only on a fixed finite precision of the basis. We retain all components of that full level. The point map itself still has level \(2700\).

Define the finite group
\[
      D=\prod_{s=2,3,5}
        K_s^\times/\bigl(\mathbf Q_s^\times
                               \mathcal O_{c,s}^\times\bigr),
                  \qquad |D|=3\cdot18\cdot6 .
\]
Use local idele representatives \(t\) with components one elsewhere. The orders at two and five are the numbers of neighbors of an unramified maximal vertex. At three the units contribute nine and the uniformizer contributes two. Write \(\rho_t\) for geometric Artin on the ring class fields, so the action on the marked complex CM lattice in the above convention is \(m(t)\). Define the actual elliptic-curve-valued morphism
\[
       Z_i(z)=\sum_{t\in D}t_i^{\rho_t}
                            Y'\bigl(z m(t)g\bigr).              \tag{4}
\]
The isomorphisms in (1) are included inside this sum. Write \(\rho_t(u)=\zeta^{k(t)}u\). The differential coefficient relative to \(t_i\) is \(\zeta^{-ik(t)}\). Both conjugate cubic projections are nonzero by Section 2, so the differential of (4) on the full old curve is nonzero. Here one uses the ordinary tensor product of the local projections on the representation generated by the differential of \(Y'\). Its new line is the tensor of the local new lines, the places away from the old ones being untouched. Formula (4) computes this tensor projection up to the nonzero constant of (1) and the finite group order. The summands are independent of the choices of representatives since the local marked chains are stable under the indicated order units and the rational center acts trivially. Equivalently the central homotheties can be removed by rational scalars and integral central units at other primes.

We determine precisely which components see this differential. For an old ordered basis let \(d\in\mathbf F_3^\times\) denote the Weil pairing exponent at three relative to the standard complex basis. Write \(\chi(d)=1,-1\) when \(d=1,-1\), respectively. On right multiplication by a finite old determinant \(a=(a_s)\), the pairing sign is multiplied by the quadratic character of \(K\) on \(a\), explicitly
\[
          (-1)^{v_2(a_2)+v_5(a_5)}
                      \ \chi(a_3\,3^{-v_3(a_3)}).               \tag{5}
\]
For a change at a prime \(s\ne3\), this follows by transporting the three-basis through the corresponding isogeny, whose degree is \(s^{v_s(a_s)}\) up to squares. At three a unit determinant acts by its residue on the pairing. Changing the lattice by a pure diagonal power of three has unit multiplier one on the normalized pairing, by division by the degree in the Weil pairing formula. More explicitly a lattice map with determinant \(3^h v\) can be multiplied by \(3^j\) so it gives a lattice quotient with relative degree \(3^{2j+h}\) in the sublattice convention. Scaling by a rational power of three to transport from the source cancels this power of three, leaving the unit \(v\). This gives (5) also for inverse operations. In particular every \(m(t)\) in (4) preserves the 3-component sign, since its determinant is a norm.

The reference lattice is of depth one at two, since \(\mathbf Z[\lambda]\) has index two in \(\mathcal O_K\). It is maximal at five. Our prescribed initial vertices have depth one at both these primes. Their changes have even determinant valuation at two and odd determinant valuation at five. Indeed the valuation modulo two is distance modulo two in the local tree, and vertices at depth one in the unramified case are all neighbors of the maximal vertex. At three we can and do take
\[
    g_3=\begin{pmatrix}9&0\\0&1\end{pmatrix}
                         \begin{pmatrix}1&0\\9j&1\end{pmatrix},
                            \qquad j\in\{0,1,2\}.                \tag{6}
\]
The initial lattice is generated by \(-9\lambda,1\). Its first two quotient steps ascend to the maximal vertex. The three choices of the line lift modulo \(27\) give precisely the three possible final edges of (3). The unit part of \(\det g_3\) is one. Thus \(g\) changes \(\chi(d)\) by a minus sign.

Consider the local idele \(t_0=1+3\lambda\) at three. It has order three in \(D\). We have
\[
                             \rho_{t_0}(u)=\zeta^2u .            \tag{7}
\]
In fact \(1+3\lambda\) has rational norm \(28\), and its factor at two is the inert principal prime, on which the cubic character is trivial. At its norm-seven factor \(\lambda\equiv2,\ \zeta\equiv4\bmod7\), and \(u^7/u=3^2\equiv2=\zeta^2\bmod7\). The geometric Artin of the local three-unit equals the arithmetic Artin of the other prime factors by the principal idele relation. This gives (7) in the right-lattice convention and fixes the orientation of the character.

Write \(U(s)=\left(\begin{smallmatrix}1&s\\0&1\end{smallmatrix}\right)\). A direct check gives
\[
       g_3^{-1}m(t_0)^a g_3\in U(-a/3)K_0(27),\qquad a=0,1,2 .
                                                                  \tag{8}
\]
For \(a=1\) the matrix has rows
\((1-3j,-1/3)\) and \((81+27j^2,1+3j)\). Left multiplication by \(U(1/3)\) gives an integral matrix with lower-left entry divisible by \(27\). For \(a=2\) use the subgroup of \(K_0(27)\) of determinant one modulo three. The integral remainder for \(a=1\) belongs to that subgroup, as its determinant is \(28\). On this subgroup the diagonal entries agree modulo three and conjugation by \(U(1/3)\) preserves integrality and the lower-left condition. This proves (8).

For a basis of component \(d'\), the action of \(U(-a/3)\) on the marked map is multiplication by \([\zeta^{-a\chi(d')}]\). Indeed the cubic deck argument of R1966 and R1978 applies unchanged to \(Y'\), since \(9\mid2700\), \(a_3(X)=0\), and the surviving Fourier indices of its CM newform are \(1\bmod3\). On the standard complex basis the transformation is \(z\mapsto z-a/3\). On an adapted basis the exponent is multiplied by its determinant modulo three, and the cusp normalization kills the additive constant.

Group the terms of (4) in cosets of \(\langle t_0\rangle\). The component seen just before the cubic deck operation is \(\chi(d')=-\chi(d)\) by (5) and (6). The coefficient from (7) and the isomorphism in (1) is \([\zeta^{ia}]\). Hence the three terms in a coset add by the factor
\[
                      \sum_{a=0}^2[\zeta^{a(i-\chi(d'))}].
\]
This factor is zero unless \(\chi(d')\equiv i\bmod3\), when it is multiplication by three. We conclude that (4) is zero off the sign
\[
                           \chi(d)=-\chi(i).                    \tag{9}
\]
It is nonconstant on every component of that sign. To justify the last assertion, on the full old level the local unit norms at two and five fill their entire unit groups. At three they fill the units congruent to one modulo three, since rational unit squares already fill that subgroup. These norms therefore act transitively on the components of each sign. The right action of each such unit-torus element permutes the summands in (4) up to a common invertible cubic multiplier. Together with the nonzero differential on the full old curve this proves the assertion on every permitted component.

## 4. Every actual line value at the correct parity

Take the reference CM point of Section 3 with standard complex basis. Quotient by one line at each auxiliary, transporting the old full basis through the resulting degree-\(n\) isogeny, and denote this old full-level point by \(x_n\). The three-pairing sign at \(x_n\) is \(\chi(n)=(-1)^{\nu(n)}\), where \(\nu\) counts the prime factors. Denote the marked point of level \(2700\) after the old change \(g\) by \(y_n\). The old isogenies and the auxiliary ones commute by their coprime degrees. CM reciprocity and (4) give the actual identity
\[
                         Z_i(x_n)=
              \sum_{t\in D}\rho_t\bigl(t_i Y'(y_n)\bigr)
                                            \quad\text{in }A_i(H_{cn}).
                                                                  \tag{10}
\]
This is a sum over the full local old torus, retaining all repetitions in the map to the ring class group. By (9) it is zero for \(i=1\) and \(\nu(n)\) even, or \(i=2\) and \(\nu(n)\) odd.

For the other parity it is nontorsion for every sufficiently large \(n\), simultaneously for every choice of the auxiliary lines. First, the torsion of \(A_i(H_{cn})\) has a common bound. The primes \(11,17\) are good and inert in \(K\), and they do not divide \(cn\). Each is a principal prime in the order, hence splits completely over \(K\) in \(H_{cn}\). Prime-to-residue-characteristic torsion injects under good reduction at each one. Using both gives the common bound, and consequently a finite set of possible torsion points over the algebraic closure. Second, the old full-level curve is fixed and (4) is nonconstant on every component of the relevant sign. The inverse image of this finite set is finite. The points \(x_n\) for unbounded squarefree \(n\) eventually avoid it, since at each auxiliary prime the conductor of the underlying source acquires that prime. More precisely the reference source has conductor two, and after the indicated quotients it has conductor \(2n\). This proves the nontorsion assertion.

## 5. Exact passage to the complete derivative

Write \(G_n=\operatorname{Gal}(H_{cn}/K)\). Its kernel over \(G_1\) is the product of the local groups of orders \(\ell+1\). Let \(\sigma_\ell\) generate the corresponding factor and put
\[
     D_\ell=\sum_{j=1}^{\ell}j\sigma_\ell^j,\qquad
                            D_n=\prod_{\ell\mid n}D_\ell .
\]
The subscripted \(D_n\) is the derivative operator and \(D\) of Section 3 is the finite old torus quotient. For representatives \(\mathcal R_n\) of the old classes define
\[
        P_{i,n}=\sum_{\rho\in\mathcal R_n}
                           \rho D_n\bigl(t_iY'(y_n)\bigr).
                                                                  \tag{11}
\]
The exact norm over a fresh auxiliary subgroup is zero. Indeed \(t_i\) is defined over \(H_c\), the quotient marking is transported, and the Hecke eigenvalue \(a_\ell(X)\) is zero. This also gives the zero row sums for products of auxiliaries. Thus
\[
                    (\sigma_\ell-1)D_\ell=(\ell+1)-N_\ell
\]
gives invariance modulo \(p\) under each auxiliary subgroup. The class of (11) modulo \(pA_i(H_{cn})\) is independent of the lifts and invariant under \(G_n\), including its old quotient.

The map \(D\to G_1\) is surjective since \(K\) has class number one. Indeed every finite idele can be made a unit by multiplication by a global element and then only the old unit coordinates remain. The ring class number at \(c\) is
\[
               h_c=90(1+1/2)(1+1/5)/3=54 .
\]
Thus the multiplicity in this map is \(324/54=6\). The images in \(G_n\) of representatives for the same old class differ by auxiliary elements, which leave the derivative invariant modulo \(p\). Since all Galois actions commute, (10) gives
\[
                    D_n Z_i(x_n)\equiv 6P_{i,n}
                               \pmod {pA_i(H_{cn})}.             \tag{12}
\]
The operator on the left uses the actual auxiliary actions on (10), not a separate choice of frame at each summand. The products of the additive logarithms on the line torsors give exactly these weights modulo \(p\) after the common choice of generators. Origin changes disappear by the zero row sums. The same facts show that changing any starting auxiliary lines leaves the derivative class fixed.

In particular (9) gives unconditional zero derivative classes on the wrong parity. On the other parity (12) expresses each derivative as an explicit weighted sum of nontorsion values once \(n\) is sufficiently large. It does not deduce indivisibility of that sum from nontorsion of its summands.

## 6. Descent and the two different finite–singular comparisons

For sufficiently large \(p\) the modules \(V_i=A_i[p]\) are absolutely irreducible and mutually nonisomorphic over \(\mathbf F_p\). Here is a direct verification also giving \(\operatorname{End}_{G_{\mathbf Q}}V_i=\mathbf F_p\). At the norm-seven prime in (7), Frobenius on \(X\) is multiplication by an algebraic integer \(\pi\) of \(K\) of norm seven. Indeed it commutes with the maximal CM order in the reduction and hence belongs to its quadratic centralizer. Its ideal and its conjugate are distinct. Under (1) the corresponding eigenvalues for \(A\) and \(B\) are \(\zeta\pi,\zeta^2\pi\) in some order on one CM line, and their conjugates on the other. The two pairs are disjoint and all four values are distinct. This remains true outside a fixed finite set of primes. The CM eigenspaces over \(\overline{\mathbf F}_p\) are therefore distinguished by this element of \(G_K\), and complex conjugation interchanges them. This proves the assertions.

Normality of \(H_{cn}/\mathbf Q\) and irreducibility show that a nonzero \(V_i\)-point rational over \(H_{cn}\) would put all of \(V_i\) there. The Weil pairing would put \(\mu_p\) there as well, impossible for a generalized dihedral extension with abelianization of exponent two. Consequently (11) descends uniquely by the Kummer map and inflation–restriction to
\[
                               \kappa_{i,n}\in H^1(K,V_i).
\]
Outside \(n\) the classes satisfy the ordinary finite Selmer conditions. To see this, descend first over \(H_c\), where all the successive auxiliary extensions are unramified away from their own primes, and corestrict to \(K\). At a prime away from \(pn\) of good reduction the unramified Kummer condition is immediate by restriction to inertia. At \(p\) use the same unramified good-reduction norm argument as in R1885. Explicitly, restriction on the local Weil–Châtelet group to a finite unramified extension is injective for a curve of good reduction, by local duality and surjectivity of the point norm. The norm is onto on the special fiber by Lang's theorem and the cyclic finite-field norm calculation, and on the positive formal filtration by the surjective residue traces on the successive quotients and completeness. At the bad primes over \(2,3,5\), both fixed local curves over the fixed fields \(K_v\) have no \(p\)-torsion for sufficiently large \(p\). The local Euler characteristic formula and duality give \(H^1(K_v,V_i)=0\).

Fix a fresh inert auxiliary \(\ell\). The prime \((\ell)\) is principal in \(\mathcal O_{cn}\), and the completion of \(H_{cn}\) at the chosen place is \(K_\ell\). The extra extension at \(\ell\) is totally ramified of degree \(\ell+1\). Let \(F_\ell\) denote arithmetic Frobenius on reduced points. Bars denote reduction at this place. Take representatives in (11) compatibly after forgetting the fresh line. Put \(j=3-i\) and
\[
                  d_{i,\ell}=\frac{\bar u^i}{(\bar u^j)^\ell},
      \qquad \tau_d(x,y)=(d^2x,d^3y).
\]
Here \(d_{i,\ell}^3=3^{i-j}\) in the residue field and \(\tau_{d_{i,\ell}}\) is an isomorphism from the reduction of \(A_j\) to that of \(A_i\). For every old automorphism \(\rho\) the same ratio is obtained with \(u\) replaced by \(\rho u\), since \(i-j\ell\equiv0\bmod3\). Hence
\[
         \overline{t_i^\rho}\,F_\ell
                       =\tau_{d_{i,\ell}} F_\ell\,\overline{t_j^\rho}
                                        \quad\text{on }X .
\]
The auxiliary generators in \(D_n\) fix \(u\). At every transported branch the fresh quotient reduces to relative Frobenius on the CM curve, including the old marking. Thus if
\[
             U_{i,n\ell}=\sum_{\rho\in\mathcal R_{n\ell}}
                                \rho D_n\bigl(t_iY'(y_{n\ell})\bigr),
\]
we have
\[
  (\sigma_\ell-1)P_{i,n\ell}=(\ell+1)U_{i,n\ell},\qquad
           \overline U_{i,n\ell}=
                    \tau_{d_{i,\ell}} F_\ell\,\overline P_{j,n}. \tag{13}
\]
In particular simply identifying the finite and singular values on the same cubic twist would give an incorrect comparison.

All the targets are supersingular at \(\ell\), with \(F_\ell^2=[-\ell]\). Take the singular coordinate by evaluating a cocycle at an inertia lift of \(\sigma_\ell\), and the finite coordinate by evaluation at arithmetic \(\ell^2\)-Frobenius. The former equals \(-[(\ell+1)/p]\overline U_{i,n\ell}\), since one subtracts the division of the difference in (13) and the inertia difference of the chosen division point reduces to zero. The latter on \(\kappa_{j,n}\) equals \(-[(\ell+1)/p]\overline P_{j,n}\), by the scalar square of Frobenius. We obtain
\[
       \boxed{\quad
          \partial_\ell\kappa_{i,n\ell}=
                \tau_{d_{i,\ell}} F_\ell\,
                       \operatorname{loc}_{\ell,f}\kappa_{3-i,n}.
                  \quad}                                        \tag{14}
\]
This is an isomorphism on the two-dimensional local coordinates and requires no division by \((\ell+1)/p\).

## 7. Simultaneous fresh primes with the CM field itself as base

Let \(\iota\) be complex conjugation, also acting on cohomology over \(K\). For either \(V_i\) and any nonzero \(\beta\in H^1(K,V_i)\), at least one of
\[
                     \beta+\iota\beta,\qquad
                       [\lambda](\beta-\iota\beta)               \tag{15}
\]
is a nonzero invariant class. Both are invariant since \(\bar\lambda=-\lambda\). They come from rational cohomology, uniquely since \(p\) is odd. At an inert prime of \(K\), a zero localization of \(\beta\) forces zero localization of both expressions in (15), because the prime of \(K\) is unique. Thus a nonzero finite evaluation of the chosen invariant class detects \(\beta\).

We record explicitly the rational Chebotarev argument. We need either two independent rational classes on \(A\), or one nonzero rational class on each of \(A,B\). Put
\[
       L_0=\mathbf Q(V_1,V_2,\mu_{120},H_c),\qquad
                             L=L_0(\mu_{p^2}).
\]
The first degree is prime to \(p\). Indeed the residual actions over \(K\) lie in the units of the two CM algebras, and \(H_c\) is fixed of degree \(108\) over \(\mathbf Q\). Also \(\mu_p\subset L_0\). Restriction of the rational classes to \(G_{L_0}\) gives homomorphisms. Their joint image is the entire direct sum of the two coefficient modules. It is a stable subspace of a sum of simple modules. A proper subspace would yield a nonzero rational intertwining quotient killing the image, hence a zero class by injectivity of restriction across the prime-to-\(p\) degree. On \(V_1\oplus V_1\) this contradicts independence because the endomorphism field is \(\mathbf F_p\). On \(V_1\oplus V_2\) it contradicts nonvanishing by nonisomorphism. Restriction to \(G_L\) keeps the entire image, since the quotient by that new image has order at most \(p\), whereas every nonzero simple quotient available here has order \(p^2\).

Prescribe complex conjugation on \(L_0\), and exponent \(-1-p\bmod p^2\) on \(\mu_{p^2}\). This is compatible since the extra degree is \(p\). For a lift \(\sigma\) of these choices, the two rational cocycles \(z\) have
\[
                            z(\sigma^2)=(1+\iota)z(\sigma).
\]
Changing the lift by \(G_L\) varies the two \(z(\sigma)\) freely and independently. Thus the positive local lines can be prescribed independently, in particular with one value zero and the other nonzero, or with both nonzero. Chebotarev on the finite quotient recording the fields and the cocycles gives infinitely many required fresh primes. We choose places with that Frobenius, away from the finitely many ramified places. At those primes evaluation at \(\sigma^2\) is the finite coordinate over \(K\).

If \(v\) is a rational class with a nonzero such finite value, the two classes \(v,[\lambda]v\) over \(K\) have finite values spanning the whole \(V_i\). Indeed the first value is in the positive eigenspace of the chosen reflection, and the second is nonzero in its negative eigenspace by anticommutation. This works for both the split and the inert study primes.

## 8. Consequences for the complete sums

Let \(S_n\subset\operatorname{Sel}_p(A/\mathbf Q)\) be the strict space obtained by requiring zero local values at the auxiliaries dividing \(n\). Each rational finite row has dimension at most one, since at such a prime the eigenvalues of Frobenius are \(1,-1\bmod p\). Restriction to the finite space over \(K\) is injective at these rows by the quadratic local degree. Thus
\[
                    \dim S_n\ge d-\nu(n).
\]

Suppose \(\kappa_{2,n}\ne0\) and take any nonzero \(v\in S_n\). Extract a nonzero rational class on \(B\) by (15). Choose a fresh prime where this class and \(v\) both have nonzero finite value. Equation (14) gives nonzero singular value of \(\kappa_{1,n\ell}\). Both \(v,[\lambda]v\) on \(A\) over \(K\) are strict at all factors of \(n\) and have finite values at \(\ell\) spanning the finite space. One therefore pairs nontrivially with this singular value by local Tate duality. Every other local term is zero by strictness or the common finite conditions. This contradicts global reciprocity. We have proved
\[
                     \kappa_{2,n}\ne0\quad\Longrightarrow\quad
                                     S_n=0.                     \tag{16}
\]

Suppose instead that \(\kappa_{1,n}\ne0\) and \(\dim S_n\ge2\). Choose \(v\in S_n\) independent of the nonzero rational class on \(A\) extracted from (15). Choose a fresh prime killing the value of \(v\) and detecting that rational class. Equation (14) gives nonzero \(\kappa_{2,n\ell}\), while \(v\) is still a nonzero member of \(S_{n\ell}\). This contradicts (16). We obtain
\[
                    \kappa_{1,n}\ne0\quad\Longrightarrow\quad
                                   \dim S_n\le1 .               \tag{17}
\]
These two implications prove the stated degree bounds. In particular a nonzero one-factor class on \(A\) or two-factor class on \(B\) forces \(d\le2\), so the given rational rank two implies \(\Sha(A/\mathbf Q)[p]=0\). When \(\Sha(A/\mathbf Q)[p]\ne0\), the parity input of Section 3 of [the original strict calculation](../notes/2026-12-11-all-squarefree-products-of-inert-logarithms-and-one-common-strict-selmer-space.md) gives \(d\ge4\).

The one-factor and two-factor tests are on the very parity branches where (10) has nontorsion individual values. Equation (12) still requires a nonzero full logarithmic sum modulo \(p\). The parity computation and the fiber bound alone do not give that assertion.
