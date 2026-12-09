# R1459 — 第一输出槽的三分选择与两坐标系中不可删的双项恒等式

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-first-coordinate-three-division-selector-and-its-two-complete-ordinary-tensor-rows.md)。以下保留全部证明正文。

# A first-coordinate three-division selector with two complete nonzero tensor components in each system of ordinary coordinates

Use $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, the lattice $\Lambda=\Omega\mathcal O_K$, and the same sufficiently large ordinary split prime and marked chart as in [the two centered conditional logarithms](../notes/2026-12-08-two-centered-conditional-logarithms-of-the-same-positive-mass-three-division-translate.md). Write $R=\Omega/3$, $Q=\Omega/9$, $A_\Lambda=\operatorname{area}(\Lambda)/\pi$. The covariance of the degree-$d$ reduced translation is fixed by
$$
 (\mathcal T_t^d F)(z)=\exp[-d\bar t(z+t/2)/A_\Lambda]F(z+t).
$$
Write $P_i$ for the complete separate sixth-root angular average in variable $i$, $P_\angle$ for the unary average, and $\Pi=P_1P_2$. The measure map is $B=\left(\begin{smallmatrix}1&-2\\2&1\end{smallmatrix}\right)$, with analytic arguments $B^t(z,w)$. Take the original $S$-wave of degree $(72,72)$ and its scalar-five output of degree $(360,360)$. With $G=\sigma(3z)/(3\sigma(z))$, $S=\sigma^2$, it is, up to one common nonzero normalization,
$$
 H=\sum_{g\in\mu_6}\sum_{j=1,2}
 c_j(\mathcal T_{-R}^8G)(3gz)(\mathcal T_R^2S)(6hw),
 \qquad h=-\omega^j g,\quad (c_1,c_2)=(\omega,-\omega^2).
 \tag{1}
$$
Indeed translating the numerator of $G$ by $-3R=-\Omega$ gives the original $U=\sigma(9z)/(9S_{-R}(3z))$ up to one fixed scalar. The reduced exponential cancels the nonconstant part of the period multiplier. This identity is independent of $g$. We can use (1) itself as the common scale.

On the output the known separate projection is
$$
 \Pi B_*H=k_1 b_0\boxtimes a+k_2 b\boxtimes a_0,\qquad k_1k_2\ne0 .
$$
Here $b_0=h_{-20000}(\delta\,\cdot)$, $b=h_{-200}(\delta\,\cdot)$, $a=a_{225}(2\,\cdot)$ and $a_0=a_{22500}(2\,\cdot)$ are the previously marked sections, with $e(b)=e(a)=0$ and $e(b_0)e(a_0)\ne0$. Moreover $P_2B_*H=\Pi B_*H$ before any translate: the full two-variable section is invariant under simultaneous rational sixth-root rotation. Thus applying $P_2$ on the output does not require projecting the first variable after moving it. This is important in using the two independent systems of coordinates.

We apply a character projector using **only the first output coordinate**, then translate by $Q$ in this coordinate. Write $l\in\Lambda$ and $U_l=l/3$. The three-torsion group is the genuine $E[3]$, with its commuting translations in degree 360 and, on the native side, the compatible translations $\mathcal T^{72}_{(U_l,-2U_l)}$. Let
$$
 \langle C,l\rangle=\exp((C\bar l-\bar C l)/A_\Lambda).
$$
Under a consistent orientation of this perfect pairing on $E[3]\times\Lambda/3\Lambda$, the $(g,j)$ summand in (1) has character
$$
 \langle R,gl\rangle\langle 2R,-4hl\rangle
 =\langle \bar g(1+8\bar\omega^{\,j})R,l\rangle
 =\langle \bar g(1-\bar\omega^{\,j})R,l\rangle.                 \tag{2}
$$
For the first numerator and denominator the periods are $3gl,gl$, with the same sigma sign. For the second section the period is $-4hl$ and the squared sign is one. Their center-independent exponentials are removed by the reduced translations. Since $(1-\omega)R$ and $(1-\omega^2)R$ are opposite nonzero $\delta$-division points, all labels fall into just two characters. Call the label of $(1,1)$ the plus choice. Its six terms are $g\in\mu_3,j=1$ and $g\in-\mu_3,j=2$; the minus choice exchanges $1,2$. These labels are actual finite Fourier projections, averaging the operator against the inverse character. In particular we have only used the three-primary part here; the half-periods of the first native degree-eight mother are not being treated as periods.

Denote the resulting raw native section **after** the shift $(Q,-2Q)$ by $g_\pm'$. Then $B_*g_\pm'$ is the corresponding first-coordinate-only operation on $B_*H$. In the native coordinates the first and second new marks of $(g,j)$ before reduction are $(g-1)R$ and $(1-4h)R$. Introduce marked unary measures with the following exact native scales:
$$
 \begin{split}
 s_0&=G(3\,\cdot),& d&=P_\angle[(\mathcal T_R^8G)(3\,\cdot)],\\
 u&=P_\angle[(\mathcal T_R^2S)(6\,\cdot)],&
 v&=P_\angle[(\mathcal T_{(1-\omega)R}^2S)(6\,\cdot)] .
 \end{split}
$$
The curve labels are $-8,-648,324,4$, respectively. In the first slot the six $R$-translates give the marked original $-648$ row, with the opposite mark giving the same average by evenness. The scalar-one $\sigma^2$ mother in the second slot carries the dyadic component of $E_{324}$ and the quinary vacuum. The six independent ternary unit centers in its original $S$-wave give the angular average at $R$, hence the true $E_{324}$ row. Nonzero $\delta$-division instead gives its ternary low-even $E_4$ line, as in [the three ordinary projective periods](../notes/2026-12-08-three-ordinary-projective-periods-and-the-two-ternary-neighbours-of-the-reference-pairs.md). In particular $e(u)e(v)\ne0$: at the origin the individual squared translated sigma values are nonzero and angular averaging leaves the origin value unchanged.

## The two native coefficients and their phases

For fixed sign there are exactly two native product rows:
$$
 \Pi g_\pm'=K_\pm\bigl(s_0\boxtimes u+\omega^2 d\boxtimes v\bigr),
 \qquad K_+=c_1\zeta^{-4},\quad K_-=c_2\zeta^4,\quad
 \zeta=\exp(\delta |R|^2/A_\Lambda)=e^{2\pi i/9}.                  \tag{3}
$$
This equality uses the normalization (1). To verify it, take the plus selector. At $g=\omega,\omega^2$ the first mark is nonzero $\delta$-division, where $G$ has a simple zero and its translate has nontrivial order-three rotation character. Its first angular average is zero. At $g=1$ the first mark is zero. The second mark $1-4h$ in units of $R$ reduces to $1+\omega=-\omega^2$ for $j=1$. For the other three $g=-\omega^b,j=2$, the first marks reduce to unit multiples of $R$. Thus these three have first angular factor $d$. Their second marks reduce to $(1-\omega^{b+2})R$. The term with $b=1$ has second mark zero and its bare $S$ has nontrivial rotation weight two. The two remaining second angular factors are $v$ up to their reduced phases.

Here are the scalar factors in the common coordinates. Composing $\mathcal T_t^d\mathcal T_{t'}^d$ contributes $\exp[d(\bar t t'-\bar t't)/(2A_\Lambda)]$ relative to $\mathcal T_{t+t'}^d$. Changing a mark $T$ to $T+\lambda$ with $\lambda\in\Lambda$ contributes $\exp[d(\bar\lambda T-\bar T\lambda)/(2A_\Lambda)]$ for these mothers with trivial semicharacter. Both are applied before the angular averages. The total composition phase upon adding $(gR,-4hR)$ to $(-R,R)$ in (1) is $\zeta^{4(g-\bar g+h-\bar h)/\delta}$. The unary $G$ is rotation invariant and $S(uz)=u^2S(z)$ for $u\in\mu_6$. Replacing a marked point $T$ in the latter by $uT$ consequently multiplies its angular average by $u^2$. The separately rotated arguments $3gz,6hw$ add no further factor after the averages.

* At $g=1,j=1$, $h=-\omega$. The composition phase is $\zeta^{-4}$. The second mark is $(-\omega^2)R+\omega\Omega$. The rotation multiplier of $S$ is $\omega$ and the period factor is $\omega^{-1}$.
* At $g=-1,j=2$, $h=\omega^2$. The first mark $-2R$ differs from $R$ by a parallel period. The second mark is $(1-\omega^2)R-\omega^2\Omega$. Its rotation multiplier relative to $(1-\omega)R$ is $\omega$ and its period multiplier is $\omega^{-1}$. The complete multiplier is $\zeta^{-4}$.
* At $g=-\omega^2,j=2$, $h=\omega$. The first mark is $\omega R$ and the second is $(1-\omega)R-\omega\Omega$. The composition phase is $\zeta^8$ and the second period factor is $\omega$. This gives $\zeta^8\omega=\zeta^2$.

The sum of the two last multipliers is $-\omega\zeta^{-4}$, so that the two coefficients are $c_1\zeta^{-4}$ and $-c_2\omega\zeta^{-4}$. For the other selector conjugate the roots in these computations. The conjugate second reference direction relative to $(1-\omega)R$ acquires the factor $(-\omega^2)^2=\omega$; the direction $R$ has no such factor. With $c_1,c_2$ exchanged, this gives coefficients $c_2\zeta^4,-c_1\zeta^4$. Their ratio is again $\omega^2$. Thus the two native angular averages are proportional and neither true $d$ term cancels. The raw selected sections are different.

For later use the first-slot conditional holds even before projecting in the second variable. At $g=-1,-\omega,-\omega^2$ both $e$ and $L$ kill the original rotated first marked row if $-648$ is bad. Both functionals are invariant under $\mu_6$. The two nonzero $\delta$-division translates are also killed, and $g=1$ has first factor $s_0$. Consequently
$$ ((L-m(s_0)e)\otimes{\rm Id})g_\pm'=0\qquad(-648\text{ bad}).      \tag{4}
$$

## The first output mark and the unchanged second output condition

In degree 360 the original $b_0,b$ coordinates are $F_i(c_*\delta z/2)$ in the scalar-five real-period normalization. The [scalar-five Weyl formula (7)](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md) sends a rational finite displacement $v_*$ to $-\bar v_*\Omega/8$ in the $F_i(c_*\,\cdot)$ coordinate. Hence the first-coordinate shift $Q$ gives exactly $v_*=4w_0$, where $w_0=\delta/9$. The other old vectors are fixed in this operation. At $2$ the displacement is a multiple of $4$, at $5$ it is integral and all remaining good places are spherical.

Both original low rows at $3$ are the same odd line $f_{-1/3}-f_{1/3}$ up to a fixed scalar, with $f_t=D_t f_0$, $f_0$ the low vacuum. The first-coordinate translations by $l/3$ in (2) are the displacements $4\delta\overline{(l/\Omega)}/3$. Writing $l/\Omega=m+n\delta$ at $3$ this gives the displacement $4n+(4m/3)\delta$. It translates the Schrödinger variable by $4m/3$ and its modulation is trivial on $(1/3)\mathbf Z_3$. The two input functions $\psi_3(\pm5t)\mathbf1_{(1/3)\mathbf Z_3}(t)$ have opposite nontrivial characters for this group: for $m$ a unit the two factors $\psi_3(\pm20m/3)$ are distinct. Thus each selector in (2) selects just one of these two low terms in each first output row. The off-$3$ factors are unchanged, since these displacements are in the prescribed dyadic and odd good stabilizers and in the quinary integral stabilizer. In particular this operation commutes with the second-coordinate projection.

The subsequent shift changes these two possible centers to
$$ w_0(4+\delta)\equiv w_0\omega^2,\qquad
    w_0(4-\delta)\equiv w_0\omega\pmod{\mathcal O_{K,3}}.               \tag{5}
$$
Indeed $w_0\delta=-1/3$, $4+\delta-\omega^2=-3\delta\omega$, and $4-\delta-\omega=3\delta\omega^2$. Every surviving vector has **one unit center on the six-element high orbit**. All Weyl cocycles in this step are fixed roots of unity and do not annihilate a selected single term. In the complete rational sixth-root average its six translates have distinct high labels. With the unchanged factors at $2,5$ the residue character and the uniformizer sign at $3$ are determined by the principal $\omega,-1$ conditions in the norm-one realization. Equivalently one can match each six-element sum directly to the true scalar-five high orbit of [the $225$ row](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md): on the unit orbit the principal-subgroup character is the one of that orbit, and rational rotation determines the six coefficients from the coefficient at the initial center. The low-to-high change here is precisely the one from $25$ to $225$. It multiplies the old Hecke character by the ternary cubic Kummer character of $3$ and the curve coefficient by $9$. At $2$ the rational unit $3$ is a cube, at $5$ it is also a cube in $\mathbf Q_5^\times$, since cubing permutes $\mathbf F_5^\times$ and the resulting simple root lifts by Hensel's lemma, and the infinite splitting stays fixed. The original first two curves themselves have identical splitting at $3$: their ratio in the cubic parameter is $10\equiv1\bmod9$. The quadratic change from $25$ to $-200$ is also trivial locally at $3$, since $-2$ is a square there. This proves that the two new marked first rows have labels $-180000$ and $-1800$, retaining their respective dyadic and quinary data. Their nonzero central values are certified in the [fifty-four-curve calculation](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md). For example the first has label 388800jr1 and $0.969633366006<L(1)<0.969633366007$. The second is 388800ok1.

Fix the actual resulting angularly averaged representatives in the two coordinates, naming the first rows $r_0,r$ respectively. A simultaneous reversal of the selector changes the initial centers in (5) by a rational sixth-root rotation; it only changes the fixed nonzero scales of the corresponding projected rows. In each sign there are nonzero constants $C,D_1$ such that
$$
               \Pi B_*g'_\pm=C\,r_0\boxtimes a+D_1\,r\boxtimes a_0.    \tag{6}
$$
The labels in order are $(-180000,225)$ and $(-1800,22500)$. All physical arguments in the unchanged second sections are those of the original decomposition. Here one first applies $P_2$ to the original $B_*H$, applies the finite projector and shift in the first variable, then takes the first angular average. This ordering avoids passing a first-coordinate angular average through the shift. Before the last first-coordinate average the same two **second factors** are already the unaltered $a,a_0$. Thus badness of $225$ implies the full conditional
$$
 ({\rm Id}\otimes(L-m(a_0)e))B_*g'_\pm=0.                             \tag{7}
$$
Indeed $e(a)=L(a)=0$ then, and the second coordinate of the tested functional is rotation-invariant, so $P_2$ can be inserted before it. There is no requirement that $-200$ be bad for (6) or (7).

## The identity with both rank-two terms

Write $e(\mu)=\int_{\mathbf Z_p}1\,d\mu$, $L(\mu)=\int_{\mathbf Z_p^\times}\log_p x\,d\mu$, $m(s)=L(s)/e(s)$ for nonzero mass, and $c=1-\bar\pi^{-1}$. All displayed unaries are in their marked physical variables, for which the unit mass is $ce(s)$. The projective integral $J$ takes $\log_p(x/y)$ on the two-unit region. Thus $J(s\boxtimes t)=c(L(s)e(t)-e(s)L(t))$ and $N(s\boxtimes t)=J(s\boxtimes t)/(ce(s)e(t))$ for nonzero masses. Since the integrands for these masses and $J$ are separately sixth-root invariant, $\Pi$ can be used for evaluating them in either coordinate system.

Let $A=K_\pm$, $B_1=\omega^2K_\pm$, and let $C,D_1$ be the coefficients in (6) for this same choice of raw section. Its full mass is
$$
   M=e(g'_\pm)=e(B_*g'_\pm)=A e(s_0)e(u)=D_1 e(r)e(a_0)\ne0.
$$
The other native row has zero first mass $e(d)=0$. The other output row has zero second mass $e(a)=0$. Expanding the two projective integrals with these complete tensors gives
$$
 \boxed{\displaystyle
 N(s_0\boxtimes r)-N(u\boxtimes a_0)
 -\frac{J(g'_\pm)-J(B_*g'_\pm)}{cM}
 =-\frac{B_1e(v)}M L(d)-\frac{C e(r_0)}M L(a).}                       \tag{8}
$$
In particular, if $-648$ is bad, a nonzero left-hand side suffices for finiteness of the usual $225$ primary at this prime by the original ordinary comparison. If both are bad it vanishes. This identity involves the $L(d)$ and $L(a)$ of the original marked rank-two periods, and differs from the other marked comparison, whose residual term is the $-200$ first-slot logarithm. Formula (4) has the same native first center as that earlier comparison, while (7) controls the entire **second** output fiber. Equality of the two complete nonzero-mass tensors after $B_*$ is not asserted. Whether their actual projective integrals force a nonzero original rank-two logarithm at infinitely many primes remains open.
