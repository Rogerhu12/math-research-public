# R1463 — 两个原参考周期之间的范数十六全算子

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-complete-norm-sixteen-operator-on-the-two-reference-periods-of-the-curve-with-coefficient-750.md)。以下保留全部证明正文。

# A norm-sixteen operator on the two reference periods of the curve with coefficient 750

Write $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$ and $E_d:y^2=x^3+d$. Use the split study primes and Hermite lines of [the first-coordinate selector](../notes/2026-12-09-the-first-coordinate-three-division-selector-and-its-two-complete-ordinary-tensor-rows.md). Comparing its formula (8) with [the second-coordinate comparison](../notes/2026-12-08-three-ordinary-projective-periods-and-the-two-ternary-neighbours-of-the-reference-pairs.md) gives among the reference terms the two ordered differences $N(22500,25)$ and $N(-20000,-1800)$. We keep their actual ordinary projective measure. For unaries $s,t$ of nonzero mass its normalization is
$$
 N(s,t)=m(s)-m(t),\qquad m(s)=L(s)/e(s),\qquad c=1-\bar\pi^{-1}.
$$
For the unit indicator $U(t)=1_{\mathbf Z_p^\times}(t)$ and $K_0(t)=U(t)\log_p(t)$ on the projective line, this equals $cI(K_0)/I(U)$. Indeed the two integrals for the primitive projective image of a tensor are $c\,e(s)e(t)N(s,t)$ and $c^2 e(s)e(t)$. This quotient permits a unitary local calculation without identifying the period scales of two different ordered pairs.

Use the definite algebra $B=K+jK$, $j^2=-1$, $jz=\bar z j$, ramified at three and infinity, with order $\mathcal O_K+j\mathcal O_K$. Write $\kappa_u$ for the sextic character in $\phi_d\kappa_u=\phi_{du}$ and $\eta_u=\kappa_u^2$. The two CM factors in the ordered pair
$$
 A=(22500,25),\qquad B_0=(-20000,-1800)
$$
have common product $\phi_{750}^2$. For the first the relative character is $\Omega=\kappa_{30}$. For the second take $\Omega\,\tau\eta_3^{-1}$, with $\tau=\chi_{-2}\circ N$. For example on the first slot the relative coefficient is $30\cdot(-2)^3/3^2=-80/3$; multiplication by $750$ gives $-20000$. Reversing the two slots inverts the relative character. The following are the full cubic and quadratic twists of this rectangle. Brackets give the known ranks from [the fixed curve certificate](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md).
 
| Toric multiplier on $\Omega$ | $1$ | $\eta_3$ | $\eta_3^{-1}$ |
|---|---|---|---|
| $1$ | $(22500,25)$ [0,0] | $(202500,2025)$ [1,1] | $(2500,225)$ [0,2] |
| $\tau$ | $(-180000,-200)$ [0,2] | $(-1620000,-16200)$ [1,1] | $(-20000,-1800)$ [0,0] |

Individual slots are reduced by positive rational sixth powers. Directly the second slot at the last corner is $750/(-80/3)=-225/8$; multiplication by $2^6$ gives $-1800$. The ordinary transfer used here is the full good-Hecke construction for the primitive Hermite image, as in [the fixed Brandt model](../notes/2026-12-08-one-ordinary-brandt-table-at-every-study-prime-and-the-complete-good-hecke-identities-of-the-original-theta-sections.md). Both reference products have nonzero mass and hence nonzero raw table. Their fixed finite toric lines are multiplicity one in the transfer of $\operatorname{AI}_K\phi_{750}$. One can thus use vectors $f_A,f_B$ of norm one in its local restricted tensor product with probability Haar on each compact torus and common spherical reference at all the good places. Write $I_v$ for the split-prime functional in this model. We use $R(g)f(x)=f(xg)$, so $R(g_1)R(g_2)=R(g_1g_2)$. On the projective column in either split old compact picture this is the inverse pullback $R(g)F(z)=J(g^{-1},z)F(g^{-1}z)$ with the normalized principal-series multiplier. For each stripped torus character write $[\chi]$ for its unit vector $F_\chi(z)=\bar\chi(z)$. Then $R(t)[\chi]=\chi(t)[\chi]$ on the compact torus. The coefficient of $[\chi]$ is the integral against $\chi(z)$. The actual removed determinant characters are restored at the indicated places. Both quotients $cI_{f_A}(K_0)/I_{f_A}(U)$ and $cI_{f_B}(K_0)/I_{f_B}(U)$ retain their own physical normalization. All six branches in the table are realized on the specified old types below. For the rank-one pairs one can also see the vanishing of the split-ordinary wild component by the two split Gauss sums as in [the two odd components](../notes/2026-12-09-the-complete-split-ordinary-wild-distributions-of-the-two-rank-one-ternary-components.md).

Set
$$
             y=4+\omega,\qquad h=\delta+j y,\qquad h^2=-16.
$$
At all finite primes away from two $h$ is a maximal-order unit. At the old places three and five its action still has to be used. At the study prime in the slope first-coordinate/second-coordinate convention its action is the root-preserving involution
$$
             H(t)=\frac{\delta t-\bar y}{yt-\delta}.                    \tag{1}
$$
Here the reduction is projectively invertible at $p$. The measure is evaluated on the whole projective line, with zero assigned to the two endpoints by the unit test. Left rational invariance and right spherical invariance away from $2,3,5,p$ give, for the full old translation $h_{\rm old}=(h_2,h_3,h_5)$,
$$
                     I_{R(h_{\rm old})v}(K)=I_v(K\circ H).            \tag{2}
$$
The possible inverse in transporting vertices has the same projective action because $h^2$ is central. The equality first follows on vertex shadows by moving the rational element in each evaluation, including the parent vertex in the ordinary distribution. The preserved root ensures that both depths and their fixed $\bar\pi$ stabilization factors agree. Passage to locally analytic tests gives (2). In particular $K_0\circ H$ carries both the transformed unit domain and the logarithm of the quotient in (1).

## The dyadic compact picture

Removing $\chi_{-2}(\det)$ from the original dyadic representation gives the spherical representation for $E_{16}$. Indeed $750/(16(-2)^3)=-375/64$ is a sixth power in $\mathbf Q_2$ since $-375\equiv1\bmod8$ is a square and every unit is a cube. The relative character of $f_A$ in this picture is $\gamma^2$, represented by $[\gamma^2]$, with $\gamma=\eta_{2,2}$ and $\gamma(\omega)=\omega^{-1}$. The cubic factor can equivalently be computed from $\kappa_{30}$ after removing $\chi_{-2}\circ N$: $30/((-2)^3\,2^4)=-15/64$ is a sixth power at two. Let $T_2=\mathcal O_{K,2}^\times/\mathbf Z_2^\times$ act on the projective line by multiplication. Write its characters as $\chi$, with conductor $n$ the least $n\ge1$ for triviality on $1+2^n\mathcal O_{K,2}$, and $n=0$ for the trivial character. The quotient of level $n\ge1$ has size $3\cdot2^{n-1}$.

Realize $j$ as $z\mapsto r\bar z$ with $r\equiv1+6\omega\bmod32$ and $Nr=-1$. The indicated class has norm $31\equiv-1\bmod32$, and the norm on the unramified principal units lifts this congruence. In the basis $(1,\omega)$ the coordinates of $hz$ for $z=a+b\omega$ are
$$
              (10a+12b,\,25a-10b)\pmod {32}.
$$
For a primitive $z$ let $\nu$ be the common dyadic valuation of $hz$. The balls $\nu\ge j$ ($1\le j\le4$) are the successive reductions of $z_*=10+\omega$ to the corresponding levels; $\nu\le4$ by the elementary divisors $(1,16)$. Outside the last ball, the class after dividing by $2^\nu$ is $\omega$ modulo $2$. The two terminal sons at depth five, represented by $z_*,26+\omega$, have image $\omega^2,1$ respectively. Matrix multiplication gives both residue statements. The unitarized spherical principal-series weight is $(-1)^\nu2^{\nu-2}$. Indeed the ratio of diagonal elementary factors has valuation $4-2\nu$ and the normalized unramified parameter for $a_2(E_{16})=0$ has square $-1$. The determinant twist has value one at $16$.

For the Fourier expansion in the eigenvector basis $[\chi]$, the coefficient is the integral against $\chi$ with probability Haar. A level-$j$ centered ball has character integral $\chi(z_*)/(3\cdot2^{j-1})$ when $n\le j$ and zero otherwise. On the exterior and the first three consecutive shells the weighted values are $\omega^2/4,-\omega^2/2,\omega^2,-2\omega^2$ respectively; on the two terminal sons they are $4\omega,4$. Here $h^{-1}$ and $h$ have the same action, while the source value on the residue class $\omega$ is $\overline{\gamma^2(\omega)}=\omega^2$. Subtracting consecutive ball integrals gives
$$
 D_2(\chi)=
 \begin{cases}
   -\omega^2\,\chi(z_*)/4,&n=1,3,\\
   -\delta\omega^2\,\chi(z_*)/12,&n=5,\\
   0,&\text{otherwise}.
 \end{cases}                                                          \tag{3}
$$
For $n=5$ the two son characters differ by sign and $\omega-1=-\delta\omega^2$. The conductor counts at $1,3,5$ are $2,6,24$ and their squared amplitudes sum to $8/16+24\cdot3/144=1$. The true torus label restores the determinant twist, giving $\tau_2\chi$. In particular the dyadic factor of the targeted second reference is $\chi=\gamma^2\tau_2$. Since $Nz_*=91$ and $\chi_{-2}(91)=1$, this coefficient is $-1/4$.

## The ternary and quinary factors

At three put $X=1-\delta\sim\omega$, $a=1+3\delta$, where $\sim$ permits a central rational scalar. In the multiplicative division model use $U^i=1+\delta^i\mathcal O_{B,3}$. The conductor-five representation is trivial on $U^4$. Its twelve dimensions consist of three lines on each of the four depth-three characters in the orbit of the inducing $J=K_3^\times U^2$-line. These are the explicit conductor-five compact-induction lines as in [the division-algebra calculation](../notes/2026-12-08-two-distance-two-toric-periods-with-a-common-rank-zero-factor-on-noncommuting-apartments.md) and the proof of Proposition 3.9 of [Cai, Shu and Tian](https://arxiv.org/pdf/1408.1733). In detail $J$ stabilizes the real depth-three character of the inducing line, while coset representatives of $U^1/U^2$ modulo the $K_3$-line are the three $G^b$, $G=1+j\delta$, $b=0,1,-1$, $G^3=-8$. The other real parameter is obtained by $j$. The $U^2$-extension is given by the $K$-trace, so a pure $3j\mathcal O_{K,3}$ remainder, after factoring a $K_3$-unit, has character one there. This can also be seen from conjugation by $\delta$, which negates that remainder, and the odd order of $U^2/U^4$. The actual character on $U^3\cap K_3^\times$ is nontrivial: $750=2\cdot3\cdot5^3$, the cubic part of $\kappa_3$ there is $\eta_3^{-1}$, and $\eta_{3,3}(a)=\omega$. The unit character of $\theta_{750,3}$ on $X,a$ is $\omega^{-1},\omega^{-1}$. On $X$ this follows from the principal $\omega$ relation: the $E_1$ local character at three is trivial on $1+\delta\mathcal O_{K,3}$, $\eta_{2,3}(X)=\omega$, and $\eta_{3,3}(X)=1$, since $\eta_3$ is a global character ramified only at three. These use the Kummer convention for $\phi_d$ in both slots.

Choose unit $e_0$ on the inducing line, $e_b=R(G)^b e_0$, $e'_b=R(j)e_b$. The $X$ eigenvalues on $(e_0,e_1,e_{-1})$ are $(\omega^{-1},1,1)$; on the primed triple they are their conjugates. For instance the residual factor in $(G^{-b}XG^b)X^{-1}$ for $b=\pm1$ has $K$-component $1-3\delta$ modulo $U^4$, with a remaining $3j\mathcal O_{K,3}$ component on which the character is trivial. The nontrivial depth-three character distinguishes the two triples. If $\delta e_0=\ell e_0$, then $\ell=\pm1$ and $\delta e_b=\ell e_{-b}$ since $\delta G\delta^{-1}=4G^{-1}$. Also $j$ commutes with $\delta$ projectively. In fact $\ell=+1$. To see the sign use the torus character $\Omega\eta_2^{-1}$ for $(5625,100)$. Its ternary value on $a,X$ is $\omega^{-1},\omega^{-1}$, so it can occur only on $e_0$. Its value on $\delta$ is $-1$: $\Omega_3=\eta_{3,3}^{-1}(\chi_3\circ N)_3$ and $\eta_{2,3}(\delta)=1$ because $\delta^2$ is central. Here any cubic character trivial on the center has trivial value on $\delta$. At the two other old places removing a quadratic determinant twist gives a principal series, whose torus is the regular projective compact picture. At every good finite place the prescribed component is unramified and has the split toric model. At infinity the definite character is trivial on the circle. The individual root numbers for $5625,100$ are $+1,-1$ respectively by the cited certificate and the [strict rank-one calculation](../notes/2026-12-08-the-single-rank-one-pair-in-the-complete-quartic-dyadic-moment-and-its-gaussian-ray.md). Their product is negative. Thus the Tunnell–Saito criterion excludes this character at three on the given definite algebra: an admissible global choice of local distinguished algebras would have product sign positive. It follows that $\ell\ne-1$.

Write $v_\pm=(e_1\pm e_{-1})/\sqrt2$, with the analogous $v'_\pm$. The source component of $f_A$ is $v_-$: $\Omega_3$ has trivial $X$ and negative $\delta$ on the unprimed depth-three block. Let $w=j\delta$ and $H_3=j^{-1}h=y-w$. The elements $G^{-b-1}H_3G^b$ belong to $J$. For $b=0,1,-1$ their respective $K$-components, up to rational scalars, are $y-3,-1+2\delta,y-3$, with remaining $j$-terms in $3\mathcal O_{K,3}$ on removal of a $K$-unit. This is multiplication with $w^2=-3$, $wz=\bar z w$. Now $y-3=-\omega^2$, and $-1+2\delta\sim X^{-1}a^{-1}$ modulo $U^4$. Hence
$$
 R(h)e_b=u_b e'_{b+1},\quad (u_0,u_1,u_{-1})=(\omega,\omega^2,\omega),\qquad
 R(h)v_-=\frac{\omega^2}{2}(v'_+-v'_-)-\frac{\omega}{\sqrt2}e'_0.   \tag{4}
$$
The three ordered labels have $(X,\delta)$ eigenvalues $(1,+1),(1,-1),(\omega,+1)$, respectively. All three have the same new depth-three parameter. This distinguishes the entire compact torus characters, with no unaccounted ternary multiplicity. Their squared norms in (4) sum to one.

At five, removing $\chi_5(\det)$ gives the good spherical representation for $E_6$, since $750=5^3\cdot6$. The untwisted character of the source is $\kappa_{30}^4=\eta_{5,5}^{-1}$: $\chi_5\circ N$ is the quadratic part of $\kappa_{30}$ locally because $6$ is a sixth power in $\mathbf Q_5$. The nontrivial cubic is $\gamma_5$ determined by $\gamma_5(1+\delta)=\omega$, $\gamma_5(\delta)=1$; indeed $1+\delta=-2\omega^2$ and $\eta_{5,5}(\omega)=\omega$. Let $\epsilon_5=\chi_5\circ N$, so $\epsilon_5(\delta)=-1$, $\epsilon_5(1+\delta)=1$. The six classes on the projective residue torus are $(1+\delta)^i\delta^b$ for $i=0,1,2$ and $b=0,1$. With $j=2$ times conjugation modulo five, the matrix of $h$ in the basis $(1,\delta)$ is $\left(\begin{smallmatrix}2&-1\\0&-2\end{smallmatrix}\right)$. Evaluating the source function $F_{\gamma_5}=\bar\gamma_5$ on its images gives the two ordered triples $(1,\omega^{-1},\omega)$ and $(\omega,\omega^{-1},1)$. The full expansion by probability Haar is
$$
 R(h)[\gamma_5]=\tfrac12\{[\gamma_5]+\omega[\gamma_5^{-1}]
                     +[\epsilon_5\gamma_5]-\omega[\epsilon_5\gamma_5^{-1}]\}.
                                                                         \tag{5}
$$
The determinant twist is one at $h$ itself. Each character in (5) must be multiplied by $\epsilon_5$ when reporting its actual projective torus character.

## The 384 summands and the original logarithm

Index the products of (3), (4) and (5) by $i=(\chi,\sigma,b,e)$, where $\sigma$ is one of the three ternary lines, $b=\pm1$ is the cubic exponent at five, and $e=0,1$ is the extra quadratic exponent in (5). Let $C_i$ be their product coefficient and $f_i$ the associated unit vector with identical spherical components elsewhere. Every one of the $32\cdot3\cdot4=384$ products is nonzero. These are mutually orthogonal as local torus vectors. Fix the branch of the rational markings represented by $\omega,\delta$; their study-prime action on the slope is multiplication by $\omega/\bar\omega$ and by $-1$ respectively. Let $\xi_i$ be the character on this six-element group whose values are the products of the three **actual** old characters on these two rational elements. The correct angular projection is
$$
   P_{\xi_i}K(t)=\frac16\sum_{a\in\langle\omega,\delta\rangle/\mathbf Q^\times}
             \bar\xi_i(a)\, K((a/\bar a)t).
$$
Indeed applying the old torus operator $a$ first gives $\xi_i(a)I_{f_i}(K)$, whereas moving the same rational element to the study prime gives $I_{f_i}(K((a/\bar a)t))$. All other finite components away from $p$ are spherical units. The character and its inverse in the projection are fixed by this identity. Consequently
$$
 I_{f_A}(K\circ H)=\sum_{i=1}^{384}C_i I_{f_i}(P_{\xi_i}K).           \tag{6}
$$
Upon summing absolute squares one gets one in the finite unitary representation. Independently, none of these terms can be discarded solely by the CM norm-genus self-twist: $\operatorname{nrd}(h)=16$ is a square at every old place, and each old torus projector commutes with the norm genus. The initial toric line lies in the positive genus, as detected by its nonzero split-prime table. This statement about genus gives no assertion of a nonzero value for each separate logarithmic period.

Here is the full count for the straight test $K_0$. Write $\chi(\omega)=\omega^{-a}$, $a=0,1,-1$. The dyadic actual label $\tau_2\chi$ has $\delta$ value $\chi(\delta)$ since $\chi_{-2}(3)=1$. At five the actual label is $\gamma_5^b\epsilon_5^{1+e}$, with $\omega$ value $\omega^{-b}$ and $\delta$ value $(-1)^{1+e}$. Thus $\xi_i=1$ asks for the ternary eigenvalues
$$
                  X=\omega^{a+b},\qquad \delta=(-1)^{1+e}\chi(\delta). \tag{7}
$$
If $a+b=0\bmod3$ both values of $e$ survive with their unique ternary sign. If $a+b=1\bmod3$ only the sign $+1$ on $e'_0$ survives. Otherwise neither does. So per dyadic $\chi$ the total is one, two or three according as $a=0,1,-1$. The numbers of dyadic characters in the three respective groups are $10,11,11$ by (3): in conductor one there are only $a=1,-1$, once each, and the two higher shells distribute equally among all three. There are exactly $65$ surviving old products, of which $48$ have dyadic conductor five in the indicated normalization. The compatible old data determine actual global finite-order torus characters, since $K$ has class number one, the compact norm-one units have been imposed and the principal $\delta$ fixes the extra uniformizer sign at three. This count addresses the original tame-trivial study test only.

For clarity all 17 lower-conductor products in (7) have rational sextic-twist labels. They can be specified without a genus or a rank prediction. In the following display a simultaneous $\pm$ supplies two pairs. Each entry is obtained by the rational $3$-isogeny $E_d\longrightarrow E_{-27d}$ on each actual factor and a rational sixth-power reduction. This changes neither the Hecke character in the chosen CM type ($-27=\delta^6$) nor the ranks. We retain the original sections for all period integrals.
 
| $(a,b)$ | Ordered elliptic coefficients |
|---|---|
| $(0,1)$ | $(1250,450),\ (-10,-56250)$ |
| $(1,-1)$ | $\pm(25000,1440),\ \pm(200,180000),\ (3125,180),\ (25,22500)$ |
| $(-1,1)$ | $(2500,225),\ (20,28125),\ \pm(20000,1800),\ \pm(160,225000)$ |
| $(-1,-1)$ | $(12500,45),\ (-100000,-360),\ (800,45000)$ |

Here are complete local tests for reproducing the display. Write $\Omega_t=\kappa_t$ for $t=s\,2^u3^25^v$, $s=\pm1$, $0\le u,v<6$. The exponent of $3$ modulo three gives the new real $U^3$ character of (4); changing it by three is equivalent to changing $s$, because $-27$ is a sixth power over $K$. We need $u\equiv-a$ and $v\equiv b\bmod3$: on the rational cube root of unity at two and five the sextic character of the respective uniformizer is $\omega$ and $\omega^{-1}$. The dyadic stripped quadratic character is that of $-2t$ after norm. For odd $u$ it is trivial on units of $K_2$ precisely for $s=-1$ (the allowed square classes then reduce to $1,5$); this requires $a\ne0$ and gives conductor one. The other odd-$u$ choice has conductor two and is absent in (3). For even $u$ either $s$ gives conductor three. The signs of $\Omega_t$ on $\delta$ at two and five are $s(-1)^u$ and $(-1)^v$, respectively: the quadratic character is $(t,N\delta)_v=(t,3)_v$. At three the product is $s(-1)^{u+v}$, which must be positive when $a+b=1$ by (7). When $a+b=0$ both signs occur. At all the other places the unramified finite test is unchanged. Thus each of the 17 entries realizes the specified full old character. Distinctness also follows from the resulting local labels. Explicitly the two coefficients in the table are
$$
 -s\,2^{(1+u)\bmod6}5^{(3+v)\bmod6},\qquad
 -9s\,2^{(1-u)\bmod6}5^{(3-v)\bmod6}.
$$
These expressions result by applying the stated isogeny to $750t,750/t$. The other $48$ products have a stripped dyadic character genuinely of conductor five. Such a dyadic label cannot come from a rational sextic parameter: its cubic part is tame and the quadratic characters induced from $\mathbf Q_2$ have conductor at most three, including after the fixed determinant twist. In the untwisted compact picture the norm from the unramified quadratic sends $1+8\mathcal O_{K,2}$ into $1+8\mathbf Z_2$.

Three specializations explain how the arithmetic readings enter (6). Choose $f_B$ on the unit line $\tau_2\gamma^2$ in the stripped dyadic basis, with $v'_-$ at three and $\gamma_5$ at five. This is the $( -20000,-1800)$ character on restoring the twists. Equations (3)–(5) give its coefficient
$$
             C_B=(-1/4)(-\omega^2/2)(1/2)=\omega^2/16.                \tag{8}
$$
The reverse of the original pair has an absolute normalization available without comparing any period. In fact $f_{A,\mathrm{rev}}=R(j_{\rm old})f_A$: at two $r\equiv1\bmod2$ in $j=r\,\mathrm{conj}$, so $j$ sends $\gamma^2$ to $\gamma$, with no phase. At three it sends $v_-$ to $v'_-$ by definition. At five it sends $\gamma_5$ to $\gamma_5^{-1}$ with scalar one since $j=2\,\mathrm{conj}$ in the residue model. The two removed determinant characters have value one at $\operatorname{nrd}j=1$. The coefficient is
$$
      C_{A,\mathrm{rev}}=(-\omega/4)(-\omega^2/2)(\omega/2)=\omega/16. \tag{9}
$$
The matrix $j$ is maximal integral at all places and acts by $-1/t$ at the study prime. Consequently
$$
 I_{f_{A,\mathrm{rev}}}(K_0)=-I_{f_A}(K_0),\qquad
 I_{f_{A,\mathrm{rev}}}(U)=I_{f_A}(U).
$$
The other two physical rank-two columns which actually occur here are $(2500,225)$ and $(-200,-180000)$ in their displayed orders. They have the same ternary sign as the two just considered. In (3) their stripped dyadic characters are $\gamma^2$ and $\tau_2\gamma$, respectively; $Nz_*=91$ has trivial $\chi_{-2}$ value. Thus the two coefficients are $\omega^2/16$ and $\omega/16$ in this unitary convention. These lines give zero at $K_0$ when the corresponding rank-two curve is bad: the companion has nonzero mass and the original bad row has both zero mass and zero logarithm. This uses multiplicity one for the full toric line, not equality of the projected unary sections from their two different physical sources. We give the nonzero calibration on the actual split study tree, even if its first derivative vanishes. For the $-200$ row use its six-divisible positive moments in [the fixed positive diagonals](../notes/2026-12-08-two-fixed-jet-determinants-of-the-cubic-packet-and-every-positive-even-diagonal.md). For $225$ the following one fixed ordinary prime suffices. On $E_1$ at seven take the integral ordinary sigma function in $t=-x/y$. The equality of its Lie germ with $\sigma(z)$ follows by the order-three automorphism and uniqueness, as in [the all-ordinary-prime proof](../notes/2026-12-08-the-same-fixed-hermite-determinants-at-both-reduction-types.md). The integral polynomial formula $s_{225}=\sigma^{90}P_{225}(x^3)$, $\deg P_{225}=14$, gives an integral germ over $\mathcal O_7$: $\sigma/t$ and $t^2 x$ are integral units. Its [initial term](../notes/2026-12-08-actions-certificate-for-the-degree-ninety-sigma-section-and-three-physical-first-digits.md) is $35z^6$. Under the ordinary formal multiplicative coordinate this is the Amice transform of a bounded integral measure $\mu$ with $\int x^n=\Omega_7^n s_{225}^{(n)}(0)$ for a unit $\Omega_7$. Its sixth moment has valuation one, while the $7\mathbf Z_7$ part has valuation at least six. Since the Teichmüller character has order six, $V(n)=\int_{\mathbf Z_7^\times}\langle x\rangle^n\,d\mu(x)$ is a nonzero analytic function of $n\in\mathbf Z_7$, witnessed by $V(6)\ne0$. Take $n_i=6(p-1)(7p)^i$. For sufficiently large $i$, $v_7 V(n_i)=O(i)$ by its finite order at zero; the omitted nonunit integral has valuation at least $n_i$. Hence $s_{225}^{(n_i)}(0)\ne0$. Replacing $s_{225}(z)$ by the true fixed scalar times $s_{225}(2z)$ does not change nonvanishing. At the study prime, the positive unit moment at $n_i$ uses the nonzero multiplier $1-\bar\pi^{-1}(\pi/\bar\pi)^{n_i}$, and the complementary rank-zero unit moments at $-n_i$ tend to $c e(R)\ne0$. Taking the orientation of the projective moment that places $n_i$ on the rank-two row gives a nonzero value. This argument requires no extension of that nonunit Euler power to $n=0$.

In particular the honest straight equation, with $A,\mathrm{rev}$ and $B$ removed from its right-hand sum, is
$$
 I_{f_A}(K_0\circ H)+\frac{\omega I_{f_A}(U)}{16c}N(22500,25)
  =\frac{\omega^2 I_{f_B}(U)}{16c}N(-20000,-1800)
     +\sum_{\substack{\xi_i=1\\i\ne A,\mathrm{rev}, B}} C_i I_{f_i}(K_0).
                                                                         \tag{10}
$$
There are 63 summands in the last expression, including the two rank-two columns just identified and all 48 higher-conductor products. The mass constants are separately nonzero, each for its own line. The other application of the same involution is
$$
              I_{f_A}(K_0)=\sum_{i=1}^{384}C_i
                            I_{f_i}(P_{\xi_i}(K_0\circ H)).             \tag{11}
$$
Equation (11) has all 384 summands before integration. In (1), $y,\bar y$ and $\delta$ are nonzero, so the transformation does not normalize the diagonal torus. One cannot pass from the straight equation to (11) by keeping just its 65 terms. The unit masses in (10) likewise do not determine any of the logarithmic integrals in (11).

One further unitary check uses the span of the two reference lines $f_A,f_B$. The operator $R(h_{\rm old})$ has square one and is self-adjoint. The two ternary $U^3$ eigencharacters are distinct and are exchanged by $h$; hence its two diagonal coefficients on these lines both vanish. Its compression to their ordered span has off-diagonal coefficients $\omega^2/16$ and $\omega/16$, interchanged by adjunction. In particular each translated vector has squared norm $255/256$ in the orthogonal complement. Neither the involution nor the nonzero local overlap identifies $N(22500,25)$ and $N(-20000,-1800)$. Further arithmetic information on the complementary periods or their combination with the transported logarithm is needed for an unconditional conclusion about the original Tate–Shafarevich groups.

**Correction of the compact-picture phase.** The first revision expanded the functions $\chi(z)$ in the two split old pictures while assigning them the eigencharacters $\chi$. For the right action on projective columns these functions have eigencharacters $\bar\chi$. In (3) and (5) the dyadic and quinary coefficients are therefore conjugated relative to that revision; the ternary induced basis in (4) already used the right action. In particular the absolute reverse-pair coefficient in (9) and its occurrence in (10) are $\omega/16$. The coefficient $\omega^2/16$ in (8), the lists of full torus characters and the study-prime transport (2) and (11) retain the displayed values.
