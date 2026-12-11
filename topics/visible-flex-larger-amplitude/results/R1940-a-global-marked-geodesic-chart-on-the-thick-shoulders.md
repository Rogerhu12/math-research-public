# A global marked geodesic chart on both complete thick shoulders

**Status: proved.** On the northern R1920 shoulder, with every R1932 cap-pose parameter $|\lambda|\le.018$, geodesics launched orthogonally from the waist reach the cap once and foliate the whole annulus. Writing the material angle as $q(x,\theta)$ for launch label $\theta$, we have $|q_x|<.067560$ and the normal Jacobi length $J>.649$ everywhere. A choice of the actual relative R1924/R1932 seams retains $|q_x|<.068$ and $J>.64$. Central reflection gives the other shoulder. This applies to the area-normalized closed movie with all its reach and amplitude bounds.

Use $U=Y_x,V=Y_q$, $C=V\times U$, $A=C\times V$, $D=U\times C$. The raised $x,q$ connections on each Hessian column $H_{ij}$ are $(A\cdot H_{ij},D\cdot H_{ij})/|C|^2$. Put $p=q_x$ and $v=|U+pV|$. Then
$$
p'=-\Gamma^q_{xx}+(\Gamma^x_{xx}-2\Gamma^q_{xq})p+
(2\Gamma^x_{xq}-\Gamma^q_{qq})p^2+\Gamma^x_{qq}p^3,\qquad
p(0)=-U\cdot V/|V|^2.
$$
If $s$ is arclength, the normal component of the launch variation satisfies $J_{ss}=-KJ$, $J(0)=|V|$ and $z(0)=J_s/J=-A\cdot H_{qq}/(|C||V|^3)$. Thus $z_x=-v(K+z^2)$. Compute $K=[(C\cdot H_{xx})(C\cdot H_{qq})-(C\cdot H_{xq})^2]/|C|^4$.

Eight disjoint cosine-time interiors cover the 128 time intervals of R1920, with common boundary nodes. Each of the 768 longitudinal steps has size $1/240$. The 768 angular intervals are grouped into 64 packets. The three closed pose slabs have centers $-.012,0,.012$ and radius at least $.006$. The original coefficient, basis roundoff and tensor interpolation bounds enclose all six spatial jets. The code expands every jet error by another $8\,10^{-7}$ in Euclidean norm. Products use the two first-order norm radii plus their product; all regular denominators have strictly positive lower bounds. Vertex boxes, polynomial force intervals and comparison tests carry outward guards.

For each of the $3\cdot16\cdot64$ initial packets, enlarge the current angle interval by twice the step on either side under the temporary bound $|p|<2$. Take the coefficient hull on every intersected angular sector, with periodic wrap. Starting at the previous slope bounds, choose lower and upper affine barriers by enclosing the cubic on each barrier's own range. The code checks the strict derivative inequalities and that both entire lines retain $|p|<2$. Integrate those barriers outward to enclose the next angles. For $z$ use a lower affine barrier; its squared magnitude is bounded by its two endpoints. With upper $K$, bound $-v(K+z^2)$ from below using $|C|/|V|\le v\le|U|+|p||V|$ according to sign. Its endpoint derivative test is strict on each step. The upper bound on $z_x$ from bounded $v,K$ excludes positive blowup. Integrating $vz$ from below bounds $\log J$. All 3072 packets passed all 768 steps. The worst lower $\log J$ exceeded $-.431972$.

For the corrected seam take the small R1924 Hermite lifts and smooth bulk perturbation inside the six-jet allowance. Flatten the area ramp with arbitrarily small $C^2$ cost. On the shrinking final seam strips the remaining second derivatives are uniformly bounded by the relative construction, the rank stays positive and $\Gamma,K$ are uniformly bounded. Off them the remaining correction tends to zero in $C^2$. The smooth reference ray and its linear Jacobi ODE therefore change by $o(1)$ uniformly: integrate the bounded forcing on the short strips, then apply Gronwall to the reference flow on the complement. The waist initial slope, speed and geodesic curvature use the already matched tangential and first jets. Use fixed sufficiently thin strips. At every cut the area Jacobian identity $q_\theta=Jv/|C|>0$ and degree one give a circle diffeomorphism. In $(s,\theta)$ the complete metric is $ds^2+J^2d\theta^2$ through the cap hit. Each ray segment realizes the intrinsic annular distance from the waist since $|ds|_g=1$.

Let $L(\theta)$ and $Q(\theta)$ be the hit length and marked cap angle; put $\sigma=s/L$. In the initial orthonormal coframe the current Gram matrix is $P^\top P$ with
$$
P=\begin{pmatrix}L/L_0&\sigma[L'-(L/L_0)L'_0]/J_0\\0&J/J_0\end{pmatrix}
$$
at corresponding $(\sigma,\theta)$. Cap label alignment also requires $Q=Q_0$. These exact formulas expose the remaining physical discrepancies. At 17 phases the unshifted sampled maxima of $|Q-Q_0|, |L/L_0-1|, |J/J_0-1|$ were $.04641,.03011,.23760$. The same clock test completed at $\lambda=\pm.018$. Such samples alone give no invariant ppm exclusion.

The R1920 workflow path at `8e54c5990d04dda10d8efb5e13924c14ec6f0fe9` (run 48816570122) uses 384/192 steps and 161/81 angles. At `f8822e09994cf04db5dd9f067dcced6f7e4ac5a1` (run 48820324052) it proves the full directed result. ZIP SHA256 in word order for the three numerical and eight directed returns:
cf94e32f57e27c936a0050e83212d6bde4221b0d4b054574aa8c213dfd1861c1
abee85715abcaa882b5a714c02fbdc121645fc2e649e87c2a4d7ca08ea4e9a29
c328474e6bafc01fa70e8368b0ac8d3fbfdaf7aa6f7666c0206472c569485561
e12ed8ba67eccec7449d3122ca344da66e4e4e32d7a5f9e4d25fd8028f241706
6f693e1dec857f5e6040e862fa37704796ba1eadaa17afa87087fbaabd35c9d1
61a4b8360585e6f667f09bec086e3e59056d6ada0195828cfaf0b74cc5a65f27
7e7677259cdb6ff0991163e5073cd57292db7369131096c3ee91f43889671e1f
71b69ef89895e3775b0fbe62563cc8d77d95db2dfb65c2fa4b735250511e98af
88d9fb43be41d830a6e9c3cabc03b1f00a9afa1376569ce976d7b893a6ab54cd
174500e631c993a64b3e6bae208467e380c1326bc9170e67505b144c80bbcdc6
f9528e2aff4b8d368c59a1ea26d11c473ccf6d59eb3a88ad5f04c396e791acd4