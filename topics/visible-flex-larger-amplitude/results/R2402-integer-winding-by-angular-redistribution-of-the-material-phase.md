# R2402. Allocate a single integer winding by the transverse curvature budgets of a full annulus

**Angular allocation.** Consider an annulus swept by compact transverse segments of the R2398 problem. Let the first characteristic label $u$ have period $2\pi$. Use any local second asymptotic coordinate $v$ along those segments. The integration origins form a section. Put
$$
 H(u)=\sqrt3\,(L(u)+R(u))/\pi,\qquad
 \mathcal N=\frac1{2\pi}\int_0^{2\pi}H(u)^{-1}\,du ,
$$
using extended nonnegative values for reciprocals. Assume smooth carrier and slope data with strict carrier curvature margin on a compact annulus as in R2398. Then the largest admissible integer winding of an increasing circle relabeling has the following sharp leading-curvature test. Every admissible degree $m$ satisfies $m\le\mathcal N$. Every positive integer $m<\mathcal N$ works with strict slack. No assertion about equality at a positive integer is needed.

Indeed the two reciprocals and $I$ of R2398 are intrinsic under a change of second label. With $\bar v=\chi(v)$ $b$ and $dv$ transform oppositely, $\Gamma^1_{22}$ acquires the squared inverse derivative, and $\Gamma^1_{22}\,dv/b$ stays unchanged. This also deals with the overlap of local second labels. Moving the basepoint of $I$ changes the two maxima by opposite constants.

Use $\bar u=\theta(u)$ with positive $w=\theta'$ of mean one and fast angle $m\theta(u)$. Then
$$
 \bar b=b/w,\quad\bar a=a/w,\quad
 \bar\Gamma^1_{22}=w\Gamma^1_{22},\quad
 \bar\rho_\pm=\rho_\pm/w^2,\quad
 \bar I=wI .
$$
The physical leading load is unchanged. Hence $\bar H=wH$ and $m wH\le1$. Integration gives necessity. For sufficiency take smooth periodic strict majorants $l>L,r>R$ so close that
$$
 J=\sqrt3(l+r)/\pi,\qquad N=\langle1/J\rangle_u>m .
$$
These exist by compactness and monotone convergence, first adding a positive uniform constant and then approximating the continuous maxima. Take $w=1/(NJ)$. It has the required mean and $m wH<1$. In the new labels use the two physical reciprocal-slope parameters
$$
 (\bar l,\bar r)=w(N/m)(l,r).
$$
Their sum is $\pi/(\sqrt3 m)$ and they strictly exceed the required maxima. This gives precisely the R2398 construction at $h=1/m$. Choose the smoothing scale uniformly, using a common even mollifier in the fast angle. Integration on the two moving linear pieces shows that their convolution is smooth in $u$ as well. Normalize to unit RMS on each line. All correctors in R2390 are periodic in the same label. With smooth data identically unloaded on end collars, and zero slow height there, they vanish on the collars and glue to the bare position.

**Price of integer winding.** Since $\mathcal C$ is homogeneous of degree two and $G_{22}$ is unchanged, the limiting absolute cubic price at every slow point is the R2398 formula with arguments $(l+I,r-I)$ multiplied by just $(N/m)^2$. Thus one integer, for example the largest integer strictly below $N$, gives a common explicit loss factor on every transverse segment. This uses a circle reparametrization with variable density in place of the maximum of $H$ as the scale constraint.

For a continuous family of such smooth data on a common compact parameter interval, continuous also in the required spatial derivatives and with common strict margins, the construction works with a single integer $m<\inf_t\mathcal N(t)$. A uniform small majorant error suffices by the increasing open cover obtained from $\langle1/(H+\epsilon)\rangle>m$. Use periodic smoothing of the maxima in $u$ with uniform slack and fix the additive constant of $\theta$ at the marked origin. This yields continuous spatially smooth positions, exactly the initial map if unloaded there with zero offset. Neither the passage to sharply cornered slopes nor taking the angular majorants close is uniform in higher derivatives. These must be paid at finite wavelength.
