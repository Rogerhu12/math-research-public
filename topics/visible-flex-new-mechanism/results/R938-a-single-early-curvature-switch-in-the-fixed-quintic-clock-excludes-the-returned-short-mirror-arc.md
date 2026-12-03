# The first fixed quintic clock turns too early for the returned short mirror

**Classification.** The radius $.55$, pole height $1.218$ and bridge length $L=.885$ refer to the two registered endpoints of the [wide spindle return](R938-five-registered-rims-of-the-ruled-spindle-and-the-first-complete-bridge-to-its-widest-rim.md). The following exclusion applies to a $C^2$ mirror-preserving isometric bridge whose end data are in the stated open windows. It already holds for the relaxed endpoint-window problem. Passing from numerical end data to the exact negative-shoulder endpoint requires an enclosure in these windows. All decimals used in inequalities below denote exact rationals.

Use physical unit meridian arclength $s$. On the short mirror write $X_s=(\sin\theta,\cos\theta)$ in radial and upward coordinates. The supplier output gives the original-label displacement and two unit tangent components
\[
(\Delta r,\Delta z,w_0,w_1)=(.17946872692055,.67737227085097,.35645624666765,-.82577478769674)
\]
to the displayed precision. The proof only requires $\Delta r>.175,\ \Delta z<.680,\ .36<\theta_0<.37,\ -.98<\theta_1<-.96$, with both specified tangent vectors in the upward half-plane. Here $\theta_1$ initially denotes its principal choice. Fix a curvature bound $B=4.55$. It applies if the reach is at least $.25$, or if it is at least $D/10$ at the stated opposite pole heights (then $D\ge2.436$).

## A sign test on the **whole** meridian

Let $p(s)$ be the quintic matching $(p_0,v_0,a_0)$ and $(.55,v_1,0)$ at $0,L$. Write the cubic $p''$ in Bernstein form on $s/L$. Its controls are
\[
 d_0=a_0,\quad d_1=20(.55-p_0)/L^2-(12v_0+8v_1)/L-2a_0,\quad
 d_2=20(p_0-.55)/L^2+(8v_0+12v_1)/L+a_0,\quad d_3=0.
\]
The true profile obeys $.818<p_0<.823,\ .036<v_0<.042,\ .173<a_0<.175$ and $-.801<v_1<-.798$. Indeed $p(0)=2.56/\pi$ at the original waist and on the last $.21$ of the true shoulder $p''=.46^2p$; integrating twice with its earlier nonnegative velocity gives the two sharpened lower bounds. The lower bound for $a_0$ follows from $.818$ and $.46^2$. The previously established positive-to-flat taper gives the generous stated $v_1$ window. Substitution yields $d_1<-.40,\ d_2<-3.28$. After division by $(1-x)^3$ the sign of $p''(Lx)$ is that of $d_0+3 d_1 y+3d_2 y^2$ for $y=x/(1-x)$. This decreases strictly from a positive value and is negative at $x=.08$; already $.175(.92)^2-1.20(.08)(.92)-9.84(.08)^2<0$. Hence the single interior zero obeys $s_*<.08L$. The same test on exact dyadic coefficients applies independently to the finite registered reference. Its intrinsic curvature alone is within budget. In particular the endpoint bounds above give $|d_i|<4.14$ and all six radius controls are at least $.55$, hence $|K|<4.14/.55$ in the bridge. The true donor disks have $K=1/.35^2$ or a smaller absolute value in the taper and the flat annulus. The true negative shoulder has $|K|\le.46^2$.

On a spatial mirror of the registered map, $X_s$ is in the mirror plane and $X_u$ is perpendicular to it. In particular $II_{su}=0$ on that axis. A unit-speed material meridian is a geodesic, so $X_{ss}$ is normal to the surface. Its signed normal curvature equals $\theta'$ up to one constant orientation sign. Alternatively reflection parity follows directly by differentiating the symmetry twice. Thus everywhere that $K$ is nonzero the Gauss equation forces $\theta'\ne0$. This uses only a $C^2$ immersion and a continuous shape operator. Each of the two complementary intervals has monotone heading. Furthermore the whole angular turn is at most $BL<4.03$, which gives the principal terminal lift since $2\pi-(.37+.98)>4.9$. At the first switch the heading lies between $.36-4.55(.08L)>0$ and $.37+4.55(.08L)<.70$. The terminal interval is therefore decreasing and the whole curve stays in $[-.98,.70]$. This conclusion does not presuppose upward motion on the interior or a particular sign at the left end.

## A projection the registered chord cannot pay

Set $\psi=-.14,\ C=\cos(.84)$ and $v(\phi)=(\sin\phi,\cos\phi)$. On the whole angular range $g(\theta)=\cos(\theta-\psi)-C$ is nonnegative. The path must traverse $[-.96,.36]$. Integrating a primitive of $g$ and using $|\theta'|\le B$ gives
\[
 \Delta r\sin\psi+\Delta z\cos\psi-LC
       =\int_0^L g(\theta(s))\,ds
       \ge \frac{\sin(.5)+\sin(.82)-1.32C}{4.55}>.071.
\]
Indeed $\sin(.5)>.479$, $\sin(.82)>.730$, and $.667<C<.668$. On the other hand $\sin(.14)>.139$ gives an upper bound $.680-.175(.139)-.885(.667)<.066$. All displayed trigonometric inequalities follow by the alternating series through order eight with the first omitted term. This proves the exclusion with an explicit open margin. The positive-curvature portion and the two mirror conditions are essential to this argument. In particular the separate, curvature-bounded, common-length axis paths retain their independent geometric meaning.

## A joint choice of radius and spatial axes

Choose three signed continuous weights $w,c_0,c_1$ with magnitudes at most one and two everywhere positive fields $b_0,b_1$. Define
\[
 p''=w c_0 c_1 a,\quad \theta_i'=w c_i b_i,\quad
 \ell_i=-c_{1-i}a/(pb_i).
\]
Then $\theta_i'\ell_i=-p''/p$ everywhere, including at switches of either axis. If $b_i\le B$, $|a|\le Bp_{\min}b_i$ and $p\ge p_{\min}>0$, both required curvatures are bounded. Taking $w(L)=0$ and $c_i(L)\ne0$ allows two different finite nonzero terminal circumferential curvatures and zero meridian curvatures. The initial choices $w=c_i=1$ accommodate the positive initial angular accelerations. Choosing separate signs permits the long and short meridians to turn in opposite directions on part of the bridge. A meridian with $\ell_i$ of either sign still must agree continuously with each original signed end curvature.

The zeroth and first moments of $w c_0 c_1a$ fix the right radius and slope, and the zeroth moments of $w c_i b_i$ fix both right tangent directions. Integrating $(\sin\theta_i,\cos\theta_i)$ tests all four physical position conditions. These data can be computed together before freezing the common metric. On each full latitude with $K>0$ the shape operator is definite and its sign is continuous around the circle. Let $\epsilon_i$ be the sign of the actual normalized $X_u\times X_s$ dotted with the chosen unit plane normal on mirror $i$. The two signed radial curvatures must have the same sign there. Thus whenever $\epsilon_0\epsilon_1 c_0c_1<0$ and $w>0$ the radius must obey $p''\ge0$. With $w\ge0$, it suffices to impose $\epsilon_0\epsilon_1 a\le0$ on every such span. The signs must agree with the actual coorientation at both hard ends. This further necessary condition is incorporated before testing positions. A successful pair leaves the full angular bridge and its normal tube to be constructed.
