# R1155. A unit-speed neutral axis on the actual R1152 sphere gives two exact metric rows, a uniform third-row bound, and a macroscopic signed tube

We keep the *same* R1152 marked sphere and the metric $g_*=F_0^*\langle\, ,\,\rangle$ from its complete zero position. We change the entire positive-phase Cartesian family, including the second surface jet and the terminal cap poses. The true relative Gram supremum over the closed material domain and every phase is now below $.394$, compared with the R1152 carrier's rigorous lower bound $>.54$. On the side both angular entries (angular-angular and angular-radial) equal the prescribed entries exactly, and the whole metric on the two end caps is unchanged. Every pair of original points has nonincreasing Euclidean chord relative to the original state. At *every* phase the new whole signed normal product reaches $.94$ while $D_0<8.65$. The terminal held-frame Hausdorff distance exceeds $1.75>.2D_0$. The finite residual is still large; we exhibit a value above $.38$ on this same field. The fixed-metric approximation required by the README remains open.

The reconstruction is **scripts/resume_20261130/r1155_unit_speed_neutral_axis.py**, 5429 bytes, Git 79c3ab8a3652c6fcaccb58833c9d1dbbe1d76194. The axis has exactly unit speed on its neutral material rail. Exact finite piecewise polynomial primitives and the inverse of one strictly increasing polynomial clock suffice. No spline derivative independent of the position is used.

## 1. Rewriting the original exterior wall

Recall the actual zero input of R1152. Its core side with $|z|\le3.13$ is $(c+(b+e)n,z)$, where $n=(\cos a,\sin a)$, $c=hn+h'T$, $b=.20$, $e=.016\sin^6[(\pi/2.04)(z+3.06)]$ on $|z|\le3.06$ and zero outside, and $T=(-\sin a,\cos a)$. The support $h$ is the sum of the two ellipse supports with semiaxes $(1,.001)$ and $(.0005,.020)$. The whole reference is the exterior normal parallel of radius $R=.95$ of that core, with two rounded actual lips and flat Cartesian faces. Every quantity involving $z$ in the next display uses the original core marking. Set $p=e'$ and define
$$
 \zeta=z-Rp/\sqrt{1+p^2},\qquad
 f(\zeta)=e+R[(1+p^2)^{-1/2}-1].
 \tag{1}
$$
The original exterior side is exactly $(c+(b+R+f)n,\zeta)$. This is a change of coordinates on *one* original material domain, since
$$
  \zeta'=1-\frac{Rp'}{(1+p^2)^{3/2}}
           >1-.95(.118)>.887,\qquad f_\zeta=p .
$$
The latter follows because the original $z$ derivative of $f$ is $p\zeta'$. In particular $|f_\zeta|<.040$, $f\ge-.00076$, $f\le.016$, and $|f_{\zeta\zeta}|<.229$: when $p'\ge0$ use $.118/(1-.95(.118))<.134$, and when $p'<0$ use $\zeta'\ge1$ and $|p'|<.229$. The wavy part maps *onto* the same interval $[-3.06,3.06]$ by monotonicity and the vanishing of $p$ at its ends. Thus its complete open neighboring collars in $3.06<|\zeta|\le3.13$ have $f=f_\zeta=f_{\zeta\zeta}=0$.

Write $H=h+h''+b+R+f$, $Y=(c+(b+R+f)n)_y$. Then $H>1.149$, $|Y|\le1.187$, and $(c+(b+R+f)n)\cdot n>1.169$. The complete diagonal metric in these coordinates is $H^2 da^2+(1+f_\zeta^2)d\zeta^2$. The cap charts and initial circumference, grip and diameter are *exactly* those of R1152. In particular $8.17\le D_0<8.65$ and the open lower face rectangle $-1<x<1,\ |y|<.03$ has diameter $>2$.

## 2. A finite polynomial unit-speed neutral rail through the entire turn

In the $y,\zeta$ plane we use real part for the vertical component and imaginary part for the horizontal component. Take $B=3.125$, end ramp width $r=.060$ and $W=2B-r=6.19$. In an auxiliary variable $s$, set $w=0$ for $s\le-B$ and $w=1$ for $s\ge B$. On the first ramp take $w'=P((s+B)/r)/W$, $P(x)=10x^3-15x^4+6x^5$; on the middle interval $w'=1/W$; on the last ramp use $w(s)=1-w(-s)$. Since $\int_0^1P=1/2$, the pieces meet. They have three continuous spatial derivatives and $w'$ has zero first and second derivatives at the constant ends.

Let $\Theta=.575t^2$, $n_0=64$, $\delta=\Theta/n_0$ and define the complex polynomial and its *polynomial norm*
$$
 Q(w)=(1-w+w e^{i\delta})^{n_0},\qquad
 V(w)=1-2(1-\cos\delta)w(1-w),\qquad q(w)=V(w)^{n_0/2}.
$$
Indeed $q=|Q|$, and $q\in[.99935,1]$. For the lower bound use $V\ge1-\delta^2/4$ and $q\ge1-n_0\delta^2/8$. Therefore both coordinates of $Q(w(s))$ and its speed have actual finite polynomial primitives on each of the three pieces. Define
$$
 \Lambda=\frac{2B}{\int_{-B}^{B}q(w(s))ds},\qquad
 \zeta(s)=-B+\Lambda\int_{-B}^s q(w(v))dv,\qquad
 A_{\rm n}(\zeta)=-B e_z+
      \Lambda\int_{-B}^{s(\zeta)}(\Im Q(w(v)),\Re Q(w(v)))dv .
 \tag{2}
$$
Use the straight unit-speed lower and upper continuations of $A_{\rm n}$ outside $[-B,B]$, in the directions $e_z$ and $(\sin\Theta,\cos\Theta)$ respectively. The scalar polynomial inverse in (2) is uniquely defined and regular since $\Lambda q>.99935$; $1\le\Lambda<1.00066$. It is the *same material height* (1) at every phase. The purpose of the inverse is to construct the moving unit-speed rail, not to declare the whole nonlinear surface equal to the target by an unproved axial relabeling.

Put $U=A_{\rm n}'=(\Im Q,\Re Q)/q=(\sin\phi,\cos\phi)$, $E=(\cos\phi,-\sin\phi)$. Then $|A_{\rm n}'|=1$ at every material height. With derivatives in physical reference height $\zeta$ the turn rate is
$$
 k=\phi_\zeta=\frac{n_0\sin\delta}{\Lambda}w'(s)V^{-(n_0/2+1)},
 \qquad 0\le k<.093 .
 \tag{3}
$$
For example $k\le (.575/6.19)(1-(.575/64)^2/4)^{-33}<.093$. Both ramp lengths measured in $\zeta$ are below $1.00066(.060)<.061$, so the ramps stay strictly inside the two *flat collars*: $B-.061>3.06$. Where $f_\zeta\ne0$, $w'(s)=1/W$; there
$$
        |V_\zeta|\le \delta^2/(W\Lambda q)<.0000131,\qquad
        |k_\zeta|\le 33(.093)|V_\zeta|/V<.000041 .
 \tag{4}
$$
There is no radial profile derivative multiplying a large ramp derivative. Symmetry gives $q(1-w)=q(w)$, $Q(1-w)=e^{i\Theta}\overline{Q(w)}$, hence $\phi(-\zeta)=\Theta-\phi(\zeta)$. The construction stays regular with all phases, and at $t=0$ it gives the straight original coordinate everywhere.

Finally choose $C=1.188$, set $\Gamma=A_{\rm n}+C(E-e_y)$ and define on the *entire initial solid* the spatial map
$$
       \mathcal F_t(X,Y,\zeta)
       =X e_x + A_{\rm n}(\zeta)+(C+Y)E(\zeta)-Ce_y .
 \tag{5}
$$
Our marked sphere is $\widetilde F_t=\mathcal F_t(F_0)$. The rail at $Y=-C$ has exactly unit speed. The axis at zero transverse coordinate has speed $m=1-Ck>.8895$ and tangent $U$. The field (5) and its full spatial two-jet agree across all material chart seams and depend strongly continuously on $t$ in $C^2$. The cap regions are rigidly moved by (5), with the lower cap fixed pointwise, because their heights lie beyond $|\zeta|=3.13>B$.

## 3. Metric control in every direction, chords and the terminal observables

The Cartesian derivative of (5) has mutually orthogonal columns $e_x,E,A U$ where $A=1-(C+Y)k$. Throughout the slab $|Y|\le1.187$,
$$
      1\ge A\ge 1-(1.188+1.187)(.093)>.7791 .
$$
Every original material point belongs to this slab, and so does every straight segment between any two of them. Hence every marked endpoint chord is at most the original Euclidean chord, on the entire closed body. The exact Gram difference is $(A^2-1)\,d\zeta\otimes d\zeta$ on the whole sphere. Both caps are rigid. On the complete side the two entries involving $da$ therefore agree identically with $g_*$. The relative operator norm there is
$$
          \frac{1-A^2}{1+f_\zeta^2}< 1-.7791^2<.394 .
 \tag{6}
$$
This is a genuine bound at every point and every phase, on precisely the metric which had terminal error above $.54$ for R1152. At $t=1$, $a=\pi/2,\ z=\zeta=-1.02$, (1) gives $Y=1.171$ and $f_\zeta=0$. By (3), $k\ge64\sin(.575/64)/(1.00066 W)>.0927$ there. Consequently the true radial discrepancy exceeds $1-[1-(1.188+1.171)(.0927)]^2>.38$. Equation (6) does not give a fixed-metric solution.

To verify the macroscopic condition it is crucial to compare *complete images* in an oblique direction. At terminal phase let $v=-E_{\rm end}=(-\cos\Theta,\sin\Theta)$ in the $y,z$ plane. The original R1152 sphere is the $.95$ exterior parallel of its original core. By support at a true maximizing core point its support in direction $v$ is at least $3.13\sin\Theta+.221\cos\Theta+.95$, using the original upper core rim at $n=-e_y$. On the deformed whole body, $\Gamma'\cdot v=m\sin(\Theta-\phi)\ge0$, with equality on the upper straight branch. Since $|Y|\le1.187$, (5) gives $h_t(v)\le \Gamma(B)\cdot v+1.187$. By (2),
$$
 \Gamma(B)\cdot v=-B\sin\Theta+
    \int_{-B}^B\sin(\Theta-\phi(\zeta))d\zeta-C(1-\cos\Theta).
$$
The average of $\phi$ on this interval is exactly $\Theta/2$ by symmetry. Concavity of the sine on this angle range bounds the integral by $2B\sin(\Theta/2)$. Thus
$$
 \begin{split}
 h_0(v)-h_1(v)\ \ge {}&
    2B[\sin\Theta-\sin(\Theta/2)]+(3.13-B)\sin\Theta\\
 &\quad +C(1-\cos\Theta)+.221\cos\Theta-.237
       >1.75>.2D_0 .
 \end{split}
$$
For the strict numerical bound use $\sin(.575)>.5438,\ \sin(.2875)<.2836,\ .8391<\cos(.575)<.8393$. The witness is in the original-to-terminal direction of the symmetric Hausdorff definition. No comparison to a particular homologous terminal mark is needed. The original open grip remains fixed with its original diameter.

The global axial chart used in §4 is one-to-one on the filled original body as well. Its volume Jacobian in (5) is $A$. It is positive everywhere and strictly below one on an open set for every positive phase; $C+Y>0$ on the whole original solid. The bounded enclosed volume strictly decreases. It follows that the terminal boundary is not congruent to the original boundary even allowing reflections. A sequence of orthogonal motions and translations taking the Hausdorff error to zero would have bounded translations and a convergent subsequence, hence would give an exact congruence. This proves positive $\delta_{\rm E}$.

## 4. A signed tube common to the two true caps and full nonconvex side

Use the infinite straight extension of the exterior side for the following separation argument. Write $P=f_\zeta$, $Y=(c+(b+R+f)n)_y$, $B_1=\sqrt{A^2+P^2}$, $n_h=n_xe_x+n_yE$, $T_h=T_xe_x+T_yE$. Its normalized outward normal is $N=(A n_h-PU)/B_1$. The curvature form entries in the orthonormal basis $T_h,(P n_h+AU)/B_1$ follow by differentiating (5):
$$
 -A/(HB_1),\qquad kPT_y/B_1^2,\qquad
 \frac{AP_\zeta+(A^2+2P^2)k n_y-P(m_\zeta-k_\zeta Y)}{B_1^3}.
 \tag{7}
$$
Their absolute bounds are $.871,.0062,.503$, respectively. The first two follow from $H>1.149,\ B_1\ge A>.7791$. For the last use
$$
       .229/.7791^2+1.01(.093)/.7791+
       .040(1.188+1.187)(.000041)/.7791^3<.503 .
$$
Here $m_\zeta=-C k_\zeta$. In the end ramps the last term is *zero*; everywhere else where $P$ is nonzero (4) applies. The ratio factor $1.01$ bounds $(1+2u^2)/(1+u^2)^{3/2}$ when $|u|\le.040/.7791$. Thus all signed offsets of the side through $|\ell|\le.945$ have nonsingular differential.

For a displaced point $J_\ell=\widetilde F+\ell N$, solve $(J_\ell-\Gamma(\eta))\cdot U(\eta)=0$. At the original height $\zeta$ the absolute value is at most $.945|P|/.7791$. For $|\eta-\zeta|\le.30$ its $E(\eta)$ component before taking the indicated dot product has absolute bound $1.187+.945+.093(.30)^2/2<2.137$. The final term is the cross-axis projection of the integrated axis displacement, from $m\le1$ and $|U'|\le.093$. Thus the derivative of this root equation is $-m+k(J_\ell-\Gamma(\eta))\cdot E(\eta)<-.690$. A unique nearby root $\bar\zeta$ exists with
$$
                    |\bar\zeta-\zeta|<1.76|P|<.071 .
$$
At $P=0$ the root is $\bar\zeta=\zeta$. The entire chart $\Gamma(\eta)+X'e_x+Y'E(\eta)$ is one-to-one on $|Y'|<2.14$: at fixed $Y'$ physical world vertical height has strictly positive derivative $(m-kY')\cos\phi$ and covers the line, and then at fixed world height horizontal $y$ increases with derivative $1/\cos\phi$ in $Y'$. Therefore the roots near different original sections lie in one globally consistent chart.

With $V_\ell=J_\ell-\Gamma(\bar\zeta)$ the true outward radial product satisfies
$$
 V_\ell\cdot N\ge
 \frac{1.169}{\sqrt{1+(.040/.7791)^2}}-.945
 -[1.76/.7791+.093(1.76)^2/2](.040)^2>.21 .
$$
Indeed the original horizontal outward support is $>1.169$, the signed displacement contributes $\ell$, and the projection of the short integrated axis onto $N$ costs at most $|\bar\zeta-\zeta||P|/.7791+.093|\bar\zeta-\zeta|^2/2$. This excludes both a zero radial vector and a tangent radial ray. For each fixed $\ell$, projection of the regular offset to $(\bar\zeta,\arg V_\ell)$ is a proper local diffeomorphism from the extended cylinder onto the cylinder (properness follows from the height bound). On a sufficiently distant straight section it is the polar map of the convex contour $c+(b+R+\ell)n$ which encloses the origin. The covering therefore has one sheet. Its positive radial graph value at a fixed height and polar ray increases with $\ell$ at rate $1/(N\cdot \widehat V_\ell)>0$, since varying the material coordinates produces tangent displacement only. Consequently all signed levels are jointly injective.

Cut in the open straight collars at $\zeta=\pm3.127$. At each cut $k=P=0$ so $\bar\zeta=\zeta$. On the entire proved axial chart the projection along a chosen cut-frame axis increases with $\eta$ at fixed $X',Y'$; the derivative is $(m-kY')\cos(\phi-\phi_{\rm cut})>0$. This separates the whole interior side product from either exterior cut half-space. Each actual cap beyond its cut is intrinsically joined by the original R1152 lip and face in the same rigid pose. Its signed products are the true convex core end parallels $R+\ell\ge.005>0$, jointly embedded by uniqueness of convex projection. The core end normals point outward along their respective cut axes. Those products thus remain beyond their own cut planes and coincide with the side products on the overlapping straight collars. The outer products at the *two different caps* also stay apart: the lower product is below its lower cut in world height, whereas the upper cut axis is above $-3.125+.8895\cos(.575)(6.25)>1.53$, and an upper end point has vertical displacement bounded below by $-\sin(.575)(.221+.95+.945)>-1.16$ from that plane's axis point, with nonnegative local axial advance. This proves whole signed normal injectivity through $.94$. Every nearer nearest point meets the closed embedded surface along its normal, so the reach is at least $.94>.1D_0$ at every phase of (5).

## 5. Reconstruction and scope

The reference used in the companion is the actual Cartesian zero position of R1152 in all its material charts (including both regular Cartesian face centers). The code forms each polynomial primitive in (2) by ordinary integration of polynomial coefficients. For example on the lower ramp the inner polynomial $w$ has ascending coefficients $(r/W)(0,0,0,0,2.5,-3,1)$. On the upper ramp it uses the exact reflection identity for $Q$; on the middle interval it uses the affine variable $w$. The same primitives give the monotone arclength inverse. Its two derivatives are $1/(\Lambda q)$ and $-(\Lambda q)'/(\Lambda q)^3$ in original $s$ units. Two-variable second-derivative arithmetic then gives the true Cartesian position, angular and radial derivatives, and all three second derivatives of (5). At phase zero the original R1152 primitives are returned unchanged. No coordinate list, material mesh, or numerical run is claimed here.

This new comparison changes all space positions in the turning zone and the full cap motion. It supplies a uniform quantitative improvement of the actual whole fixed-metric error *and* a complete proof of the updated thickness requirement for that same field. The redesign does not change the frozen R1152/Run143 scientific input or authorize mixing their terminal outputs. Equation (6) leaves a full scalar radial error to remove. It is not a refinement effect and the present explicit neutral-rail field alone does not meet the target accuracy.
