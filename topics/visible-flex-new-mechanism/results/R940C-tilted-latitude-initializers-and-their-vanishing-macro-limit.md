# R940C. Tilted circular sections on the complete broad shoulder and sleeve

Follow the exact meridian of R940C from the fixed upper planar grip through its free annulus, rounded cap and central sleeve. Write its radius and height as $\rho(s),Z(s)$, with $s$ increasing toward the lower end. Any regular meridian parameter may be used and $m^2=\rho'^2+Z'^2$. Set $e_2=(0,1,0)$, $e_1=(\cos\theta,0,\sin\theta)$ and $e_3=(-\sin\theta,0,\cos\theta)$. For a smooth tilt function, zero on the protected open collar, put
$$
 C'=Z'e_3,\qquad
 Y=C+\rho(e_1\cos p+e_2\sin p).
$$
Initialize the center at the actual upper plane. Once $\theta$ reaches its terminal value, the entire remaining sleeve and lower cap undergo one common rigid motion. The true measured Cartesian centers and material jets cross the joins by the same formulas. In particular the term $\rho\theta'\cos p$ is a real normal velocity of a tilted ring. Differentiating gives
$$
 G=\rho^2,\quad F=0,\quad E=\rho'^2+(Z'+\rho\theta'\cos p)^2.
$$
Thus the actual largest relative metric error over the full material circle is
$$
 (2|Z'|\rho |\theta'|+\rho^2\theta'^2)/m^2.
$$
Given a budget $\varepsilon>0$ choose a clamped weight $|b(s)|\le1$ and prescribe
$$
 \theta'=b(s)\frac{\sqrt{Z'^2+\varepsilon m^2}-|Z'|}{\rho}.
$$
The scalar formula is invariant under oriented smooth meridian changes. Reverse its sign in a chart running in the opposite direction. At a horizontal flat portion the tilt per unit radial length can be as large as $\sqrt{\varepsilon}/\rho$. Orient the nonflat segments so that $Z$ is nonincreasing. Then $|Z'|=-Z'$ on the whole oriented meridian, including the flat segments, giving the same second traces at the marked and unmarked joins for matched $C^2$ input and smooth weight. The construction gives an immersion if $Y_s$ stays transverse to $Y_p$; for $\varepsilon<1$ its meridional speed is strictly positive by the relative bound. Its global embedding and rolling conditions require separate checks.

This family of perfectly circular sections alone cannot converge to exact isometry at a fixed macroscopic displacement. Indeed every such curve with this center law and relative error at most $\varepsilon$ satisfies $|\theta'|\le \sqrt{\varepsilon}\,m/\rho$. On the fixed interval where the tilt may change let $J=\int m/\rho$. This is finite because the transition stays away from both poles. Let $A=\int |Z'|$ along the complete meridian and $R=\max\rho$. Then $\sup|\theta|\le J\sqrt{\varepsilon}$, and the distance of each moving label to its value on the stationary reference image is at most $(A+R)J\sqrt{\varepsilon}$ by the displacement of its center and the rotation of its radius vector. The stationary grip is identical. The Hausdorff distance between any two phase images is at most $2(A+R)J\sqrt{\varepsilon}$. For the parameter choices of the computation the start and end windows are subsets of one fixed interval. This gives the stated degeneration uniformly, including when the chosen window varies. A fixed-angle rigid subbody is an initializer at finite distortion. To escape the circular restriction, the subsequent solver admits Cartesian fields depending independently on the meridian variable and azimuth all across the upper free annulus, cap and central sleeve. They vanish on the protected collar and match the true second traces. No part of the central sleeve is prescribed to remain a rotated exact open band in the general material problem.
