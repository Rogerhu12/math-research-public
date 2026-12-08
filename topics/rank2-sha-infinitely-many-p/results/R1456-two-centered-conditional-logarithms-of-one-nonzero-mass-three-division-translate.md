# R1456 — 同一非零质量三分平移的两个原中心化条件与完整旧投影

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-two-centered-conditional-logarithms-of-the-same-positive-mass-three-division-translate.md)。以下保留全部证明正文。

# Two centered conditional logarithms of the same nonzero-mass three-division translate

Take the equianharmonic curve $E:y^2=x^3+1$, $\delta=\sqrt{-3}$, $\omega=(-1+\delta)/2$, the lattice $\Lambda=\Omega\mathcal O_K$, the physical first variable $z$ and second variable $w$ of the two-graph comparison. The ordinary prime $p=\pi\bar\pi$ is sufficiently large on the original ray $\pi\equiv\bar\pi\equiv1\bmod720$, with $v_p(\pi)=1$, $\alpha=\bar\pi$, in the common chart $z=\Omega_*\log(1+T)$. For a measure in that chart put $e(\mu)=\int_{\mathbf Z_p}1\,d\mu$, $L(\mu)=\int_{\mathbf Z_p^\times}\log_p(x)\,d\mu$ and $m(\mu)=L(\mu)/e(\mu)$ when $e(\mu)\ne0$. These are the full mass, the unit logarithm and their quotient, respectively. Contractions in one variable take values in the whole space of measures in the other variable. Denote the corresponding separate averages under $\mu_6$ by $P_1,P_2$. A bad prime for a curve means here that the usual primary component is infinite.

We use equations (1)–(4) of the [ordinary conditional identities, R1449](R1449-two-conditional-logarithmic-identities-and-noncommuting-distribution-relations.md). Sections denote their ordinary measures wherever a contraction is taken. Put $R=\Omega/3$, $P=\Omega/18$, $G=G_{-8}=\sigma(3z)/(3\sigma(z))$, and $S=\sigma^2$. The two mother sections in the native degree-72 coordinates are $G(3z),S(6w)$. With $U(z)=\sigma(9z)/(9S_{-R}(3z))$ and $V(z)=(\mathcal T_R^2 S)(6z)$ set
$$
 H=\sum_{g\in\mu_6}\sum_{j=1}^2 c_j U(gz)V(h_jw),\qquad h_j=-\omega^j g,\quad (c_1,c_2)=(\omega,-\omega^2).
 \tag{1}
$$
Any fixed nonzero scalar in the definition of either mother is absorbed into the two usual constants. The measure map is $B=\left(\begin{smallmatrix}1&-2\\2&1\end{smallmatrix}\right)$, so that the arguments of $B_*H$ are $B^t(z,w)$. Before translating, $P_1B_*H=P_1P_2B_*H=k_1 b_0\boxtimes a+k_2 b\boxtimes a_0$ with $k_1k_2\ne0$. Here $b_0=h_{-20000}(\delta z)$, $a=a_{225}(2z)$, $b=h_{-200}(\delta z)$, $a_0=a_{22500}(2z)$ in degree 360, with $e(b_0)e(a_0)\ne0$ and $e(a)=e(b)=0$.

## One translate with two different controlled logarithms

Write $H_P=\mathcal T_{(2P,P)}^{72}H$, using the displayed compatible lifts. The quadratic normalization in the reduced translation gives
$$
 B_*H_P=\mathcal T_{(0,P)}^{360}B_*H,\qquad
 P_1B_*H_P=k_1 b_0\boxtimes\mathcal T_P^{360}a
               +k_2 b\boxtimes\mathcal T_P^{360}a_0. \tag{2}
$$
Indeed $B^t(0,P)=(2P,P)$ and $BB^t=5I$. The translation on the right commutes with $P_1$, which suffices. In particular if $-200$ is bad then
$$
 ((L-m(b_0)e)\otimes{\rm Id})B_*H_P=0.
 \tag{3}
$$
This follows by contractive equality of measures in (2), $L(b)=0$, $e(b)=0$ and separate invariance of the first tested functional. It imposes no unit condition in the complementary coordinate. The full mass in (2) is nonzero. To see this one needs $a_{225}(2P)\ne0$. In the degree-90 six-sigma factorization its kernels are those of $3\delta,2\delta,5,2+3\omega,2+3\omega^2$, with $2\delta$ counted twice. The argument $2P$ has order nine, $3(2P)=R$ and $\delta R\ne0$. The first kernel misses it and each remaining norm $12,25,7,7$ has three-part below nine. The nonzero Weyl exponential and the factor $k_1b_0(0)$ complete the assertion.

For the first native variable, its six sections after this translation are nonzero constants times rotations of $(\mathcal T^8_{(g-1)R}G)(3z)$. This follows directly by translating the original $U$: the numerator argument shifts by $9g(2P)\in\Lambda$ and the denominator by $3g(2P)=gR$. Combining the reduced factors gives the total degree $81-9=72$. Equivalently apply the Weyl law to the original translate of $G(3z)$, whose old center is $-R$. The list of underlying marks, in the order $1,\omega,\omega^2,-1,-\omega,-\omega^2$, is
$$
 0,\quad (\omega-1)R,\quad-(\omega-1)R,\quad R,\quad\omega^2R,\quad\omega R.
 \tag{4}
$$
The first gives the normalized rank-zero section $G(3z)$. The next two marks are the nonzero $\delta$-division points. Each is a simple zero of $G$, fixed by $\omega$. The translated section has a one-dimensional rotation character there: rotation fixes the marked translate up to scalar, and its nonzero derivative forces that scalar to be $\omega$. Hence both full mass and unit logarithm vanish by rotation. The final three marks are rotations of the original single center of $U$, so vanish under $e$ and, for bad $-648$, under $L$. The entire other-variable measure can be left untouched in this argument. Consequently
$$
 ((L-m(G(3\cdot))e)\otimes{\rm Id})H_P=0\qquad(-648\text{ bad}).
 \tag{5}
$$
The constants in (3) and (5) concern different rank-zero curves. In the native graph the only full-mass term in the first variable is $g=1$, whose two second-variable centers are $(1-\omega^j)R$, both nonzero $\delta$-division. Equations (2)–(5) apply to a single actual nonzero-mass marked section.

## Exact second-slot character selection

For $Q=q/6\in E[6]$ with $q\in\Lambda$, act first on $H$ by $\mathcal T_{(2Q,Q)}^{72}$, and apply the translate with $P$ only afterwards. All these operators are second-coordinate-only after $B_*$. Let $\langle A,q\rangle=\exp((A\bar q-\bar A q)/A_\Lambda)$, where $A_\Lambda=\operatorname{area}(\Lambda)/\pi$. The scalar of the first operator on the $(g,j)$ summand in (1) is
$$
 \langle R,gq\rangle\,\langle 2R,h_jq\rangle
       =\langle \bar g(1-2\bar\omega^{\,j})R,q\rangle
       =\langle-\bar g\omega^j R,q\rangle.
 \tag{6}
$$
For the first factor the numerator period is $3gq$ and the denominator period is $gq$. Their sigma signs are equal and cancel; the old denominator $-R$ produces $\langle R,gq\rangle$. The second input has period $h_jq$ and squared sign one. Its reduced translate by $R$ produces $\langle 2R,h_jq\rangle$. The center-independent exponentials are exactly those removed by the reduced translation of total degrees 72 on both variables. This gives a character of $E[6]$ independent of the representative $q$, factoring through $q\bmod3\Lambda$. The pairing on $E[3]\times\Lambda/3\Lambda$ is perfect. Reversing both sign conventions in the pairing reverses all labels together.

Project to the character $-\omega R$ by the inverse-character average. Exactly $(g,j)=(1,1),(\omega,2)$ remain. Once translated by $P$ the first mark of the second summand is a nonzero $\delta$-division point. Thus the separate native first angular projection now consists of a single tensor: a nonzero multiple of
$$
     G(3z)\boxtimes (\mathcal T_{(1-\omega)R}^2 S)(-6\omega w).
 \tag{7}
$$
The sign of the mark here uses the original $V(h_j w)$ convention; it can equally be rotated to the argument $6w$ with the corresponding rotated mark. Both displayed factors have nonzero full mass. On the output second coordinate the very same selection on the $a$ factor in (2) selects $u=\omega^2$ in its degree-ten expansion $\sum_{u\in\mu_6}u(\mathcal T_{\bar u R}^{10}h)(-6w)$. Indeed its character is $-10\bar uR=-\bar uR$ and the subsequent translate subtracts $6P=R$ from the mark. Thus it gives a nonzero multiple of $(\mathcal T_{(\omega-1)R}^{10}h)(-6w)$. The true scalar-five low odd row for $E_{25}$ is the difference of the two opposite translates of this odd vacuum; separate angular averaging recovers its low row up to a fixed nonzero constant and the indicated scale. The proof of the degree-ten formula gives $h(\delta R)\ne0$. Choosing the companion selector with $(g,j)=(1,2)$ reverses the two $\delta$-division marks.

The two contractions (3), (5) remain valid on the raw selected and translated section under the same two bad conditions. Formula (7), however, already applied a separate *native* first projection. It does not assert (3) for the one tensor in (7). In fact the two branches before that last projection cannot be separated by operations solely on the second output coordinate. For a single selector one can see this directly: write native Weyl marks $a_g=-\bar gR/3$, $b_h=\bar hR/6$, taking coherent three-primary solutions (two is invertible there). For the above pair the differences are $\Delta a=(1-\omega^2)R/3$, $\Delta b=-(1-\omega^2)R/6$. In output coordinates the second difference is $(2\Delta a+\Delta b)/5=(1-\omega^2)R/10\in E[3]$, absorbed by the same eigencharacter in (6). The two raw terms therefore differ by a nonzero scalar and a translation in the *first* output coordinate; their images under every second-only operator vanish together. For all selectors combined the actual local statement is even simpler. On returning to the scalar-five description the whole three-adic first vector is exactly $f_{-1/3}^{(5)}-f_{1/3}^{(5)}$, independent of every second-slot operation. A solitary native Weyl summand goes to one of the two first center basis vectors and has a nonzero even component. One can detect the even component on the analytic sections: the nine nonzero translates $(\mathcal T_C^8G)(3z)$, $C\in E[3]$, have distinct characters under the $1/3$-period shifts, since eight is prime to three. The nine $(\mathcal T_D^2 S)(6w)$ likewise have distinct characters under $1/6$-period shifts. Their 81 products are independent. The parity operator in the first output coordinate interchanges two genuine distinct marked tensors, and it commutes with every second-variable operator. This is the genuine finite change of variables of [the original two-axis calculation](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md), (3)–(5).

## The two other low projections and their actual curve labels

In the original $S$ input the genuinely odd first-low pairs are $(-20000,225)$ and $(-200,22500)$. Write each pair as the two coefficients $d$ of $y^2=x^3+d$. To complete the three-dimensional first low space take its symmetric line $f_{-1/3}+f_{1/3}$ or its vacuum $f_0$ while keeping the original $S$ wave at the other places before the rational angular projections. The complete products in the two cases have the following curves, with fixed nonzero coefficients in the same common two-variable scale:
$$
 \begin{array}{c|cc}
 \text{first low line}&\text{first product}&\text{second product}\\\hline
 +&(-160,28125)&(-25000,180)\\
 0&(-100000,45)&(-1000,4500).
 \end{array}
 \tag{8}
$$
For the 3-place symmetric overlap at high label $k=1$, the two actual half-pairing phases from the odd calculation are $\omega,\omega^2$, and the $S$-wave contributes $\epsilon(\omega^2)=\omega,\epsilon(\omega)=\omega^2$. The symmetric sum is $\omega^2+\omega=-1$. At $k\mapsto\omega k$ both forward phases change by $\omega^2$ and the high $S$ coefficient by $\omega^2$, so their product changes by $\omega$. At $-k$ one interchanges the two low signs and the high coefficient is even. On the vacuum the only pair is $(-k,k)$, the half-pairings are zero and the coefficient is $\epsilon(k)$. Both full local overlaps are nonzero.

The symmetric low line changes only the sign of the element $-1$ in Yang’s norm-one torus $G_3=K_3^1$ from the odd low line, preserving its cubic on principal units. The torus element acts by the genuine parity operator, a common splitting factor times $f_s\mapsto f_{-s}$. The vacuum changes its cubic from the low $E_{25}$ class to the $E_1$ class. At two the old high waves and the second dyadic basis are as for the true $S$ input and even in both coordinates. Both dyadic components have nonzero coefficient by the actual overlaps at two in R1406. Rational parity in each output variable therefore selects the even-even subspace at five. In the finite five-place wave $\mathbf1_{i+2j=0}$ all three even cubic eigenlines occur once. Each has nonzero overlap with its prescribed opposite partner by the sum-of-squares calculation in the [eight even products](../notes/2026-12-08-the-eight-rank-zero-products-in-the-even-parts-of-the-positive-binary-comparison.md). This accounts for the complete 2/3/5 test and leaves spherical data elsewhere.

Twist both slots by the quadratic character on $G_v=K_v^1$ that takes $z/\bar z$ to $\chi_{5,v}(N_{K_v/\mathbf Q_v}z)$. It is well defined by Hilbert 90 since changing $z$ by a rational scalar changes its norm by a square. For $-1\in G_v$ take the representative $z=\delta$, with $N\delta=3$. At three the unramified quadratic character has $\chi_{5,3}(3)=(3/5)=-1$, and at five the ramified quadratic character likewise has $\chi_{5,5}(3)=-1$. Its pullback at two is trivial because the unramified quadratic extension $K_2$ contains $\sqrt5$. These are precisely the two quadratic parity changes. Consequently on the symmetric line multiply both displayed odd coefficients by $5^3$ and reduce modulo rational sixth powers. This gives the first row of (8). On the first low vacuum change the cubic additionally by $t^{-2},t^2$, $t=5$. The first condition at three is $5/t$ a local cube. The high character is determined by simultaneous covariance. The change at two is trivial since $5$ is a dyadic cube and the unique required remaining cubic at five occurs in its even subspace. This gives the second row. All the coefficients in both output slots have odd five-adic valuation after sixth-power reduction. In particular the pair of rank-one curves with coefficients $-50,100$ belongs to a different local test. The identity of CM characters $\varphi_{-8}\varphi_{-20000}=\varphi_{-50}^2$ arises from opposite cubic twists and leaves these local parities unchanged.

At the center of either even projection every native summand has factor $U(g\cdot0)=0$, since the relevant old center labels in both coordinates are units modulo $\delta$. Thus the two products in each row of (8) have exactly cancelling center contributions. The factors at $-1000,4500,45$ already have certified nonzero primitive central value in the even table, so the original central theta formula proves $L(E_{-100000},1)\ne0$ as well. In the symmetric row $28125$ and $-25000$ have nonzero primitive central values by the [companion-value certificate](../notes/2026-12-08-one-specified-genus-factor-for-both-physical-derivatives-and-four-certified-companion-values.md). It follows that $L(E_{-160},1)\ne0$ if and only if $L(E_{180},1)\ne0$. This argument does not independently certify either member of the latter equivalence.

Finally the unsquared Fourier identity in the two ordinary orientations exchanges $\pi$ with $\bar\pi$ as it replaces a primitive wild character by its inverse. On conductor $p^k$ it retains the scalar $\bar\pi^{-k}\chi(\nu_k)^{-1}\tau(\chi)$. Even for rationally normalized rows, complex conjugation acts on $K$ as well as the character field. Hence that identity gives no single-branch derivative formula for either rank-zero constant in (3), (5). On our ray the unit mass of a row $s$ is $(1-\alpha^{-1})e(s)$; genuine rescaling by a $p$-unit $c$ adds $(1-\alpha^{-1})\log_p c$ to $m(s)$. At positive integral degree $n$ the Euler factor itself is $1-\alpha^{-1}(\pi/\bar\pi)^n$. Before separating the nonunit mass, this last power does not vary analytically across $n=0$. Equations (3) and (5) give two original fiberwise constraints on the same nonzero-mass section. A relation forcing a nonzero logarithmic derivative of one of the original rank-two rows at infinitely many study primes remains open.
