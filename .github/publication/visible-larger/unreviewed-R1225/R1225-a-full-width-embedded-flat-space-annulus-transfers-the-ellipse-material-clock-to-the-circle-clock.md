# R1225. A full-width embedded flat space annulus transfers the ellipse material clock to the circle clock

Take the actual normalized ellipse perimeter $f=R_0\in(1.541,1.543)$ from R1221 and the finite width $L=1.25$. One nonplanar embedded annulus realizes $dw^2+f^2dq^2$ for every material and through the complete quarter-period shift. Its two prescribed angular clocks label the azimuth of the *surface normal*. Both spatial exit curves and their two-jets are solved on the same surface. They are different from the old planar ellipse and circle. On this strip $\delta_{\rm mat}>.992$, $D_0<4.60$, and $|k_{\max}|<1/.47$. The two exits require closing pieces, and the local curvature bound does not certify all distinct-foot normal chords.

## 1. Actual data and a finite periodic ordinary equation

Put $h=\sqrt{4\cos^2u+\sin^2u}$, $\rho=4/h^3$, $W(u)=\int_0^u(h-f)$, $J=W+h'$, $q_0=u+J/f$ and $q_1=u$. Then $q_0'=\rho/f$. In the open quadrant $(0,\pi/2)$, $\rho$ increases from $.5$ to $4$ with mean $f$, so $J<0$ there and vanishes at both ends. Similarly $W>0$ because $h$ decreases and has mean $f$. Hence $|J|\le|h'|\le1$. With the true degree-one lifts define
$$
 b=(q_1-q_0)/L,\qquad \psi=\arctan(fb).
$$
Both functions are odd and $\pi$-periodic. On the quadrant $0\le fb\le .8$. There is a smooth odd $\pi$-periodic function satisfying
$$
 \theta''=(1-\theta'^2)\tan(\psi-\theta),\qquad
 -.30\sin 2u\le\theta\le0\quad(0\le u\le\pi/2),\qquad |\theta'|\le.60. \tag{1}
$$

Write $\phi=-\theta$ and $B=.30\sin 2u$. Its two Dirichlet values are zero. First note the strict supersolution inequality $4B>(1-B'^2)\tan(\psi+B)$ in the open quadrant. With $c=\cos 2u$, $s=\sin 2u$, set
$$
 k(c)=[1.5/\sqrt{2.5+1.5c}-.221]/1.25 .
$$
The Fourier estimates for this ellipse in R1223 give $W/s>.221$; also $h'/s=-1.5/h$. Thus $fb\le k(c)s$. Since $\tan(.30s)\le .31s$ by convexity, the tangent addition formula gives the sufficient test
$$
 k(c)(1.372-.732c^2)<.89+.1116c^2.
$$
For $c\ge0$ use $k(c)\le k(0)<.583$. For $c=-d<0$ take consecutive $d$ endpoints $0,.20,.30,.37,.44,.52,.62,.74,.89,1$. Each $[a,b]$ satisfies $k(-b)(1.372-.732a^2)<.89+.1116a^2$, using only the stated positive square root.

On the compact convex set of functions with zero Dirichlet values and Lipschitz constant at most one, clamp a trial $\phi_0$ to $[0,B]$. Integrate $p'=-\tan(\psi+\operatorname{clamp}(\phi_0))$, choosing the unique additive constant with $\int_0^{\pi/2}\tanh p=0$. Strict monotonicity, the two limits at infinity and the uniform bound of the forcing give existence, uniqueness and continuous dependence of this constant. Map the trial function to $\int_0^u\tanh p$. This continuous self-map has a Schauder fixed point. The output is concave and nonnegative. At an interior positive maximum of $\phi-B$, the derivatives would agree and $\phi''=-(1-B'^2)\tan(\psi+B)>B''$, a contradiction. Thus the clamp is inactive. Concavity and the barrier's endpoint slopes give $|\phi'|\le.60$. Odd reflection at each endpoint and uniqueness of the smooth equation with value and slope there give a smooth periodic extension of $\theta$. Only one such solution is needed.

## 2. Cartesian integration, common frame and actual periodic exits

Use $n=(\cos u,\sin u,0)$, $T=(-\sin u,\cos u,0)$ and the vertical $e_z$. Define
$$
 Z=-\theta',\quad \ell=\sqrt{1-Z^2},\quad N=\ell n+Ze_z,\quad
 P=N\times T=-Zn+\ell e_z,
$$
$$
 Y=\cos\theta\,T+\sin\theta\,P,\quad
 X=-\sin\theta\,T+\cos\theta\,P,\quad R=X+fbY .
$$
Then $Y\times X=N$. The in-plane connection of $(Y,X)$ along $u$ vanishes because $\theta'+Z=0$. Since $T'\cdot N=-\ell$, $P'\cdot N=-Z'/\ell$ and $Z'=-\ell^2\tan(\psi-\theta)$, the real frame obeys
$$
 Y'=aN,\qquad X'=-fb\,aN,\qquad
 a=-\ell\,\frac{\cos\psi}{\cos(\psi-\theta)}<0,\qquad R'=fb'Y. \tag{2}
$$
Integrate $\Gamma_0'=f q_0'Y$ and set
$$
 q(w,u)=q_0(u)+wb(u),\quad d=q_u=(1-w/L)\rho/f+w/L,\qquad
 {\mathcal F}(w,u)=\Gamma_0(u)+wR(u). \tag{3}
$$
The clock is an orientation-preserving degree-one diffeomorphism for every $w$. The horizontal parts of $Y$ reverse under a half-turn and its vertical component $\ell\sin\theta$ is odd at both quadrant axes. The weight $q_0'$ has the two reflection symmetries. Thus the full vector period of $\Gamma_0'$ is zero. The same true position, all frame vectors, and the upper $\Gamma_1=\Gamma_0+LR$ close without a deck displacement. Choose the common horizontal center as origin, with the two planes of reflection as coordinate symmetry planes.

In the $(w,u)$ chart the position derivatives are $f dY$ in $u$ and $R$ in $w$. On the true $(w,q)$ chart they are $F_q=fY$ and $F_w=R-fbY=X$. This proves all three metric identities. The three material second derivatives are
$$
 F_{qq}=faN/d,\qquad F_{wq}=-fbaN/d,\qquad F_{ww}=fb^2aN/d. \tag{4}
$$
The same formulas apply one-sided at the two ends. The lower and upper clocks are exactly $q_0$ and $q_1$. For every fixed $w$ the horizontal projection of its spatial ring is a strictly convex centered curve: $\det(Y_{xy},Y'_{xy})=-a\ell\cos\theta>0$, and the tangent degree is one since its $T$ component is positive. Positive degree-one curvature gives a unique support in each direction. Neither exit can lie in a plane. Its full-dimensional projection and half-turn symmetry with equal opposite heights would make the plane horizontal; then $fd\ell\sin\theta\equiv0$ and (1) would force $\psi=0$.

## 3. Embeddedness over the complete width

The ruling's vertical component is
$$
 0<R_z=\ell(\cos\theta+fb\sin\theta)
       =\ell\cos(\psi-\theta)/\cos\psi\le1.
$$
Uniformly $R_z>.575$ since $\ell\ge.8$ and $\cos(.30)-.8\sin(.30)>.719$. Within $.35$ radians of either axis, $|\sin 2u|<.645$, $|\theta|<.194$ and $|fb|\le1.024|\sin 2u|<.661$, giving $R_z>.681$. The sign and the bounds continue by symmetry. The lower-exit vertical range satisfies
$$
 \Delta z_0\le .30\int_0^{\pi/2}\rho\sin 2u\,du=.400.
$$
Indeed $dh=-1.5\sin(2u)\,du/h$ gives the integral $4/3$. The upper range is at most $.30 f<.463$. The full ranges equal at most the single-quadrant variations by the reflection symmetries and the sign of $\sin\theta$.

At every actual height $z$ extend every ruling to that same horizontal plane, using $w_z(u)=(z-\Gamma_{0,z}(u))/R_z(u)$. The full extended ring has $d(w_z,u)>0$, even where it extends past a material boundary. In fact let $d_0=\rho/f$. For $d_0<1$ the lower zero of $d$ would require an additional length $Ld_0/(1-d_0)$. Within $.35$ of the major axis this exceeds $.598$, whose product with $.681$ is greater than $.400$. Further from that axis, still with $d_0<1$, $d_0>.371$, giving a product greater than $.423$ with $R_z=.575$. At the other end, for $d_0>1$ the additional length to zero is $L/(d_0-1)$. Within $.35$ of the minor axis this exceeds $.781$, whose product with $.681$ is greater than $.463$. Away from that axis $\rho/f<1.66$, which gives the required upper margin with $.575$. Since $R_z>0$, all actual heights lie between $\min\Gamma_{0,z}$ and $\max\Gamma_{1,z}$. These are precisely the two possible worst extensions.

The derivative of that whole extended level at fixed $z$ is
$$
 fd(w_z,u)(Y-Y_zR/R_z)=fd(w_z,u)(\ell/R_z)T .
$$
The level is therefore a simple strictly convex complete plane curve with its true normal-angle parameter. All points actually present at that height lie on this one curve. Distinct heights cannot intersect, and the height on each ruling increases strictly. This proves injectivity and hence embedding of the entire compact annulus including both actual boundaries.

## 4. A material chord witness, all oblique diameters, and curvature

Let $x_0,y_0>0$ be the horizontal semiwidths of the first exit along its two axes. Its half-turn pairs have exactly equal opposite heights. Their physical chords are $2x_0,2y_0$. Put $g=\cos\theta-1$. It vanishes at both quadrant ends, $|g|\le .045\sin^2 2u$, and $Y_{xy}=\cos\theta\,T-g'n$. Integration by parts against the lower angular density gives
$$
 (x_0-y_0)-1=\int_0^{\pi/2}g\,[2\rho(\sin u-\cos u)-\rho'(\cos u+\sin u)]\,du .
$$
The term $1=2-1$ comes from the actual ellipse. The bracket is nonpositive until at least $\cot u<2/11$. For $\sin u\ge\cos u$ substitute $\rho'/\rho=9\sin u\cos u/(4\cos^2u+\sin^2u)$; with $t=\cot u$ its sign is that of $2-11t-t^2-8t^3$. On the remaining interval put $s_0=\pi/2-u<.18$. The bracket is at most $2\rho\le8$, and $1-\cos\theta\le s_0^2/2$ by the Lipschitz bound. Thus $x_0-y_0>1-4(.18)^3/3>.992$. Under $F_t(w,q)=F(w,q+\pi t/2)$ the opposite marked pairs at the two axes are exchanged at $t=1$. The triangle inequality for their true chord lengths yields $\delta_{\rm mat}\ge x_0-y_0$ even after any reflected or unreflected rigid motion.

For a bound on every cross-angle diameter, the first exit satisfies in the first quadrant
$$
 x(u)-x_{\rm ell}(u)
 \le .045\left[\rho(u)\cos u+\int_0^{\pi/2}\rho'\cos u\,du\right]<.109,\qquad
 y(u)-y_{\rm ell}(u)\le .045\rho(u)\sin u\sin^2 2u<.093 .
$$
For $x$ integrate from the $y$ axis, retaining the boundary term and the positive part of $g(2\rho\sin u-\rho'\cos u)$. The integral $\int\rho'\cos u=2-.5$ and $\max\rho\cos u<.89$. For $y$ integrate from the $x$ axis; its bulk terms $g(2\rho\cos u+\rho'\sin u)$ are nonpositive. Bound the remaining factor by $16c^2/(1+3c^2)^{3/2}<2.06$, with $c=\cos u$. Strict convexity and the two reflection planes place this quadrant in the first horizontal quadrant. Its horizontal norm is therefore at most $2+\sqrt{.109^2+.093^2}<2.144$.

On the second exit its horizontal support in direction $e$ is one quarter of the total variation of its $e$-coordinate, by centered convexity. Compare $Y_{xy}$ with $T$: their difference in norm is at most $.045\sin^2 2u+.18|\sin 2u|$ by (1). The entire density there is $f$, giving horizontal circumradius at most $f[1+(.045\pi+.72)/4]<1.90$. Every intervening point is on the straight segment between the corresponding end points and thus has horizontal norm less than $2.144$. The vertical range is at most $L+\Delta z_0\le1.65$. Consequently
$$
 D_{\rm strip}<\sqrt{(2\cdot2.144)^2+1.65^2}<4.60,\qquad
 \delta_{\rm mat}>.2D_{\rm strip}.
$$

Equation (4) is rank one, with its sole nonzero principal curvature in absolute value
$$
 |k_{\rm strip}|=\frac{|a|(1+f^2b^2)}{fd}=
 \frac{\ell}{fd\cos\psi\cos(\psi-\theta)} .
$$
Here $fd\ge\min(\rho,f)$. With $c=\cos 2u$, $j=1-c^2$ the denominator factor $\cos\psi\cos(\psi-\theta)$ is at least
$$
 [1-(.045+.30k(c))j]/[1+k(c)^2j].
$$
This uses $\cos\theta+fb\sin\theta$ in the numerator and $\tan\psi=fb$. For a complete endpoint check take the $c$ intervals with endpoints
$$
 -1,-.75,-.40,0,.20,.35,.45,.50,.55,.60,.65,.70,.75,.80,.85,.90,.95,1 .
$$
On each $[a,b]$ put $j_0=1-\min_{[a,b]}|c|^2$, $m_0=\min(1.541,4/(2.5+1.5b)^{3/2})$. Direct substitution yields
$$
 m_0[1-(.045+.30k(a))j_0]>.47[1+k(a)^2j_0].
$$
All constants use the actual width $L=1.25$. Thus $|k_{\rm strip}|<1/.47$ throughout the whole strip. A focal bound does not by itself certify distinct-foot normal chords or the nearest-point geometry after adjoining other materials.

## 5. Actual remaining closure

Both exits are material geodesics at intrinsic separation $L$ and have nonzero normal curvature. Their full world boundary positions and jets follow from (2)–(4). Closing pieces must match these data, continue the same angular movie, and pay a global normal radius on the closed surface. The present strip's image is constant under its material shift. Strictly positive shape displacement requires an actual closing construction. Neither that extension nor all signed normal products of the resulting closed body follow from the curvature comparison in §4.
