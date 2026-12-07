# Full Fourier support and a nontorsion division unit on the native marked slopes

Use the two original conductor markings and the [quadratic-coefficient identity (5)–(6)](2026-12-07-fixed-division-slopes-in-the-quadratic-coefficient-of-the-native-comparison.md). Put $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+1$, $\delta=\sqrt{-3}$, $d=222$, $f=2\delta\cdot37$, $\gamma_T=D\psi_d(T)/d$ and $\xi_T=\gamma_T^2/x_T^{d^2}$. Let $L=K(E[37])$. The prime $2663$ is used once to certify a matrix of **fixed algebraic numbers**; it is independent of the prime at which the logarithms are evaluated.

There is a positive-density conjugacy class of good inert primes $p\equiv-1\bmod222$ on which, with compatible arithmetic Frobenius $\sigma$ and either original $j=1,3$, the genuine full-depth sum
$$
        \Gamma_{j,\sigma}(p)=\sum_{T}e_{j,T}a_T\,\sigma(x_T)
                                      \log_p\sigma(\xi_T)              \tag{1}
$$
is nonzero. All $T$ are the primitive original $f$-marks, $e_{j,T}=-w_j(T)^{-1}$ and $a_T=E_1^*(T)$. This proves nonvanishing for the complete logarithmic sum in the isolated degree-two term. Its appearance in the native marked value is through the residue of $(q-1)\Gamma_{j,\sigma}(p)/(6C_p p d^2)$ in the linked formula (6). The assertion here supplies neither a bound on its valuation nor the value of the other native terms.

## The field and the specialization

The full $E[2\delta]$ is rational over $K$: its dyadic points have $x^3=-1$, and its nonzero $\delta$-torsion points are $(0,\pm1)$. Since $37$ splits in $K$, the $37$-division representation over $K$ lands in $G=(\mathbf F_{37}^\times)^2$. It is onto. At either prime over $37$ the curve has good ordinary reduction, so inertia is trivial on the étale line. The two CM idempotents split the lines. The Weil pairing gives the cyclotomic determinant, whose inertia image over $K_{\mathfrak p}=\mathbf Q_{37}$ is $\mathbf F_{37}^\times$. Thus inertia supplies the whole other factor. Interchanging the two primes gives the remaining factor. This proves $[L:\mathbf Q]=2\cdot36^2=2592$. The torsion and $\gamma_T,\xi_T$ belong to $L$. The canonical coordinate $a_T$ is in $L$ too, as follows by applying $[221]T=-T$ with the rational slope addition law on the vector extension.

Let $\ell=2663$, choose a place of $L$ above $\ell$, and let $\sigma$ be its arithmetic Frobenius. Since $\ell\equiv-1\bmod222$ and the good curve is supersingular there, $\operatorname{Fr}_{\ell^2}=[-\ell]$ is the identity on the actual conductor marks. The unramified local degree of $L$ is two, and $\sigma$ acts there as residue-field conjugation. To impose both the same Frobenius and $p\equiv-1\bmod222$, use the conjugacy class of this actual Frobenius in the normal compositum $L(\mu_{222})$. Chebotarev gives positive density and the desired choice of places. Extra primes dividing fixed denominators may be removed.

## The finite certificate

Run [the integer-only certificate](../scripts/check_fixed_native_division_slope_fourier.py). Elements of $\mathbf F_{\ell^2}$ are recorded by $r+\ell s$ for $r+s i$ with $i^2=-1$. Fix $\omega=3644315$ of order three and $\zeta=1606249$ of order $36$ in this encoding. Multiplication by $\omega$ on $E$ is $(x,y)\mapsto(\omega x,y)$. In that field use
$$
 P=(6470856,6808929),\quad Q=(625571,6806990),\quad T_*=(2,\ell-3).
$$
The script checks $P,Q$ have order $37$ and respective $\omega$-eigenvalues $26,10$, the distinct roots of $z^2+z+1\bmod37$. It checks $T_*$ has order six. The $1296$ representatives
$$
      T_{ij}=T_*+[2^i]P+[2^j]Q,\qquad 0\le i,j<36,
$$
therefore parametrize the ray marks modulo $\mu_6$. Indeed the six units act simply transitively on the primitive $2\delta$ components, and the two independent nonzero $37$ components are then arbitrary. Changing the generator of either line translates the Fourier indices in the input array. The normalized tame character is trivial on global units after the sixfold phase of the full summand is included; choosing the fixed $2\delta$ component changes individual character factors by common nonzero constants.

Compute $u'$ by adding $221$ copies of $(T_{ij},0)$ on the vector extension, whose addition adds the ordinary chord slope to the two $u$-coordinates. Then $a_{T_{ij}}=-u'/222$ because the canonical lift satisfies $[221](T,a_T)=(-T,-a_T)$. No intermediate affine sum needed to evaluate this coordinate is the identity: the inputs have order $222$ and all partial multiples before the last sum are positive and less than $222$. The script forms
$$
 A_{ij}=a_{T_{ij}}\,x(T_{ij})^\ell,\qquad
 \widehat A_{rs}=\sum_{i,j}\zeta^{ri+sj}A_{ij}.
$$
It verifies **all 1296 coefficients are nonzero**, including $\widehat A_{00}=2393$. This is an exact reduction, hence implies nonvanishing of the corresponding Fourier coefficients of the fixed characteristic-zero array $a_T\sigma(x_T)$. On representatives with constant $2\delta$ component the multiplier $e_{j,T}$ is a character of $G$ times a constant, so it only permutes this full support. On restoring the six units each complete summand in (1) is unchanged: $e_{\nu T}=\nu^{-1}e_T$, $a_{\nu T}=\nu^{-1}a_T$, $\sigma(x_{\nu T})=\nu^2\sigma(x_T)$ and $\xi_{\nu T}=\xi_T$. Thus the sum over representatives changes by the factor six.

The certificate also proves directly that the fixed unit is nontorsion. Since $\phi_d=x([d])\psi_d^2$, comparison at $T+z$ gives $\phi_d(T)=\gamma_T^2$. The standard division recurrence gives $\phi_d(T)=-\psi_{d-1}(T)\psi_{d+1}(T)$; both indices are odd so this formula is independent of the even-index sign convention. At $T_{00}$ the certificate obtains
$$
    \bar\xi_{T_{00}}=5395238,\qquad
    \bar\xi_{T_{00}}^{(\ell^2-1)/11}=2072\ne1 .
$$
The reduction has order divisible by $11$. A root of unity in $L$ cannot have order divisible by $11$, since $\mathbf Q(\mu_{11})$ has degree $10$ and $5\nmid2592$. This proves the claim without estimating elliptic units at a complex place.

## The full logarithm

In $\overline{\mathbf Q}[G]$ an element is invertible exactly when all its character values are nonzero. The coefficient array just proved has this property. Moreover $\sigma(\xi_{gT})=(\sigma g\sigma^{-1})\sigma(\xi_T)$; replacing the indexing $g$ by this automorphism of $G$ preserves invertibility. The class of $\sigma(\xi_{T_{00}})$ in $\overline{\mathbf Q}\otimes_{\mathbf Z}L^\times$ is nonzero by the nontorsion certificate. Multiplying it by the specified group-ring unit leaves a nonzero vector. This is exactly the formal logarithmic tensor of (1), up to the nonzero constant for the six unit orbits.

Outside finitely many primes all the fixed numbers $\sigma(\xi_T)$ are local units. For these units a rational relation among their $p$-adic logarithms is precisely a rational multiplicative relation modulo roots of unity. [Brumer's $p$-adic logarithm theorem](https://doi.org/10.1112/S0025579300003703) says that a rationally independent basis of these logarithms is also independent over $\overline{\mathbf Q}$ in the chosen $p$-adic embedding. Applying this to the nonzero tensor proves (1).

For separate fixed-character comparisons the same certificate computes four further determinants. Parametrize the two local sextic factors by exponents $(a,b)=(\pm6,\pm6)$ against the chosen generators. The four columns are $(1,2),(1,6),(1,8),(1,12)$. The rows are the arrays $-A_{ij}\zeta^{j'(ai+bj)}$ for $j'=1,3$, and then their entrywise $\ell$-th powers, all transformed using the same positive Fourier exponent. In lexicographic sign order $(+,+),(+,-),(-,+),(-,-)$ the four determinants are respectively $5015051,265900,4445748,5442527$. This additional finite calculation does not enter the nonvanishing proof of (1).


## Original logarithmic germ and the remaining universal term

For the fixed rational function $f_d=\psi_d^2/x^{d^2}$ put
$$
  \Xi_T(Z)=\frac{f_d(T+Z)}{f_d(Z)},\qquad
  G(P,u)=(u+y/x)^2-1/x^2=(v^2-1)/x^2 .
$$
The local variable $Z$ here is a point of the vector extension near its identity, and elliptic scalars mean its projection. Each $\Xi_T$ is a rational unit at $O$ with value $\xi_T$: $f_d(Z)=d^2 z^2(1+O(z))$, $f_d(T+Z)=d^2\gamma_T^2 z^2/x_T^{d^2}(1+O(z))$ in the elliptic logarithm $z$. Its divisor is
$$
 d^2\big((R)+(-R)-(R-T)-(-R-T)\big),\qquad R=(0,1).
$$
Indeed the common divisor $2\sum_{A\in E[d]}(A)$ cancels under translation by $T$ in the two occurrences of $f_d$. Its full $p$-adic logarithm also has a [fixed expression by translated three-torsion Coleman functions](2026-12-07-the-complete-division-function-quotient-on-the-original-thirty-seven-marks.md) when those primitives are normalized as in the corresponding Coleman calculation.

For the Serre field $\mathscr S$ of [R1236 (14)](../results/R1236-the-relative-primitive-and-the-complete-fixed-vector-extension-source.md) on the actual moving marked family, at its central fibre one has the equality of full rational germs
$$
       \mathscr S\log\Xi_T(Z)=-d^2\big(G(T+Z)-G(Z)\big).             \tag{2}
$$
To prove it retain $H=u^2-x$ on the relative curve. The zeta division identity gives $D\log\psi_d=d[d]^*u-d^2u$. Using $\mathscr S u=-xu-y$, $DH=-2(xu+y)$ and $[\mathscr S,D]=-a\partial_u/3$ on a relative short model with coefficient $a$, obtain
$$
 D\,\mathscr S\log\psi_d =
       D\left(\tfrac12([d]^*H-d^2H)\right).
$$
Both functions inside the derivative also have the same $\partial_u$-derivative, namely $D\log\psi_d$, by $[\partial_u,\mathscr S]=D$. Their difference is therefore a function of the base. This function cancels when taking the translate at $T+Z$ minus the one at $Z$. The $[d]$ terms cancel as well because the **canonical** lift satisfies $[d]T=0$ on the relative vector extension and $\mathscr S$ respects the group law. Finally at $a=0,b=1$, $\mathscr S\log x=2x+2yu/x$. Combining with $H$ proves (2). Equivalently the complete fixed source for the native operator is
$$
        v(T+Z)^2=1+x(T+Z)^2G(Z)
                         -\frac{x(T+Z)^2}{d^2}\mathscr S\log\Xi_T(Z).
                                                                         \tag{3}
$$
In particular the comparison is an identity *before* the high invariant derivatives, with its universal term included. The vertical derivative of $\mathscr S\log\Xi_T$ is $D\log\Xi_T$.

There is an explicit fixed CM formula for that universal term:
$$
              G(P)=-\frac{H(P)+H([\delta]P)}{2}.                     \tag{4}
$$
Indeed $x_\delta=-(x^3+4)/(3x^2)$ and $u_\delta=(3u+2y/x)/\delta$. The former follows from the degree-three quotient by $(0,\pm1)$ on this short curve, normalized by differential $\delta$. For the latter, the vertical coefficient is $\bar\delta=3/\delta$ and $D(3u+2y/x)=3x_\delta$. This gives $D u_\delta=-\delta x_\delta$, with the additive constant fixed by oddness. Direct substitution proves (4). In (3), multiplication by $x(T+Z)^2$ precedes $\widehat L^2\widehat D^{p-4}$. Consequently the nonzero fixed sum (1) at $Z=O$ is not yet an evaluation of that entire differentiated product.

The [public calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/47784849537/job/146512398074) passed on 2026-12-07 at 08:55:26 UTC with Python 3.14.4, workflow commit `73ce69b697ee0f48020a729b1b37a911c168d6f1`. The source SHA-256 was `dd3474ee0d294570e7073a63a2916556cb94aaed314a4af99aa8c2f5c257f18e` and standard-output SHA-256 was `55a35d36e491df0e9c8acfbc18ee6ae198888d4327ebb2945af10e14b5afad28`.
