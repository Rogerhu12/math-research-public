# Two transported curvature integrals exclude an exact R924 bridge at the required reach

Assume a $C^2$ exact isometric immersion of the original R924 material with its held left Enneper collar. Assume the completed marked embedded shell has reach at least $0.03$ times the diameter of its reference image. These requirements are inconsistent already on the first $1/64$ of material arclength beyond the prescribed left cut. There is no symmetry, Fourier, or meridian ansatz in this conclusion.

## A physical diameter and a material elliptic circle

[R910 §2](R910-a-short-flat-component-a-wider-marked-rim-and-a-complete-fixed-moving-metric.md) specifies the hard circle on the outer planar rim. At phase zero its radius in Euclidean space is $R_b=\operatorname{fl}(1.02)+3/10>1.31999$. The two stationary material points at angles $0$ and $\pi$ have positions $(R_b,0,Z_t)$ and $(-R_b,0,Z_t)$. The same circle and the enlarged marked R906 closure are retained in R914, R917 and R924. Consequently the required reach $\tau$ satisfies
$$
\tau\ \ge\ 0.03\,\operatorname{diam}(F_0)\ \ge\ 0.06R_b\ >\ 0.0791.
$$
This is a physical chord in the fixed part of the shell.

Measure $s$ from the first bridge's left Enneper cut, and write $g=ds^2+D(s)^2d\phi^2$, $U=D'$. Here $L=47/40$, $\epsilon=1/2048$. The endpoint data come from
$$
 r_0+r_0^3/3=3/4+(3/4)^3/3+1/200,\quad r_1=1/32-1/2048,\qquad
 \lambda_0=1,\quad \lambda_1=\frac{6/5}{1/32+(1/32)^3}.
$$
For $i=0,1$ the endpoint triples are
$$
 D_i=\lambda_i r_i(1+r_i^2),\quad
 U_i=\frac{1+3r_i^2}{1+r_i^2},\quad
 A_i=\frac{4r_i}{\lambda_i(1+r_i^2)^3}.
$$
The monotone cubic at $.753$ and $.754$ brackets $r_0$. Direct substitution, using positive denominators, gives $1.179<D_0<1.184$, $1.180<D_1<1.182$,
$$
 |D_1-D_0|<.01,\quad 1.72<U_0<1.73,\quad 1<U_1<1.01,\quad
 .77<A_0<.80,\quad 0<A_1<.01.
$$
The [original R917 radius provider](../scripts/r917_tilted_annulus_and_exact_three_connector_material.py) defines the underlying quintic $P$, which matches all six endpoint data. In $x=s/L$ it is
$$
 P=D_0+U_0s+A_0s^2/2+c_3x^3+c_4x^4+c_5x^5.
$$
Writing $\Delta=D_1-D_0$, the exact coefficients are
$$
\begin{split}
c_3&=10\Delta-(6U_0+4U_1)L-(3A_0-A_1)L^2/2,\\
c_4&=-15\Delta+(8U_0+7U_1)L+(3A_0/2-A_1)L^2,\\
c_5&=6\Delta-3(U_0+U_1)L+(A_1-A_0)L^2/2 .
\end{split}
$$
The preceding rational intervals give $-20<c_3<-18.3$, $0<c_4<27$, $-12<c_5<0$. For $s_*=1/64>2\epsilon$ the actual R924 radius is $P$, so
$$
 D''(s_*)< .80-\frac{6(18.3)}{64L^3}+\frac{12(27)}{64^2L^4}<-.20.
$$
In particular this entire material circle has strictly positive intrinsic Gauss curvature $-D''/D$.

We also need the slope on the whole route, including the short R924 join. On $0\le s\le1/64$ the coefficient bounds give
$$
 |P''|\le .80+\frac{120s}{L^3}+\frac{324s^2}{L^4}+\frac{240s^3}{L^5}<2.1,\qquad |P'|<1.77.
$$
On $[0,2\epsilon]$ the exact left Enneper continuation $D_E$ has $|D_E'|<1.75$ and $|D_E'''|<3$, the latter from $4(1-5r^2)/(1+r^2)^5$. The displayed coefficients give $|P'''|<81$ on this short interval. Since $P,D_E$ match through second order at zero, $|P-D_E|\le14s^3$. The [actual R924 join](../scripts/r924_matched_open_Enneper_collars_and_fixed_whole_metric.py) is $(1-w)D_E+wP$ on $[\epsilon,2\epsilon]$, where $0\le w\le1$ and $|w'|\le15/(8\epsilon)$ by the quintic smoothstep. The extra derivative term is bounded by $[15/(8\epsilon)]14(2\epsilon)^3<.001$. The exact open collar, short join and remaining polynomial therefore all satisfy $|U|<2$.

## Weak Codazzi transports the two opposite signs

Choose a continuous unit normal on the annulus and use the orthonormal frame $X_s,X_\phi/D$. Denote its second-form entries by $k,\omega,a$ in radial, mixed, angular order. They are continuous. Commuting weak mixed derivatives of the $C^1$ frame gives the Codazzi identity and the pointwise Gauss identity
$$
 (D a)_s=Uk+\omega_\phi,\qquad ka-\omega^2=-D''/D .
$$
These are precisely the material identities used in the R938 angular-spectrum argument. For a fixed angular interval $I=[u,v]$, angular mollification of its indicator, followed by distributional integration in $s$, gives
$$
 \frac{d}{ds}\int_I Da\,d\phi
 =\int_I Uk\,d\phi+\omega(s,v)-\omega(s,u).
$$
Continuity of $k,\omega,a$ identifies the traces at the endpoints and makes the right-hand side continuous. Thus this integrated identity holds up to the initial circle without assuming third derivatives of the immersion.

Reach at least $\tau$ bounds the operator norm of the shape operator by $1/\tau$. Equivalently, Taylor expansion along every tangent direction in the two rolling-ball inequalities bounds both signed normal curvatures by $1/\tau$. It follows that $|k|,|\omega|\le1/\tau$ in the displayed orthonormal frame. Hence for any angular interval of width $\pi/3$,
$$
 \left|\int_I Da(s_*)\,d\phi-\int_I Da(0)\,d\phi\right|
 \le \frac{(2+2\pi/3)}{64\tau}<.81 .
$$
The strict bound follows from $\pi<22/7$ and $\tau>.0791$.

For one of the two global choices of normal the exact hard data are $D_0a(0,\phi)=-2r_0\cos(2\phi)/(1+r_0^2)$. The opposite orientation multiplies all signs together. On $I_0=[-\pi/6,\pi/6]$ and $I_1=[\pi/2-\pi/6,\pi/2+\pi/6]$ the initial integrals have opposite signs and common magnitude
$$
 \frac{2r_0}{1+r_0^2}\frac{\sqrt3}{2}
 > \frac{1.506}{1+.754^2}\,(.866)>.83 .
$$
Their magnitudes at $s_*$ still exceed $.02$ and their signs still differ. But $ka-\omega^2>0$ at every angle of that circle, so $a$ never vanishes. Its continuity on the connected circle forces a single strict sign. The two sector integrals of $Da$ must then share that sign, which is the contradiction.

The exclusion applies to the original fixed R924 metric and hard physical data, including arbitrary spatial fields and insertion choices if they realize these same data and metric. It also applies to the stronger fixed reach $0.12$. The calculation does not convert a measured metric error into a bound on its derivatives or on its Gauss curvature. It therefore does not settle a prescribed nonzero near-isometry tolerance. Modifying the R924 radius changes the transport and the locations of its elliptic circles and requires a separate argument.
