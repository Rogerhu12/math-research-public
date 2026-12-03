# An exact full J12 waist shoulder with a radius-$0.30$ normal strip

**状态：已证明。这里得到的是同一新度量的整宽肩和完整双侧法向条带；远帽闭合尚未完成。**

Let the tangent at turning angle $\theta$ be $e_0=(-\sin\theta,\cos\theta,0)$ and the outward horizontal normal be $\nu_0=(\cos\theta,\sin\theta,0)$. Give the marked waist its true arclength $u$. Its radius of curvature is
$$
 \rho(\theta)=\frac9{25}+\frac{16}{25}\frac{F_{12}(2\theta-\pi)^2}{1156},
 \qquad F_{12}(\psi)=\sum_{|j|\le11}(12-|j|)e^{ij\psi}.
$$
There is an exact smooth periodic isometric shoulder with this waist on the fixed material
$$
  g=dt^2+p(t)^2\,du^2,\qquad p(t)=1+t^4/64,\qquad 0\le t\le 327/1000.
$$
In particular it includes the preceding radial target $t_*=0.326517005228893$. Take a generalized central cylinder over the same waist, with axial height from $-1/100$ to $1/100$, and attach the exact shoulder at the top and its reflection at the bottom. The entire joined embedded $C^2$ strip has diameter less than $2.83$ and a one-to-one normal map for all signed offsets $|d|\le0.30$, including different offsets. Its outer rims are genuine closed material circles; no far cap is asserted. This is a new choice of $p$. It does not transfer either the old wide-waist potential certificate or a result for a different radial acceleration.

## True initial curve and meridian Cauchy existence

The initial curve $\gamma_\theta=\rho e_0$, centered by half-turn symmetry, is a strictly convex centrally symmetric embedding. Indeed $\rho>0$, the tangent turns once and $\pi$-periodicity of $\rho$ makes the full period close; each normal-direction height attains a unique maximum and minimum. The period mean of $F_{12}^2$ is $12^2+2\sum_{i=1}^{11}i^2=1156$, so the perimeter is $2\pi$. Since $|F_{12}|\le144$, one has $9/25\le\rho<12$ and $b:=\min\kappa>1/12$. Its centered convex support function is
$$
 h(\theta)=\tfrac12\int_0^\pi \sin s\,\rho(\theta+s)\,ds .
$$
Twice integrating by parts verifies $h+h''=\rho$; the half-period condition fixes the solution. Consequently $h\ge.36$ and $\max|\gamma|=\max h\le.36+.32\pi<1.366$.

Use the smooth quartic-inlet periodic Cauchy construction for any positive smooth waist curvature, and its weighted-gradient continuation. With inward $N=T\times e$, $T=X_t$, $e=X_u/p$, write its shape coefficients as $\ell,m,n$ in the $e,T$ frame. Put $v=p'$, $q=\sqrt{p''/p}$, $L=p\ell$, $r=(1+m/q)/L$, $s=(1-m/q)/L$. At zero take $r=s=\rho$ as functions of the marked initial arclength. The quartic construction gives smooth fields for $t>0$ and the straight-cylinder two-jet at zero. In angular time $d\tau=q\,dt$ the diagonal equations are
$$
 (\partial_\tau+s\partial_u)r=-A(r-s)/2+B r^2s,\qquad
 (\partial_\tau-r\partial_u)s=A(r-s)/2+B rs^2,
 \quad A=\partial_\tau\log(p^2q),\quad B=pvq .
$$
For this $p$, $A>0$ for $t>0$ since $p^2q=(\sqrt3/4)t p^{3/2}$. The positive comparison principle and $B\,d\tau=v\,dv$ give
$$
 .36\le r,s\le R_b=(b^2-v^2)^{-1/2}\qquad(v<b).
$$
For completeness, at a maximum of either component the mixing has nonpositive sign and the cubic is bounded by $B\max(r,s)^3$; the minimum argument preserves $.36$. For positive times $r+s$ is bounded above and below. The differentiated equations for $(r+s)r_u,(r+s)s_u$ are linear in these two derivatives along their respective characteristics: the transport derivatives $\mp r_us_u$ cancel with the derivative of $r+s$ along those characteristics. For example the characteristic derivative of $r+s$ along $\partial_\tau+s\partial_u$ has gradient term $(r+s)s_u$ and source $Brs(r+s)$, canceling $-(r+s)r_us_u$ in the product. All remaining coefficients are bounded on any positive-time compact interval with $v<b$. Their suprema and Grönwall bound both gradients there. Higher angular derivatives follow by differentiating the equations; the highest derivatives again satisfy a linear system with bounded coefficients once the lower derivatives have been bounded. Starting from the established smooth inlet therefore continues the true periodic solution to the stated endpoint. The integrated flat Euclidean frame has trivial period because the initially closed frame and position evolve by the same periodic radial equations. This gives one globally marked isometric immersion. At the inlet $m=O(t^3)$, $n=O(t^2)$ and $\ell\to\kappa$, so both attachments to the intervening cylinder are $C^2$.

The exact identities for every label are
$$
 \ell=\frac{2}{p(r+s)},\qquad m=q\,\frac{r-s}{r+s},\qquad
 n=-p''\,\frac{2rs}{r+s}.
$$
In particular $0<\ell\le25/9$, $|m|\le q$ and $0\ge n\ge-p''R_b$. On the stated domain $v<.0022$, $p''<.0201$, $R_b<12.01$, $q<.142$. The positive eigenvalue of the shape matrix is at most $(25/9+\sqrt{(25/9)^2+4(.142)^2})/2<2.79$ since $n\le0$. The negative eigenvalue has magnitude less than $.0201(12.01)+.142<.384$ by the row discs and $\ell>0$. These are actual curvatures of the exact map.

On a reflection axis $m=0$ and the Codazzi equation gives
$$
 \frac{d}{dt}\{(p\ell)^2+v^2\}=2p\ell\,m_u .
$$
A constant-curvature open sector with $m_u=0$ would yield the familiar first integral. Reflection alone supplies no reason for $m_u$ to vanish on the nonconstant J12 waist. Neither the scalar existence comparison nor the thickness proof below needs that extra assumption.

## Outward normals at every pair of signed offsets

Write $\nu=-N$ for the outward normal, $h$ in a vector subscript for horizontal projection, and $\hat z$ for the upward unit vector. At a fixed $u$, $e_t=mN$, $T_t=nN$ and $\nu_t=me+nT$. The integrals
$$
 I_m(t)=\int_0^t q\,dt<.0232,\qquad
 I_n(t)=\int_0^t p'' R_b\,dt=\arcsin(v/b)<.0265
$$
give $|T_h|\le I_n$, $|e_h-e_0|<.0232$ and
$$
 |\nu_h-\nu_0|\le I_m+\tfrac12 I_n^2<.0236 .
$$
Here one integrates $|n|\,|T_h|$ with the increasing upper primitive $I_n$. Integrating $|T_h|$ also gives $|X_h-\gamma|<.0022$, since $I_n(t)\le12.01\,v(t)$ and $p-1<.00018$. Thus $|X_h|<1.3682$, $|X_z|\le.337$ and the combined-strip diameter is at most $2\sqrt{1.3682^2+.337^2}<2.83$.

Set $Y=X+d\nu$, $a=1+d\ell$, $G=Y_{u,h}/(pa)$. With $|d|\le.30$, one has $a\ge1-.30(25/9)=1/6$ and
$$
 G=e_h+(dm/a)T_h,\quad |G-e_0|<.0301,\qquad
 |Y_h-(\gamma+d\nu_0)|<.0093 .
$$
Apply the actual normal strip test with outward normal $X_u\times X_t/|X_u\times X_t|=\nu$, horizontal determinant $[\ ,\ ]$, and $u,t$ in the order displayed. Four strict signs follow.

* For $B=Y_h\cdot\nu_h$, one has $B\ge h-1.366(.0236)-.0022-.30>0$.
* For $C=[\nu_h,Y_{u,h}]$, division by $pa$ leaves at least $1-.0236(1+.0301)-.0301>0$.
* For $A=[Y_h,Y_{u,h}]$, first take $d\le0$. Because $h\ge.36$, $|\gamma+d\nu_0|\le|\gamma|$. Hence $A/(pa)\ge .36-.30-.0093(1+.0301)-1.366(.0301)>0$. When $d\ge0$, one uses $h+d\ge.36$ and $|\gamma+d\nu_0|<1.666$ to obtain a larger positive lower bound.
* $D=(Y_u\times Y_t)\cdot\nu>0$ since both principal tangent multipliers are positive by $.30(2.79)<1$.

The generalized cylindrical belt satisfies the same statements with zero evolution. Reflection and reversing the outward running material coordinate at the lower copy give the same signed outer-normal tests when $t$ is oriented from lower rim to upper rim. The nonzero horizontal radius follows from $B>0$, and the winding number of each offset rim is one by homotopy to the waist. The annulus normal theorem (equivalently, the positive Jacobian of azimuth and height at fixed offset and strict radial increase at fixed azimuth/height) thus proves injectivity of the whole normal map for any compact signed-offset subinterval of $[-.30,.30]$. The bounds are strict on the closed parameter set, so they cover the two endpoint offsets as well. This conclusion includes all angles, heights and pairs of offsets. It does not assert metric reach for the free boundary edges, nor the existence of either far cap.

## Other marked waists within the same proof

The existence, curvature, diameter and signed-normal conclusions use only that the turning density is smooth, $\pi$-periodic, has mean one, and lies in $[.36,12]$. For such a density the same two bounds on $h$ follow by writing $\rho=.36+(\rho-.36)$ in the positive support integral. Also $b\ge1/12$ is sufficient in each numerical inequality. The argument consequently applies to a second explicit marked inlet: let $q(\theta)$ be the $\pi$-periodic convolution of the indicator of $[-.105,.105]$ (centered at the chosen transverse axis) with an even, unit-mass smooth nonnegative bump of support $[-.015,.015]$. Equivalently its constant core has half-width $.09$ and its two transitions have width $.03$. Then $\langle q\rangle=.21/\pi$, $0\le q\le1$ and $\rho=.36+.64q/(.21/\pi)<10$. The same fixed $p$ gives that waist its own exact shoulder and normal strip. More generally the stated inequalities apply unchanged to a smooth plateau with a different transition law having this same mean and range. Any mark and phase-transport claims use the actual constant arcs and the separate global construction for that particular waist. No equality of the two extrinsic surfaces is required.

For the J12 waist specifically, the material quarter-phase diameter-change witness is the exact chord half-difference $23693466151011587072/25020781046818932375>.94$. This follows directly from the above finite Fourier curve by evaluating the long and short axes. The remaining diameter and unmarked-image requirements must use the final closed material family.

Related results are [quartic inlet development](R938-an-exact-negative-entrance-for-the-full-marked-near-stadium-waist.md), [weighted continuation on a quartic shoulder](R938-macroscopic-negative-shoulder-with-an-injective-normal-tube-and-positive-round-disk-area-transport.md), and [injectivity across the entire signed normal strip](R938-two-interior-normal-tests-suffice-with-rim-data-and-one-support-inequality-closes-the-sphere.md).
