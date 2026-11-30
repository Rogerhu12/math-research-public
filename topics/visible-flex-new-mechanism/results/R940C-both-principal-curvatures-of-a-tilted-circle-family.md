# Controlling both principal curvatures of a bent R940C circle family

Use any common increasing regular meridian coordinate $s$ and a fixed horizontal axis for the tilt. Let $(e_1,e_2,e_3)$ be the positively oriented frame with $e_1'=u e_3$, $e_3'=-u e_1$, $e_2'=0$. Here $u=\theta'$ and $v=u'$. With $e_r=e_1\cos p+e_2\sin p$, $e_p=-e_1\sin p+e_2\cos p$, consider
$$
 X=C+\rho e_r,\qquad C'=Z'e_3,\qquad \rho>0 .
$$
The reference material on this band is $(\rho'^2+Z'^2)ds^2+\rho^2dp^2$. The initial frame is vertical. Where the controls vanish near the held upper disk, its position and both jets agree with the registered reference.

Set $A=\rho'$, $B=Z'+\rho u\cos p$, $E=A^2+B^2$ and assume $E>0$. Then $X_s=Ae_r+Be_3$, $X_p=\rho e_p$, and $N=(A e_3-B e_r)/\sqrt E$. Differentiating at fixed $p$ gives
$$
 X_{ss}=\rho''e_r-Bu e_1+(Z''+2Au\cos p+\rho v\cos p)e_3,\qquad
 X_{sp}=A e_p-\rho u\sin p\,e_3,\qquad X_{pp}=-\rho e_r .
$$
In the tangent frame $(X_s/\sqrt E,X_p/\rho)$ the shape matrix is $\left(\begin{smallmatrix}a&b\\ b&c\end{smallmatrix}\right)$ with
$$
 a={A Z''-B\rho''+u\cos p(2A^2+B^2)+A\rho v\cos p\over E^{3/2}},\quad
 b=-{Au\sin p\over E},\quad c={B\over \rho\sqrt E}.
$$

Fix a positive curvature allowance $k$. When $|c|<k$, both principal curvatures have absolute value at most $k$ precisely when
$$
 -k+{b^2\over k+c}\ \le a\ \le k-{b^2\over k-c}.
$$
These are the two Schur complement tests for $kI\pm S\succeq0$. If $|c|>k$ there is no admissible $v$. If $|c|=k$ the exact condition is $b=0$ and $|a|\le k$. At fixed $s,u,p$ the quantity $a$ is affine in $v$. If $A\rho\cos p=0$, test the constant term against these bounds. Otherwise they form an interval in $v$, with the endpoints exchanged for a negative coefficient. Intersecting the intervals over $p$ is necessary and sufficient for the complete latitude of this circular family. Smooth clamped controls can link the intervals across meridians, with their common continuous $v$ and the integral $\theta(s)=\int u\,ds$. The accumulated centers must be integrated with the same $\theta$ to give a single spatial field.

The three Gram components on this family are $E,0,\rho^2$. Consequently the exact whole-circle relative metric budget $\eta$ is equivalent to
$$
 2|Z'|\rho |u|+\rho^2 u^2\le \eta(A^2+Z'^2).
$$
In particular it limits possible total tilt as in the original tilted-circle result. A fixed finite spatial increment that makes the rings noncircular must be evaluated anew with all its derivatives after a change of base tilt. The analytic intervals above apply only to the circular base. A finite rule in $p$ samples the intervals. The physical enlargement radius for the final closed shape is $0.1D_0$ using its actual initial diameter; the local curvature condition alone does not prove global reach.
