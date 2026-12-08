# R1370 — 四元数整数测试向量、两个原周期与真实首商

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-integral-quaternionic-test-vectors-and-the-two-original-toric-periods.md)。以下保留全部证明正文。

# The integral quaternionic test vectors in weight \(p+1\) and the two original toric periods

Let \(K=\mathbf Q(\sqrt{-3})\), \(C=E_{-200}\), \(E_d:y^2=x^3+d\), and \(\Phi=\varphi_C\). Let \(p\equiv11,17\bmod24\) be sufficiently large and \(n=p+1\). Use the unitary finite Jacquet–Langlands representation of \(C\) on the definite algebra \(B\) ramified at \(5,\infty\), and the two complete old toric vectors with characters denoted by \(\lambda=\xi q,\xi\) in the [original one-factor criterion](../notes/2026-12-08-one-generalized-weight-one-factor-in-the-usual-selmer-test-for-e-minus648.md). The weight-\(n+2\) classical form in this calculation is \(F_n=\Theta(\Phi^{n+1})\). We construct a primitive quaternionic lattice normalization of its transfer, including the determinant factors at the old places. In that normalization the \(\lambda\)-period of the surviving extreme-weight test vector is a \(p\)-unit and the \(\xi\)-period is in \(p\mathcal O\). Both periods are nonzero in characteristic zero for all sufficiently large study primes. A normalized invariant Gram denominator for each complete vector paired with its dual is also a \(p\)-unit.

The signs of the two finite characters can both be reversed by contragredience. We use the left and right tests of the \(\bar b^n\) kernel in the [complete trilinear calculation, (2)–(5)](../notes/2026-12-08-the-vanishing-trilinear-projection-and-the-two-remaining-critical-cm-powers.md). In its principal-ideal convention the two finite labels at the output are \(\lambda^{-1}\) and \(\xi^{-1}\). On converting from ideals to ideles one inverts the finite principal-ideal label, on both sides. The two extreme archimedean characters are opposite. Equivalently the low pair of Hecke characters is \(\Phi\lambda^{-1},\Phi\xi\), and the high pair is \((\Phi\lambda)^{2n+1},(\Phi\xi^{-1})^{2n+1}\). This specifies the two tests independently of using the dual formula for a matrix coefficient.

## An integral model on the actual class chart

Write \(\mathcal R\) for the maximal order in the \(B_{5,\infty}\) model of the one-factor criterion, containing \(\mathcal O_K\). It has class number one and \(\mathcal R^\times=\mu_6\). For example the mass at discriminant \(5\) is \((5-1)/12=1/3\) with stabilizers modulo \(\{\pm1\}\); the specified order containing \(\mu_6\) already accounts for that mass (or use the class and unit calculation in the original criterion). Fix a rational integral splitting \(\mathcal R_p\simeq M_2(\mathbf Z_p)\). The unramified quadratic subalgebra \(\mathcal O_{K,p}\) acts as a nonsplit torus modulo \(p\). Enlarge the coefficient DVR \(\mathcal O\) by a fixed finite coefficient field for the old vectors and by the unramified splitting at \(p\); omit the finitely many ramified denominator primes. The polynomial lattice at the varying weight is
\[
 W_n=\mathcal O[X,Y]_n\otimes\det^{-n/2}.
\]
It is the center-trivial unitary algebraic representation of the positive-norm rational quaternions evaluated in the chosen splitting. We allow inverses of reduced norms prime to \(p\). Substitution in homogeneous polynomials is taken in a single consistent right- or left-action convention. The two conventions replace a positive-norm recharting quaternion by its inverse; their determinant character on the Dickson line below is identical.

Use local newvectors at \(2,3\) of respective \(\mathrm{GL}_2\) conductor exponents \(6,3\). At \(5\) take one of the two residual torus characters of the conductor-two depth-zero transfer, with \(1+\mathfrak P_5\) acting trivially. Each of the two characters of \(\mathbf F_{25}^{\times}\) occurs once in the two-dimensional induced representation, and they are exchanged by a quaternionic uniformizer. All other levels are spherical. Thus use \(K_0(2^6),K_0(3^3)\) there with trivial central character, and the indicated character of \(\mathcal R_5^\times\). One may instead realize this \(5\)-type by its finite averaging idempotent at a smaller fixed subgroup. Choosing its dual character gives the dual model. This is a fixed characteristic-zero newvector of \(C\), say \(f\), defined over a fixed number field, with a primitive integral restriction to the compact chart away from a finite set of primes.

The definite module consists of polynomial-valued functions on the class chart of \(\widehat{\mathcal R}^{\,\times}\), with left \(\mathcal R^\times\)-equivariance, and with the chosen right compact types. One can choose the representatives with component \(1\) at the study prime. They have norm of valuation zero at all finite primes. The lattice and its reduction are obtained by taking invariants on a finite free module of values: the finite stabilizers have orders dividing \(6\), and the fixed compact character projectors introduce only fixed denominators. In particular this model commutes with reduction for all primes under consideration. These descriptions also hold at a fixed deeper level needed for the translated old tests. For the definite class-chart, varying coefficient module and norm-neighbor realization, see [Dembélé–Voight, §§7–8](https://jvoight.github.io/articles/hmf-crm-bcn-053024.pdf).

In the rational \(p\)-basis put
\[
                         \Delta_p=X^pY-XY^p.
\]
For \(u\in\mathrm{GL}_2(\mathbf F_p)\), substitution on the unnormalized polynomial gives \(\Delta_p(u(X,Y))=\det(u)\Delta_p(X,Y)\). With the determinant twist the factor is
\(\det(u)^{1-n/2}=(\det(u)/p)\), the Legendre character. In particular \(x\mapsto\Delta_p\,\bar f(x)\) is a genuine section of the reduced definite module on the compact chart: the only left identifications are by units of positive rational norm \(1\), and the finite right compact types are unchanged. There is no requirement that \(\Delta_p\) be invariant under every \(\mathrm{GL}_2(\mathbf F_p)\).

For a good prime \(\ell\ne p\), rewriting any of the ordinary norm-\(\ell\) neighbors in this class chart uses a rational quaternion whose reduced norm has valuation one at \(\ell\) and zero elsewhere, hence equals \(\ell\); inverse representatives give \(\ell^{-1}\). The unitary Hecke sum on the line acquires \((\ell/p)\). The Fourier-normalized arithmetic weight-\(n+2\) Hecke operator is \(\ell^{n/2}\) times that sum. This can equivalently be seen from the usual polynomial-valued Brandt action by the unnormalized symmetric power on a norm-\(\ell\) quaternion. Thus the arithmetic eigenvalue on our section is
\[
                 \ell^{n/2}(\ell/p)a_\ell(C)=\ell\,a_\ell(C)\pmod p .
                                                                    \tag{1}
\]
This is exactly the residual eigensystem of \(F_n\). Using class charts of unequal norm without compensating their labels would change this check.

Let \(\mathfrak m\) denote that good residual system. The whole classical exact-level \(43200\), trivial-diamond weight-\(p+3\) generalized component has integral rank one by the [complete exact-level Hasse sequence and Hecke calculation](../notes/2026-12-08-the-isolated-global-cm-eigenform-and-the-actual-weight-one-product-for-the-first-toric-moment.md). On the definite module use the image of its own good Hecke algebra, finite over the complete DVR; its special-fibre product projectors lift. In characteristic zero, Jacquet–Langlands and the local newvector theorem map every constituent of the specified compact types to classical conductor dividing \(43200\). At \(5\) any constituent containing the prescribed regular residual character is its depth-zero transfer up to unramified twist, since the stabilizer of this regular character in \(B_5^\times\) is \(\mathbf Q_5^\times\mathcal R_5^\times\); its \(\mathrm{GL}_2\) conductor exponent is two. All these systems therefore occur at the classical level in the preceding sentence. Only \(F_n\) can contribute to \(\mathfrak m\). It does transfer, since raising \(\Phi\) to \(n+1\) retains the inducing old type and at \(5\) the regular characters. Its conductor is exactly \(43200\). Its specified local lines each have dimension one, and global multiplicity one gives exactly one copy. The integral definite summand is therefore free of rank one. Its reduction contains the nonzero vector \(\Delta_p\bar f\) by (1). Choose its integral generator \(G\) with
\[
                            \bar G=\Delta_p\bar f.                  \tag{2}
\]
The scalar ambiguity in this prescription is a \(p\)-unit. This argument uses the classical block to bound the characteristic-zero *dimension* of the definite block. It makes no integral-lattice identification via Jacquet–Langlands.

## Transport of the complete old vectors

This step includes right translates whose reduced norm has nonzero valuation at an old prime. For \(g\in\prod_{v=2,3,5}B_v^\times\), acting trivially elsewhere, put
\[
    \epsilon_p(g)=\prod_{v=2,3,5}(v/p)^{v_v(\operatorname{nrd}g_v)} .
\]
On rewriting \(xg\) at fixed deeper compact level with \(x\) and the new representative in \(\widehat{\mathcal R}^{\,\times}\), the recharting quaternion has positive reduced norm \(\prod_v v^{v_v(\operatorname{nrd}g_v)}\) or its inverse; scalar choices only multiply this by a rational square. Its component at \(p\) is integral and invertible. It follows directly from the determinant calculation that for unitary right translation \(r(g)\)
\[
                     \overline{r(g)G}=\epsilon_p(g)\Delta_p\,r(g)\bar f .
                                                                    \tag{3}
\]
This argument applies to every individual translate and to their compact averages. On the compact torus the factors are \(1\); a uniformizer of the ramified torus at three is *not* a compact unit.

The unitary local types of \(F_n\) and of \(C\) are related at the old places by precisely the determinant twists required for (3), up to isomorphism. Indeed \(\Phi_u^n=(\Phi/N^{1/2})^n\) is trivial at \(2\) and \(5\) on all of \(K_v^\times\): it is trivial on units and on the rational uniformizer. At either place the unramified quadratic character of \(\mathbf Q_v^\times\) restricts trivially on \(N_{K_v/\mathbf Q_v}(K_v^\times)\), since \(K_v\) is unramified quadratic there. The induced local representation and its Jacquet–Langlands transfer consequently have this quadratic self-twist. At \(3\) the ratio on the toric uniformizer \(\delta=\sqrt{-3}\) is \((-1)^{n/2}\), as \(\delta/|\delta|=i\) and \(6\mid n\); its value on units is \(1\). This is the restriction by norm of the unramified character taking \(3\mapsto (3/p)\): quadratic reciprocity and \(p\equiv11,17\bmod24\) give \((3/p)=(-1)^{n/2}\). The entire local \(F_n\) representation at \(3\) is therefore the indicated twist of the old one; this includes the action of \(\delta\), of norm \(3\).

Choose the intertwiner from each twisted representation to its actual high local model by the selected newvector. At \(2,5\) an unramified self-intertwiner normalized to fix the chosen compact line generator has square \(1\), since its square commutes with the irreducible representation. The compact newvector line is fixed by the normalization (including the chosen residual character at \(5\)). The self-intertwiner preserves each old toric eigenspace because its twisting character is trivial on the local quadratic torus. On a nonzero toric line its scalar is \(1\) or \(-1\), by multiplicity one and its square. At \(3\) use the twist itself with its value on the uniformizer. Thus the following transport yields actual complete high toric test vectors with the original finite normalizations up to fixed units; it does not identify different lines by appealing to their dimensions alone.

For either original toric vector \(f_j\), \(j=\lambda,\xi\), choose a fixed expression in the old local translates of the indicated newvector, \(f_j=\sum_i d_{ji} r(g_{ji}) f\). Such expressions exist by local irreducibility; choose coefficients over a fixed number field by solving the finite linear system after passing to a common compact level. After excluding finitely many primes all coefficients are integral. The fixed vectors and toric normalizations here are those of the original old matrix coefficient; multiplying them by any fixed nonzero scalar changes none of the assertions below for large \(p\). Set
\[
 G_j=\sum_i d_{ji}\epsilon_p(g_{ji})r(g_{ji})G .
\]
In characteristic zero this is the image of the specified toric vector under the preceding local intertwiners. At \(3\) it has the torus character multiplied by the prescribed sign on \(\delta\). On the two complete slots the powers of the unitary infinity ratio added to the finite toric labels have the same value \((-1)^{n/2}\) at \(\delta\), one being the inverse of the other; hence this matches both original high tests. Equations (2)–(3) give, at every point of the deeper compact chart,
\[
                                 \bar G_j=\Delta_p\,\bar f_j.       \tag{4}
\]
In particular \(G_j\) is primitive whenever \(f_j\) is primitive, irrespective of whether the global toric period of \(f_j\) vanishes. Use the same construction for the two contragredient vectors.

## The two periods and their Gram denominators

Represent one of the conjugate eigenlines for \(K_p^\times\) in the rational integral splitting by \(v=(a,b)\) primitive over \(\mathcal O_{K,p}\). Its reduction is not a line over \(\mathbf F_p\), since the torus acts irreducibly on the rational two-dimensional residue representation. Hence \(\Delta_p(v)\in\mathcal O_{K,p}^\times\). This holds for both lines. Choose these vectors as the two embeddings of an integral eigenbasis: their determinant is a unit at unramified \(p\), so both evaluation and its dual extreme-weight coefficient have unit normalization. In an eigenbasis for the nonsplit torus one must also transform the polynomial \(\Delta_p\); using the original displayed expression in those new coordinates would incorrectly give zero. Evaluating \(W_n\) on an eigenline is the extreme archimedean toric weight functional, algebraically transported to \(p\). The determinant twist is part of this identification; the same choice of fixed embedding of \(K\) is made for the weight-zero and high forms. For the fixed algebraic model one may alternatively split over \(K\) in the basis \(1,j\), where the torus is diagonal. Away from the fixed discriminants this fixed splitting and the rational integral \(p\)-splitting after extending to \(K_p\) identify the same maximal order with \(M_2(\mathcal O_{K,p})\). Their conjugating matrix is integral and invertible up to a central scalar: the normalizer of a matrix maximal order stabilizes its standard lattice up to homothety. The fixed two eigenlines thus admit the primitive choices used here, with an invertible alternating pairing. A scalar change of primitive integral eigenvector has unit \(n\)-th power.

Since \(h_K=1\), the finite ideles in the global toric period can be represented by \(\widehat{\mathcal O}_K^\times\) after a principal \(K^\times\) factor is transferred to infinity. In the two extreme tests the infinity character cancels precisely the character of the chosen evaluation functional there. The remaining integral is over a fixed compact unit quotient, including the quotient by global units; this follows directly by sending any fractional ideal associated to a finite idele to its principal generator. The high finite characters on these compact units are exactly the old characters, because \(\Phi_u^n\) is trivial on them. Both eigenvalues of every global unit have \(n\)-th power \(1\). With a common probability measure on compact units (or the same fixed volume in both periods), (4) gives the integral reduction
\[
          \overline{\mathcal P_{j,n}}
                  =\Delta_p(v_j)\,\overline{\mathcal P_{j,0}},
                         \qquad j=\lambda,\xi .                    \tag{5}
\]
The sum in (5) is a finite average with fixed denominators. In particular it involves the entire original old character and right toric line. The selected \(\lambda\)-basal period is a fixed nonzero algebraic number by the old local tests and Waldspurger applied to \(L(D_0,1)L(R_0,1)\). The \(\xi\)-basal period vanishes by the factor \(L(D,1)=0\). These are the basal conclusions in the original criterion, with simultaneous conjugation if using the dual model. Consequently
\[
             v_p(\mathcal P_{\lambda,n})=0,\qquad
             v_p(\mathcal P_{\xi,n})\ge1 .                         \tag{6}
\]
In the second inequality the valuation is finite for all sufficiently large study primes. Indeed the characteristic-zero toric central products of these extreme tests are respectively
\[
 L(D_0,1)L_K(\varphi_{R_0}^{2n+1},n+1),\qquad
 L(R,1)L_K(\varphi_D^{2n+1},n+1).
\]
The two high factors are simultaneously eventually nonzero by the [fixed auxiliary prime \(7\) calculation](../notes/2026-12-08-simultaneous-eventual-nonvanishing-of-the-two-moving-central-hecke-values-at-one-auxiliary-prime.md). The low factors are nonzero. The local toric functionals on the chosen vectors are nonzero: at the bad places this follows by the full torus-line transport, at infinity by extreme-weight evaluation on the corresponding line, and at an unramified place by the spherical unramified toric test. Waldspurger's product formula therefore proves the assertion. This characteristic-zero use of the product formula establishes ordinary nonvanishing and supplies no integral period comparison.

For the invariant polynomial contraction use, up to an overall sign fixed by the alternating form on the standard lattice,
\[
  [X^iY^{n-i},X^{n-i}Y^i]_n=(-1)^i/\binom ni,\qquad
  [X^iY^{n-i},X^jY^{n-j}]_n=0\quad(i+j\ne n).
\]
For \(n=p+1\) every binomial denominator has \(p\)-valuation at most one. The two coefficients of \(\Delta_p\) are at \(i=1,p\), where the binomial is \(p+1\), a unit. Therefore for reductions \(V=\Delta_p u\bmod p,\ V^\vee=\Delta_p v\bmod p\) one has the *integral* identity modulo \(p\)
\[
                        [V,V^\vee]_n=\frac{2}{p+1}uv\bmod p .     \tag{7}
\]
Indeed in every complementary pair outside \(1,p\) both numerator coefficients are multiples of \(p\). This pays every potentially nonunit denominator. Sum (7) on the fixed class chart with stabilizer weights. Take the old dual vector to have nonzero invariant pairing with the chosen old vector, for instance via its unitary conjugate over a fixed coefficient field. Its old finite pairing is a fixed nonzero algebraic number. Thus the Gram denominator on each of the two lifted complete vectors paired with its transported dual is a \(p\)-unit for all sufficiently large \(p\). At a nonreal old character a self-pairing on the same finite line can vanish; (7) applies to the genuine dual.

In fact one can use the genuine algebraic Hermitian norm. In the fixed splitting over \(K\) the conjugation descent for the rational compact form is implemented by \(P\mapsto P^*=\rho_n(J)\bar P\), where \(J\) is the matrix of the quaternionic conjugate-linear generator, \(J^2=-5I\) in the \(K+jK\) presentation. One can use, for example, \(z\mapsto\operatorname{diag}(z,\bar z)\) and \(j\mapsto\left(\begin{smallmatrix}0&-5\\1&0\end{smallmatrix}\right)\). The action of \(J\) on \(\bar\alpha\) recovers \(\alpha\) for every quaternion \(\alpha\). The operator \(*\) commutes with the rational quaternion action and squares to \(1\) in even center-trivial weight. The contraction \([P,P^*]_n\) is definite up to an overall sign: in this eigenbasis it is the sum of the squared complex coefficients with positive weights \(5^{\pm(i-n/2)}/\binom ni\), up to that sign. Unit-normalizing one extreme monomial at infinity introduces only a power of \(5\). At the inert prime \(J\) and the maximal-order change of basis above preserve the lattice (up to central homothety, which acts trivially on \(W_n\)). In the rational integral splitting, coefficient conjugation also commutes with the rational quaternion group, so \(*\) is a scalar times coefficient conjugation by absolute irreducibility of the symmetric power. The scalar is a local unit since both maps preserve the lattice in both directions. Thus \(\bar G_j^*\) is a unit times \(\Delta_p\,\overline{f_j^*}\), where the last old function is the corresponding ordinary complex conjugate of the finite values. Applying (7) gives the unit assertion for the true algebraically normalized Hermitian Gram. In particular the reference functional divided by a primitive unit-normalized vector norm has no hidden \(p\) denominator. This assertion uses the algebraic invariant contraction; an independently chosen Petersson or theta normalization needs its own comparison.

The eigenspaces, old idempotents and the two extreme evaluation lines admit a \(K\)-model: the Hecke eigentraces are rational, the quaternionic polynomial representation is split over \(K\), and the old characters take values in \(\mu_6\). The old vectors can be obtained by their finite torus projectors and fixed algebraic translates in this model. A further fixed algebraic scalar in an old normalization is a unit after finite exclusion. One may take a \(K\)-rational generator of the high minimal eigenline and clear its valuation at the unique prime of \(K\) over \(p\); a residue-field unit needed in (2) also lifts to \(K\). In particular the valuation of a quotient of these two \(K\)-normalized extreme periods is unchanged by complex conjugation. This identifies precisely the elementary use of inertness when taking the squared norm of a period quotient.

## The complete first quotient on the positive-rank side

There is also a first-order formula on the finite Brandt module that does not require a characteristic-zero eigenvector as input. Average the displayed polynomial lift over the fixed left unit group:
\[
          D^\circ=\frac1{6}\sum_{\gamma\in\mu_6}\rho_n(\gamma)\Delta_p .
\]
It is a true invariant integral polynomial reducing to \(\Delta_p\). Thus \(D^\circ f\) is a section on the *minimal* compact class chart. For good \(\ell\) let \(T_{\ell,n}\) be the arithmetic weight-\(n+2\) matrix on this chart, and \(a_{\ell,n}=a_\ell(F_n)\). These eigenvalues are explicit from \(\Phi^{n+1}\) on the ideals above \(\ell\), with zero at inert \(\ell\). Consider the following simultaneous equations for a vector \(U\) over the residue field:
\[
 (\bar T_{\ell,n}-\bar a_{\ell,n})U
       =-\overline{(T_{\ell,n}-a_{\ell,n})(D^\circ f)/p}
                     \qquad(\ell\nmid 30p).                        \tag{8}
\]
The numerator on the right is divisible by \(p\) componentwise by (1). The norm-neighbor Brandt matrices and the old weight-zero \(f\) determine it, using their true values modulo \(p^2\). The existence of (2) gives a solution, namely the reduction of \((G-D^\circ f)/p\). Its ambiguity is exactly \(k\,\Delta_p\bar f\), since the *entire* generalized minimal \(\mathfrak m\)-block has dimension one. Only finitely many equations are needed for a given \(p\): take a finite subset whose common kernels have attained the minimal possible dimension in the finite-dimensional space. The explicit computation may add good primes until that dimension is one, whereupon it stops. No fixed set of small good primes independent of \(p\) has been used here.

Use \(A_j=\sum_i d_{ji}\epsilon_p(g_{ji})r(g_{ji})\) on weight \(n\). The two original evaluation functionals average over the fixed compact units as above; write \(L_{j,n}\) for this linear functional on arbitrary vectors of the deeper chart, even if the vector is not a full eigenvector for the noncompact old torus. On the \(\xi\)-side one has exactly
\[
 L_{\xi,n}(D^\circ f_\xi)=D^\circ(v_\xi)\mathcal P_{\xi,0}=0.
\]
Indeed this is a compact-unit identity with the very same finite character on both terms. For any solution of (8) we therefore obtain
\[
 \frac{\mathcal P_{\xi,n}}p \ \equiv\
 \bar L_{\xi,n}\left(
       \bar A_\xi U+
       \overline{\frac{A_\xi(D^\circ f)-D^\circ f_\xi}{p}}\right)
                   \pmod p .                                      \tag{9}
\]
The second term uses the *complete* finite old translates, and is integral by (3). The solution ambiguity changes its first term by a multiple of \(\Delta_p\bar f_\xi\), whose period is zero by (5). Consequently (9) determines the first quotient as a single well-defined scalar once the leading normalization (2) and the old lifts are fixed. In particular variations \(G\mapsto(1+p b)G\) have no effect on (9). This formula retains the failure of integral Dickson equivariance for both the good norm-\(\ell\) neighbors and the nonunit old translates. Either omitted error can change a first-order calculation.

Formula (6) leaves the arithmetic question whether \(v_p(\mathcal P_{\xi,n})=1\) infinitely often. To identify an integral period quotient with the original Fourier-normalized projected Petersson coefficient one must also compute the entire theta correspondence for the specified old matrix coefficient and all output operators. Primitive definite generators here carry unit ambiguity, and individual complex squared periods cannot replace the linear old sum of that correspondence. The period congruence itself does not give the required infinite set.
