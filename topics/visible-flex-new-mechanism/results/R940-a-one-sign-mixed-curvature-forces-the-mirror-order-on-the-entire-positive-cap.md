# A one-sign mixed curvature forces the mirror order on the entire positive cap

**Proved.** The [flared belt and polar disks with both mirror returns](R940-a-flared-whole-waist-and-two-unequal-polar-disks-on-one-smooth-sphere-metric-with-both-mirror-returns.md) cannot be parts of a common $C^2$ isometric immersion of the indicated sphere. This holds for all sufficiently narrow positive Poisson smoothings followed by sufficiently short sign-change collars as there. It already holds for the upper half. The conclusion concerns exact realizations of the specified pieces. It gives no finite strain gap.

Here is the more useful test for changing the input. Write the metric as $dy^2+J(y)^2dx^2$ with $y$ increasing from the belt toward a regular pole at $b$. Use $e=X_x/J$, $V=X_y$ and denote the entries of $dN$ by $a,m,n$ in this order. Take $x=0,q$ on the short and long mirrors respectively, the period being $4q$. Suppose the two reflections are realized on a full open positive collar, and $a>0$ there. Require $K=-J''/J>0$ all the way from the collar to and including the pole. If on a circle $y=c$ in that collar
$$
                    m(x,c)\ge0\quad(0<x<q),\qquad m(\cdot,c)\not\equiv0 ,
$$
then on any whole positive cap realizing the collar one has for $c<y<b$
$$
 \begin{split}
 0<J^2m(x,y)&\le\max_{[0,q]}J(c)^2m(\cdot,c)\qquad(0<x<q),\\
 a(0,y)&<a(q,y),\qquad n(0,y)>n(q,y).
 \end{split}                                                        \tag{1}
$$
If $m>0$ throughout the open quarter on the starting circle, the two polar curvatures are strictly ordered as well, with the larger in the short mirror direction. In particular a search over positive meridian controls must maintain the order even far from either end.

## 1. Regularity, reflection and the index

We use smooth material metrics. A $C^2$ isometric immersion is smooth on the positive region. Here are details to specify the regularity used below. In tangent plane graph coordinates $(s,t)$ orient the height $f$ so $D^2 f>0$. The Gauss equation gives
$$
             \det D^2 f=H=K(u(s,t))(1+|\nabla f|^2)^2,
$$
where $u$ is the $C^2$ inverse projection to material coordinates. The Gauss equation at this regularity follows also by smooth local approximation of the immersion, since the curvature forms of the induced metrics converge distributionally by convergence of the connection forms, and the extrinsic determinants converge continuously. For $p=f_s$, set $v(p,t)=f(s,t)-ps$. Then $v_p=-s$, $v_{pp}=-1/f_{ss}$, $v_{tt}=H/f_{ss}$. The equation $v_{tt}+H(-v_p,t)v_{pp}=0$ has locally positive $C^1$ coefficient. Interior Schauder regularity gives $v$ and then $f$ in $C^{2,\alpha}$ locally for $0<\alpha<1$. Pulling back the second form and using the Gauss formula for the second derivatives of $X$ gives the same gain for $X$ in material coordinates. Iterating gains a derivative at each step. See J. Viaclovsky, [Differential Analysis, MIT 18.156](https://ocw.mit.edu/courses/18-156-differential-analysis-spring-2004/pages/lecture-notes/), 2004, lectures 13 and 16.

For the second form $S$ and its pullback $S^*$ by any material reflection or translation in $x$, write $D=S-S^*$, $h=S+S^*$. Both second forms stay positive by continuity and the Gauss equation. The determinant identity gives $\operatorname{tr}_hD=0$. Codazzi holds for $D$ with the **original** metric connection. In positive isothermal coordinates for $h$ write $D_{11}=-D_{22}=u$, $D_{12}=v$. Then the two Codazzi equations read
$$
            \partial_{\bar z}(u-iv)=A(u-iv)+B(u+iv)
$$
for smooth local coefficients, since $u_1+v_2$ and $u_2-v_1$ have only connection terms. For isothermal coordinates see S.-S. Chern, [An elementary proof of the existence of isothermal parameters on a surface](https://doi.org/10.2307/2032933), 1955, pp. 771–782. The function $f=u-iv$ either vanishes identically or has isolated zeros of positive degree. Indeed put $Q=A+B\bar f/f$ off its zeros and zero thereon, extend by zero outside a smaller disk, and solve $\partial_{\bar z}w=Q$ by convolution with $1/(\pi z)$. This gives continuous $w$ by local integrability and translation continuity of the kernel. Mollifying $w$ first and passing to distributions gives $\partial_{\bar z}(e^{-w}f)=0$, hence the assertion by holomorphicity. The local alternative propagates on a connected cap. For the two reflections the difference vanishes on the collar and so everywhere. Thus the mirror mixed entries vanish all the way up. The spatial reflections themselves also persist by integrating the frame from the collar.

For the additional endpoint assertion use the translation by $q$. In any positive orthonormal frame of the original metric use
$$
                  Q_D=D_{11}-D_{22}-2iD_{12}.
$$
Its zeros are precisely the zeros of $D$, since a nonzero scalar form cannot be trace free for $h$. Its local degree at each zero is positive, by continuously changing the frame from an $h$-orthonormal one using positive symmetric transformations and rotations on a disk. In the polar frame $(-V,e)$, oriented by taking $x$ increasing as positive azimuth, $\operatorname{Im} Q_D=2(m-m^*)$. On a starting circle with $m>0$ on the open quarter, this imaginary part is positive from short to long and negative from long to short. On either axis $m=m^*=0$. By (1), proved independently below, we can use a slightly higher circle with $Q_D$ positive real at the short mirror and negative real at the long one. The polar winding is two. The polar frame turns once relative to a smooth positive frame on the disk and contributes exactly two to that winding by the transformation law. The degree in a disk frame is therefore zero. There are no zeros of $D$, in particular at the pole. This gives strict polar order by taking limits in (1). The argument works with any higher circle of strict sign.

## 2. A maximum principle for the actual mixed entry

In the positive region
$$
        (Ja)_y=m_x+J'n,\qquad (J^2m)_y=Jn_x,\qquad an=K+m^2.
$$
Set $M=J^2m$. Differentiate the first equation in $x$ and substitute $a_x=(2mm_x-an_x)/n$. The result is
$$
  \partial_y\left({a\over n}M_y-{2m\over Jn}M_x\right)
                +{1\over J^2} M_{xx}+{J'\over J}M_y=0 .                 \tag{2}
$$
The principal determinant is $K/(J^2 n^2)>0$ and there is no zeroth order term. Now $M$ vanishes on the two mirrors and tends uniformly to zero at the pole since $S$ stays bounded. Apply the ordinary maximum and minimum principles on truncated rectangles and let the upper truncation approach $b$. The strong minimum principle gives positivity in the open sector, and the boundary point lemma gives $m_x(0,y)>0>m_x(q,y)$ for $c<y<b$.

Write subscripts $s,l$ for the two mirror values. The function $L=J(a_l-a_s)$ satisfies
$$
              L_y+{J'K\over J a_s a_l}L=m_x(q,y)-m_x(0,y)<0 .            \tag{3}
$$
If it ever became nonpositive, the integrating factor would make it strictly negative thereafter. Near the regular pole $J'<0$, so it would then be strictly decreasing, in contradiction to $L(b)=0$. Thus $L>0$ and $n_s=K/a_s>K/a_l=n_l$. This proves (1).

## 3. Sign on the flared belt, including points arbitrarily near either mirror

Use the constants of the linked construction,
$$
 p=.060,\quad A=1/1.02,\quad d=.218/p,\quad q=d+1.02(\pi/2-.218),
 \quad k=.20,\quad Y=.96,\quad J=\cosh(ky).
$$
On the initial circle the curvature $a_0$ is the periodic Poisson smoothing of $p$ on $[-d,d]$ and $A$ elsewhere modulo $2q$. Use the [characteristic variables](R940-characteristic-turning-crosses-the-minimum-curvature-threshold-on-a-large-marked-stadium-and-both-sign-changes.md), with $B_p=J/\sqrt{p^2-J'^2}$ and $0<R,S\le B_p$. In this section $S$ denotes the second transport variable. Set
$$
 F=\arctan(kR),\quad G=\arctan(kS),\quad H=J'/J,\quad
 D_+=\partial_y+{\tan G\over J}\partial_x,\quad
 D_-=\partial_y-{\tan F\over J}\partial_x.
$$
Their equations and initial values are
$$
 D_+F=H\tan G,\qquad D_-G=H\tan F,\qquad F_0=G_0=\arctan(k/a_0).
$$
The desired sign is $F>G$, since $m=k(R-S)/(R+S)$. In initial turning coordinates $\alpha(x)=\int_0^x a_0\,dx$, $F_0$ is strictly decreasing from short to long. We give the endpoint estimates needed for a reflection in this comparison.

**Initial profile.** Measure the initial turn $t$ away from either mirror. The absolute slope $|\partial_t F_0|$ is strictly increasing on $[0,.217]$ from the short mirror and on $[0,.418]$ from the long mirror for sufficiently small smoothing scale. Also at the short mirror
$$
             {|F_0(.201)-F_0(0)|\over |F_0(.217)-F_0(0)|}<.1             \tag{4}
$$
in turn coordinates. To check this, the spatial derivative of $a_0$ equals
$$
 {A-p\over 2q}\,[P_\tau(x-d)-P_\tau(x+d)],\qquad
 P_\tau(s)={\sinh\tau\over\cosh\tau-\cos(\pi s/q)} .
$$
It is positive on $(0,q)$. After dividing by $\tau$, the kernels away from their singular points converge with all derivatives to $f(s)=1/(1-\cos(\pi s/q))$. At distance $z$ from a mirror the limiting absolute slope divided by scale is a positive constant times $f(D-z)-f(D+z)$, with $D=d$ or $q-d$ respectively and $z=t/p$ or $t/A$. This follows by convergence of the inverse turn map inside each constant arc. The indicated compact ranges are strictly inside those arcs. The difference has strictly positive derivative, because $f''>0$ on $(0,2q)$ and $D<q$, with $f'(2q-s)=-f'(s)$. This proves the monotonicity assertions by $C^1$ convergence. The limiting ratio in (4) is the ratio of
$$
 \cot\!\left({\pi(d-z)\over2q}\right)+\cot\!\left({\pi(d+z)\over2q}\right)
                    -2\cot\!\left({\pi d\over2q}\right)
$$
at $z=.201/p,.217/p$, respectively. The numerator is below $10$ and denominator above $189$.

**Size and distortion of the characteristic domain.** At any level $0<y\le Y$, let $u<v$ be the two initial feet in turn coordinates, using lifts. The integral $I(w)$ of $Ja$ between the two backwards characteristics satisfies $I(y)=0$ and $I'=-2k+J'\int n\,dx$ by Codazzi. Since $-n=k^2aRS\le k^2 a B_p^2$, this gives
$$
 v-u\le 2k\int_0^y\frac{dw}{\sqrt{1-(J'(w)/p)^2}}
      \le 2kY\,{\arcsin Z\over Z}<.41722,\qquad Z=J'(Y)/p .
$$
Indeed the integral of $H k^2 B_p^2$ from zero to $w$ is $-\log(1-(J'(w)/p)^2)/2$, and $J'$ is convex. Also
$$
 C=\int_0^Y H(1+k^2B_p^2)\,dy=\log J(Y)-\tfrac12\log(1-Z^2)<.2861,
 \qquad e^C-1<.332 .                                                     \tag{5}
$$
The short numerical bounds here and in (4) follow, for example, from $3.14159265358979<\pi<3.14159265358980$, the sine, cosine and exponential polynomials through degree 32 with error $<10^{-17}$ for arguments of modulus at most $2.4$, and $\sin(.69964)>Z$. For (5) compare $J(Y)^2$ and $e^{.5722}(1-Z^2)$ directly.

Follow any piecewise choice of the two transports, switching at fixed levels. The measure $2\,dx/(R+S)$ reduces to $d\alpha$ at zero. Along a flow segment its logarithmic change, including the spatial Jacobian, is exactly $-H(1+k^2RS)$. For instance $D_+(R+S)=H(R+S)(1+k^2RS)+(R+S)kS_x/J$, and the speed derivative cancels the last contribution. Thus every interval transported backwards, with the same switches for its two ends, expands in this measure by at most $e^C$ regardless of the number of switches. All feet stay between the extreme unswitched feet by scalar characteristic comparison.

**Comparison away from a mirror.** When both feet belong to the quarter, put $\Delta=F_0(u)-F_0(v)>0$. The characteristic identity for $F-G$ starts with $\Delta$ and has integral remainder bounded in absolute value by $(e^C-1)\Delta$. To see this, compare the two source values at each common lower level, use the Lipschitz constant $1+k^2B_p^2$ of the tangent on the actual range there, and follow the opposite transports from those points. Iterate. At depth $j$ the initial difference of the two transported values is at most $\Delta$, as both feet are in $[u,v]$, and the integrated weight is at most $C^j/j!$ by ordering the levels. The last remainder tends to zero since both angles are bounded. This proves strict sign in this case.

**Comparison across a mirror.** Only one mirror can be crossed. Use the coordinate increasing away from that mirror into the quarter and interchange $F,G$ if this reverses $x$. In these coordinates $u<0<v$ and $-v<u$ since the terminal point lies strictly on the positive side and the two flows are interchanged by reflection. Compare $F(x,y)$ with $F(-x,y)=G(x,y)$. The two first feet are $u$ and $-v$. Write $\Delta=|F_0(u)-F_0(-v)|>0$ and $\ell=v+u$. Now the two paths in every iterated source comparison have identical switches. Any pair of their final feet lies in $[-v,v]$ and is separated by at most $e^C\ell$, because the terminal measure of $[-x,x]$ is at most the first unswitched initial measure $\ell$.

If $v$ is in the monotone slope range, the absolute initial difference for every such pair is at most $e^C\Delta$. Indeed by evenness one may take absolute values of the two coordinates. On $[0,v]$ the largest integral of the absolute slope over an interval of length $h$ occurs on $[v-h,v]$, and its average decreases as $h$ increases. Apply this with the reference length $\ell$ and use $h\le e^C\ell$. Otherwise the mirror is short and $v>.217$, hence $|u|<.201$. By (4) even the whole oscillation on $[-v,v]$ is at most $\Delta/.9$. In either case the iterated remainder is at most $e^C(e^C-1)\Delta<.45\Delta$. Thus the sign is the initial one, reversed back to the original orientation when needed.

At the level $Y$ the resulting $m$ has a simple zero at each mirror. Indeed at a mirror the positive foot has turn in $(0,.20861)$ and the initial slope there is nonzero. The two first feet of the reflected comparison separate linearly with the terminal displacement by smooth invertibility of the flow, and the lower bound $.55\Delta$ applies. Smoothness then gives the strict one-sided derivative. Consequently strict positivity on the open quarter persists onto a full circle inside the positive collar by taking the collar sufficiently short for the fixed analytic smoothing. Here the analytic continuation estimate of the linked belt construction gives $C^1_x$ closeness of $a,m$ by shrinking the analytic strip, and the reflections hold identically.

## 4. Application to the proposed returns

For the prescribed round polar disk the long mirror curvature at the pole is in $(.239,.241)$, while the short one is $.01$. Already continuity contradicts (1). Independently, the first positive control interval away from its short matching zones has $n_l>.48$ and $n_s<.13$, which also contradicts (1). The seven endpoint equations and the individual developments on the stated domains remain valid. A replacement must change the cap data or the belt. In particular it cannot be obtained by merely refining the transverse expansion between these same returns.
