# R1254. A finite physical oscillator band with a real turn, bounded curvature, and one signed normal product

**状态：已证明；给出一个参数完全指定的真实有限旋转带。它具有宏观量级的经线切向转角，完整角周和跨所有接段的法向乘积；不是倾斜内盘、非圆宏返回或本题完成证明。**

The following is one fixed geometric input. It consists of exactly 256 finite oscillator blocks and 255 specified positive-curvature joins. Its initial cylindrical radius is $1/2$, its final radius is less than $7/8$, its total height increase is less than $2/5$, and the decrease between its incoming and outgoing meridional tangent angles is greater than $3/10$ radians. Both absolute principal curvatures are less than $33/10$ everywhere. The complete surface-normal map, with signed distances in $[-3/10,3/10]$, is an embedding over the entire band, including pairs from different blocks and joins.

The band has two actual circular boundary curves, with all their actual Cartesian jets supplied below. The two circles lie in parallel horizontal planes. The asserted turn is the change of the tangent of a generating meridian, not the relative inclination of two planar disks.

A second fact makes this input useful for the radial inverse problem. In each oscillator block the true axial-height equation is exactly conjugate to a harmonic-oscillator equation without an added gauge potential. Its full-line auxiliary operator has an explicitly separated spectrum at every nonzero integer angular frequency. The physical radial entrance data do not change that operator. We keep this auxiliary statement separate from the transfer through the retained finite block and from the boundary problem for the assembled band.

No large-$N$ limit is used. The same 256-block metric, curve, joins and boundary labels remain fixed if this input is subsequently evaluated at higher accuracy.

## 1. Completely specified unit block

Fix
$$
 c=\frac{\sqrt2}{1024},\qquad
 L=\frac98,\qquad
 d=c^2,\qquad N=256.
 \tag{1}
$$
Let $R$ be the unique solution of the ordinary differential equation
$$
 R_{tt}=c^2(t^2-1)R,\qquad
 R(-L)=1,\qquad R_t(-L)=\frac c2.
 \tag{2}
$$
Retain $-L\le t\le L$. We also use its actual continuation to
$[-L-1/32,L+1/32]$ for the short joining germs. No endpoint value is reset on this continuation.

Equation (2), including every value and derivative below, is an exact input definition. For a description involving only a convergent series, write $u=t+L$ and
$$
 R(t)=\sum_{n\ge0} a_nu^n,\qquad a_0=1,\quad a_1=c/2.
$$
With negative-index coefficients set to zero, the entire solution is given by
$$
 (n+2)(n+1)a_{n+2}
   =c^2\big((L^2-1)a_n-2La_{n-1}+a_{n-2}\big).
 \tag{3}
$$
The coefficients lie in $\mathbb Q(\sqrt2)$; in particular $c^2=1/524288$ is rational. There are no fitted coefficients or previously computed numerical outputs in (2)–(3).

Given an entrance radius $a>0$, entrance slope $P>0$, and entrance height $H$, define the physical block by
$$
 \begin{split}
 r(t)&=aR(t),\\
 p(t)&=\frac{2P}{c}R_t(t),\\
 z(t)&=H+\frac{2aP}{c}\int_{-L}^t R_t(v)^2\,dv .
 \end{split}
 \tag{4}
$$
We shall prove $R_t>0$ on the required interval. Consequently $r$ is an actual coordinate, and $dz/dr=p$. The surface
$$
 F(t,q)=\big(r(t)\cos q,r(t)\sin q,z(t)\big),
 \qquad q\in\mathbb R/2\pi\mathbb Z,
 \tag{5}
$$
is a genuine embedded rotational graph on this whole finite block. In its actual radial coordinate its first and second forms, with the upward normal, are
$
 I=(1+p^2)\,dr^2+r^2\,dq^2,\qquad
 II=\frac{p_r}{\sqrt{1+p^2}}\,dr^2+
       \frac{rp}{\sqrt{1+p^2}}\,dq^2.
$
These are the full physical forms; no coordinate defect is being discarded.

Introduce its exact output constants
$$
 A=R(L),\qquad B=\frac{2R_t(L)}c,\qquad
 C_h=\frac2c\int_{-L}^{L}R_t(v)^2\,dv .
 \tag{6}
$$
Then its radius, slope and height at the exit are $(aA,PB,H+aPC_h)$.

## 2. Bounds on the actual unit solution

We use only $0<c<1/512$. The coefficient in (2) has absolute value at most $c^2$ on the retained interval. The Volterra equation gives, with $M=\sup_{[-L,L]}|R|$,
$$
 M\le1+\frac94\frac c2+\frac{81}{32}c^2 M.
$$
It follows, using $c<1/512$, that
$$
 R(t)\le1+\frac32c,\qquad
 \left|R_t(t)-\frac c2\right|
       \le\frac52c^2 .
 \tag{7}
$$
For the first bound, substitute the preceding upper bound for $M$ and compare it to $1+3c/2$; the remaining positive term is linear in $c$ and dominates the quadratic term throughout the stated range. For the second, integrate (2) over an interval of length at most $9/4$, using that first bound.

In particular $R_t\ge(c/2)(1-5c)>0$, so $R$ is increasing and $R\ge1$ on the retained interval. Thus the absolute-value Volterra estimate has also established positivity, without having assumed monotonicity in advance.

The same argument, on the extra distance $1/32$, gives on the continued interval
$$
 1-\frac c{32}\le R\le1+\frac32c,\qquad
 \frac c2(1-5c)\le R_t\le\frac c2(1+5c).
 \tag{8}
$$
On the left continuation, integrate backward only over $1/32$; its radius decrease is less than $c/32$. On the right the total integration distance from $-L$ is $73/32$, and
$(73/32)c^2(1+3c/2)<(5/2)c^2$.
The Volterra upper bound remains less than $1+3c/2$. This proves (8) on both sides.

There is a definite slope drop across the full block. Indeed
$$
 R_t(L)-c/2=c^2\int_{-L}^{L}(t^2-1)R(t)\,dt,
 \qquad
 \int_{-L}^{L}(t^2-1)\,dt=-\frac{333}{256}.
$$
Since $|R-1|\le3c/2$ and $\int_{-L}^{L}|t^2-1|\,dt<3/2$, the perturbation of this last integral has absolute value less than $9c/4$. In particular its actual value is strictly between $-4/3$ and $-5/4$. Therefore
$$
 1-\frac83c < B < 1-\frac52c .
 \tag{9}
$$
All the negative-curvature region $-1<t<1$ and both positive-curvature buffers are retained in (4). This net drop is a statement about the actual physical slope, not an optical scattering surrogate.

## 3. The real joining germs and their prescribed interpolation

For a physical graph let
$$
 k=\frac{r p_r}{p}=\frac{d\log p}{d\log r}.
$$
On the unit block it is exactly
$$
 k(t)=c^2(t^2-1)\frac{R(t)^2}{R_t(t)^2}.
 \tag{10}
$$
In particular $k(-L)=17/16$.

Let $k_{\rm out}(y)$, $0\le y\le d$, be (10) evaluated at the unique continued point satisfying
$$
 \log R(t)-\log A=y,\qquad t\ge L.
$$
Let $k_{\rm in}(y)$, $-d\le y\le0$, be (10) evaluated at the unique continued point satisfying
$$
 \log R(t)=y,\qquad t\le-L.
$$
These are actual germs of the original unit block. They are not chosen independently as endpoint values.

Both inverses exist on the stated intervals. From (8),
$$
 \frac{d\log R}{dt}>\frac c3
$$
on the continued interval. Its additional log-radius on either side is consequently greater than $c/96>d=c^2$. The points used by these two inverses lie within $1/32$ of their respective cuts. For them,
$$
 \frac{201}{1024}\le t^2-1\le\frac{345}{1024}.
$$
Also (8) implies
$$
 \frac{49}{50}
  <\frac{R(t)}{\,2R_t(t)/c\,}<\frac{51}{50}.
$$
Substitution in (10) proves the convenient strict bounds
$$
 \frac12<k_{\rm in},k_{\rm out}<\frac32.
 \tag{11}
$$

Here is the entire connector, including its cutoffs. Define the smooth step
$$
 \eta(s)=
 \begin{cases}
 0,&s\le0,\\
 \displaystyle\frac{e^{-1/s}}{e^{-1/s}+e^{-1/(1-s)}},&0<s<1,\\
 1,&s\ge1.
 \end{cases}
$$
For $0\le y\le d$, set
$$
 \begin{split}
 \alpha_L(y)&=1-\eta(8y/d-1),\\
 \alpha_R(y)&=\eta(8y/d-6),\\
 k_J(y)&=\alpha_L(y)k_{\rm out}(y)
          +\alpha_R(y)k_{\rm in}(y-d)
          +(1-\alpha_L(y)-\alpha_R(y))\frac{17}{16}.
 \end{split}
 \tag{12}
$$
The two cutoff supports do not overlap, and all three weights are nonnegative. Thus $1/2<k_J<3/2$. Write
$$
 K(y)=\int_0^y k_J(v)\,dv,\qquad
 J_h=\int_0^d e^{y+K(y)}\,dy.
 \tag{13}
$$

At an incoming connector state $(a_+,P_+,H_+)$ use the genuine physical profile
$$
 r(y)=a_+e^y,\qquad
 p(y)=P_+e^{K(y)},\qquad
 z(y)=H_++a_+P_+\int_0^y e^{v+K(v)}\,dv.
 \tag{14}
$$
Again $dz/dr=p$. Its output is
$$
 (a_+e^d,\ P_+e^{K(d)},\ H_++a_+P_+J_h).
 \tag{15}
$$

Near $y=0$, (12) is exactly $k_{\rm out}$, and the incoming radius and slope in (14) are the actual oscillator exit. The resulting $p(r)$ is therefore the original continued block on an open interval. Near $y=d$, (12) is exactly the incoming germ of the next block, relative to its true new radius. The value $P_+e^{K(d)}$ fixes the amplitude of that next block. Solving the scalar equation $d\log p/d\log r=k_{\rm in}$ with that value shows exact agreement on an open interval there too. The additive height is fixed by (14)–(15).

This gives equality of all physical jets. In particular, in the common actual $(r,q)$ chart,
$$
 \begin{array}{lll}
 F_r=(\cos q,\sin q,p),&
 F_q=(-r\sin q,r\cos q,0),\\[2mm]
 F_{rr}=(0,0,p_r),&
 F_{rq}=(-\sin q,\cos q,0),&
 F_{qq}=(-r\cos q,-r\sin q,0).
 \end{array}
 \tag{16}
$$
The values of $r,z,p,p_r$ on each side are identical. The first and second Cartesian jets, the unit normal, the induced metric and the second form consequently match. Merely matching two numbers at a seam would not have justified (16); the open-germ construction does.

Every connector has strictly positive $p_r$ and hence strictly positive Gauss curvature. Its entire angular circle is present. There is no angular cutoff and no change of material period.

## 4. One fixed finite input and its genuine turn

Start with
$$
 a_1=\frac12,\qquad P_1=1,\qquad H_1=0.
$$
For $j=1,\ldots,256$ use the block (4). For $j<256$, put one connector (14) immediately after it and define the next input by
$$
 \begin{split}
 a_{j+1}&=a_j A e^d,\\
 P_{j+1}&=P_j B e^{K(d)},\\
 H_{j+1}&=H_j+a_jP_j C_h+a_jP_j A B J_h .
 \end{split}
 \tag{17}
$$
No connector is appended after block 256. Equations (1)–(17) specify every part of the one input, including the complete boundary germs and all integration constants.

Let $a_f,P_f,H_f$ be its actual final radius, slope and height. In the common chart of (16), the exact entrance and exit data are
$
 (r,z,p,p_r)_{\rm in}=(1/2,0,1,17/8),\qquad
 (r,z,p,p_r)_{\rm out}
   =(a_f,H_f,P_f,k(L)P_f/a_f).
$
Together with (10), (16) and (17), these give every Cartesian second jet of both complete boundary circles. Neither boundary is a flat collar: its nonzero slope has been retained.

Since $\log A\le3c/2$,
$$
 \log\frac{a_f}{a_1}
   =256\log A+255d
   <\frac{3\sqrt2}{8}+\frac1{2048}
   <\frac{27}{50}.
$$
The elementary series estimate
$$
 e^x\le1+x+\frac{x^2}{2(1-x/3)},\qquad 0<x<3,
$$
follows from $n!\ge2\cdot3^{n-2}$ for $n\ge2$. At $x=27/50$ its right side is $7043/4100<7/4$. Hence
$$
 \frac12<a_f<\frac78.
 \tag{18}
$$

By (9) and $K(d)<3d/2$,
$$
 \log P_f
   =256\log B+255K(d)
   <-\frac{5\sqrt2}{8}+\frac3{4096}
   <-\frac45.
$$
Since $e^{4/5}>1+4/5+(4/5)^2/2>2$,
$$
 0<P_f<\frac12.
 \tag{19}
$$
Also $B e^{K(d)}<1$, so the successive block entrance slopes decrease. Throughout each retained block $p/P_j\le1+5c$, and in each connector $p$ increases only to the next entrance value. Thus on the whole input
$$
 0<p<1+5c<\frac{33}{32}.
$$
It follows that
$$
 0<H_f=\int_{1/2}^{a_f}p(r)\,dr
       <\frac{33}{32}\frac38
       =\frac{99}{256}<\frac25.
 \tag{20}
$$

The actual angle of the generating tangent to the outward horizontal is $\beta=\arctan p$. Consequently
$$
 \beta_{\rm in}-\beta_{\rm out}
    >\arctan1-\arctan(1/2)
    =\arctan(1/3)>\frac3{10}.
 \tag{21}
$$
For the last strict inequality, integrate $1/(1+x^2)$ from $0$ to $1/3$ and bound the integrand below by its endpoint value. The local positive buffers and joins do turn back slightly; (21) is the net change between the actual ends, not a false monotonicity claim.

The exact meridian length is also specified by finite quadratures. On block $j$ it is
$$
 a_j\int_{-L}^{L}R_t(t)
       \sqrt{1+\left(2P_jR_t(t)/c\right)^2}\,dt,
$$
and on its following connector it is
$$
 a_jA\int_0^d e^y
       \sqrt{1+\left(P_jB e^{K(y)}\right)^2}\,dy.
 \tag{22}
$$
Their finite sum is the intrinsic radial length of this one input. Radius, height and length are not recomputed from a desired boundary pose. In particular the true reserve over its end chord is the value
$$
 \ell^2-(a_f-1/2)^2-H_f^2>0
 \tag{23}
$$
of these fixed expressions. Positivity follows alternatively from the strict triangle inequality for the integral of the nonconstant unit meridian tangent; (21) makes its nonconstancy explicit. This note makes no quantitative assertion that (23) already allows a prescribed nonaxisymmetric inner-disk pose.

## 5. Both curvatures over every block and join

For the graph $z_r=p>0$, the absolute principal curvature values are the absolute values of
$$
 \kappa_r=\frac{p_r}{(1+p^2)^{3/2}},
 \qquad
 \kappa_q=\frac{p}{r\sqrt{1+p^2}}.
 \tag{24}
$$
With the upward normal used below, the eigenvalues of $dN$ are the negatives of these quantities. Formula (24) also gives the signed meridional turning rate $\beta_s=\kappa_r$ in meridional arclength.

Throughout a retained oscillator block, (4) gives
$$
 \kappa_r
  =\frac{p}{(1+p^2)^{3/2}}\,
       \frac{c^2(t^2-1)R(t)}{a_jR_t(t)^2}.
$$
Use $|t^2-1|\le1$, $a_j\ge1/2$, (7), and
$$
 \frac{p}{(1+p^2)^{3/2}}\le\frac{2}{3\sqrt3}<\frac25.
$$
Then
$$
 |\kappa_r|
   <\frac25\,
       \frac{8(1+3c/2)}{(1-5c)^2}
   <\frac25\cdot8\cdot\frac{103}{100}
   <\frac{33}{10}.
 \tag{25}
$$
The middle inequality follows directly by substituting $c<1/512$ in the increasing rational expression. This is an absolute bound for the actual physical graph after all its amplitude and radius scalings.

On a connector, $p_r=k_Jp/r$, so
$$
 0<\kappa_r
      <\frac32\frac{2/5}{1/2}=\frac65.
 \tag{26}
$$
Everywhere, $0<\kappa_q<1/r\le2$. Equations (16), (25) and (26) prove the same strict $33/10$ bound across every seam, over all angles and over the complete fixed radial width. There is no separate uncontrolled interval at which a large logarithmic derivative is converted into a large physical curvature.

## 6. One global signed normal product for the entire band

Individual normal products of pieces would not prove a product for their union. We instead use the single globally defined graph $z=h(r)$ furnished by (17). Parameterize its generating curve by arclength $s$, so
$$
 r_s=\cos\beta>0,\qquad z_s=\sin\beta>0.
$$
Its upward normal is
$$
 N=-\sin\beta\,e_r+\cos\beta\,e_z.
$$
For $|\tau|\le3/10$, the signed offset has generating coordinates
$$
 r_\tau=r-\tau\sin\beta,\qquad
 z_\tau=z+\tau\cos\beta .
 \tag{27}
$$
By (24)–(26),
$$
 r_\tau=r(1-\tau\kappa_q)>0,\qquad
 (z_\tau)_s=(1-\tau\kappa_r)\sin\beta>0,
 \tag{28}
$$
including the joins. For example $1-|\tau||\kappa_r|>1-(3/10)(33/10)=1/100$; the angular factor is greater than $1-3/5$.

Fix a world height $Z$ common to two proposed normal points. The signed levels whose offset meridians contain this height are precisely those satisfying
$$
 |\tau|\le3/10,\qquad
 z_{\rm in}+\tau\cos\beta_{\rm in}
       \le Z\le
 z_{\rm out}+\tau\cos\beta_{\rm out}.
 \tag{29}
$$
Both endpoint cosines are positive. The admissible levels thus form an interval, possibly with endpoints included. At any interior level with an interior meridian point, implicit differentiation at fixed $Z$ gives
$$
 \left.\frac{\partial r_\tau}{\partial\tau}\right|_Z
  =-\sin\beta
     -(1-\tau\kappa_r)\cos\beta\,
         \frac{\cos\beta}
              {(1-\tau\kappa_r)\sin\beta}
  =-\frac1{\sin\beta}<0.
 \tag{30}
$$
The same strict ordering extends to the allowed interval endpoints by continuity; if it has positive length, integrate (30) on its interior. Thus two distinct admissible signed levels cannot have the same radius at this height. On a single level, the strict inequality in (28) gives a unique meridian point. Since $r_\tau>0$, the azimuth then gives a unique material angular label.

This proves injectivity of
$$
 (r,q,\tau)\longmapsto F(r,q)+\tau N(r,q)
 \tag{31}
$$
on the whole compact product
$[1/2,a_f]\times\mathbb S^1\times[-3/10,3/10]$.
Its differential is nonsingular by the two stretch factors in (28) and the unit normal direction. Hence (31) is an embedding. In particular the argument covers a point in one oscillator block paired with a point in any other block or connector, and opposite signed distances.

Because this is a surface with boundary, (31) is the claimed full surface-normal product, not a claim about all normal cones of its boundary as a closed set. Nor does it control a pair containing an additional cap that has not been supplied. A closed completion must pay those pairs on its own full geometry.

## 7. The exact physical operator and its spectral scope

Set $X=\sqrt c\,t$ on each block. By (2) and (4),
$$
 r_{XX}=(X^2-c)r,\qquad
 p=\lambda r_X,\qquad
 \lambda=\frac{2P}{a\sqrt c}>0 .
 \tag{32}
$$
For an actual axial-height mode $u(r)e^{imq}$ the homogeneous physical equation is
$$
 {\cal L}_m u=(p u_r)_r-m^2\frac{p_r}{r}u.
$$
A direct substitution, keeping the same unknown $u$, gives the exact forced identity
$$
 -\frac{r_X}{\lambda}{\cal L}_m u
    =-u_{XX}+m^2(X^2-c)u
    =:{\cal H}_m u.
 \tag{33}
$$
There is no Liouville-dependent extra potential in (33). The positive bounded source factor on this retained finite block and the ordinary physical measures must still be carried when using its inverse.

In particular, varying the positive physical input values $a,P$ changes the radius, slope, height and source normalization in (4), but not the modal operator $\mathcal H_m$ on its stated $X$ interval. More generally one could vary a positive increasing radial solution of (32) through that finite interval; the same operator identity holds wherever $r,r_X>0$. The definite input in this note uses (2), not that more general unchosen freedom.

For the **auxiliary whole line** $X\in\mathbb R$, the standard Hermite realization of $\mathcal H_m$, for $|m|\ge1$, has eigenvalues
$$
 \Lambda_{mn}=|m|\big(2n+1-c|m|\big),\qquad n=0,1,\ldots .
 \tag{34}
$$
They satisfy a uniform, explicit nonzero gap:
$$
 |\Lambda_{mn}|\ge2^{-21}.
 \tag{35}
$$
To verify it, put $j=|m|$ and $z=2n+1$. The integer
$1024^2z^2-2j^2$ is nonzero. If $|\Lambda_{mn}|\le1$, then
$z\le cj+1/j$ and
$$
 |\Lambda_{mn}|
 =\frac{j\,|1024^2z^2-2j^2|}
        {1024^2(z+cj)}
 \ge\frac1{1024^2(2c+1/j^2)}
 >2^{-21}.
$$
If the absolute eigenvalue is larger than one the bound is automatic. The omitted angular mean $m=0$ is a different operator and has no such whole-line gap. There is no contradiction with the positive solution $r$ of $\mathcal H_1r=0$ used on the retained finite interval: that solution is not a whole-line square-integrable eigenfunction.

The actual hyperbolic interval is $-\sqrt c<X<\sqrt c$. Its full characteristic travel is
$$
 T=\int_{-\sqrt c}^{\sqrt c}\sqrt{c-X^2}\,dX
    =\frac{\pi c}{2}.
 \tag{36}
$$
It is the same in every block, and $|\sin(mT)|\ge c_T/|m|$ for a fixed positive constant. For example one may take $c_T=2^{-21}$. Indeed for the nearest integer $l$ to $jc/2$, the nonzero integer $2j^2-(2048l)^2$, followed by the difference-of-squares factorization and $2048l\le\sqrt2j+1024$, bounds that distance below by
$1/(2048\cdot1027j)$. Use $|\sin(\pi x)|\ge2\operatorname{dist}(x,\mathbb Z)$ and $1024\cdot1027<2^{21}$. These are full integer statements, not assertions only about the two seeded angular modes.

The retained finite block ends at $X=\pm L\sqrt c$, strictly inside positive forbidden regions. Its actual input is a pair of Cauchy quantities, not a chosen decaying whole-line eigenfunction. If
$$
 {\bf u}_X=
 \begin{pmatrix}0&1\\m^2(X^2-c)&0\end{pmatrix}{\bf u},
 \qquad {\bf u}=(u,u_X)^T,
 \tag{37}
$$
its exact transfer matrix is defined by this finite interval and has determinant one. In the physical flux state $(u,p u_r)$ it is conjugated by
$\operatorname{diag}(1,\lambda)$. Equation (37), together with the true positive connectors, is the matrix to compose for a physical band boundary problem.

We do **not** identify the spectrum of a Dirichlet problem at $\pm L\sqrt c$ with (34). A boundary condition at these cuts is an additional choice. Positive-buffer localization, as used explicitly in R1028, can give appropriate large-mode comparisons for such a choice, with constants depending on the actual buffers. It is not an all-integer replacement for checking its finite modes. Similarly (35) for every separate auxiliary block does not prove an all-integer gap, a two-mode kernel, or any prescribed return for the 256-block product.

For complete specificity, on the actual joined band the physical first-order state equation is
$$
 \frac{d}{dr}
 \begin{pmatrix}u\\v\end{pmatrix}
 =
 \begin{pmatrix}
   0&1/p\\
   m^2p_r/r&0
 \end{pmatrix}
 \begin{pmatrix}u\\v\end{pmatrix},
 \qquad v=p u_r.
 \tag{38}
$$
All coefficients and every seam value in (38) have been fixed by (1)–(17). Any future natural-tail, planar-end, cap or midpoint row must be applied to this actual full transfer. The mean, any finite kernel and the nonlinear characteristic corrections require their actual equations as well.

## 8. What this input supplies for the macro problem

[R1028](R1028-a-narrow-physical-two-mode-joint-exact-finite-serial-assembly-and-a-whole-image-support-estimate-with-the-disk-held.md) already supplies true narrow two-mode joints and finite nesting; it also proves why the tilt of near-planar thin joints cannot be multiplied into a macroscopic result at fixed total width. The present input is a different finite object. It specifies a non-shallow physical band, its actual amount of meridional turning, every boundary and joining jet, and a uniform normal product across the whole band, while keeping exactly solvable modal oscillator blocks.

The spectral distinction is also consistent with [R1237](R1237-one-optical-mean-controls-finite-accumulation-of-the-resonant-oscillator-spectrum-under-non-small-angular-potentials.md): an auxiliary spectral or Fredholm result does not settle the finite kernel and the actual boundary rows of a nonlinear cap or annulus. Here the physical identity (33) is particularly direct, but does not remove that obligation.

The value $N=256$ is fixed in the input. Increasing its evaluation accuracy must keep (1)–(17), the same material period, the same original field and all its boundary data. No sequence of increasing block counts is offered as a way to suppress a metric defect.

This band is not yet joined to the macro spindle of R1243, and it does not have tilted planar disks at its ends. Its induced first form is exactly radial because (5) is a surface of revolution; the rotation/material-shift cancellation would give the same map on this particular reference. Thus (21) is not a nonrigid phase, not $\delta_{\rm mat}$, and not a proof that a prescribed macro inner pose exists.

What is now available for a subsequent genuine return problem is a fully defined finite-width geometric and spectral input rather than a formal negative well with unspecified physical shape. To obtain the nonaxisymmetric macro donor one must solve its actual static height or frame equations with real inlet and outlet rows, preserve the required full circle periods, and prove the full normal product after any caps are attached. The small solution of R1025 and the thick local graft of R1252 remain valid separate results; their amplitude intervals have not been extrapolated to (21).
