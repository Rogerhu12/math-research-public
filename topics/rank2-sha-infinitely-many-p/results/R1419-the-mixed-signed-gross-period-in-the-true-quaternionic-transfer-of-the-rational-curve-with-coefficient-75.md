# R1419 — 原mixed signed周期的真E75四元数转移与完整有限环面角色

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-mixed-signed-gross-period-in-the-true-quaternionic-transfer-of-the-rational-curve-with-coefficient-75.md)。以下保留全部证明正文。

# The mixed signed torus distribution is a quaternionic modular form for the rational curve with coefficient 75

Work over \(K=\mathbf Q(\sqrt{-3})\). In the [fixed projective Hecke table](../notes/2026-12-08-the-fixed-projective-hecke-table-and-the-integral-signed-first-derivative-of-the-opposite-periods.md), take the **ordered** degree-360 rows \(A,0\), for \(E_{225}\) and \(E_{25}\). The original test vector, including all old places and the positive Gaussian at infinity, is denoted by \(S\). It is the external product of the actual two unaries with their shared scalar-five local model. Let \(\Phi_{A0}\) be its theta function on \(G=\mathrm{SU}(x\bar x+y\bar y)\). We extend this specific function to the multiplicative group of a rational quaternion algebra. We compute all its degree-one good Hecke eigenvalues, identify its Jacquet–Langlands transfer, and determine the finite character on its embedded torus. This preserves the signed first derivative of the \(E_{225}\) test. It does not require a Jacquet–Langlands isomorphism of integral lattices.

## The splitting and the middle character

Write \(B=K+ jK,\ j^2=-1,\ tj=j\bar t\) for \(t\in K\), with \(B\) a **right** \(K\)-space in the displayed order. Its reduced norm is \(x\bar x+y\bar y\) on \(x+jy\). For \(b\in B^\times\), left multiplication \(L_b\) is a unitary similitude, of multiplier and \(K\)-linear determinant \(\operatorname{nrd} b\). Left multiplication identifies \(B^1\) with \(G\). One can see the latter isomorphism directly: an isometry of determinant one is determined by its first unit column and the uniquely determined second column, exactly as for multiplication by a norm-one element. The algebra is definite, ramified at \(3,\infty\). At a finite prime it splits exactly when \(-1\) is a local norm from \(K\); at a nonsplit unramified prime all rational units are norms, and at 3 the residue of a norm unit is a square, whereas \(-1\) has nonsquare residue. At infinity a norm is positive.

Use the global unitary Weil splitting on \(U(B)\) restricting on the two coordinate tori to the product of the two *same* scalar-five unary splittings \(\omega_\chi\). To describe this choice intrinsically, start with a global unitary splitting, which exists for this symplectic oscillator, and compare its two restrictions with the prescribed unary ones. The two differences are characters. They are the same: interchanging the identical symplectic summands is represented up to scalar by the interchange of the two Schwartz factors; conjugating either unitary lift by this operator therefore gives the other coordinate lift. Twisting the splitting by the inverse of this common difference on the determinant makes both restrictions equal to the prescribed ones. The comparison character is trivial on rational torus elements, by the rational compatibility of the global splittings. The corresponding twist still has the global rational theta invariance and leaves the action on \(G\) unchanged. Denote the resulting action by \(\omega_U\). At a good split place it has the usual linear polarization in which
\(\omega_U(d)f(x)=\chi_{\mathfrak l}(\det d)|\det d|^{1/2}f(xd)\) for \(d\in\mathrm{GL}_2(\mathbf Q_\ell)\), \(x\) a row vector. Indeed the linear-change-of-variables formula holds on the derived group and agrees with the fixed unary splitting on the diagonal by Yang's Corollary 2.10(i); these generate the full group. [Prasad, *Theta correspondence for unitary groups*, §1](https://www.math.iitb.ac.in/~dprasad/pacific.pdf), [Yang, *Theta liftings and Hecke L-functions*, §2.2](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf).

For \(c=25,75,225\) let \(\theta_c\) be the unitary Hecke character of \(E_c:y^2=x^3+c\), consistently oriented at infinity. We take \(\theta_c=\chi\widetilde\eta_c\), where \(\widetilde\eta_c(a)=\eta_c(a/\bar a)\); in particular the two input compact eigencharacters are \(\eta_{225}^{-1},\eta_{25}^{-1}\). For the middle character existence follows equally by defining \(\eta_{75}\) from \(\theta_{75}/\chi\), which is trivial on the rational ideles. The map \(a\mapsto a/\bar a\) identifies their quotient locally with the norm-one group, and a rational norm-one element lifts to a rational element by Hilbert 90. Thus the character descends adelically and is automorphic. The two physical identifications for the ends are those already fixed in the projective calculation.

We have the global **unsquared** cubical-twist identity in the following form:
\[
       \theta_{75}^2=\theta_{225}\theta_{25},\qquad
       \eta_{75}^2=\eta_{225}\eta_{25},\qquad
       \mu=\theta_{75}/\chi=\widetilde\eta_{75}.                      \tag{1}
\]
For the first equality transport all curves to the same \(j=0\) model. The relative CM characters of \(E_{c_2},E_{c_1}\) are the sixth-root Kummer characters of \(c_2/c_1\), with the same choice of CM embedding on every curve (or all their inverses). Here \(225/75=75/25=3\). Choosing one sixth root of 3 for these two successive isomorphisms proves equality of the two relative characters on the *whole* Galois group of \(K\), including decomposition groups at the three old primes. Equivalently \((x,y)\mapsto(u^2x,u^3y)\), \(u^6=3\), is the same isomorphism in both steps over the indicated extension. The second identity follows from the first since \(a/\bar a\) maps ideles onto the adelic norm-one group. In particular for an idele \(v\) with \(v\bar v=1\) we have
\(\mu(v)=\eta_{75}(v^2)=\eta_{225}(v)\eta_{25}(v)\).

## A function on the full multiplicative group

Let \(B^{\times,+}(\mathbf A)\) consist of elements whose reduced norm is the norm of a \(K\)-idele. For \(b\) in this subgroup choose \(a\in\mathbf A_K^\times\) with \(a\bar a=\operatorname{nrd}b\), and put
\[
        f^+(b)=\mu(a)^{-1}
          \vartheta\big(\omega_U(L_b R_{a^{-1}})S\big).              \tag{2}
\]
Here \(R_{a^{-1}}\) denotes right multiplication by the scalar \(a^{-1}\) on \(B\), and \(\vartheta\) has the same rational CM normalization as the original theta functional. The composite is an isometry. On replacing \(a\) by \(av\) with \(v\bar v=1\), the scalar torus in the theta value acts by \(\eta_{225}(v)\eta_{25}(v)\), since its argument is \(v^{-1}\) on both coordinates. For all adelic \(v\) this statement holds at every \(U(B)\)-translate. Indeed the center commutes with each translate, its local compact actions are precisely the eigencharacters above, and every norm-one idele is rational times local compacts and its archimedean component since \(h_K=1\). Rational invariance finishes that argument also for split uniformizers. The prefactor changes by the inverse of the same quantity by (1). Hence (2) is independent of the choice of \(a\). Its restriction to \(B^1(\mathbf A)\), with \(a=1\), is exactly the original \(\Phi_{A0}\).

Let \({\cal J}=B^\times(\mathbf Q) B^{\times,+}(\mathbf A)\). Extend \(f^+\) by rational left translation on \(\mathcal J\) and by zero on the complement, and call the resulting function \(f\). For compatibility, if \(b\in B^\times(\mathbf Q)\cap B^{\times,+}(\mathbf A)\) its positive rational reduced norm is the norm of an element \(a\in K^\times\). Here one can verify the local-global step without a general norm theorem. Its valuations at all inert primes are even. Realize these by rational inert primes, a valuation at the ramified prime by \(\sqrt{-3}\), and a valuation at a split prime by a generator of a prime above it, since \(h_K=1\). The product has the same positive rational norm at every prime, hence has exactly the prescribed norm. Now \(\mu(a)=1\) and \(L_b R_{a^{-1}}\) is rational unitary. Multiplicativity in the pair and rational theta invariance give the required compatibility. The subgroup \({\cal J}\) is open and closed, since the local norm conditions contain the unit groups at every unramified place and open subgroups at the finitely many other places. The extended function is smooth of finite level, using the local norm maps on units to choose matching lifts near the identity; all but finitely many local level groups are the full unit groups. Real positive scalars and \(B^1(\mathbf R)\) act trivially: the former are rational-central ideles on which \(\mu=1\) (take \(a\) equal to that scalar), and the latter fix the Archimedean Gaussian. The same argument with the idele \(a=r\) shows that all of \(\mathbf A_\mathbf Q^\times\) is in its trivial central character. The real factor is thus of weight zero on the definite group. As the quotient modulo this center is compact, this is a quaternionic automorphic form. It is nonzero because its restriction gives the original mixed function; (2) of the projective calculation and the nonzero rank-zero reference together with positive-parity nonvanishing for the numerator show that this mixed restriction is nonzero.

At every unramified finite \(\ell\), \(f\) is right invariant under the full quaternion unit group. In the split-\(K_\ell\) case this follows directly from the split integral model, because determinants and the matching \(a\) can be chosen to be units, with \(\mu,\chi\) unramified. In the unramified inert case write an integral matched isometry as an integral determinant-one element times \(\operatorname{diag}(1,d)\), \(d\) a norm-one unit; both factors fix the good vacuum. Again \(\mu\) is unramified. Thus the extensions allow the usual degree-\(\ell\) Hecke computation, even though that computation would not make sense on the norm-one group alone.

## The degree-one Hecke eigenvalues

At a good split prime take representatives \(b_j\) for the \(\ell+1\) neighbors having determinant exactly \(\ell\). In the two component coordinates for \(K_\ell\) take \(a=(\ell,1)\). The local isometries in (2) act on a spherical test \(1_L\), \(L=\mathbf Z_\ell^2\), by the linear substitutions \(\ell^{-1}b_j\) in the first split component. Their common factor including \(\mu(a)^{-1}\) equals
\[
                 \ell^{1/2}\theta_{75,\mathfrak l}(\ell)^{-1}.
\]
Their supports run over the \(\ell+1\) **index-\(\ell\)** sublattices of \(L\). Indeed \(\ell^{-1}b_j\) has determinant \(\ell^{-1}\), and a fixed right coset acts on the spherical vector independently of its representative. Every residue vector of \(L\) nonzero modulo \(\ell\) lies on one of the lines and zero lies on all. The sum of the indicators is \(1_L+\ell 1_{\ell L}=1_L+R_{\ell^{-1}}1_L\), where the last operator denotes the normalized radial dilation of the projective calculation. On the global theta functional this radial term has eigenfactor \(\theta_{225,\mathfrak l}(\ell)\theta_{25,\mathfrak l}(\ell)=\theta_{75,\mathfrak l}(\ell)^2\), by the scalar-torus evaluation proved there, also valid at every unitary translate by its centrality. Therefore
\[
                    T_\ell f=a_\ell(E_{75}) f .                       \tag{3}
\]
At an argument outside \(\mathcal J\) both sides vanish, since the split uniformizer is already locally norm-matched.

At a good inert place identify \(B_\ell^\times\) with \(\mathrm{GL}_2(\mathbf Q_\ell)\). Take all neighbors with the same determinant \(\ell\). At any argument, their products with that argument lie *all* in \({\cal J}\), or all outside it. In the second case their sum is zero. In the first case fix one of these products to reduce the calculation to (2), after one common rational translation. Relative to this chosen neighbor, all other neighbors are reached by determinant-one elements at \(\ell\) and the matching idele \(a\) has no need to change. The local translated arguments are the even neighbors of one intervening odd vertex. Their \(\varphi\)-values sum to zero by the per-odd-vertex relation of the projective calculation, which is a local oscillator identity and can be evaluated after an arbitrary common isometry before applying the global functional. Thus \(T_\ell f=0=a_\ell(E_{75}) f\) at every argument. This treats the other support coset as well; computing an inert sum only on the original norm-one subgroup would not suffice.

The Hecke operator here is the sum over right cosets, so unitary Satake parameters \(z,z^{-1}\) yield \(\sqrt\ell(z+z^{-1})\), in agreement with the classical weight-two normalization. Together with trivial central character this specifies both unramified Satake parameters, up to their common Weyl permutation, at all good primes. A one-dimensional constituent on \(B^\times\) cannot occur: at good inert primes every reduced-norm character has Hecke eigenvalue \((\ell+1)\) times a nonzero scalar. By the global Jacquet–Langlands correspondence for the remaining constituents and strong multiplicity one on \(\mathrm{GL}_2\), the nonzero form (2) belongs to the definite quaternionic transfer of the **actual rational curve \(E_{75}\)**. Its full Satake traces give more information than the distance-two eigenvalues alone. A self-twist of this dihedral representation gives the same isomorphism class. The identification does not assert a single new vector at the old places; their fixed test is still given by (2). [Jacquet–Langlands, *Automorphic Forms on GL(2)*, §§15–16](https://publications.ias.edu/rpl/bibliography).

## The embedded torus and the primitive Gross orbits

Embed \(K^\times\) into \(B^\times\) by **left** multiplication. For an idele \(t\) in this torus choose \(a=t\). In the right \(K\)-basis \(1,j\),
\[
 L_t R_{t^{-1}}=\operatorname{diag}(1,\bar t/t),\qquad
 \Omega_0(t)=\frac{\theta_{75}(t)}{\theta_{25}(t)}
            =\frac{\theta_{225}(t)}{\theta_{75}(t)} .                 \tag{4}
\]
On the original torus-compact old slots the second coordinate therefore gives the character \(\eta_{25}(\bar t/t)^{-1}=\widetilde\eta_{25}(t)\); the prefactor from (2) gives \(\mu(t)^{-1}\). Their product is exactly \(\Omega_0(t)^{-1}\). The character \(\Omega_0\) is finite anticyclotomic, trivial on rational ideles and nontrivial globally. It is the relative sextic Kummer character of 3 with the orientation of (1). Triviality of its infinity type does not remove its finite components. The same computation includes nonsplit compact torus elements coming from ramified uniformizers, as it uses the existing full norm-one eigencharacters rather than a test restricted to principal units.

For completeness normalize the Haar measure on
\(K^\times\backslash \mathbf A_K^\times/\mathbf A_\mathbf Q^\times\) to have mass one, and at the study prime choose \(g_{\alpha,m}\) as in (1) of the projective calculation, trivial at all remaining places. Let \(\xi\) on \(T_K\) be a primitive wild character there, trivial on its tame subgroup. Write \(\xi^\natural(t)=\xi(\bar t_p/t_p)\) on the \(p\)-unit representatives of the adelic quotient, with trivial character on all the remaining unit factors and on the archimedean component. This describes the global anticyclotomic character uniquely: class number one permits representatives with integral unit components at every finite place, and the ambiguity by global units \(\mu_6\) has trivial \(\xi\)-value. For \(t_p\in\mathcal O_{K,p}^\times\), the isometry \(\operatorname{diag}(1,\bar t_p/t_p)\) fixes the spherical vacuum and sends the lattice slope \(\alpha\) to \(\alpha\bar t_p/t_p\), preserving the normalization \(1/N\) of its average. The map \(\mathcal O_{K,p}^\times/\mathbf Z_p^\times\to T_K\) given by \(t_p\mapsto\bar t_p/t_p\) is onto. At nonsplit unramified \(p\), a representative provided by Hilbert 90 can be divided by a rational power of \(p\) to make it a unit. Its push-forward of probability Haar measure is probability Haar measure. At all old unit components and infinity the character in (4) exactly cancels the old transformation of (2). Thus
\[
 \begin{split}
 (p+1)p^{2m-1} \int f(tg_{\alpha,m})\,
           \Omega_0(t)\,\xi^\natural(t)^{-1}\,dt
       &=\sum_{v\in T_K/T_{2m}}
                        \xi(v)^{-1}\,\Phi_{A0}(g_{\alpha v,m})\\
       &=(-1)^m T_{A0}(\xi).
                                                                    \tag{5}
 \end{split}
\]
The first equality uses the complete old archimedean and finite compact factors in the Haar quotient. Repetitions caused by global roots of unity are counted with their Haar multiplicity on both sides. No class-number or Gauss-sum normalization at \(p\) remains. The \(g_{\alpha,m}\) are even vertices along one fixed inert ray. Choosing a different initial tame slope multiplies the input by a tame torus translate against which \(\xi\) is trivial.

Writing the base-change factors of the associated Rankin product with (4) gives at the untwisted wild origin the two Hecke characters \(\theta_{75}\Omega_0=\theta_{225}\) and \(\theta_{75}\Omega_0^{-1}=\theta_{25}\). At a finite wild character the factors acquire opposite wild twists (the convention in (5) fixes their order). This computation explains why the original signed measure \({\cal N}_{A0}\), whose first derivative squared is \((p+1)^2 h_A\), belongs to a fixed modular elliptic-curve representation even though its usual-primary implication concerns \(E_{225}\). A period for the trivial finite torus character on \(E_{75}\) is a different specialization. No step gives nonvanishing of this derivative for infinitely many inert primes.


---

# 完整补证：同一个 E75 转移中的两条原 signed 导数与完整二进球

完整源稿提交 1887dfc0b139c30cb2bd726a486fac0936d26318，blob baf5021c75c6556a93d7528a4e3fca1a927bcca2；主代理及两位代理均已全文独审。原第二目标置于第二槽产生负号，六个距离二顶点在每个原 wild digit 上逐项相同比例；只证明完整十顶球，不把结论延伸到全部二进局部表示。

# Two original signed derivatives on one dyadic ball in the transfer of the curve with coefficient 75

Let \(E_c:y^2=x^3+c\), \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), and \(\omega=(-1+\delta)/2\). Fix the supersingular signed-variable normalization of the [signed opposite-period distribution](../notes/2026-12-08-the-fixed-projective-hecke-table-and-the-integral-signed-first-derivative-of-the-opposite-periods.md), including its Artin generator and its tame average. We use a sufficiently large rational prime \(p\) inert in \(K\). The two rank-two curves in this result are \(E_{225}\) and \(E_{-200}\). The two rank-zero reference curves are \(E_{25}\) and \(E_{-1800}\).

There is one fixed characteristic-zero quaternionic modular form \(f\) in the Jacquet–Langlands transfer of \(E_{75}\). Take the original signed evaluation on \(f\) and on its right translate by the matrix \(\operatorname{diag}(1,4)\) at 2. The first derivatives detect the original two signed quadratic coefficients, respectively. The formula at 2 holds on each tame-averaged wild digit at every finite depth. At the three neighboring vertices at distance one the same evaluations vanish identically. The six translates at distance two have explicitly proportional evaluations. These assertions use the full dyadic torus, the ramified uniformizer at 3 and the same arithmetic normalization of the two signed distributions.

## Changing the ordered pair in the physical theta construction

Write \(\theta_c\) for the unitary CM Hecke character with the infinity type already chosen for \(E_c\). Put \(q=\chi_{-8}\circ N_{K/\mathbf Q}\). The two ordered pairs of coefficients are
\[
        (A,0)=(225,25),\qquad (B,D)=(-1800,-200).
\]
The second pair is the simultaneous quadratic twist by \(-2\) of the first one. In particular the following are identities of full Hecke characters:
\[
 \theta_B=q\theta_A,\quad \theta_D=q\theta_0,\qquad
 \theta_A\theta_0=\theta_B\theta_D=\theta_{75}^2,\qquad
 \Omega=\theta_{75}/\theta_0,\quad \Omega'=\theta_{75}/\theta_D
               =q\Omega .                                             \tag{1}
\]
All four \(\theta\)'s in (1) use the same complex embedding. The first middle-character identity follows also from \(225/75=75/25=3\). At base specialization the two theta factors for \(\Omega'\) are \(\theta_{75}\Omega'=\theta_B\) and \(\theta_{75}/\Omega'=\theta_D\). Thus the rank-zero member occupies the first slot of the second pair.

Here is a construction of the actual fourth unary, including the old types. Use the scalar-five oscillator and its same splitting on each summand, in the notation of [the quaternionic transfer](../notes/2026-12-08-the-mixed-signed-gross-period-in-the-true-quaternionic-transfer-of-the-rational-curve-with-coefficient-75.md). At 2 the unit \(3\) has a cube root in \(\mathbf Q_2\), since cubing is an automorphism of \(\mathbf Z_2^\times\). Thus \(225/25=9\) and \((-1800)/(-200)=9\) are sixth powers. For \(B\) take exactly the dyadic Schwartz line of \(D\); for \(A\) and \(0\) use their common dyadic Schwartz line. At 3 the quadratic twist is trivial since \(-2\in\mathbf Q_3^{\times2}\). At 5 its restriction to \(K_5^\times\) is trivial: \(\mathbf Q_5(\sqrt{-2})/\mathbf Q_5\) is unramified and the norm from unramified quadratic \(K_5\) has even valuation. At infinity the norm is positive. Use the precise \(A\)-vector, including its full character at the ramified place 3, at these three places for \(B\). Away from \(2,3,5,\infty\) take the spherical vacuum. An unramified change of a Hecke character at a split good place changes its Euler value, while preserving this local test vector. Indeed Yang's unramified split local formula retains the spherical vector for the unramified character. These choices also describe \(D\) from \(0\). They realize the required torus-weight line for \(B\) in the actual oscillator at every place. [Yang, Corollaries 2.10, 2.12–2.14 and Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf).

The curve \(B\) has conductor \(388800\), Cremona label \(388800\mathrm{ok}1\), root number \(+\) and rank zero. The certified outward interval for its central value is \([4.178023520675,4.178023520676]\). In particular its primitive central value is positive. The arithmetic proof here uses this positivity with the constructed nonzero local eigenvectors and Yang's central period identity. It gives a nonzero value of the fourth unary at the origin. [Fixed 54-curve certificate and its Actions record](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md).

Use the same algebraic theta structure as for the other three rows. The four finite Schwartz inputs all have fixed old rational supports and periodicities taken from the existing two dyadic and two triadic inputs, so one common multiple of their periods and their denominators works. Passing to a common theta cover pulls all their theta sections back in the same frame. Finite translations of the theta basis and its clock operator define that basis over a number field up to a common nonzero scalar. In particular the linear combination defining \(B\), with algebraic finite weights, has the same common scalar. This is the construction of the [algebraic unary sections](../notes/2026-12-08-one-explicit-sigma-quotient-at-the-origin-and-at-primitive-four-torsion.md). Normalize the new reference value to \(s_B(0)=1\), keeping \(s_0(0)=1\) and \(s_A(0)=s_D(0)=0\). If a further common pullback is used, the primitive Fourier trace is evaluated with its pulled-back old trivialization on both factors. Equivalently one can work throughout with the four original adelic Schwartz functions and perform the common scalar normalization at the end.

Now apply the signed raw construction to these four rows. The translation eigenlattices needed in its proof are common after clearing finitely many fixed bad primes: the proof averages over the very same isotropic graphs in the same scalar-five two-fold oscillator; it uses only the fixed algebraic old data and is linear in either input. The class table is finite at the resulting fixed old level. For \(i,j\in\{A,0,B,D\}\), denote the bounded signed distributions by \(\mathcal N_{ij}\) and use \(\iota T=(1+T)^{-1}-1\). The previous norm-one tree argument, or its proof applied to these four inputs, gives
\[
 \begin{split}
     \mathcal N_{ij}(0)&=(p+1)s_i(0)s_j(0),\\
     Q_i^*&=\mathcal N_{i0}/\mathcal N_{00},\qquad
     \mathcal N_{ij}(T)=\mathcal N_{00}(T)Q_i^*(T)Q_j^*(\iota T).
                                                                    \tag{2}
 \end{split}
\]
For the second identity the original product of opposite primitive Fourier sums is used at each order \(p^{2m-1}\); the same signed cyclotomic factor occurs on both sides. The unit \(\mathcal N_{00}(0)=p+1\) allows division in the bounded algebra. Equality follows from the finite-zero property for a nonzero bounded power series over the integer ring of a finite extension. The four values use the same primitive label and its opposite. A fixed tame character at 2 therefore introduces no \(p\)-varying Euler factor in (2). In particular \(Q_B^*(0)=1\).

We use for the two rank-two rows the already established original comparison \((Q_A^*)^2=F_A,\ (Q_D^*)^2=F_D\) with reference \(E_{25}\). It is unnecessary to transfer a new signed main conjecture between the reference curves. Writing \(h_i=[T^2]F_i\), (2) gives exactly
\[
 \mathcal N'_{A0}(0)=(p+1)(Q_A^*)'(0),\qquad
 \mathcal N'_{BD}(0)=-(p+1)(Q_D^*)'(0),\qquad
 \left(\frac{\mathcal N'_{i j}(0)}{p+1}\right)^2
   =\begin{cases}h_A &(i,j)=(A,0),\\ h_D &(i,j)=(B,D).
     \end{cases}                                                     \tag{3}
\]
The minus sign comes from placing the target in the second slot. Nonzero \(h_i\) suffices for finiteness of the entire usual \(p\)-primary Tate–Shafarevich group of that rank-two curve. This is the same sufficient criterion as for the common old reference \(E_{25}\).

## One automorphic representation and a two-dimensional torus subspace

Put \(B_{\mathbf Q}=K+jK\), \(j^2=-1\), using a right \(K\)-basis \(1,j\); this algebra is ramified at \(3,\infty\). Distinguish the algebra \(B_{\mathbf Q}\) from the label \(B=-1800\). Extend the ordered theta functions to \(B_{\mathbf Q}^\times(\mathbf A)\) by the norm-matched construction of the quaternionic transfer, using \(\mu=\theta_{75}/\chi\) in each case. By (1) the restriction of \(\mu\) to \(K^1\) cancels the product of the two unary weights for both pairs. At every split good prime the degree-one operator on either extended function is
\(\sqrt{\ell}\,\theta_{75,\mathfrak l}^{-1}(1+\theta_{75,\mathfrak l}^2)\), and at inert good primes it is zero. The two functions belong to the same true transfer \(\Pi=\pi_{75}^{B_{\mathbf Q}}\) by Jacquet–Langlands and multiplicity one. The construction is nonzero for each ordered pair: the first signed source provides nonzero primitive toric evaluations, and for the second pair the anticyclotomic nonvanishing theorem applied to its two underlying positive-sign CM factors gives simultaneous nonzero primitive periods at some high conductor. Use one sufficiently large inert study prime and a distinct auxiliary good prime at least 5 in that nonvanishing theorem. Both untwisted global signs are positive. In the even local conductor exponents of the original signed test the root numbers remain positive; at the study prime the ratio of the two CM characters is the sixth-power class 9, and the common unramified inert local sign change at an even conductor exponent is trivial. The two finite exceptional sets of primitive characters may be removed simultaneously, including inversion of the second label. [Burungale–He–Kobayashi–Ota, Theorem 1.1](https://arxiv.org/abs/2408.13932). Denote the two extended functions by \(f,f'\) respectively.

At \(3,5\) the local normalized right torus characters are the same for both pairs, namely \(\Omega_v^{-1}\). Indeed \(L_t R_{t^{-1}}=\operatorname{diag}(1,\bar t/t)\), the second unary supplies its full local torus character, and \(q_v=1\). The compact torus modulo center includes the class of the \(K_3\)-uniformizer \(\delta\). Local toric multiplicity one bounds each corresponding local eigenspace by one, also at the division-algebra place. For a compact torus modulo center this follows for the actual vector eigenspace from its equivalent statement for equivariant linear functionals, by semisimplicity and unitarity. At all remaining finite places except 2 both functions are spherical. At infinity their definite weight-two transfer is trivial. Thus the two global vectors are on exactly the same one-dimensional away-from-2 factor. This uses the separate conditions at every place, in the fixed multiplicity-one automorphic copy. [Cai–Shu–Tian, §3A](https://arxiv.org/abs/1408.1733).

At 2 set \(\mathcal T=K_2^\times/\mathbf Q_2^\times\), \(T_d=\operatorname{im}(1+2^d\mathcal O_{K,2})\), and \(H=\mu_3\langle\delta\rangle T_3\). Put \(\epsilon=\chi_3\), the quadratic character of \(\mathbf Q_2^\times\) for \(\mathbf Q_2(\sqrt 3)\). Since 3 is a cube in \(\mathbf Q_2^\times\), its sextic Kummer character on \(K_2^\times\) is quadratic and equals \(\Omega_2=\epsilon\circ N\). One also has \(\Pi_2=\pi_{1,2}\otimes\epsilon(\det)\): \(75/3=25\) is a sixth power in \(\mathbf Q_2\) and the sextic twist by 3 is its quadratic twist here. On undoing this determinant twist the two original right characters become respectively \(1\) and \(q_2\).

The finite group \(\mathcal T/T_3\) has order 12 by counting units modulo 8 and dividing by the four rational unit classes. The residue units \(\mu_3\) give its order-three part. The class of \(\delta=1+2\omega\) has order two and lies in \(T_1\setminus T_2\). Hence \([\mathcal T:H]=2\). For \(q_2=\chi_{-8}\circ N\), one has \(q_2(\delta)=\chi_{-8}(3)=1\); the character is trivial on \(\mu_3T_3\). It is nontrivial at \(1+4\omega\), whose norm is 13. It follows that \(1,q_2\) give exactly all extensions of the trivial character on \(H\) in \(\mathcal T\). With the determinant twist restored, \(f,f'\) span the entire \(\Omega_2^{-1}|_H\) eigenspace with the prescribed away-from-2 old line. We next identify each line in an explicit integral vertex model.

## A vertex model at the prime 2

Take \(G_2=\mathrm{GL}_2(\mathbf Q_2)\), \(K_0=\mathrm{GL}_2(\mathbf Z_2)\), and \(J=\mathbf Q_2^\times K_0\). At this split quaternionic place identify the embedded \(K_2\) with the multiplication action on the lattice with basis \(1,\omega\). This identifies the integral torus with a nonsplit Cartan modulo 2 and specifies the vertex and the coordinates for the translate. Any change of the ordered \(\mathbf Z_2\)-basis carries all the tests below by the corresponding conjugation.

Here is a local proof of the required compact-induction model that works in residue characteristic two. The curve \(E_{16}\) has the good model \(Y^2+Y=X^3\) under \(x=4X,y=8Y+4\). Passing from \(E_{16}\) to \(E_1\) uses a sixth root of 16. Over the maximal unramified extension at 2 its Kummer inertia is cyclic of order three. This inertia acts on a prime-to-6 Tate module by the two primitive cubic eigenvalues, so the Artin conductor exponent is 2 and the Swan conductor is zero. The central character of its weight-two representation in unitary normalization is trivial. By the local newform theorem the representation \(\pi_{1,2}\) has a vector fixed by \(\Gamma_0(4)\), and none fixed by \(\Gamma_0(2)\). The statement for \(\Gamma_0\) in place of \(\Gamma_1\) uses the trivial central character. [Casselman, *On some results of Atkin and Lehner*](https://personal.math.ubc.ca/~cass/research/publications.html).

Conjugation by \(d=\operatorname{diag}(1,2)\) sends \(d^{-1}\Gamma_0(4)d\) onto the principal congruence subgroup \(\ker(K_0\to\mathrm{GL}_2(\mathbf F_2))\): the off-diagonal entries become even and both diagonal entries are odd. The principal-congruence fixed space is therefore nonzero. Every constituent in it, regarded as a representation of \(\mathrm{GL}_2(\mathbf F_2)\cong S_3\), is the sign character. The other two irreducibles have a vector fixed by a transposition, which would lift to a \(\Gamma_0(2)\)-fixed vector. Choose a nonzero sign vector \(v_0\). Its \(J\)-line has trivial scalar action. The vectors obtained from it at distinct vertices of the Bruhat–Tits tree are orthogonal for the invariant positive Hermitian form. To see this, reduce a pair of distinct vertices by the Cartan decomposition to the base and \(\operatorname{diag}(1,2^r)\) with \(r>0\). The upper unipotent with top-right entry 1 acts by \(-1\) on the first line; its conjugate into the stabilizer of the second has top-right entry \(2^r\) and acts by \(+1\). The two lines are orthogonal. The translates span the irreducible smooth representation. Thus \(\pi_{1,2}\) is the compact induction of the inflated sign character from \(J\), with one line at every vertex. This proof also gives a basis for the actual smooth representation: all its vectors are finite linear combinations of vertex vectors. The sign on a line changes with its chosen representative through the prescribed action of \(J\).

The base vertex vector is fixed by \(\mathcal T\); its mod-2 units act by the alternating subgroup of \(S_3\). At distance two put \(g=\operatorname{diag}(1,4)\) and \(v_g=R(g)v_0\). With \(R\) denoting right translation on automorphic forms, the stabilizer of its vertex is \(gJg^{-1}\). In the chosen basis a unit \(t=a+b\omega\) acts by multiplication, with conjugate matrix
\[
 g^{-1}\begin{pmatrix}a&-b\\ b&a-b\end{pmatrix}g
             =\begin{pmatrix}a&-4b\\ b/4&a-b\end{pmatrix}.           \tag{4}
\]
Hence the stabilizer in \(\mathcal T\) is \(T_2\). For \(4\mid b\) the integer \(a\) is odd and (4) acts on the sign line by \((-1)^{b/4}\). This is \(q_2(t)\), as \(a^2-ab+b^2\equiv1-b\bmod 8\). The orbit has six vertices and is the entire sphere of radius two. Representatives are
\(\mathcal R=\{1,\omega,\omega^2,\delta,\delta\omega,\delta\omega^2\}\), all rational elements of the global torus.

Restore the determinant twist. Normalize the Hermitian norm of \(f_2\), the local factor of the first form, to one for this norm calculation only. The base line is the \(\Omega_2^{-1}\)-line, by toric multiplicity one. If \(P_{\Omega'}\) denotes compact averaging against \(\Omega'_2(t)\) with probability Haar measure, (4) gives
\[
       P_{\Omega'} R(g)f_2=\frac16\sum_{r\in\mathcal R}
                          \Omega'_2(r) R(rg)f_2,\qquad
       \|P_{\Omega'}R(g)f_2\|^2=\frac16 .                            \tag{5}
\]
In fact both sides are obtained by quotienting the torus by \(T_2\); on it the weight cancels the stabilizer action. The six terms are orthogonal vertices with coefficients of absolute value \(1/6\). It follows that their sum spans the torus line of the second form. The first and second physical dyadic lines are also orthogonal since their compact characters differ. Consequently, in the global automorphic representation there is a nonzero constant \(c\), independent of the study prime, the primitive character and the depth, such that
\[
                  f'=c\,P_{\Omega'}R(g_2)f.                          \tag{6}
\]
Here \(g_2\) denotes the adele supported at 2 with value \(g\); the projector acts on the local factor at 2. The factor \(c\) is the ratio in the physical normalizations. Equation (5) determines the norm of the projected unit vector, without making a unit-norm choice for either global form.

For the algebraicity of \(c\), one can use the finite raw identity (8) below. Choose a tame average on which \(f'\) is nonzero, whose existence follows from nonzero primitive evaluations. Its value is algebraic by the normalized algebraic finite class table for \((B,D)\). At 2 multiply \(g\) by the local central scalar \(1/2\), which acts trivially. This replaces \(g\) by an element of reduced norm one. Hence the other value in (8) is a finite sum of entries on the same algebraic definite class table for \((A,0)\), evaluated after a fixed norm-one right translation. Their nonzero ratio is \(c\). It is a unit outside a fixed finite set of primes.

## Equality on every tame average and the entire ball

Let \(\mathscr L_{p,m,s}\) be the raw functional that takes the sum of the values on the \(p+1\) old-normalized even vertices of tame slopes \(\lambda\gamma^{-s}\), \(\lambda\in\alpha\mu_{p+1}\), with the same \((-1)^m\) as in the signed construction. Here \(s\) ranges over the wild quotient of order \(p^{2m-1}\), \(\gamma\) is the fixed Artin generator and \(\alpha\) is the given opposite base slope. Every component of the evaluation outside \(p\) is the identity. One may take separately any of these functionals, their wild Fourier combinations, their signed group-ring quotients, or the corresponding bounded first derivatives when these quotients exist.

For every vector \(v\) with the same away-from-2 old factor as \(f\) and for each \(r\in\mathcal R\), one has the exact covariance
\[
         \mathscr L_{p,m,s}(R(r_2)v)
                  =\Omega_2(r)^{-1}\mathscr L_{p,m,s}(v).            \tag{7}
\]
Indeed insert \(r^{-1}\in B_{\mathbf Q}^\times(\mathbf Q)\) on the left at each point of evaluation. The component at 2 then cancels. At every remaining place away from \(p\), the new right argument is \(r_v^{-1}\), so the unchanged vector factor contributes \(\Omega_v(r)\) at the nonsplit old primes and 1 at the good spherical unit arguments. This step includes the action of \(\delta^{-1}\) at 3. The infinite component is trivial. At \(p\), \(r_p\) is a unit. Its conjugation on the even vertex multiplies its slope by a sixth root of unity, since \(\bar r/r\in\mu_6\); the sign of the inverse of the ratio is immaterial for this exact permutation of the full tame sum, and the remaining right compact factor fixes the spherical vector. The wild digit \(s\) stays fixed. The global character \(\Omega\) is trivial on the principal idele \(r\); as \(\Omega_p(r)=1\), the product of the remaining character factors is precisely \(\Omega_2(r)^{-1}\). The covariance applies in particular to \(v=R(g_2)f\). This proof works at the fixed tame sum, before taking any Fourier coefficient or any limit.

Since \(q_2(r)=1\) on these six representatives, (5)–(7) yield
\[
     \mathscr L_{p,m,s}(f')=c\,\mathscr L_{p,m,s}(R(g_2)f),\qquad
     \mathscr L_{p,m,s}(R((rg)_2)f)
              =\Omega_2(r)^{-1}\mathscr L_{p,m,s}(R(g_2)f).          \tag{8}
\]
Thus the signed function on the right of the first equality exists with its full integral accuracy, after the one fixed scalar \(c\). All its finite raw coefficients are already those of the physical pair \((B,D)\) divided by \(c\). In particular its signed limit is \(\mathcal N_{BD}/c\). The left toric period can use \(\Omega'\) outside \(p\), as dictated by the ordered pair \((B,D)\); the raw finite samples in (8) keep all those old local components at the identity.

At distance one take \(d=\operatorname{diag}(1,2)\). The element \(\delta=1+2\omega\) fixes this vertex. Formula (4) with 4 replaced by 2 gives a mod-2 transposition. Hence \(R(\delta_2)R(d_2)f=-\Omega_2(\delta)^{-1}R(d_2)f\). On the other hand (7) gives the positive character \(\Omega_2(\delta)^{-1}\) on its tame evaluation. Thus every \(\mathscr L_{p,m,s}(R(d_2)f)\) vanishes. The rational rotations \(\mu_3\) take this vertex to all three neighbors of the origin, and (7) gives the same vanishing there. This vanishing holds even when both signed derivatives in (3) are nonzero.

For clarity let \(\mathscr D_p\) denote the first derivative of the signed tame-averaged functional on the span of the base, the three places at distance one and the six places at distance two, tensored with the one fixed away-from-2 old factor. The preceding finite identities define it on that whole ten-dimensional span. Then
\[
 \begin{split}
        \mathscr D_p(f)&=(p+1)(Q_A^*)'(0),\\
        c\,\mathscr D_p(R(g_2)f)&=-(p+1)(Q_D^*)'(0),\\
 \mathscr D_p\text{ vanishes on the entire ball of radius two}
                   &\quad\Longleftrightarrow\quad h_A=h_D=0 .        \tag{9}
 \end{split}
\]
The ball consists of ten *vertex lines*, each with the sign prescribed by its stabilizer. If their linear span supports a nonzero signed first derivative for infinitely many study primes, the finite pigeonhole principle gives one fixed curve among \(E_{225}\) and \(E_{-200}\) with finite whole usual \(p\)-primary group for infinitely many such primes. Equations (3)–(9) do not prove this antecedent. The compact induction already has twelve distinct vertex lines at distance three. The rational rotations used in (7) have at most six elements there; the two physical derivatives do not provide the evaluations on all subsequent spheres.

