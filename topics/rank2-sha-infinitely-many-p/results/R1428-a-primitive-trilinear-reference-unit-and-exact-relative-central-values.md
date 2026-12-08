# R1428 — 原始三线性参考单位与实际两周期的精确相对中心值

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-a-primitive-trilinear-reference-unit-and-the-exact-relative-central-values-of-the-two-physical-periods.md)。以下保留全部证明正文。

# A primitive trilinear reference unit and the exact relative central values of the two physical periods

Let \(i=A,O\) denote respectively the ordered pairs \((225,25),(-1800,-200)\), write \(K=\mathbf Q(\sqrt{-3})\), and let \(\theta\) be the unitary character of \(E_{75}\). Use the two **specified** characters \(\Omega=\Omega_i,\ \Lambda=\Omega_i\epsilon_5|_K\) of [the four certified companion values](../notes/2026-12-08-one-specified-genus-factor-for-both-physical-derivatives-and-four-certified-companion-values.md). Write
\[
 l_\sigma=L_K(1/2,\theta\sigma),\qquad L_\sigma(n)=L_K(1/2,\theta^{2n+1}\sigma).
\]
Write \(\bar\Lambda=\Lambda^c=\Lambda^{-1}\), and use \(\bar\Omega\) similarly. For all sufficiently large inert \(p\), put \(n=t(p+1)\), \(1\le t\le p-3\), and let \([F]_t=\langle F,\Psi_t\rangle/\langle\Psi_t,\Psi_t\rangle\) at the primitive normalized \(\Psi_t=\Theta(\varphi_{75}^{n+1})\). The subscript denotes the physical embedding when reducing algebraic Fourier coefficients. We treat each row separately.

There is a *fixed* pair of primitive unary characters at fixed old dilations such that its single \(x^n\)-harmonic Petersson period \(R_t\) is a \(p\)-unit for **every** such \(t,p\). Both source forms in this period are cuspidal. For this actual period the four triple-product factors are exactly
\[
                 l_\Lambda l_{\bar\Lambda} L_\Lambda(n)L_{\bar\Lambda}(n).
                                                                    \tag{1}
\]
In particular both displayed moving central values are nonzero in the entire interval. For the first row these are the two CM powers of \(E_{28125},E_{3125}\); for the second row they are the powers of \(E_{-225000},E_{-25000}\). Indeed each finite twist has exponent dividing six and \(6\mid n\), so \((\theta\sigma)^{2n+1}=\theta^{2n+1}\sigma\). The fixed low values are the primitive ones in the four-curve certificate, with no auxiliary Euler polynomials.

## Choosing the right and left torus weights of the same definite representation

Use the finite unitary class model of [the single companion projection](../notes/2026-12-08-recovering-the-original-signed-series-from-one-fixed-companion-toric-character.md). With the Hermitian product linear in its first argument, the actual form on \(H'\) is \(f(g)=\langle\tau(g)v,w\rangle\), and \(w\) is fixed by \(\Gamma'=\langle\mu_6,j,\delta_{\rm old}\rangle\) projectively, \(\delta=\sqrt{-3}\). The full old torus, including the uniformizer at 3, lies in \(H'\). The \(\Lambda\)-projection \(w_\Lambda\) for simultaneous multiplication \((x,y)\mapsto(xu,yu)\) is nonzero by the cited certificate and Waldspurger. Its character on the actual old group depends on the reciprocity convention. We specify both characters by their effect on the coordinates. If \(w_\Lambda\) belongs to the character \(\nu\) of that group, left multiplication of \(g=\bar z\) by \(\bar u\) multiplies its matrix coefficient by \(\nu(\bar u)\), since the inner product is conjugate linear in \(w_\Lambda\). This is the simultaneous-coordinate multiplier giving \(\chi\chi'=\Lambda\) in the ideal convention. Let \(v_*\) be the orthogonal projection of \(w\) onto \(\nu^{-1}\); conjugation by the rational \(j\) exchanges these two projections and fixes \(w\). Then
\[
 f_*(g)=\langle\tau(g)v_*,w\rangle,\qquad
 f_*(1)=\|v_*\|^2>0 .                                               \tag{2}
\]
It is in the *same* automorphic copy of \(\pi_{75}\) with the same evaluation map, since \(v_*\in\tau\). We use an algebraic model and an invariant algebraic Hermitian metric (average a fixed one over the finite group); choose the evaluation functional algebraically as in the cited note. All constants and projections in (2) thereby lie in a fixed number field. In particular \(f_*(1)\) is a unit outside a finite set of rational primes, common to every \(t\).

Set \(W_*(z)=-f_*(\bar z)\) on the old-unit norm locus \(D\), zero elsewhere. In its \(\Lambda\)-projection replace \(w\) by \(w_\Lambda\). This projection is a nonzero function: the span of \(\tau(H')v_*\) is all of the irreducible \(\tau\). It is nonzero already on \(H\) since \(H'=\langle\delta_{\rm old}\rangle H\) and \(w_\Lambda\) is fixed by \(\delta_{\rm old}\). The latter assertion follows by applying a torus projector to the \(\delta_{\rm old}\)-fixed evaluation vector. The \(\nu^{-1}\)-projection is likewise \(\delta_{\rm old}\)-fixed. Multiplying \(z=x+jy\) on the left by \(u\) sends \((x,y)\) to \((ux,\bar u y)\) and multiplies the table by \(\nu^{-1}(\bar u)\), since \(g\) is now multiplied on the right by \(\bar u\). Thus we have chosen opposite characters on the **group**, and the resulting ideal characters satisfy
\[
             \chi(\chi')^c=\Lambda^{-1},\qquad \chi\chi'=\Lambda.
                                                                    \tag{3}
\]
This avoids a switch between the right adelic character and the ideal character in the first equality.

All these tables are invariant under the separate global unit rotations in \(x,y\). Indeed the two global \(\mu_6\) torus tuples act trivially on both projected vectors, as they commute with the projectors and fix \(w\); opposite and simultaneous rotations thereby supply the two separate \(\mu_3\)'s. Conjugation by \(\delta_{\rm old}\) supplies the separate sign on \(y\), hence both signs. Fourier expansion on the finite pairs of gcd strata therefore has a nonzero coefficient with both characters trivial on global units, satisfying (3). Those equations give
\[
                    \chi=\chi^c,\qquad \chi'/(\chi')^c=\Lambda^2\ne1.
\]
One way to see the first equality is to conjugate the simultaneous equation and divide it into the first one; the second follows by dividing the two equations directly. On a zero residue stratum a coordinate runs through multiples of the *whole modulus* and its primitive unit character is trivial. This can occur on the \(x\)-side here. The zero stratum in \(y\) cannot occur. Keep the former stratum, including its nonzero integral multiples of the modulus.

For such a nonzero Fourier coefficient use its individual-stratum array and expand its old Euler conditions into primitive-dilation arrays, as in [the single frequency theorem](../notes/2026-12-08-each-individual-old-frequency-and-one-primitive-theta-product-give-the-full-signed-series.md). At least one has
\[
 c_*=\int_D J_*\overline{W_*}/\int_D|W_*|^2\ne0.
\]
Indeed the coefficient times its original Fourier basis element gives the positive numerator \(\operatorname{vol}(S)|A_h|^2\). This decomposes into finitely many such numerators. The removal of a nonconductor ideal condition is the ordinary divisibility identity, also valid on the zero residue class. For example an \(x\)-coordinate unconstrained after \(x=au\) includes \(u=0\) in the finite array. We retain it in defining \(c_*\). For a nonprimitive ideal omitted by \(1-\chi(\mathfrak l)V_{N\mathfrak l}\), the array equality at zero holds with the two values canceled if the trivial primitive character assigns value one there; a genuinely ramified character has extension by zero at that coordinate. Equivalently one can expand indicator functions directly with residual characters on the integral congruence module before forming any theta series. After the expansion select \(J_*\) with \(c_*\ne0\) and retain that array for every \(p,t\). Any common old scalar can be removed, rescaling \(c_*\) and all its periods identically.

The \(\Gamma\)-averaged class function from \(-\mathbf1_DJ_*(z)\) projects by the fixed good Hecke polynomial \(P_{75}\) onto \(c_* f_*\). Indeed (3) puts it on the designated full right torus line after that projection, of multiplicity one; its inner product with \(W_*\) is unchanged by unit averaging. The \(\delta_{\rm old}\) condition includes the full prime-3 character just as above. This proves the same single-frequency formula for the new vector at every finite sphere without a changed good Hecke system.

## First digit of the reference

Define \(R_t=[T_{x^n}(J_*)]_t\) with the undivided normalized harmonic \(T_G(J)=\sum J(x,y)G(x,y)q^{Nx+Ny}\). Put \(r=p-1-t,\ w=(t+2)(p-1)+2\). Form the undivided bracket \(S^x\) with kernel \(K_+(Nx,Ny)\), on \(\mathbf1_DJ_*\), and its integral trace \(T_{p,w} S^x/p\) just as in [the two separately divisible periods](../notes/2026-12-08-the-two-separately-divisible-primitive-trilinear-periods-in-each-physical-second-digit.md). The kernel calculation is unchanged. Modulo \(p\) its input is \((-1)^t\vartheta^r T_{x^n}(\mathbf1_DJ_*)\); the output after \(U\), on primitive generators of norm divisible by \(p^2\), is the constant weight \((-1)^{t+1}\). The other generators have zero contribution. There is no division by a split or nonintegral linear character in this calculation.

For clarity, after the polynomial \(P_{75}\) the complete shell sum of \(J_*\) at \(p^{2+a}m\), \((p,m)=1\), is \(-12c_* a_m(f_0)\) times the sphere of \(f_*\) at distance \(2+a\), including the old output mask. The sign is from \(W_*=-f_*(\bar z)\). Sums on the \((p+1)\)-regular tree of a \(T_p=0\) eigenfunction are zero at odd distance; at even distance \(2s\), \(s\ge1\), they are \(-(p+1)(-p)^{s-1}f_*(1)\). This follows from \(S_2=T_p^2-(p+1)\) and \(S_{j+1}=T_pS_j-pS_{j-1}\) for \(j\ge2\). Thus after reduction the full output is \((-1)^{t+1}12c_* f_*(1)f_0\), \(f_0=f_{75}\), and all further \(p\)-power indices agree. The input gives \((-1)^t(t+1)R_tf_0\) by the actual primitive benchmark \(r_1=1,\ r_{d>1}=0\) of [the weight interval](../notes/2026-12-08-an-interval-of-primitive-cm-petersson-periods-with-one-physical-second-digit.md). Its good projector, simple-pole lift independence and removal of the old output norm mask apply unchanged at this fixed old level. Consequently
\[
                  (t+1)R_t\equiv-12c_*f_*(1)\pmod p.               \tag{4}
\]
The fixed right side is a unit at every sufficiently large prime, and \(t+1\) is a unit throughout the interval.

We always put the harmonic on **\(x\)** in this reference. The actual term at the *integer* \(x=0\) vanishes since \(n>0\), before any derivative or Petersson projection; nonzero multiples lying on the zero residue stratum remain. The primitive character \(\chi=\chi^c\) is multiplied by \(\theta^n\), whose two infinite types are different. Its theta newform is cuspidal, including when \(\chi=1\). The unmodified \(y\)-character \(\chi'\ne(\chi')^c\) gives a cuspidal weight-one theta and its zero term is zero. Thus both unary series used in (4), with their primitive fixed degeneracies, are the true ideal sums over nonzero ideals; the factor six in each comes from the six generators. Neither a weight-one Eisenstein constant nor an omitted finite residue class enters (4). Substituting \(\Omega_*=\Lambda\) in the original four-factor table gives (1), whose nonvanishing follows from (4) and the triple-product formula. This proof of nonvanishing includes local test vectors.

## Comparison at the same old places

Now require \(12\mid n\). This still permits the full interval for \(p\equiv11\bmod12\), and the even \(t\) in it when \(p\equiv5\bmod12\). For the **original** row use the specified left \(\Lambda\) and one actual primitive-dilation array \(J\) with its nonzero projector coefficient \(c(J)\). Define \(A_t,B_t\) using, respectively, \(y^n,\bar x^n\) for row \(A\), or \(x^n,\bar y^n\) for row \(O\). Write \(\sigma_2\) for the rank-two weight, \(\sigma_0\) for the rank-zero weight: these are \((\Omega,\bar\Omega)\) or \((\bar\Omega,\Omega)\), respectively. There is a fixed nonnegative algebraic number \(k(J,J_*)\), independent of \(n,t,p\), such that
\[
\begin{aligned}
 \frac{|A_t|^2}{|R_t|^2}
    &= k(J,J_*)\,\frac{l_{\sigma_0}}{l_\Lambda}
                         \frac{L_{\sigma_2}(n)}{L_{\bar\Lambda}(n)},\\
 \frac{|B_t|^2}{|R_t|^2}
    &= k(J,J_*)\,\frac{l_{\sigma_0}}{l_{\bar\Lambda}}
                         \frac{L_{\sigma_2}(n)}{L_{\Lambda}(n)}.     \tag{5}
\end{aligned}
\]
The same \(k\) appears on the two lines. All denominators are genuinely nonzero by the certificate and (1). We allow \(k=0\); in that case both original terms vanish exactly at these weights. The proof of (4) shows that the analogous fixed local factor of the reference itself is nonzero. It is important to keep the original finite complex scalar of \(J\) in **both** orientations. Any choice to divide it out must be made simultaneously and changes the corresponding \(c(J)\) in the physical formula.

Here are the normalizations in (5). On principal ideals prime to the old conductor, \((a/|a|)^n=\theta^n((a))\). At 2,3,5 the **local unitary** character \(\theta^n\) is trivial if \(12\mid n\). Indeed its finite unit values are sixth roots. Uniformizers 2 and 5 over the two inert places may be taken positive rational and the one over 3 is \(\delta\), with archimedean phase of order four; by the principal-idelic relation the other old unit values contribute only sixth roots, and every good place evaluates a unit. Thus both signs of the high harmonic leave the ordered pair of finite unitary local representations of \(\chi,\chi'\) unchanged. Likewise the target at all three places is the fixed unitary representation of \(E_{75}\). This argument pertains to the complete local characters and includes the prime-3 uniformizer.

Use Collins, *Anticyclotomic p-adic L-functions and Ichino's formula*, §2.1, Theorem 2.1.2 and the classical-vector normalizations immediately preceding it. The formula for primitive newforms of weights \(k,m-k,m\), evaluated at \(f(D_xz)g(D_yz),h(D_hz)\), has factor
\[
 \frac{9(m-2)!(k-1)!(m-k-1)!}
 {\pi^{2m+2}2^{4m-2}D_x^kD_y^{m-k}D_h^m}
       L(f\times g\times\bar h,m-1)\prod_{\ell}\mathcal E_\ell I_\ell^*.
\]
The statement of that classical theorem chooses translations inside the lcm of the primitive levels with no unique strict maximum at a prime. We do not impose those restrictions on the old division conditions. For arbitrary fixed positive \(D_x,D_y\) use instead the adelic formula (Ichino, Theorem 1.1) on the actual translated local newvectors. To pass to the classical product, intersect their stabilizers and use the normalized Petersson measure there. Replacing this common open by a smaller one does not alter the normalized integral (with unnormalized measure it gives only its fixed index). The translate of a unitary vector of weight \(j\) differs from the classical \(F(Dz)\) by a scalar of absolute value \(D^{j/2}\), so the same inverse powers in the displayed squared formula remain. The archimedean integral and the adjoint identities in Collins §2.1 preceding Theorem 2.1.2 depend on the weights and on the *underlying primitive* forms; unitary finite translation preserves their norms. Their unramified local factor is one outside the finitely many ramified or translated places. At all remaining places retain the integral of the actual translated vectors, without using the special test-vector evaluations. This gives precisely the comparison below, allowing any fixed measure-convention multiplier in the old constant; it is the same on our two orientations.

Here \(D_h=1,\ m=n+2,\ \{k,m-k\}=\{1,n+1\}\), the product is supported at ramified or translated finite places, and \(\mathcal E_\ell\) includes the modified adjoint correction. The normalized Petersson measure is compatible on passing to a common level. We divide each squared integral by the same \(\|\Psi_t\|^4\). The lifts of a negative angular monomial use the holomorphic newform obtained by conjugating the *ideal variable* in the high character: at finite places its local representation is \({\rm Ind}(\chi\theta^{-n})\) or \({\rm Ind}(\chi'\theta^{-n})\), with the same normalized newvector at every old place as the positive orientation after the unitary local identification. Its coefficients are the actual relevant ideal sum; no conjugation of the external coefficient of \(J\) is made. The formula applies to weight one since \(m>k>0\); its gamma and factorial product is symmetric in the two lower weights. See [the classical formula](https://arxiv.org/pdf/1612.06948).

More specifically, if \(x=a u,\ y=b v,\ D_x=N(a), D_y=N(b)\), the primitive ideal theta product includes \(6^2\) and the fixed scalar of the array. Its high \(x^n\)-coefficient includes the extra \(a^n\), and the \(\bar x^n\)-coefficient \(\bar a^n\); similarly for \(b\). In the absolute square these factors exactly cancel the \(D_x^n\) or \(D_y^n\) on the high input. Thus the residual classical-dilation factor is \(1/(D_xD_y)\) for either orientation. At each bad place the actual two translates by the original \(D_x,D_y\) remain inside \(I_\ell^*\); no primitive unshifted vector replaces them. The primitivity and normalized first coefficient fix the finite Whittaker vectors. Their unitary matrix coefficients agree for the two orientations because the representations at the three places, the relative translates, and the residue characters are the same. In particular swapping which weight is high does not swap which *finite* vector is assigned \(D_x\). This proves equality of the local products for \(A_t,B_t\), not merely equality of their supports. Apply the same argument to the fixed reference array \(J_*\) at its own two old translations. Its local product is fixed and nonzero by (4). At every other finite place the normalized integral is one, including at the good study prime \(p\). The power change in the original theta factors affects their L-functions there and is kept in the primitive central L-values.

For algebraicity, unitary normalization of the three representations at \(2,3,5\) gives algebraic local parameters: they are finite-character inductions, with possible algebraic root-of-unity uniformizer values, and norms evaluated at rational or half-integral exponents. The target is supercuspidal at each such place. At 2 its depth-zero cuspidal type for \({\rm GL}_2(\mathbf F_2)\) is the sign, up to determinant twist; the unipotent of order two acts nontrivially. At 5 its depth-zero inducing cubic character is regular. At 3 the inducing and conjugate inducing characters differ on cubic wild units, so the ramified-quadratic induction has irreducible Weil parameter. These are the actual local types of the [fixed quotient](../notes/2026-12-08-the-mixed-signed-gross-period-in-the-true-quaternionic-transfer-of-the-rational-curve-with-coefficient-75.md). Hence a target matrix coefficient has compact support modulo center. The translated local trilinear integral is a finite sum of algebraic matrix coefficients with rational Haar volumes: one may pair rational smooth vectors with their duals, normalizing the newvector pairing to one; at each compact open level the admissible vector and dual spaces and these fixed pairings are defined over \(\overline{\mathbf Q}\). The remaining adjoint/Euler factors of Collins are algebraic and nonzero. The archimedean and primitive target factors cancel in the comparison; the absolute squares of the fixed old scalars and the remaining factors \(1/(D_xD_y)\) are algebraic. The local normalized trilinear integral for a vector and its conjugate is nonnegative (it is the squared-absolute-value Hermitian trilinear form up to a positive normalization on a unitary tempered triple, zero if the form or the evaluator vanishes). Thus the ratio of the original and the reference factors is the fixed nonnegative \(k\) in (5). Equivalently one can leave the constant as the ratio of these signed local products; the identities and valuation consequences only require its algebraicity and its equality on the two lines.

Finally the primitive triple L-series in unitary notation factor as follows. The original two products have the factors
\[
 l_{\sigma_0} l_{\bar\Lambda} L_{\sigma_2}(n)L_\Lambda(n),
 \qquad l_{\sigma_0} l_\Lambda L_{\sigma_2}(n)L_{\bar\Lambda}(n)
\]
respectively, from the four choices in the two CM inductions of the earlier period table. The reference has (1). Their archimedean weights and their target norms match exactly; division gives (5). In particular the cross-multiplied identity
\[
   |A_t|^2\,l_\Lambda L_{\bar\Lambda}(n)
       =|B_t|^2\,l_{\bar\Lambda} L_\Lambda(n)                      \tag{6}
\]
holds even when the original rank-two high value or the original old trilinear functional vanishes. Relative conjugation of the two original periods themselves has not been assumed.

## Absolute valuations and the two original second digits

One can put (5) over \(\overline{\mathbf Q}\) without choosing a transcendental value in a \(p\)-adic field. For each of the fixed cubic curves \(C\) let \(d_C\) be its rational coefficient, \(f_C\) its primitive conductor generator in \(K\), and \(\Omega_C\mathcal O_K\) its period lattice for \(dx/(2y)\). Write \(H_C(s)\) for the actual Eisenstein–Kronecker diagonal with its two factorial normalizations as in [the absolute reference valuation](../notes/2026-12-08-the-absolute-supersingular-reference-period-and-all-the-leading-diagonal-digits.md), explicitly
\[
 H_C(s)=6s!(2\pi/\sqrt3)^s(f_C/\Omega_C)^{2s+1}N(f_C)^{-s}
                         L_K(\varphi_C^{2s+1},s+1),\qquad 6\mid s .
\]
The low critical value in this notation is \(l_C=H_C(0)\Omega_C/(6 f_C)\). The ratio of two weight-\(2s+2\) values is algebraic after cancellation of the periods:
\[
 \frac{L_C(s)}{L_D(s)}
 =\frac{H_C(s)}{H_D(s)}
    \left(\frac{\Omega_C}{\Omega_D}\frac{f_D}{f_C}\right)^{2s+1}
      \left(\frac{N(f_C)}{N(f_D)}\right)^s .                       \tag{7}
\]
The period ratio is algebraic and a \(p\)-unit for all large \(p\): over the fixed splitting field the isomorphism between \(y^2=x^3+d_C\) and \(y^2=x^3+d_D\) scales the invariant differential by a sixth root of \(d_D/d_C\); the primitive lattice generator is then unique up to a sixth root of unity. This proof applies also when both old conductors were written with different real or imaginary generators. As all compared quantities have the same \(s\), the two factorial factors of the diagonal and the common \((2\pi/\sqrt3)^s\) introduce no hidden valuation. A rank-zero companion \(C\) here has \(H_C(0)\ne0\) algebraic by the primitive certificate and CM algebraicity, hence a unit away from finitely many primes.

For precision the leading diagonal formula applies to *each* of these finitely many \(j=0\) curves. Its proof uses the same Picard–Fuchs family, \(F_C(0)=H_C(0)\), integrality outside the fixed old conductor, and \(\kappa_C=\binom{(p-1)/2}{(p-2)/3}d_C^{(p+1)/6}\). Changing finitely many fixed old division marks and their finite Hecke character preserves these hypotheses: the section is a sum of the translated reduced zeta values on prime-to-\(p\) étale torsion, with a fixed smoothing multiple \(c\equiv1\) modulo their exponent; its denominator \(c(c-1)\) is a unit outside a fixed set. The deformation equation, and the residual Cartier computation giving \(\kappa_C\), are those for \(y^2=x^3+tx+d_C\) with the same Néron differential. Therefore the proof of (1) of that reference, with \(s=n=t(p+1)\), gives
\[
 H_C(n)\equiv (t!)^2\binom{(p+1)t}t^2\kappa_C^{2t}H_C(0)\pmod p
                    \qquad (1\le t\le p-3).                       \tag{8}
\]
All factors in front of \(H_C(0)\) are units (Lucas: \(\binom{pt+t}{t}\equiv1\)). This is also an independent check of the rank-zero valuations in (5).

Use a primitive array with no arbitrary scalar, or divide all its periods by the same fixed old scalar. The finite character values and \(K\) lie in a fixed cyclotomic field \(E\). The individual ratios \([F]_t\) lie in \(E\): the Fourier input and its high holomorphic conjugate-ideal version are defined there and \(\Psi_t\) has rational Fourier coefficients. In the Hecke decomposition the oldspace coefficients are therefore in \(E\) by Galois equivariance; the scalar read by the primitive pairing is its undilated coefficient by oldspace orthogonality, also for \(J_*\). Take \(p\equiv-1\) modulo a fixed multiple of \(12\) and of the conductor of \(E\). On \(E\) complex conjugation is then the decomposition-group Frobenius, so \(v_{\mathfrak p}(|A_t|^2)=2v_{\mathfrak p}(A_t)\), and similarly for \(B_t,R_t\). This use of an actual decomposition group is necessary. Powers of the fixed conductor generators and period ratios on the right of (7) have zero valuation at every sufficiently large extension of this place. The same holds for a nonzero \(k\). From (4), (5), (7) and (8), whenever \(k\ne0\),
\[
  2v_{\mathfrak p}(A_t)=2v_{\mathfrak p}(B_t)
           =v_{\mathfrak p} H_{E_{\rm rank\,two}}(n),              \tag{9}
\]
where \(+\infty\) is allowed. If \(k=0\), both periods are exactly zero, and (9) is not asserted. Without the cyclotomic progression (5) yields the sum of the valuations at the two conjugate places. It does not identify them individually.

Here there is a further exact check on what the comparison can detect. If the two surviving periods are nonzero, (5) gives
\[
 \frac{|A_t|^2}{|B_t|^2}
       =\frac{L_\Lambda(n)/l_\Lambda}{L_{\bar\Lambda}(n)/l_{\bar\Lambda}} .
\]
After expressing this number by (7), it is congruent to \(1\bmod p\) at every sufficiently large physical inert prime with \(12\mid n\). Indeed the ratio of the two normalized \(H_C(n)/H_C(0)\) is \((d_C/d_D)^{n/3}\bmod p\) by (8). Their true period and conductor factor is
\(\{(\Omega_C/\Omega_D)^2(\bar f_C/f_C)/(\bar f_D/f_D)\}^n\).
All conductor generators can be chosen as products of \(2,5,\delta\), giving \((\bar f/f)^n=1\); changing their generators by sixth roots does not change this power. The sixth power of the period ratio is \(d_D/d_C\); the entire factor is exactly \((d_D/d_C)^{n/3}\), canceling the previous residue. No auxiliary choice of a Gaussian, Eisenstein or ordinary period occurs in this equality.

The physical first moment still uses the *sum* of the two specified second digits, with factor \(\pm(t+1)/(2t c(J))\) in the earlier note. Even when (9) has value two on its right, the two individual units \(A_t/p,B_t/p\) can cancel in that sum. The relative squared norm modulo \(p\) just computed allows this cancellation. The unit reference, the simultaneous high nonvanishing in (1), and the exact individual comparison in (5) therefore leave open the required infinitude for the original usual primary groups.
