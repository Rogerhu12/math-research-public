# R1411 — 原wild theta完整轨道、真实signed Iwasawa次数与四阶整群环检验

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md)。以下保留全部证明正文。

# The original supersingular angular quotient at wild torsion and the signed Iwasawa degree

Let \(K=\mathbf Q(\sqrt{-3}),\ \delta=\sqrt{-3}\), and \(E_j:y^2=x^3+j\). The pairs \((C,R)=(E_{225},E_{5625}),(E_{-200},E_{25})\) have the two original rank-two numerators and their respective rank-zero references. Write \(s,s_0\) for their real-normalized sections on \(E=E_1\) of common degree \(d=360\), keeping \(s_0(0)=1\). Thus the first chart uses \(s_{225}(2z),a_{5625}(2z)\), with the fixed optional scalar \(-27/64\) on the numerator; the second uses \(h_{-200}(\delta z),G_{25}(2\delta z)\). They are the original scalar-five Schwartz rows in the common archimedean variable \(c_*\delta z/2\). Fix a sufficiently large inert rational prime \(p\), put \(\mathcal O=\mathcal O_{K,p}\), and allow an unramified finite coefficient extension for the fixed algebraic normalizations. We exclude their finite set of nonunit primes. No infinite sequence of ordinary primes is used. [The scalar-five rows at all six-divisible weights](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md).

Let \(T=K_p^1,\ T_j=T\cap(1+p^j\mathcal O)\), \(e=p+1\), and \(T=\mu_e\times T_1\). Via local reciprocity and Hilbert 90, the pro-\(p\) anticyclotomic group \(\Gamma\) is \(T_1\); the class number is one and the global units have order six. We use a common Artin orientation for the two curves. A character \(\xi\) below has conductor exponent \(2m\) on the local unit group, equivalently it is trivial on \(T_{2m}\) and nontrivial on \(T_{2m-1}\). Its order on \(\Gamma\) is \(p^{2m-1}\). Pullback \(x\mapsto x/\bar x\) is an isomorphism on the relevant principal-unit quotient, including its conductor filtration. We take the character on \(\mu_e\) to be trivial. The \(p\)-adic variable of a chosen generator \(\gamma\) is \(Y=\gamma-1\).

In the [integral angular coordinates](../notes/2026-12-08-the-integral-angular-quotients-of-the-original-theta-sections-on-the-supersingular-formal-group.md), set \(B=S_Z^d,\ Z=(-1,0),\ t=-x/y\) and
\[
 w(t)=e^{-1}\sum_{u\in\mu_e}u^{-1}[u](t),\qquad W=w(t)^e,\qquad
 G(W)=\frac{\sum_{u\in\mu_e}s([u]P)}{\sum_{u\in\mu_e}s_0([u]P)}
      =\sum_{j\ge1}g_jW^j\in\mathcal O[[W]].                       \tag{1}
\]
The displayed sums in characteristic zero are divided by \(B(P)\) before evaluation on the formal group. The resulting normalized denominator has constant \(e\) and is a unit. Division of the two *unnormalized* sums gives (1). Use the actual rank-zero reference even when the numerator has a different 3-adic or dyadic row.

For each character of order \(p\) there is a primitive \(P_\xi\in E[p]\), determined up to the norm-one angular orbit by its stabilizer character, such that
\[
 v_p\bigl(\mathscr L_C(\xi)\bigr)
       =2v_p\bigl(G(W(P_\xi))\bigr),\qquad
 v_p(W(P_\xi))=\frac1{p-1}.                                        \tag{2}
\]
Simultaneously inverting \(\xi\) in the torus and signed-function convention gives the same statement. In particular let \(L=\min\{j\ge1:g_j\not\equiv0\bmod p\}\). Whenever \(2L<p-1\), the integral signed function of \(C\) has
\[
                        \mu=0,\qquad \lambda=2L.                    \tag{3}
\]
This is the full Weierstrass degree, including zeros off the augmentation. At \(L=1\) the rank bound gives finite usual \(\Sha(C/\mathbf Q)[p^\infty]\). At \(L=2\), if the usual group is infinite then \(\mathscr L_C=Y^4 U_C\) with \(U_C\in\mathcal O[[Y]]^\times\). Both specialize the original function at finite wild characters, which lie outside the disk \(v_p(Y)\ge1\) swept by the positive integral anticyclotomic weights.

## The exact wild local vector

In the actual scalar-five local Schrödinger model,
\[
 D_z f(t)=\psi_p(-15a(t+b/2))f(t+b),\qquad z=a+b\delta,\quad
 [z,z']=15(ab'-a'b).
\]
Thus \(D_zD_{z'}=\psi_p([z,z']/2)D_{z+z'}\). The symplectic lattice \(\mathcal O\) is self-dual, since \(p\nmid30\). Its fixed vacuum \(\phi_0=\boldsymbol1_{\mathbf Z_p}\) has norm one for the standard self-dual measure. The Yang splitting character at \(p\) is unramified. The compact norm-one torus fixes \(\phi_0\) for this splitting, and \(\omega(t)D_z\phi_0=D_{tz}\phi_0\). This equality retains the actual lift of \(tz\); replacing \(tz\) by a vector congruent only modulo the integral lattice would drop its Heisenberg phase. The vectors at distinct classes \(z\bmod\mathcal O\) are orthogonal: either their supports are disjoint or their quotient on a common support is a nontrivial integral-ball character. The spans with \(z\in p^{-m}\mathcal O\) realize the full space of functions supported in \(p^{-m}\mathbf Z_p\) invariant under translation by \(p^m\mathbf Z_p\); the dimensions are both \(p^{2m}\).

For \(z=p^{-m}z_0,\ z_0\in\mathcal O^\times\), the stabilizer of its label is \(T_m\). If \(g\equiv1+p^m\delta x\bmod p^{2m}\mathcal O\), the phase of \(D_{gz}\phi_0\) relative to \(D_z\phi_0\) equals
\[
         \psi_p\left(-\frac{[z,(g-1)z]}2\right)
           =\psi_p\left(-\frac{15N(z_0)x}{2p^m}\right).             \tag{4}
\]
The term discarded in the second expression is integral. In particular the phase ranges over all primitive additive characters of \(T_m/T_{2m}\) as \(N(z_0)\) ranges over \((\mathbf Z/p^m)^\times\). Each norm gives precisely one orbit modulo \(p^m\): norm is surjective for the unramified quadratic extension and a congruence norm-one unit lifts to an exact norm-one unit, by taking a square root of its principal rational norm. Select the orbit on which the stabilizer phase is \(\bar\xi|_{T_m}\). The vector
\[
        \Phi_{\xi,z}=\sum_{t\in T/T_m}\xi(t)D_{tz}\phi_0,\qquad
        \|\Phi_{\xi,z}\|^2=(p+1)p^{m-1},                            \tag{5}
\]
is independent of the representatives. It lies in the \(\bar\xi\) line. The unramified vacuum, the older shells and all other norm strata have different stabilizer characters. More generally the analogous primitive shell at \(i>m\) has stabilizer character of exact conductor \(2i\). This yields multiplicity one and gives the distinguished local test directly. At odd wild conductor no such shell occurs on this positive scalar. Equivalently the finite-anticyclotomic sign changes by \((-1)^{a(\xi)}\); the actual vector construction (4) suffices for every even conductor used here.

At the finite old nonsplit places \(2,3,5\), the additional global character induces the trivial torus character. Indeed it is unramified there. A local norm-one element lifts by Hilbert 90 to a unit at 2 or 5 after multiplication by a rational uniformizer power. At the ramified prime 3 it may require the uniformizer \(\delta\); the ideal \((\delta)\) maps to the tame angular class of \(\delta/\bar\delta=-1\) at \(p\), where \(\xi\) is trivial. All principal-unit and full compact conditions of the individual old row are preserved. At other inert places the vacuum remains spherical. At good split places \(\xi\) may change a uniformizer value, and the primitive local Euler factor of the changed character is retained with its spherical vector. At infinity keep the original positive Gaussian of weight zero. For both members of each pair the norm in (5), the scalar-five archimedean norm and the local Yang correction \((1+p^{-1})^{-1}\) at this ramified-character/unramified-field place are identical. These assertions follow also from [Yang, Lemmas 1.2(ii), 2.4, Corollary 2.14 and Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf). His theorem produces one primitive degree-one Hecke central value per squared theta evaluation.

## The common analytic translation and its integral lift

For a lift \(v\in p^{-m}\mathcal O\) of a local Weyl vector, choose a rational lift \(v^\circ\in K\) congruent to \(v\bmod p^m\mathcal O\) at \(p\), lying in the common Weyl stabilizers at the old places and integral at every remaining finite place. It exists by the Chinese remainder theorem in \(p^{-m}\mathcal O_K\); one may require any fixed old integer clearing denominators. These congruences are modulo \(p^{2m}\) on the numerator. The rational adelic Weyl change of variable in the Gaussian theta sum is exactly the reduced translation with shift
\[
                         z_v=-\bar v^\circ\Omega/(4\delta)          \tag{6}
\]
in the common degree-360 coordinate. This follows from the scalar-five formula \(w/c_*=-\bar v^\circ\Omega/8\) by changing from \(c_*z\) to \(c_*\delta z/2\). The old congruences can in particular include \(4\delta\) and \(2d\) so that \(P_v=z_v\bmod\Lambda\) is a \(p^m\)-division point. Its \(p\)-primary label is primitive precisely when \(v=p^{-m}z_0\) with \(z_0\) a unit. The Gaussian value for a section \(s=B F_s\) is
\[
     \widehat s(v)=e^{-d|z_v|^2/(2A)}s(z_v)
       =\widehat B(v)F_s(P_v),\quad A=\mathrm{area}(\Lambda)/\pi.
\]
The adelic change of variables here is the rational oscillator formula for **one vector**, before summing the entire orbit (5). At \(p\), changing a vector by \(p^m\mathcal O\) gives trivial commutator with \(p^{-m}\mathcal O\); at the older places we used vector stabilizers, not stabilizers up to a local character. Under (6) an allowed change shifts \(z_v\) by a multiple of \(2p^m\Lambda\) after increasing the fixed old modulus. Its alternating reduced-translation multiplier is one. Thus the normalization is independent of the chosen rational lift.

On torsion, write \(r_a(P)=B([a]P)/B(P)^{N(a)}\) for \(a\in\mathcal O_K,\ a\equiv1\bmod2\) as in the angular construction. The complex Gaussian exponents cancel under this quotient. For \(N=p^m\) one has \(\widehat B(v)^{N^2}=r_N(P_v)^{-1}\): the translated argument \(Nz_v\) is a period at which the reduced value is 1. The rigidified function \(r_N\) and its inverse are integral in the formal neighborhood of the origin even for this inseparable residual isogeny. Their horizontal divisors specialize above \(-Z\) or at \(-Z\), none at \(O\); the normalization \(r_N(O)=1\) fixes the vertical multiplicity. It follows that \(\widehat B(v)\) is algebraic and a principal \(p\)-adic unit. The same normalization makes \(F_{s_0}(P_v)\) integral with unit residue, while \(F_s(P_v)\) is integral.

For \(u\in\mu_e\), take \(a_i\in\mathcal O_K\) approaching \(\bar u\) at \(p\) with \(a_i\equiv1\) on the fixed old stabilizer modulus. The conjugation in \(\bar u\) accounts for (6). For large \(i\) the rational Weyl lift \(\bar a_i v^\circ\) has the exact numerator label for \(uv\) modulo \(p^{2m}\). Hence
\[
 \frac{\widehat B(uv)}{\widehat B(v)}
   =\lim_i r_{a_i}(P_v)\widehat B(v)^{N(a_i)-1}
   =\frac{B([\bar u]P_v)}{B(P_v)} .                                \tag{7}
\]
The last expression is the integral angular multiplier. The first factor converges by its integral coefficientwise construction, uniformly in the tail at the fixed point with \(v_p(t(P_v))>0\). The second converges to one since the unit is principal and \(N(a_i)\to1\). This also proves (7) for each \(t\in T\) with \(u\) replaced by \(t\), using the identical approximations. There is no evaluation of an individual divergent supersingular sigma series on the torsion point. In particular, if \(A_C(v)=\sum_{u\in\mu_e}\widehat s(uv)\) and \(A_R(v)\) uses \(s_0\), then
\[
             A_R(v)\in\mathcal O_{\overline{\mathbf Q}_p}^\times,
       \qquad  A_C(v)/A_R(v)= G(W(P_v)).                            \tag{8}
\]
The normalized sum defining \(A_R(v)/\widehat B(v)\) reduces to \(e\), which is a unit.

For \(m=1\) expression (5) uses precisely the \(e\) Teichmüller elements, with coefficient one. Complex conjugation of the original finite and infinite old rows fixes both rows, up to their fixed normalization; this includes conjugation of the fully summed high row at 3. On the physical \(D_{a+b\delta}\) it replaces \(a+b\delta\) by \(-a+b\delta=-\bar v\), and sends \(t\in T\) to \(t^{-1}\). The vector \(-\bar v=t_*v\) has the same unit norm, \(t_*=-\bar v/v\in T\). Changing variables \(h=t_*t^{-1}\) in (5), including its stabilizer phase, shows that complex conjugation on each full theta evaluation acts by the same factor \(\xi(t_*)^{-1}\), in compatible real old normalizations. This argument works for every \(m\). Thus the ratio of the two absolute squares in Yang is the literal square of the algebraic ratio of the two torus sums, up to one fixed nonzero scale. No assertion that arbitrary algebraic conjugates have equal valuations is used.

For the primitive sign-plus characters in (5), [Burungale–Kobayashi–Ota, Definition 3.13, Lemma 3.14 and Corollary 4.11(i)](https://doi.org/10.1017/S147474802300021X) give the actual imprimitive Hecke value divided by the Betti generator and the Coates–Wiles evaluation \(\delta_{\xi^{-1}}(v_+)\). The reference signed series is an integral unit: \(R\) has a fixed nonzero normalized central value. Conductor at \(p\) is nontrivial, and this place has primitive Euler factor one. Both curves in each pair are ramified at the same old prime support \(2,3,5\). The primitive central value and the BKO numerator therefore have the same Euler factors. In the negative pair the local CM isomorphism uses a square root of \(-2\) in \(K_p\); in the positive pair use \(1/\sqrt[3]{5}\in\mathbf Q_p\). They identify the original Tate lattices, LT parameter \(-p\), and the positive signed summands. With generators transported, the Coates–Wiles maps coincide up to the fixed scaling of the invariant differential and a common choice of compatible Tate basis: under a change of this basis by a local CM unit, the Gal action on the evaluation introduces its group character value and the linear differential scaling. This is immediate also from the finite sums defining the Coates–Wiles evaluation, by reindexing the torsion generator. Arbitrary changes of an **integral signed generator** multiply by the evaluation of a single \(\Lambda^\times\). The two Betti periods have algebraic ratio up to a fixed root of unity by the same global sextic twist. Finally all Yang scalar norms and the relative old theta normalizations are fixed nonzero units outside the fixed exclusions; their algebraicity follows either using the fixed real algebraic old vectors and Gram norms or by calibration at a common nonzero six-divisible positive angular weight, with the already algebraic period ratio. Thus in the compatible labels the comparison is
\[
       \frac{\mathscr L_C(\xi)}{\mathscr L_R(\xi)}
         = U_p\bigl(\xi(\gamma)-1\bigr)
              \left(\frac{\Theta_C(\xi)}{\Theta_R(\xi)}\right)^2,
       \qquad U_p\in\mathcal O[[Y]]^\times .                        \tag{9}
\]
If needed enlarge the fixed unramified coefficient ring to include the fixed scalar. Here \(\Theta_i\) is the actual sum (5) with reduced values (6) in place of the Weyl vectors; the common square-root oscillator norm cancels. This comparison involves no Gauss sum or signed LT period taken individually as a unit.

At \(m=1\), take \(P_\xi=P_v\) with the norm selected by (4). Since \(E\) has full unramified quadratic CM at this good inert prime its \(p\)-divisible formal group is LT for \(-p\), giving \(v_p(t(P_\xi))=1/(p^2-1)\); \(w=t+O(t^2)\) is integral. The norm-one residues generate the tame subgroup of size \(e\) of the first division-field Galois group. Since \(w([u]P)=u\,w(P)\), \(W(P_\xi)\) is fixed by that subgroup. By the Weil pairing the remaining degree-\((p-1)\) field is \(K_p(\mu_p)\), and the valuation of \(W(P_\xi)\) makes it a uniformizer. Now (8) and (9) give (2). For \(2L<p-1\), the term \(g_LW^L\) has strictly smaller valuation than every other term: earlier coefficients are divisible by \(p\), and later ones are integral. Thus \(v_p\mathscr L_C(\xi)=2L/(p-1)<1\). In an integral \(\Lambda\)-series the least index with unit coefficient is the unique term of this value at a primitive \(p\)-th root minus one; nonunit coefficients have valuation at least one in the unramified coefficient ring. This proves (3). With \(\mu=0,\lambda=2L\), the entire usual Selmer corank is bounded by \(\operatorname{ord}_{Y=0}\mathscr L_C\le2L\), as in the [original signed specialization](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md). Rank two, and evenness in the infinite case forcing order at least four, give the stated refinements.

## The full primitive Fourier identity at every level

Fix a norm stratum \(z_0\) in (4), and an extension \(\xi_0\) of its chosen character to \(T\), trivial on \(\mu_e\). Let \(\tau\) correspond to \(\gamma\) in \(T_1\), and write \(N_m=p^{m-1}\). For \(i=C,R\) form the integral polynomial over a finite \(p\)-adic coefficient extension
\[
  Z_i(X)=\sum_{j=0}^{N_m-1}\xi_0(\tau)^j A_i(\tau^jv)\, X^j .
\]
Integral here refers to the individual physical coefficients, including their full reduced-theta phases. For every \(N_m\)-th root \(\zeta\) this specializes to the true sum for the character \(\xi(\tau)=\xi_0(\tau)\zeta\). All these lifts have the same stabilizer and all have the exact full conductor \(2m\). Thus (9) gives the identity
\[
 Z_C(X)^2
   = V_p(\xi_0(\tau)X-1)\,
      \mathscr L_C(\xi_0(\tau)X-1) Z_R(X)^2
           \quad\text{in }\mathcal O_F[X]/(X^{N_m}-1),              \tag{10}
\]
where \(F\) includes the coefficients and \(V_p=(U_p\mathscr L_R)^{-1}\) is a single bounded unit. Inverting the common Artin convention replaces the group variable by its inverse throughout, which preserves its augmentation ideal. The power-series substitution converges in this integral group ring: on reduction \(\xi_0(\tau)X-1\) is nilpotent, so a power belongs to the maximal ideal of the coefficient ring. Over \(F\), evaluation on all roots is injective; all displayed coefficients already lie in the integral group ring, which is free over \(\mathcal O_F\). This proves (10) without integral Fourier inversion or division by \(N_m\). With arbitrary complex row phases the same identity is initially obtained with the conjugate-reversed polynomial in the second slot; the common \(t_*\) relation just proved removes it simultaneously on both sides.

In particular a failure at any one true stratum of
\[
         Z_C(X)^2\in(\xi_0(\tau)X-1)^4
                    \mathcal O_F[X]/(X^{N_m}-1)                    \tag{11}
\]
suffices for finiteness of the original usual primary group. The implication uses the necessary integral factor \(Y^4\mid\mathscr L_C\) in the infinite case, including the comparison unit and the whole reference polynomial. A collection of nonzero finite theta values alone cannot test (11). At the first layer \(L=1\) is an explicit sufficient condition, and (3) computes more of the signed characteristic series when the first nonzero coefficient occurs later. Proving that such a condition succeeds for infinitely many primes on a fixed original curve remains open.