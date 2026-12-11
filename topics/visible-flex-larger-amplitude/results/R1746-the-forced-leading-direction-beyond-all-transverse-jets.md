# R1746. A departure invisible to every transverse jet still has a forced direction

All six continuum blends of [R1742](R1742-a-sliding-space-geodesic-and-the-reversed-time-returns.md) fail to have an exact common metric, already on any interval immediately after the strip. This holds with unlimited temporal resolution and arbitrary free analytic fields on the first cell with the prescribed traces. It is independent of the pole and any numerical fit. The proof also gives a condition when the first change of the fields occurs at an arbitrarily high finite order inside the flat factor.

## A comparison that sees beyond the jets

Let $x=0$ be the departing edge of an isometric family $X_t(x,q)$, analytic on a neighborhood of that edge for each time. Use the exact continuation for small positive $x$ as comparison. At zero write
$$
              X_x=L E,\quad X_q=T,\quad T_q=\nu_t(q)N
$$
with $L>0$ constant and a unit orthogonal frame $E,T,N$. Suppose $\nu_t^2$ is nonconstant in time at a dense set of labels. Consider an auxiliary position $Y_t(x,q,z)$ analytic in $x,z$ near zero with smooth label dependence, with
$$
 Y_t(x,q,0)=X_t(x,q),\qquad
 Y_{t,z}(x,q,0)=x^j Z_t(q)+O(x^{j+1}),\qquad
 Y_{t,zz}(x,q,0)=O(x^{2j})
$$
for some integer $j\ge0$. Take the expansions also in one label derivative. In blending angle and log speed data with an analytic difference beginning at order $x^j$, the last bound follows from the two factors of that difference in the second derivative. Assume the coefficient of $x^j$ in $\partial_z |Y_{t,q}|^2(x,q,0)$ is independent of time. In particular this holds when the angular speed for each independent $z$ is common.

Take $h(x)>0$ flat at $0^+$ with $a(x)=x^2 h'/h$ analytic at zero and $a(0)\ne0$. Use either of these cases.

1. $z(x)=h(x)$, with any $j$ as above.
2. $z(x)=1-e^{-h(x)}$, with $j=0$ as in R1742.

If the actual positions $Y_t(x,q,z(x))$ have common full metric then
$$
                    Z_t(q)=A(q)E+B(q)T .                                \tag{1}
$$
The coefficients must be common to every time. Thus the leading change must be purely tangential with the very same material vector field.

Indeed set $b(z)=z$ in the first case and $b(z)=-(1-z)\log(1-z)$ in the second. Since $x^2 z'(x)=a(x)b(z(x))$, the quantities
$$
      |x^2Y_x+a(x)b(z)Y_z|^2,\qquad
      (x^2Y_x+a(x)b(z)Y_z)\cdot Y_q
$$
are identical at every time as **germs in the two independent variables** $x,z$. The difference for any two times is analytic and vanishes on the flat graph. If the germ were nonzero, divide out the smallest power of $z$ with nonidentically zero analytic coefficient. This coefficient cannot be $O(z(x))$ for all small positive $x$, by its finite order of vanishing.

Since $b(0)=0,b'(0)=1$, the first $z$ derivatives at order $x^{j+2}$ of the first expression and $x^j$ of the second give respectively the time independence of $A=E\cdot Z_t,B=T\cdot Z_t$. Factors $x^2$ multiplying an ordinary derivative of $x^j$ raise its order by at least one. In the second $z$ derivative of the first expression, order $x^{2j}$ gives $2a(0)^2 |Z_t|^2$ alone. The terms involving $Y_{zz}$ or its ordinary $x$ derivative have an extra factor $x^2$ or $x^4$. A $b''(0)$ contribution need only be considered for $j=0$, when it is of order at least two.

Consequently $(N\cdot Z_t)^2$ is common. But the angular hypothesis says
$$
              T\cdot Z_t'=B'-\nu_t(N\cdot Z_t)
$$
is also common. Squaring the last product forces $N\cdot Z_t=0$ on the dense set, hence everywhere. This proves (1). No sign assumption on the new curvature, analytic dependence on phase, or even a connected phase set was used.

## Applying the comparison at a moving ruling exit

Use $x=(s-r_0)/L$ and $h=(x/.115)^3e^{-.021/x}/(1-x/.30)$ on the first cell in R1742, so $a(0)=.021$. Let $X$ be the true ruled surface extended past $r_0$. Take $Y$ to be the position obtained with independent weight $z$ on the free fields and $1-z$ on the ruling fields. The angular speed is common for every $z$, since the log speeds on both sides are. The normalization of the vertical tangent and the zero-mean primitive depend analytically on the two variables near zero. Indeed the complex mean in the normalization has positive real part at the edge, the angular domain is compact, and the first-cell formulas have uniform local analytic extensions. This applies to arbitrary further analytic harmonics or time functions as long as this spatial analyticity and the edge values are retained.

At $x=0$ the angular normal curvature is $\nu_t=kQ/(1+r_0\alpha')$. Its squared values at $t=0,1$ differ at a dense set by real analyticity in $q$. To check nonidentity, use $q=0$. At the inverted label $|u|\le.12(.164)<.020$. Thus at $t=0$ the angle $v=u+\pi t/2$ gives $\cos(2v)>.999$ and at $t=1$ it gives $\cos(2v)<-.999$. With $a\ge.438$ and the bounds in R1742 the former normal curvature is below $.14$ and the latter above $1.74$.

Take $Z=Y_z(0,q,0)$. The two speeds both equal one here, so $B'=0$ by (1). Also $E_q$ is normal to the surface because of the developable coordinates. Hence
$$
                         E\cdot Z_q=A'(q).                             \tag{2}
$$
Let $v_0=q+\phi$, $v=u+\phi$, $\psi=v-a\sin(2v)$ at the inverted label. The edge data for the free yaw and tilt and the corresponding true values are
$$
        \bar p=-a\sin(2v_0),\quad \bar w=b\cos(2v_0),\qquad
        p=\psi-v_0,\quad w=\delta=b\cos(2\psi)-\beta .
$$
We use $b$ here for the R1742 tilt amplitude. The first variation of the tangent under the blend has yaw component $c(\bar p-p)$ and unit tilt component $\bar w-\delta-\eta_t$, where $\eta_t$ is the scalar derivative of the mean phase correction on the circle. In the same orthonormal pair the binormal has components $(-D,c)/Q$, $D=\partial_\psi\delta$. Thus
$$
             A'(q)=\frac cQ\{\bar w-\delta-\eta_t-D(\bar p-p)\}.         \tag{3}
$$
All the quantities on the right at times $t,-t$ are the same functions of $v_0$ since the amplitudes are even and the mean used in $\eta_t$ is invariant under angular translation. These functions have period $\pi$. Equation (3) at those two times makes $A'$ invariant under the translation $\pi t$ for every $t$ in the time interval. It must be constant, and periodicity of $A$ gives $A'=0$.

Finally evaluate the braces at the two labels determined by $v=0,\pi/2$. There $D=0$ and $\psi=v$. Therefore the same scalar $\eta_t$ must equal both
$$
       \beta+b\{\cos(2r_0\alpha(0))-1\},\qquad
       \beta+b\{1-\cos(2r_0\alpha(\pi/2))\},
$$
where the arguments of $\alpha$ refer to $v$. Both values of $\alpha$ are nonzero by R1742, and $0<r_0|\alpha|<.020$. The two displayed numbers lie strictly on opposite sides of $\beta$. This is the contradiction.

The test detects a genuine compatibility failure arbitrarily close to the exact strip even though the two sides of the blend have identical jets there after composition with the cutoff. It does not rule out changing the unblended edge data, or evolving a common intrinsic metric off that edge by a different method. No numerical lower bound under refinement is inferred.
