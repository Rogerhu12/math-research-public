# R28 supplement — Uniform ordinary normalization of the two physical moments near the central weight

**已证明的中间结论。** The factorials, CM periods, primitive old spectral denominator and primitive Katz norm in the original Shimizu comparison have bounded losses as the positive weights approach the center. This statement retains the previously specified residual packet. It neither supplies a uniform projection from the whole moving-level space nor proves the original mixed coefficient nonzero.

Fix a sufficiently large split study prime $p$ on the branch $\eta(p)=-1,\chi_5(p)=1$, and put $m=(p-1)p^{h-1}$, $j=m-1$, $k=2m+1$. Retain the two physical positive indices $m$, their original tangents and the reciprocal horizontal twists of [R28](R28-the-two-original-marked-periods-in-one-shimizu-pullback.md). All norms and Petersson projections use the volume convention of the [absolute-norm supplement](R28-supplement-the-dominant-petersson-norm-on-the-full-finite-ray.md). The integral horizontal module and its specified residual packet are those of the [ordinary-projector supplement](R28-supplement-ordinary-factor-and-integral-one-sided-projector.md).

## 1. The real place and the two full moments

Take $\tau=i$ on the square source, and write $y=\operatorname{Im}\tau$ to track the normalization. Set $w=(z-\tau)/(z-\bar\tau)$. The original coordinate $X_x$ for row $x$ is $A_xw$. If $2\pi i f_x(z)\,dz$ is the differential of the based elliptic map, then
$$
 m![w^m]\int_\tau^z2\pi i f_x(z)\,dz
   =(-4\pi y)^m\delta_2^{m-1}f_x(\tau)
   =(-4\pi)^m F_x^{m-1}(g_\tau).                    \tag{1}
$$
Here $\delta_b=(2\pi i)^{-1}(\partial_z+b/(z-\bar z))$ and
$F_x^{m-1}(g_\tau)=y^m\delta_2^{m-1}f_x(\tau)$. To verify (1), differentiate the primitive, substitute $z=(\tau-\bar\tau w)/(1-w)$, and extract $w^{m-1}$ from $(1-w)^{-2}f_x(z(w))$. Induction with the displayed raising operator gives the claimed coefficient. There is exactly one $m!$ per physical jet. The calculation includes the entire pulled-back differential and commutes with each finite right translate.

In BDP (4.4.3), the positive binary plane has its degree-$2m$ harmonic times a Gaussian, giving the weight-$2m+1$ Whittaker vector of $\theta_{r_m\nu}$. On the negative plane use
$$
 L_j(4\pi|v|^2)e^{-2\pi|v|^2},\qquad
 L_j(t)=\sum_{e=0}^j\binom je\frac{(-t)^e}{e!}.
$$
Xue's §2.2, (2.2.5) and Proposition 2.2.5 verify the positive radial argument on the negative quadratic plane. If the argument printed in BDP (4.4.3) is read literally as $4\pi\det(v)<0$, expand $L_j(-t)$ in the $L_i(t)$. Its top coefficient is $(-1)^j$. The terms $i<j$ have diagonal weight $2m-2i\ne2$ and pair to zero with the original weight-two form. Work with its actual weight-two projection. The resulting possible sign is constant on $4\mid m$.

The second binary character $s$ has trivial infinity type. BDP's norm-one Whittaker integral (4.5.2) gives the radial coefficient $y^{1/2}L_j(4\pi y)e^{-2\pi y}$ in the matching additive convention. Since
$$
 \delta_1^j(q^n)=j!(-4\pi y)^{-j}L_j(4\pi ny)q^n,
$$
this vector is $(-4\pi)^j/j!$ times the adelization of $\delta_1^j\theta_s$, with the conjugation appropriate to the negative plane. The forward Shimizu multiplier in BDP Proposition 4.20, (4.4.11), is
$(4\pi)^{j+1}y^{2m}/j!$ times the fixed finite volume and vector constants. Start with the unshifted level vector of that proposition and transfer the prescribed finite translates and linear combinations by equivariance. Both $j!$ factors cancel. The remaining archimedean factor before (1) is $(-1)^j/(4\pi y^{2m})$ times a fixed Haar scalar. The actual classical integrand is $f_A\delta_1^j\theta_s$ with the original outside tests. Moving the $j$ raises to the other lower-weight input gives $(-1)^j$ by integration of the total raise.

Choose the source algebraic differential with period lattice $\Omega_x(\mathbf Z+\tau\mathbf Z)$ and write
$dX_x=a_x\operatorname{KS}(\omega_x^2)$ at the original point. The scalar $a_x$ is nonzero algebraic: the original coordinate $X=T/B$ has nonzero algebraic linear term in an algebraic local parameter and Kodaira–Spencer is algebraic. The Tate differential is $2\pi i\,dz$ on the torus of periods $1,\tau$, and its squared Kodaira–Spencer image is $dq/q=2\pi i\,d\tau$. Therefore
$$
 A_x=a_x\Omega_x^2y/\pi.
$$
The full moments multiply (1) by $C_{p,x}^mA_x^{-m}$, where
$X_x=C_{p,x}\log(q_{\rm ST})$ and the $C_{p,x}$ are units in the chosen ordinary normalization. Conjugate the first row and its period together. The combined varying complex powers are
$\pi^{4m}(\bar\Omega_a^2\Omega_b^2)^{-m}$ times powers of fixed algebraic numbers.

In the absolute norm divided by the Katz period, equations (3) and (4) of the norm supplement, the two factors $\Gamma(2m+1)$ cancel. The varying powers remaining there are
$$
 \pi^{-4m}(\Omega_\infty/\Omega_p)^{4m}
$$
times fixed algebraic bases raised to $m$. The powers of $\pi$ cancel those of the two jets. The source-period ratios to $\Omega_\infty$, including the conjugate period on the first axis, are algebraic: the source elliptic lattices are all Gaussian CM lattices, and an algebraic isogeny pulls their algebraic invariant differentials to algebraic multiples. The ordinary $p$-adic CM period is a unit. Outside a fixed finite set of old primes the combined factor raised to $m$ is a $p$-adic unit.

The singly occurring residual Haar factor is not separately assigned a $p$-adic value. Calibrate it once with these same maps, no moving prime or character, and $m=4$. The registered [fourth-contact theorem](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-fourth-contact-on-the-common-conductor-800-curve.md) proves that both original $[X_x^4]J_x$ are nonzero. Hence the unsquared period is nonzero. The normalized holomorphic projection of the finite sum of old tests is algebraic by the Rankin–Cohen formula below and the normalized primitive-eigenform $q^1$ projection in its characteristic-zero Hecke module. The finite Schwartz preimage may be taken in the algebraic rational structure: finite translates of the primitive vector span the prescribed smooth vector, and solving the finite coordinate system uses algebraic coefficients. Its binary Whittaker coefficients at a specified nonzero norm are finite integrals on compact annuli, with algebraic values and fixed Haar factors. The old period-divided primitive angular value is nonzero by the same positive theta norm. The identity at $m=4$ fixes the remaining common conversion as a quotient of nonzero period-divided $p$-adic quantities.

All varying factorials and period powers have already been displayed; the residual conversion just calibrated is independent of $m,Q$ and the horizontal characters. This calibration is a classical identity on $4\mid m$ and does not require $m=4$ to lie on the selected $p$-weight branch. Fixed old split-place functions of unramified horizontal values remain in the outside test as in the split-local supplement. They are not replaced by their augmentation.

## 2. The actual holomorphic test and its ordinary center

For the forms $f,g$ of weights $2,1$ with the prescribed finite vectors, put
$$
 [f,g]_j=\sum_{e=0}^j(-1)^e
   \binom{j+1}{j-e}\binom je D^ef\,D^{j-e}g,\qquad D=q\,d/dq.
$$
The bracket is unchanged if $D$ is replaced by $\delta$. In pairing against the holomorphic dominant form of weight $2m+1$, each total raise is orthogonal by adjunction to lowering. Moving $e$ raises using Leibniz contributes $(-1)^e$. Vandermonde's identity gives the exact holomorphic projection
$$
 \pi_{\rm hol}(f\delta_1^jg)
       =\frac{[f,g]_j}{\binom{2j+1}{j}}.             \tag{2}
$$
The numerator has integral $q$-coefficients for integral inputs. For $m=(p-1)p^{h-1}$ the denominator is $\tfrac12\binom{2m}{m}$ and has valuation exactly one: addition of $m$ to itself in base $p$ has precisely one carry.

This cost disappears after ordinary projection. For Fourier exponents $a,b$ let $B_j(a,b)$ be the integral polynomial defining the bracket. Substitution $a=-b$ and Vandermonde give
$$
 B_j(a,b)-\binom{2j+1}{j}b^j\in(a+b)\mathbf Z[a,b].
$$
At each coefficient of $U_p^L$, the series in (2) and $fD^jg$ differ by a multiple of $p^{L-1}$, after the fixed coefficient normalizations. Hida's operator $\lim_n U_p^{n!}$ on the common $p$-Iwahori realization gives identical outputs. Furthermore,
$$
 D^{m-1}g\equiv D^{-1}g^{[p]}\pmod {p^h},
 \qquad D^{-1}g^{[p]}=\sum_{p\nmid n}\frac{a_n(g)}nq^n.
$$
For $p$-unit indices this is Fermat lifting; for the remaining positive indices use $m-1\ge h$. The constant term is zero because $g$ is cuspidal. This concerns the genuine ordinary projection; comparison with the tame-level Petersson projector uses the explicit ordinary units of the preceding supplement.

## 3. The old projector has bounded loss near weight one

The unvaried dominant $\theta_{r_0}$ is an irreducible weight-one newform with $p$-regular refinements. Its projective image is Klein four; its quadratic self-twists give $I$, the real field $\mathbf Q(\sqrt{5ab})$ and their imaginary quadratic product. The real field is inert at the selected $p$. Bellaïche–Dimitrov, Theorem 1.1 (Theorem A of the published version), makes the weight map étale at the chosen ordinary point.

At the fixed primitive tame level choose a sufficiently small ordinary weight affinoid about this point. Its module is finite projective over weight; the piece above this point is a single étale CM branch. Its multiplicity is one. Nearby classical weights at least two are dense, ordinary classicality applies, the tame conductor is primitive and fixed, and the selected ordinary eigenform occurs once. Its direct summand has constant rank, hence rank one also at the center. There is no extra generalized weight-one vector on this piece.

Choose an integral linear combination $H$ of finitely many good Hecke operators, and if necessary $U_p$, separating the given point from the other packets of the fixed old weight-one fiber. Write $F_0(k;Z)$ for its characteristic polynomial and $a(k)$ for its eigenvalue on the CM branch. Then
$$
 b(k)=\partial_ZF_0(k;a(k)),\qquad b(1)\ne0.
$$
After shrinking, $v_p b(k)=v_p b(1)$. Ordinary classicality and Eichler–Shimura in the selected sign identify these eigensystems and multiplicities at the positive weights used in the horizontal construction; remove the Eisenstein boundary as before. One may keep the common $p$-Iwahori realization, or obtain the unit root from
$T_p=U_p+\epsilon(p)p^{k-1}/U_p$ on the ordinary part.

At each positive weight apply the integral ordinary projector to R28's finite free horizontal module in its specified residual packet. Its image is a direct summand and commutes with augmentation, by the integral slope projector. Apply the previously constructed polynomial $D_{Q,t}$ on that summand. The residual tame-cover lifting argument still supplies its integral action. The loss $t\,v_p b(k)$ is bounded by a number depending on $p,t$ and independent of $h,Q$.

The fixed old changes of local test can also be retained uniformly. At the unvaried center choose finitely many old translates spanning the fixed-level invariants, and a nonzero minor of their Whittaker evaluations at fixed group elements. The conductor exponents of their local inducing characters are constant near this point. At old split places, the quotient of the two central finite characters cannot equal $|\ |^{\pm1}$, so the invariant-space dimension remains constant. At nonsplit places an unramified anticyclotomic character is trivial. The indicated Whittaker evaluations, also after a fixed Weil transform, are finite integrals on compactly many annuli, with algebraic coefficients depending continuously on weight and the unramified horizontal group elements. The chosen minor at augmentation has bounded valuation near the center. For any fixed augmentation cutoff its inverse is cleared by the finite geometric-series construction used for $D_{Q,t}$. No lower bound for its values at every finite character is needed.

This is a bounded-denominator statement within the specified packet. It does not assert that the same finitely many good Hecke operators isolate that packet from all $Q$-new forms as $Q$ varies. Removing the latter from the whole moving-level space can involve $U_Q$ and Fourier indices divisible by $Q$.

## 4. The absolute norm has bounded loss as well

Let $\mathfrak c_*$ be the primitive conductor of $\eta'|_{G_I}$. On $4\mid m$ the characters $r_m^2=\rho^{-4m}\eta'$ have this same finite conductor. The extra possible omissions in the old norm come from primes where $r_m$ or $I$ is ramified but $r_m^2$ is unramified. At every odd prime $3,5,73,137$, the character $\eta'$ is ramified on $I$; at an inert prime the residue-field norm is surjective. At $2$ the character
$\eta'|_I=(\chi_I\eta')|_I$ is unramified, and has value $+1$ at $1+i$: the character $\chi_I\eta'=\chi_{-150015}$ has odd conductor and value $+1$ at $2$. On the supported weights also $\rho^{-4m}(1+i)=1$. At the norm-side character $\lambda_m=r_m^2/N$ the additional removed factor is $1-1/2=1/2$.

Apply the Katz functional equation at the primitive modulus $\mathfrak c_*$. The characters $\lambda_m$ approach $\lambda_0=\eta'/N$ on this $p$-adic branch. Castella Theorem 2.1.1 gives the functional equation, up to a $p$-adic unit, under
$$
 \chi\longmapsto(\chi^c)^{-1}N^{-1}.
$$
Since $\eta'$ is quadratic and fixed by $c$,
$$
 (\lambda_0^c)^{-1}N^{-1}=\eta'.
$$
The extra dyadic removal is made at the $\lambda_m$ end before this primitive comparison. Deleting the same prime at the finite-character end would instead introduce the zero $1-1$, and is not allowed.

The primitive finite-character Katz value is nonzero by the $p$-adic Kronecker limit formula. Its two multipliers
$1-\eta'(\bar{\mathfrak p})$ and $1-\eta'(\bar{\mathfrak p})/p$
are nonzero because $\eta'(p)=-1$. The projected elliptic unit is nontorsion: the complex Kronecker limit formula identifies its nonzero real logarithm with the first derivative at zero of
$$
 L_I(\eta',s)=L(\eta',s)L(\chi_I\eta',s).
$$
The first factor has a simple zero at zero for its even nontrivial primitive Dirichlet character, and the second, odd factor is nonzero there. The derivative is nonzero. The character projection is quadratic, so after multiplication by an integer it is a genuine algebraic unit. A unit in a finite local field has zero $p$-adic logarithm only if it is torsion, by the injectivity of logarithm on a sufficiently small principal-unit subgroup. Hence the projected unit's logarithm is nonzero at the chosen embedding.

Continuity gives a fixed finite valuation of the primitive old Katz value for all sufficiently large $h$. The modified $p$-Euler terms removed at positive weights are units, as already calculated in the norm supplement: their subtracted terms have valuations $2m$ and $2m-1$. The extra dyadic $1/2$ is a unit, and the two strong-$Q$ Euler factors at augmentation have residue $2$. Consequently $v_pK_{Q,m}(1)$ is bounded independently of $h,Q$. The geometric-series inverse on any fixed augmentation truncation likewise has bounded loss.

The comparison now has the actual test (2), whose ordinary center reads the displayed $D^{-1}$ series, and all the varying factorial, period and old denominator costs are paid. A nonzero mixed fourth coefficient or a reciprocity identification with an independently normalized Beilinson–Flach class is not inferred.

## Sources

- Bertolini–Darmon–Prasanna, *Generalized Heegner cycles and p-adic Rankin L-series*, Duke Math. J. 162 (2013), (4.4.3), Proposition 4.20 (4.4.11) and Proposition 4.24: [author version](https://www.math.mcgill.ca/darmon/pub/Articles/Research/51.BDP1/paper.pdf).
- Hui Xue, *Central values of L-functions over CM fields*, §2.2, (2.2.5) and Proposition 2.2.5: [arXiv:math/0511274](https://arxiv.org/pdf/math/0511274). Only the explicitly proved archimedean computation is used here.
- Joël Bellaïche and Mladen Dimitrov, *On the eigencurve at classical weight 1 points*, Duke Math. J. 165 (2016), 245–266, Theorem A: [arXiv version, Theorem 1.1 and §§6–7](https://arxiv.org/pdf/1301.0712).
- Francesc Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, Theorem 2.1.1, including its precise full-ray interpolation and functional equation: [author version](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf). Here this cites the classical Katz–de Shalit theorem stated there.
- Daniele Casazza and Victor Rotger, *On the elliptic Stark conjecture at primes of multiplicative reduction*, §4, Katz's Kronecker limit formula (4.2): [published text](https://upcommons.upc.edu/server/api/core/bitstreams/abd531b5-7bf4-4e9a-b51c-09cb00c3c1bc/content#page=13). No multiplicative-reduction assertion about either original curve is used.
