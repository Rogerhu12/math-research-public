# A physical height, a horizontal support and a single circumference equation on the registered shoulder

**Proved.** Work first in intrinsic meridian arclength $s$, with fixed material $ds^2+D(s)^2 dp^2$, $D>0$ and $p$ of period $2\pi$. These formulas construct spatial surfaces and describe precisely the remaining conditions on them. The original numerical goal on the complete closed shell, including both stationary grip components, the opposite-image separation and all normal balls of radius $0.1D_0$, remains a separate test. We use $D_0$ only for the initial spatial diameter.

## 1. A height and a horizontal support on the same closed latitude

Fix the horizontal frame $n=(\cos\theta,\sin\theta,0)$, $t=n_\theta$ and the upward unit vector $e$. For smooth periodic scalar fields $h,z$ put
$$
 X=h n+h_\theta t+z e,\quad \rho=h+h_{\theta\theta}>0,\quad
 L=(\rho^2+z_\theta^2)^{1/2},\qquad
 \cos\lambda=\rho/L,\quad\sin\lambda=z_\theta/L .
$$
The first two coordinates parameterize a strictly convex horizontal curve by its normal, and the height may vary around it. Horizontal translations are the first harmonics of $h$. The inward horizontal bending of a fixed outer cap, where present, is kept in the actual cap map. A support representation on an interval is used only where the horizontal projection has positive curvature.

Write $h=a(s)+h_*(s,\theta)$, with $h_*$ of zero angular mean. For given $h_*,z$, the only positional freedom needed to attain circumference $2\pi D$ is the scalar $a$. Set $a_0=-\min_\theta(h_*+h_{*\theta\theta})$. On $a>a_0$ the derivative of the mean length is $\langle\rho/L\rangle>0$. The mean length tends to infinity as $a$ tends to infinity. Thus there is a unique such $a$ exactly if $D$ exceeds the limiting mean length at $a_0$. At equality a strictly positive projection cannot be inferred. This root preserves the height of every point in the support parameter and every nonconstant horizontal support mode.

Fix an angular lift with $p_\theta=L/D$ and keep its integration constant $a_*(s)$. It has degree one. At fixed material angle the radial derivative is $X_s-X_\theta p_s/p_\theta$. In the orthonormal frame $n$, $\cos\lambda\,e-\sin\lambda\,t$, $T=\cos\lambda\,t+\sin\lambda\,e$ its components are
$$
 h_s,\qquad W=\cos\lambda\,z_s-\sin\lambda\,h_{s\theta},\qquad
 V=\cos\lambda\,h_{s\theta}+\sin\lambda\,z_s-Dp_s .
$$
Hence $G=D^2$, $F=DV$, $E=h_s^2+W^2+V^2$. Differentiation at the original angle gives the cancellation
$$
 V_\theta=-\cos\lambda\,h_s+\lambda_\theta W+(D_s/D)L.
$$
Indeed $D p_{s\theta}=L_s-D_sL/D$ and $L_s=\cos\lambda(h_s+h_{s\theta\theta})+\sin\lambda z_{s\theta}$. No angle-independent integration constant has been discarded.

At each regular point let $k=(\cos\lambda,-\lambda_\theta)$ and $b=D_s L/D$. If $|b|<|k|$, the only choices yielding $E=1$, $V_\theta=0$ and $V=0$ after a suitable angular shift are
$$
 (h_s,W)=\frac{bk}{|k|^2}\ \pm\
 \sqrt{1-b^2/|k|^2}\frac{(\lambda_\theta,\cos\lambda)}{|k|},
 \qquad z_s=(W+\sin\lambda\,h_{s\theta})/\cos\lambda .
$$
Here $k$ never vanishes on the strict support chart. The branches agree at equality, and $|b|>|k|$ precludes an exact rate at that point for these prescribed functions and this horizontal frame. A smooth branch must extend around the whole circle and through any changes of branch. The two scalar rates must be derivatives of the same two functions $h,z$ on the whole band, including the integrated end data. For these compatible rates $V$ is constant along each circle. The single shift rate $a_*'$ can remove that constant. Its radial integral must give the required difference of the actual two end registrations modulo $2\pi$, with the selected relative winding. Both spatial end positions and all their prescribed derivatives still have to match. Pointwise choice of the two signs alone gives none of these global conclusions.

## 2. The same circumference correction on a measured spatial body

Let $X(y,\theta)$ be any periodic regular spatial family, where $ds=m(y)dy$, and take a fixed horizontal orthonormal frame for both $n(\theta)$ and $t(\theta)$. The raw angular variable can now be the old material angle. Add $u(y)n(\theta)$ to $X$, so the height is preserved at each raw point. Set
$$
 f(u)=\langle |X_\theta+ut|\rangle,\qquad f(u)=D(y).
$$
This convex coercive equation can be bracketed on its increasing branch. Its derivatives below apply wherever the selected root has nonzero angular speeds and $f_u=\langle T\cdot t\rangle>0$, with $T=Y_\theta/|Y_\theta|$, $Y=X+un$. In particular, strict convex projection is a sufficient geometric condition in the actual support angle. In arbitrary registered coordinates this equation changes a specified horizontal displacement mode. A missing root or loss of its positive derivative is recorded and admits no implicit differentiation. On a smooth root branch
$$
 f_u u_y=D_y-\langle T\cdot X_{y\theta}\rangle,\quad
 f_u u_{yy}=D_{yy}-\left\langle
 \frac{|Y_{y\theta}|^2-(T\cdot Y_{y\theta})^2}{|Y_\theta|}
 -T_\theta\cdot X_{yy}\right\rangle .
$$
The last term follows by integration by parts on the full circle. It needs only two material derivatives. For a Cartesian change $U$ of the original body, $\dot u=-\langle T\cdot U_\theta\rangle/f_u$. Writing $\dot T=(I-TT^\top)(U_\theta+\dot u\,t)/|Y_\theta|$ gives
$$
 \dot u_y=-\langle\dot T\cdot Y_{y\theta}+T\cdot U_{y\theta}\rangle/f_u.
$$
The registered columns at a common raw angle are $Y_y-Y_\theta p_y/p_\theta$ and $Y_\theta/p_\theta$. Their coefficient derivatives include the variations of both $p_y$ and $p_\theta$. For the angular primitive, its second radial derivative is the partial-integral formula with the boundary contribution $[T\cdot Y_{yy}]_0^\theta$ in R921. These expressions are continuous for a $C^2$ input under the given strict inequalities, by smoothing on compact regular charts or directly by the fundamental theorem and integration by parts. All fixed-material validation grids still invert their own true angular maps.

An optional $C^2$ spatial window $w\in[0,1]$, equal to zero on both prescribed open end collars, can replace $u$ by $wu$. A matching angular registration interpolates its increasing lift with the identity using the same window. The end material map and the spatial surface then agree with the complete incoming two-jets on both collars. Exact circumference correction applies where $w=1$ and the exact root and primitive are used. The transition regions and finite angular approximation require all three Gram tests. Finite shape increments need their own reach, diameter, grip, seams and opposite-image checks, including the other independently moving wing.

## 3. Obtaining the support data to two radial derivatives from measured curves

For a measured periodic curve parameterized by $p$, let $q=X_p^{xy}$ and let $\theta=\arg q-\pi/2$ have a degree-one increasing lift. Write $l=\nabla\arg q$, $H=\nabla^2\arg q$. For $f=X^x,X^y,X^z$, the moments $I_f=\int f\,v(\theta)\theta_p\,dp$ with smooth periodic $v$ give the spatial Fourier coefficients in support angle. The coefficients of $h$ follow from $h=X^x\cos\theta+X^y\sin\theta$. An integration by parts gives $I_f'=\int v(f_y\theta_p-f_p\theta_y)\,dp$. Applying it once more and eliminating $\partial_p X^{xy}_{yy}$ gives
$$
 \begin{aligned}
 I_f''=\int {}&v(f_{yy}\theta_p-2 f_{yp}\theta_y-f_p H[q_y,q_y])
       -f_p v'\theta_y^2\\
 &+X_{yy}^{xy}\cdot(f_{pp}v l+f_pv'\theta_p l+f_p v Hq_p)\,dp .
 \end{aligned}
$$
In fact $\theta_{yy}=H[q_y,q_y]+l\cdot \partial_pX^{xy}_{yy}$. The derivative of $l$ under the final integration by parts is $Hq_p$. The final expressions use only the measured six spatial traces. A local smooth approximation preserving $|q|>0$ and $\theta_p>0$ justifies the formula for $C^2$ families. A pointwise finite sample of these inequalities does not extend their validity to a whole band.

The absolute size of $E-1$ and the mixed component of a nonplanar candidate are independent tests. Neither the circumference correction nor a closed curve generated at every latitude settles the full fixed-metric problem.
