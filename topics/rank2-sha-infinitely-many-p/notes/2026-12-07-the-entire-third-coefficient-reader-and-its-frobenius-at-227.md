# The entire third-coefficient reader and its Frobenius at 227

Use the positive real radical $d^6=37$ and the three [exact ordered sextic parameters](2026-12-07-exact-radical-coordinates-for-the-original-ordered-real-thirty-seven-isogeny.md). Put $p=227$, the first good prime in the progression $5\bmod222$. With the following convention for the common integral reader, the increasing $d$-coordinates and their complete arithmetic Frobenius are respectively
$$
 W=(78,193,32,101,167,35),\qquad
 \Phi W=(78,11,6,126,134,222)\quad\bmod227 .                        \tag{1}
$$
In particular at this prime both original rank-two readings, at $d$ and $d^3$, are nonzero. There is no scalar $a\in\mathbf F_{p^2}$ and Kummer rotation $g(d)=\epsilon d$, $\epsilon^6=1$, for which $(\Phi W)_{\rm odd}=a(gW)_{\rm odd}$. In fact the ratios at exponents one and three are $-7,-1$, so this identity would give $7=\epsilon^{-2}$, contrary to $7^3\not\equiv1\bmod227$.

## The native normalization

For orders $k=p,2p-1,3p-2$ let $R_1=P_p$, $R_2=\mathcal B_kP_k$ for the middle order and $R_3=\mathcal B_{k+2}\mathcal B_kP_k$ for the last order, exactly as in the [ordered relative recursion](2026-12-07-the-ordered-six-mark-laurent-recurrence-and-the-native-kummer-coordinates.md). Put $R^-=(R(\lambda,e)-R(-\lambda,-e))/2$. Our convention for the common element omits the common old-mark, orbit and factorial factors, all units at this prime:
$$
 W=\frac1{p^2}\left(2\kappa^2 m^p R_1^-
   -\frac{4\kappa}{9\cdot37}m^{2p+1}R_2^-
   +\frac{1}{(9\cdot37)^2}m^{3p+2}R_3^-\right)\bmod p .            \tag{2}
$$
Here $m=M/\lambda$, $e=E\lambda^3$ and $\kappa=6((p-1)/2)\binom{(p-3)/2}{(p-2)/3}$. The factor $6p^2/(3p-1)!$ converting the previous integral reader to $h_{3,j}^{1/p}/C_p^2$ is a $p$-unit since $v_p((3p-1)!)=2$. Likewise $K(0)C_p=-1$ with $K(0)$ a nonzero binomial modulo $p$. The numerical vector in (1) refers to (2), not directly to the two individual $h_{3,j}$.

We compute in $(\mathbf Z/p^3)[\omega]$ with $\omega^2+\omega+1=0$. The marked Hensel root used for $d$ has residue $31+62\omega$. Its six rotations give the values of $W$. At each one take any lift of a sixth root $\lambda$ of $\tau$; the original expression (2) is invariant under the choices. The [standalone certificate](../scripts/check_original_sextic_frobenius_at_227.js) verifies each Hensel equation and checks divisibility by $p^2$ on every branch before dividing. It Fourier-inverts the six results, checks all rational coordinate residues, and verifies $\Phi W$ again by evaluating the $p$th powers on all six branches.

For the horizontal derivatives on $Y^2=X^3+aX+b$, write $D^{2k}X=A_k(X)$, $A_0=X$. Since $D=2Y\partial_X+(3X^2+a)\partial_Y$, one has
$$
 A_{k+1}=4(X^3+aX+b)A_k''+(6X^2+2a)A_k',\qquad
 D^{2k+1}X=2Y A_k'.
$$
Use the actual dimensionless model $u=(\lambda^3+\lambda^{-3}+2)/27$, $a=2u-1/3$, $b=u^2-2u/3+2/27$, and the three ordered points of the preceding recursion. The term at $-R'$ is independent of the dyadic label and its entire Fourier sum is zero. To evaluate $\dot P=\lambda\partial_\lambda P$ and $\ddot P$, substitute $\lambda(1+t+t^2/2)$ throughout the model and its three points modulo $t^3$. For $v=\lambda^3+\lambda^{-3}$, $w=\lambda^{-3}-\lambda^3$, $b_0=v-e$ and $K_e=e^2-2ve+4$, direct differentiation of the transported Serre operation gives
$$
 \begin{aligned}
 \mathcal B_kP&=kb_0P+w\dot P,\\
 \mathcal B_{k+2}\mathcal B_kP
 &=k\big((k+2)b_0^2-3w^2-K_e\big)P
   +w\big((2k+2)b_0-3v\big)\dot P+w^2\ddot P .
 \end{aligned}
$$
This includes the derivative in $e$. It is essential that the full combination (2) be formed before the division by $p^2$. In the script the quadratic ring coefficients are reduced after each operation. Each elementary product and sum is an integer of absolute value below $2^{53}$; in particular the largest product of ring coordinates is below $(227^3)^2$ and a reduced quadratic multiplication has at most three such products. Larger exponents and the binomial factor use exact repeated squaring or integer arithmetic.

## Frobenius on the original marked projector

For $S=D_i+sR$ write the old factor of $e_T$ as $s\omega^{-i}$ times a fixed root of unity. Arithmetic Frobenius exchanges $D_i$ and $D_{-i}$ and raises the old finite coefficient to its $p$th power, so both old operations invert the cubic label. On 37-slopes it sends a Kummer index $k$ to $b-k$ for a base-line-dependent $b$, since it inverts $\mu_6$. For a table of native values $W_k=W(\zeta_6^k d)$, transport at a fixed residue place permutes $W_k$ to $W_{b-k}$. Raising the whole projected sum $\sum_k\zeta_6^{-jk}W_k$ to the $p$th power inverts the Fourier coefficients as well. Reindexing leaves the same $j$-projection up to its base root of unity. Thus the rationality of the original curve and the $p$th-root convention for $h_{3,j}$ each respect the complete character projection; they give no scalar equality of the two different native twists. The endomorphism $\Phi$ of the complete residue algebra instead sends $d$ to $-r/d$ for $r^3=37$ in $\mathbf F_p$. It exchanges components one and five and negates component three. The non-proportionality in (1) directly checks this distinction on the entire original third-coefficient expression.

## Reproducibility

The [Actions run](https://github.com/Rogerhu12/math-research-public/actions/runs/47797015765), job 146553207106, used Node.js v24.22.3 at workflow commit 365b8c7897eec3d0352addd60109762130edfe2e. It completed the calculation at 10:08:09 UTC on 2026-12-07, without arguments. Source SHA-256 is `8643c0893ead8646d1f11871326b23a537b1355446214f8dd4aeac74ac20cc8e`, stdout SHA-256 is `c4bf07c11bb8278ca3f93d7f54eace6bea6824781fe576dc3b0d3aeac5cc7356`. This calculation is at a single prime.

## Checking the fixed arithmetic exclusions at this prime

For clarity the two nonzero entries at this particular prime also meet the arithmetic comparison in [R1231](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md). Here are the exclusions in that proof.

* The discriminants are supported at $2,3,37$. The marked level $222$ is prime to $227$. All primitive points have their prescribed exact order on the special fibre. Their poles are disjoint, all finite weights are units, and all differences between distinct $\mu_6$ point orbits used as simple poles of $G_j$ are units. At $p$ the Néron models are good and the twist isomorphisms scale differentials by powers of the unit $d$. If the earlier smoothed lattice comparison is used one can take $m=223\equiv1\bmod f$ and $227\nmid6m(m-1)N(f)$; the unsmoothed comparison in R1231 uses the same underlying common lattice.
* In the auxiliary distribution argument for $C^2\mathcal L_5=\mathcal L_5$ use $a=112-111\omega$ as in the fixed-conductor proof. Its eigenvalue $\omega^2$ differs from the holomorphic eigenvalue $\bar a$ by $112(1-\omega^2)$ up to sign. This is a unit at $227$; the isogeny degree is also prime to $227$ since $N(a)=112^2+112\cdot111+111^2\equiv 69\bmod227$. Thus $h_{1,5}=c_5^{p^2}$ is a unit. No interpolation polynomial of degree 1296 from the *tagged* earlier problem is needed here.
* The [exact central value](2026-12-07-the-exact-rank-zero-central-value-from-the-same-ordered-thirty-seven-isogenies.md) is $L(E_{37^5},1)/\Omega^+_{37^5}=18$, a $227$-adic unit. [Burungale–Kobayashi–Ota, proof of Corollary 4.11(i)](https://doi.org/10.1017/S147474802300021X), for $p\ge5$ good supersingular, makes the auxiliary Rubin function a unit under exactly this hypothesis. The cyclotomic trivial-character signed interpolation also gives a unit: its elementary Euler factor in the plus normalization is a unit for $p>3$. On each of the three twists the local formal groups are isomorphic by a unit over $K_p$. Thus the first-layer character comparisons in the two directions have unit ratios of their signed local bases by the argument in R1231. The primitive lattice factors consist of the common $f$, the six global units, the twist scalars and the ratio of the lattice generator to the real period. All have valuation zero at $227$; the latter comparison also follows from the explicit period computation of the central-value note.
* All remaining integral normal-basis, finite character separation and quadratic moment arguments in R1231 require $p>5$. Its exact functional equation compares the same lattice and the unit auxiliary group-ring element. The conversion of the strict reader to (2) uses $q-2>3p+2$, $\mu_6$ of order prime to $p$, the integral tame-level expansions from R1235, and the binomial unit $\kappa\equiv179\bmod227$. In particular the auxiliary $1-\xi$ denominators at tame cusps are units and the marked target chart used above is regular by the successful Hensel and inversion checks.

Therefore the two fixed rank-at-least-two curves $y^2=x^3+37$ and $y^2=x^3+37^3$ both have finite **entire usual** $\Sha[227^\infty]$. The finite example also gives a counterexample to the asserted type of scalar proportionality for the full native Frobenius. It supplies one prime for each curve.

## The Frobenius identity for the first whole column

One lower Frobenius identity does hold for the native ordered source. In fact on the entire characteristic-$p$ marked six-point chart, with the dimensionless quotient model of the recursion and its Hasse polynomial $H(\lambda)$, one has
$$
 P_p(\lambda)=\frac43\left(\lambda^p-\frac{H(\lambda)}{\lambda}\right),
 \qquad P_{2p-1}=H P_p,\qquad P_{3p-2}=H^2P_p \quad\bmod p.          \tag{3}
$$
For the first identity the product differentiation rule in characteristic $p$ gives $D^pY/Y=(D\log Y)^p+D^p\log Y$. It follows either by the Bell polynomial (all intermediate multinomial coefficients are divisible by $p$) or by the identity $(D+f)^p=D^p+f^p+D^{p-1}f$ for $f=(DY)/Y$. Also $D^p=H D$ on scalar rational functions. Thus at each of the three old marks $D^p\log Y=H D\log Y-(D\log Y)^p$. The two opposite old cubic averages of $f_1(s_i)=-2-4s_i$ are $-4/(3\lambda)$ and $-4\lambda/3$. Frobenius interchanges the coefficients of these averages, giving (3). The last two equalities follow by applying $D^p=HD$ to $D^{p-1}\log Y$ and $D^{2p-2}\log Y$, which are rational on the marked chart. All of (3) holds before specializing to the 37-kernels.

Write $A_1,A_2,A_3$ for the three geometric columns in (2), including their powers of $m$ and factors $(9\cdot37)^{-(i-1)}$ but excluding $2\kappa^2,-4\kappa,1$. Every normalized quotient at a good inert prime is supersingular and has $H=0$. Since $p$ is odd, the odd projection preserves $\lambda^p$, and (3) gives the full identity
$$
                         A_1=\frac43\Phi(M)\quad\bmod p .
$$
Moreover $B_p=(A_2-\kappa A_1)/p$ is integral. On each quotient in the integral relative marked family this follows by applying the single integral operator $(D^p-H_{\rm source}D)/p$ to the actual scalar $D^{p-1}\log y$, followed by one original source Serre derivative. The pulled-back quotient differential is normalized; its Hasse invariant agrees after reduction with the source Hasse invariant. At the centre $H_{\rm source}=0$ and $\mathscr SH_{\rm source}=\kappa$. The normalized odd projection and transport give precisely the displayed difference. For the two original rank-two characters the second lower gate of R1235, equation (8), gives zero against $B_p$: in that equation $D^{m_k}U=4D^{m_k-1}g_t$ on the entire family, obtained by differentiating the log-divisor identity $D^2U=4Dg_t$. Thus $(B_p)_{\rm odd}$ lies on the same $\Phi(M)_{\rm odd}$ line whenever R1231 applies. The first-column identity and the single-divided lower gate leave the genuine twice-divided reader (2), whose full Frobenius has the values (1).
