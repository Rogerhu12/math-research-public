# Five real waist constraints on the ordinary Newton and parameter-defect particular solutions

**Proved on the selected member, on the negative side.** For the ordinary Newton source $-f_{\delta_*}$ and the ordinary parameter-defect source $s=F_\nu+A Z-Z_r$, respectively, there exist genuine physical particular solutions $k_f,k_s$ on $[0,r_*]$ with zero independent jumps. Each meets all five exact raw waist conditions $(u_1,v_1,u_2,v_2,\Pi v)=0$. Only these five original coordinates of its root Cauchy datum are allowed to vary. With normalized angular measure and the original orthonormal real coordinates, all entries in this table are strict upper bounds.

| Complete norm | Newton | Parameter defect |
|---|---:|---:|
| Euclidean norm of the five free root coordinates | $6.21904\,10^{-8}$ | $.00001361465$ |
| Negative body $L^2(dr;L^2_\phi)$ | $6.878\,10^{-7}$ | $.000152030$ |
| Raw waist $H=k(0)$ | $4.18201\,10^{-8}$ | $.00000915522$ |
| Original primitive $y=b_{\rm waist} I H_1$ | $2.56236\,10^{-9}$ | $.000000560948$ |
| Ordered half-sum $x=\mathcal B^{-1}U_p y$ | $3.473\,10^{-9}$ | $.000000760285$ |
| Target above the 96 coordinates $\|P_{\ge97}x\|_2$ | $3.999\,10^{-10}$ | $.000000087524$ |
| Direct $\|\Theta x\|_2$ | $6.46\,10^{-9}$ | $.00000141410$ |
| Recovered $\|T^{-1}\Theta x\|_2$ | $6.748\,10^{-9}$ | $.00000147708$ |

The two original characteristic density means vanish exactly on each of the resulting negative particular solutions. For every integer $J\ge65536$ the full ordered high target also obeys $\|P_{\ge J}x_f\|_2<1.08319\,10^{-8}/J$ and $\|P_{\ge J}x_s\|_2<2.37130\,10^{-6}/J$.

## Exact choice of the five root coordinates

Let $h$ be the original zero-root, zero-independent-impulse particular solution for either source. Write $N_{\rm body}t$ for the true homogeneous negative solution with the prescribed five coordinates $t$ at $r_*$, all other root coordinates zero, and $N t$ for its ordinary raw waist. Write $P$ for the orthogonal five-coordinate extraction at the waist. [The full five-column receipt](R154-five-actual-negative-root-columns-and-elimination.md) gives $\sigma_{\min}(PN)>.6707159$ and, for $Q$ the complementary projection and $K=QN(PN)^{-1}$, $\|Q-KP\|<1.002591$. Set exactly
$$
 t=-(PN)^{-1}P h(0),\qquad k=h+N_{\rm body}t .
$$
Then $Pk(0)=0$, $\|t\|\le\|h(0)\|/.6707159$ and $\|k(0)\|\le1.002591\|h(0)\|$. The homogeneous response is linear and has the same underlying coefficients and zero jumps. Put $c=.2333968743003$, $R=1/200$, $U=8.22$, $C=6.531704$, and $C_c=1.36$. [NRO.1-2](R149-supplement-ordinary-negative-response-from-the-strong-positive-root.md) bounds an incoming mixed root atom anywhere in $[c,r_*]$ by $C$ in the ordinary state at every subsequent backward point of this window. The [signed complete root estimate](R150-finite-actual-negative-root-signed-damping-and-physical-waist.md) bounds the ordinary state at the one cut $c$ by $C_c$ for every such insertion. The whole strict propagation from $c$ to each $r\le c$ costs $U$. Consequently the full negative-body gain of the homogeneous response to this atom in $H^{1/3}_{\rm odd}\oplus L^2_{\rm even}$ is at most
$$
 G=\sqrt{RC^2+c(UC_c)^2}<5.420515 .
$$
This uses disjoint radial interiors for the two output integrations. Therefore $\|N_{\rm body}t\|\le G\,65^{1/6}\|t\|$. The highest odd input index is $2$, and $65^{1/6}<2.00517476$ by sixth powers.

For Newton the [actual negative body/waist integration](R150-finite-actual-negative-rows-and-two-high-waist-forcings.md) gives the zero-root bounds $1.182196\,10^{-8}$ and $4.171202\,10^{-8}$. For the zero-root parameter defect, take the exact same two full source budgets as [ASQ22.2](R149-supplement-small-true-Theta-reception-of-the-negative-parameter-defect.md), $F=1.307204\,10^{-6}$ on both radial windows jointly, $F_H=1.254870\,10^{-9}$ for the high root remainder already in the stronger units, and $W=7.269$ for the low root angular conversion. For the strict forcing the endpoint gain is $U\sqrt c$ and the negative-body gain is $D_s=cU/\sqrt2$ by the true Volterra estimate in NRO.3. For the root forcing the endpoint gain is $UC_c\sqrt R$ and the negative-body gain is $G\sqrt R$, each from the strong integral, with the correct unit mixed atom. The low root and strict ordinary *inputs* are radially disjoint. Applying their joint square bound $F^2$, and adding the high remainder separately, gives
$$
\begin{aligned}
 \|h_s(0)\| &\le U\sqrt{c+C_c^2RW^2}\,F+UC_c\sqrt R\,F_H<9.131557\,10^{-6},\\
 \|h_s\|_{L^2([0,r_*];L^2_\phi)}
 &\le \sqrt{D_s^2+G^2 R W^2}\,F+G\sqrt R\,F_H<4.051305\,10^{-6}.
\end{aligned}
$$
These new bounds retain the true strict and root pieces of $F_\nu+AZ-Z_r$ and the full high, while setting the independent root and jumps to zero in $h_s$. Substituting this and the homogeneous gain in $k=h+N_{\rm body}t$ proves the first three rows. For every $|\alpha|,|\beta|\le1$, the joint negative body bound is $.000152719$ for $\alpha k_f+\beta k_s$ with all five exact waist conditions.

## Actual means, primitive, and full ordered high targets

The [original strict equations and density readout](R133-supplement-complete-primitive-and-mean-strict-propagation-to-the-waist.md) use the radial scalars $q(r)=\sqrt{-K(r)}$, $m(r)=\langle v(r,\cdot)\rangle$, $n_g(r)=a_{\rm phys}(r)^2/m(r)^2$, and the exact identity $\Pi(n_g T(q)H)=n_g\Pi(T(q)H)$. In particular neither scalar depends on the angular integration variable at the waist. The original unsummed characteristic means equal $n_g(0)(\Pi H_1\pm q(0)\Pi H_2)/\sqrt{2q(0)}$. For $p=\mathcal H^{-1}$ the selected density also preserves each normalized integral, since $\int p'(\theta)\chi_\pm(p(\theta))\,d\theta/(2\pi)=\int\chi_\pm(\phi)\,d\phi/(2\pi)$ on the degree-one circle. Oddness of $H_1$ and $\Pi H_2=0$ give $\langle n_g(H_1\pm q H_2)/\sqrt{2q}\rangle=0$ for the two independent original means. The genuine waist primitive has multiplier $1/(4j)$ on the $j$th orthonormal real pair. Its first two odd modes vanish, hence $\|I H_1\|\le\|H\|/12$. The measured scalar $b_{\rm waist}<.73524954$ from R154 and ASQ22's full bounds $\|U_p\|<1.01601$ and $\|\mathcal B^{-1}\|<1.334$ prove the next two rows, including every output of the density and its inverse.

For the high target put $F=U_p y=p'(y\circ p)$. From ASQ22, $\|p''\|_\infty<.854$, $1/\sqrt{\inf p'}<1.01$ and $\|p'\|_\infty<1.018$. The derivative chain rule and change of variables give
$$
 \|F'\|_2\le d\|H\|_2,\qquad d=.73524954\bigl(.854(1.01)/12+1.02713\bigr),
$$
where $1.018^{3/2}<1.02713$ by squaring. In the original two-sign Toeplitz split of ASQ22.4, the complete output consequently obeys
$$
 \|P_{\ge97}x\|_2\le .002083\|H\|_2+.090036\|x\|_2 .
$$
Indeed the derivative cost is $d/388<.002083$, and the multiplier contribution is $2.51/196+(.491+.008)/8+.06524(.322)/\sqrt2<.090036$. The exact relations $\Theta x=T E_{96}^{a*}x+\Theta P_{\ge97}x$ and $T^{-1}\Theta x= E_{96}^{a*}x+T^{-1}\Theta P_{\ge97}x$ now give the last two rows using $\|T\|<1.51$, $\|\Theta P_{\ge97}\|<3.04$, $\|T^{-1}\|<2.694$. The table applies the formulas before rounding the displayed intermediate bounds.

For $J\ge65536$, use (3)-(4) of the same complete negative-row integration with its cutoff $J/24>2048$. Its two same-sign cases give
$$
 J\|P_{\ge J}x\|_2\le (d/4)\|H\|_2+
 \{2.51(24/92)+.322(6)(.02311)/\sqrt2\}\|x\|_2
 <.25901\|H\|_2
$$
for nonzero $H$, using $\|x\|_2\le1.334(1.01601)(.73524954)\|H\|_2/12$. The zero case follows directly.

## The separate signed strict-parameter test

Retain the actual normalized centre directions of the original [strict parameter pivot](R150-finite-actual-three-signed-physical-columns-and-strict-parameter-pivot.md). Pair the *unchanged* true strict column plus any $\alpha k_f,\beta k_s$ ordinary readouts, $|\alpha|,|\beta|\le1$, with the corresponding direction. The original genuine strict lower bounds are $.00142558$ direct and $.00128068$ recovered. By the last two rows the combined direct projection stays $>.00142415$ and the recovered projection stays $>.00127919$. This is a bound on the specified three affine waist readouts. A global inverse must still enforce the positive-selected graph on the five root coordinates as well as the other root, height, interface, and boundary data. The body bound above is confined to $[0,r_*]$; the positive part of $q_\nu-Z$, the original high inverse feedback, and the coupled inverse-body threshold remain open.
