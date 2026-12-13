# A variance remainder in the two-normal price and the short outer routes on the long bend

**Proved.** For the price with the two endpoint normal lines there is a gain measured by a weighted variance of the unit tangent along any comparison curve. The weight need only pay for the actual turning rate of the normal and a scalar total. This gives the full directional comparison, **with no limiting loss**, in the region where a small longitudinal displacement of an outer mark from a stationary cut and a small meridian penetration of the shoulder can occur together on the [long bend](R940-a-long-bend-with-one-whole-stationary-side-and-only-two-unpaid-disks.md). The initial side length can be shorter than the developed straight segment. We allow the moving outer radius to increase from $3.934$ to over $6.57$ while the entire cut remains prescribed. Further boundary pairs and the actual common filling are separate questions.

## 1. Weighting the tangent variance

Use angular speed and length units for normal radius one. For endpoint normals $N_i$, displacement $D$ and a unit $e$ write
$$
 \phi_i=\arcsin |e\cdot N_i|,\qquad f(a)=a-\sin a,\qquad
 P=\sup_e\{e\cdot D+f(\phi_0)+f(\phi_1)\}.
$$
Let an absolutely continuous comparison curve join the endpoints with speed $T$, unit tangent $V$ and an absolutely continuous unit field $N$ perpendicular to $V$ with the prescribed normal lines at its ends. Values of $V$ where $T=0$ are irrelevant. Write $z=|N'|$. Suppose
$$
     z\le k\le T,\qquad
     \int k\ge \pi-2+\frac2\pi\int z.                                \tag{1}
$$
Then
$$
       P\le\int k+\left|\int(T-k)V\right|
        =\int T-\min_{|e|=1}\frac12\int (T-k)|V-e|^2.              \tag{2}
$$
The exact expression on the right also permits one to bound the saving below using just one component of $V$ and a free scalar in place of that component of $e$.

In fact for fixed $e$ let $\phi=\arcsin|e\cdot N|$ and $a=\min\phi$. Then $|\phi'|\le z$ by spherical distance. Write $W(u)=1-\cos u$. On each side of a point attaining the minimum apply the primitive of $W-W(a)$ to get
$$
 \int k W(\phi)\ge
   f(\phi_0)+f(\phi_1)-2f(a)+W(a)\left(\int k-\phi_0-\phi_1+2a\right).
$$
For $0\le a\le\pi/2$,
$$
                 f(a)\le(1-2/\pi)aW(a).
$$
To see this, for $a>0$ the ratio to $aW(a)$ is the integral from zero to one of $(\sin(ua/2)/\sin(a/2))^2$. The latter ratio of sines is increasing in $a$ by monotonicity of $v\cot v$. Now $\phi_0+\phi_1-2a\le\int z$ and $\phi_0+\phi_1\le\pi$. Taking the convex combination with weights $2/\pi,1-2/\pi$ gives $\phi_0+\phi_1-(4/\pi)a\le\int k$. Thus the two charges are paid by $\int kW(\phi)$. Since $e\cdot V\le\cos\phi$, (2) follows.

## 2. The local comparison on one moving side

Use the parameters and coordinates of the long bend. Put
$$
 H_0=2.45,\quad R=B+b=3.934,\quad P_t=C+b\in[R,6.58),\quad
 U=2H_0+\pi b,
$$
and let
$$
 a(u)=b\left[1-\cos\min\left(\pi,\frac{(u-H_0)_+}{b}\right)\right].
$$
For a point of the stationary cut at meridian distance $d$ from the outer rim and a point of the outer rim at initial longitudinal distance $m$ from that cut take **any** path on the initial angular rectangle, without excursions to the far cap. Write $\ell$ for its length. For $d\ge H_0$ the true target data satisfy
$$
                           P\le \ell                                \tag{3}
$$
on the following rectangles, with $\delta=d-H_0$:
$$
\begin{array}{c|c}
  \delta & 0\le m\le m_*\\ \hline
 [0,.60]&1.80\\
 [.60,.75]&1.50\\
 [.75,.90]&1.20\\
 [.90,1]&.75
\end{array}
$$
In particular $\ell\ge d\ge H_0>\pi/2$ and the comparison of [Section 1 of the four-disk proof](R940-an-exact-middle-cylinder-and-all-spatial-end-normal-inequalities-on-four-free-disks.md) holds. If $0\le d\le H_0$ and $0\le m\le4.70$ a target curve of length at most $\ell$ with the indicated endpoint normals and normal speed at most one exists directly.

For the latter assertion, suppose the maximum transverse coordinate $w$ on the initial route exceeds $H_0$. Projection to the angular interval and transverse variation give
$$
 \ell^2\ge m^2(1-a(w)/R)^2+(2w-d)^2 .
$$
Now $1-(1-a(w)/R)^2\le (w-H_0)^2/(bR)$. Also
$$
 4w(w-d)\ge4w(w-H_0)\ge
     \frac{4U}{U-H_0}(w-H_0)^2\ge\frac{4.70^2}{bR}(w-H_0)^2 .
$$
Thus $\ell\ge\sqrt{m^2+d^2}$, as holds immediately if $w\le H_0$. The developed segment on the new cylindrical outer wall does the job.

### A lower bound on arbitrary initial routes for $d\ge H_0$

Parametrize by constant speed on $[0,d]$. Put $q=m/d$, $L=\sqrt{1+q^2}$. The developed length is $dL$. The transverse coordinate $u$ goes from $d$ to zero, and we set
$$
    E=\int_0^d |u'+1|^2,\qquad
    A=\delta_*+\frac{m_*^2}{4d_-},\qquad
    c=\frac{2-A^2/(2bR)}{2bR(1-A^2/(2bR))^2}.
$$
Here and below $\delta_*$ is the upper endpoint of the row, $d_-$ the least possible $d$ there. Assume $\ell\le dL$, since the other case follows directly by the target segment below. By transverse variation $w\le d+m^2/(4d)$, so $(u-H_0)_+\le A$. Consequently
$$
 (1-a(u)/R)^{-2}\le 1+c(u-H_0)_+^2.
$$
Cauchy applied to the longitudinal travel in the metric $du^2+(1-a(u)/R)^2 dx^2$ gives
$$
 \ell^2\ge d^2+dE+\frac{m^2}{1+(c/d)\int_0^d(u-H_0)_+^2}
 \ge d^2+m^2+dE-\frac{cm^2}{d}
           \left(\sqrt{\delta^3/3}+\frac{d\sqrt E}{\pi}\right)^2.
$$
For the second inequality compare $u$ with $d-s$ in $L^2$ and use the zero-endpoint interval Poincaré inequality on $u-(d-s)$. The quadratic in $\sqrt E$ is bounded below by its unrestricted minimum. With
$$
 c_1=\frac c{1-cm_*^2/\pi^2},\qquad
 c_2=\frac{c_1}{\sqrt{1-c_1\delta_*^3/(3d_-)}}
$$
this gives
$$
 \ell^2\ge d^2+m^2-\frac{m^2}{d}c_1\frac{\delta^3}3,\qquad
 \ell\ge dL-\frac{q^2}{2L}c_2\frac{\delta^3}3.                       \tag{4}
$$
The last square root uses $m^2/(d^2+m^2)\le1$.

### The comparison curve and its saving

Take the actual diagonal on the target at meridian coordinate $u=d-s$, angular coordinate $\theta=qs/P_t$, $0\le s\le d$. It joins the prescribed physical marks since $m\le1.8$ always lies on the target outer bend. Its speed satisfies
$$
 T^2=1+q^2(1-a(u)/P_t)^2.
$$
The target length is at most
$$
 dL-\frac{q^2}{2L} c_3\frac{\delta^3}3,\qquad
 c_3=\frac{(1-\delta_*^2/(12b^2))(1-\delta_*^2/(4bR))}{6.58b}.        \tag{5}
$$
Indeed $L^2-T^2=q^2(2a/P_t)(1-a/(2P_t))$, and on the shoulder $2a\ge (u-H_0)^2(1-\delta_*^2/(12b^2))/b$ by the cosine expansion. The coefficient in (5) alone is smaller than needed in (4).

For the field of true unit normals take $k=z=|N'|$ on $0\le s\le\delta$ and $k=.59$ on the vertical wall $\delta<s\le d$. On the shoulder put $\eta=(\delta-s)/b$. There
$$
 z^2=b^{-2}+q^2\cos^2\eta/P_t^2,\qquad
 T^2-z^2\ge 1-b^{-2}+K q^2,\qquad
 K=(1-\delta_*^2/(2bR))^2-R^{-2}>0.
$$
On the wall $z=q/P_t<.19$. Its integral there is at most $1.80/R$. Since $.59H_0>\pi-2+(2/\pi)1.80/R$, (1) holds. In the saving of (2) we can reduce $T-k$ to the following constant weights on the indicated subintervals:
$$
 w_c=(1-b^{-2}+Kq^2)/(2L)\quad(0\le s\le\delta),\qquad
 w_v=.41\quad(\delta<s\le d).
$$

Use just the $z$ spatial coordinate of the tangent (distinct from the scalar speed notation above). On the vertical wall its value is $q\sin\theta/L$. Since $0\le\theta\le1.80/R<\pi/2$, its wall average $\bar V_z$ is at least $q\sin(q\delta/P_t)/L$. On the shoulder the same component is
$$
 V_z=\frac{q(1-a(u)/P_t)\sin\theta-\sin\eta\cos\theta}{T}
       \le\frac{q\sin\theta}{L}-\frac{\sin\eta\cos\theta}{L}.
$$
Here $(1-a(u)/P_t)/T\le1/L$. Thus
$$
   \bar V_z - V_z(s)\ge
   \frac{\delta-s}{bL}\cos(q_*\delta_*/R)
                        \frac{\sin(\delta_*/b)}{\delta_*/b},
      \qquad q_*=m_*/d_- .
$$
For the variance, first use Jensen on the wall. Minimizing over a free scalar then gives at least
$$
   \frac{w_vH_0}{w_vH_0+w_c\delta}
       \int_0^\delta w_c(V_z-\bar V_z)^2\,ds
$$
before the factor $1/2$ in (2). This also follows by splitting the shoulder into its mean and its own variance. Since $w_vH_0>1$ and $1-b^{-2}<.008$, the saving in (2) is at least
$$
 \frac{q^2}{2L} c_4\frac{\delta^3}3,\qquad
 c_4=\frac{1}{1+\delta_*(.008+Kq_*^2)/(2L_*)}
      \frac{K}{2b^2 L_*^2}
      \left(\cos(q_*\delta_*/R)\frac{\sin(\delta_*/b)}{\delta_*/b}\right)^2,
 \qquad L_*=\sqrt{1+q_*^2}.
$$
We used monotonicity of $(.008+Kq^2)/\sqrt{1+q^2}$ for $q\ge0$.

For the four successive rows, substitution gives the following bounds. For example the alternating sine and cosine expansions through degree 9 with the next term error suffice.
$$
\begin{array}{c|ccc}
 m_* & c_2\text{ upper}& c_3\text{ lower}&c_4\text{ lower}\\ \hline
 1.80 & .337 & .143 & .214\\
 1.50 & .328 & .139 & .244\\
 1.20 & .332 & .133 & .231\\
 .75  & .329 & .130 & .228
\end{array}
$$
Hence $c_3+c_4>c_2$. Combining (2), (4) and (5) proves (3). The argument covers $\delta=0$ and $m=0$ as well. The uniform gap in coefficients is useful here because the actual difference of lengths in question goes to zero as both labels approach the corner of the curved region. The proof compares the real initial paths with the real prescribed data. It does not impose the diagonal comparison curve as part of a future isometric filling.
