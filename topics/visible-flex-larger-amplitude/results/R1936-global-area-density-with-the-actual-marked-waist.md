# Area density on the whole thick sphere with a fixed marked waist

**Status: proved.** The R1932 movie has material coordinates preserving both complete labeled R1876 disks and the R1820 waist for which the whole area-density ratio to time zero lies between $1-.8\,10^{-6}$ and $1+.8\,10^{-6}$. There is also a choice fixing the waist in which the complete area form is exactly constant. Both realize the same images, with $D_0<3.294$, marked displacement at least $.664$, distinct endpoint images and all-time reach $\ge.331$. R1928's two diagonal estimates apply in their own coordinates.

In the normalized polar basis on the complete cap, R1884 gives lower eigenvalue bounds $.48965$ for the positive second form $H$ and $2.92686$ for $3.014g_0-H$. Thus $g_0>1.13I$. The six original R1876 returns (run 48774312882) use length divisors $.6215589627,1.1828908852$, rounded up here. Recovering their absolute Gram bounds gives
$$
 (|\Delta E|,|\Delta f|,|\Delta G|)<10^{-6}(.012,.359,.320).
$$
The larger eigenvalue of the symmetric majorant with these entries is below $.557\,10^{-6}$. Consequently the full **relative metric operator** error on the two closed disks is below $.50$ ppm in every material direction. The square root of the two-dimensional relative determinant obeys the same error.

Write $\mu_t$ for the induced area form before changing labels. Both hemispheres have the same constant total area by the central reflection and the R1932 scalar choice. Initially the horizontal radius of the northern cap is at most $\sqrt{1.646^2-.92226^2}<1.365$; its height is in $[.92226,1.53517]$. Its strictly concave graph has convex superlevel projections in this radius-$R$ disk. Each has perimeter at most $2\pi R$. Bounding $\sqrt{1+|\nabla z|^2}$ by $1+|\nabla z|$ and applying coarea gives initial cap area at most $\pi R^2+2\pi R(1.53517-.92226)<11.2$. The initial shoulder area exceeds $7.785$ after the R1932 corrections.

On each hemisphere choose a smooth $\chi=1$ on both protected neighborhoods, zero elsewhere apart from collars of initial area less than $.1$ in the free shoulder. Choose the protected waist ribbon sufficiently narrow; its original area form is exact. By compactness the cap and waist density errors on the added collars are below $.55$ ppm. Choose $0\le\eta\le1$ on the remaining free shoulder with disjoint support and $\int\eta\mu_0>7.5$. Set
$$
 \nu_t=\mu_0+\chi(\mu_t-\mu_0)+a_t\eta\mu_0,\qquad
 a_t=-{\int\chi(\mu_t-\mu_0)\over\int\eta\mu_0}.
$$
Its mass is the original mass and $|a_t|<(.50\cdot11.2+.55\cdot.1)10^{-6}/7.5$. Its relative density error is below $.8$ ppm everywhere.

Here is a relative realization without time derivatives of the movie. On the free annulus write $\mu_t-\nu_t=f(x,q)dx\wedge dq$ with compact support. With $I(q)=\int f(x,q)dx$, choose a periodic primitive $B'=I$ using zero mass. Take $H(x)$ smooth, zero near the bottom and one near the top. A compact primitive of the discrepancy is
$$
 \beta=\left(\int_0^x f(s,q)ds-H(x)I(q)\right)dq-H'(x)B(q)dx.
$$
Integrate the auxiliary parameter $s$ from zero to one with $\iota_{V_s}[(1-s)\nu_t+s\mu_t]=-\beta$. The pullback of $\mu_t$ is $\nu_t$. This fixes the two protected neighborhoods. All operations depend continuously on $t$ in the spatial regularity needed for the $C^2$ maps and are supported away from the poles.

For exact area with a fixed waist, first match the densities on a small disk about each pole. Write $\mu_t=A_t(r,q)r\,dr\,dq$. Solve $\int_0^{R}A_t(s,q)s\,ds=\int_0^r A_0(s,q)s\,ds$ on each ray. The finite R1876 polynomials with the stated center correction give smooth one-sided polar expansions with bounded angular derivatives. Their Cartesian $C^2$ jets give a constant leading density and a linear first harmonic as the coefficient of $r$. Division of the integral equation by $r^2$ hence gives $R/r=\kappa+r\ell(q)+O(r^2)$, with $\ell$ a first harmonic and the corresponding differentiated remainders. The map $y\mapsto(R/r)y$ is $C^2$ also at the center. Here $|\kappa-1|<10^{-6}$; a cutoff to identity on a small doubled disk preserves strict radial monotonicity. The remaining difference is compactly supported between the pole neighborhoods and the exact waist, with zero mass on each hemisphere. The same primitive and flow with target $\mu_0$ now give the exact assertion.

Two original physical searches used the R1920 workflow path. Run 48809269511 at `8ea2c73cfcb8cc1446faacd1ad2c8f165629302c` completed six offset-flow tests. Run 48810078541 at `8e538cd6ec02a6b41a1c6573a590781797fa06c7` completed both 26-step fits. The independent relative $(E,f,G)$ maxima were $(.04722,.02115,.03381)$ and $(.05501,.02717,.03179)$, and the sampled $.331$ normal-ball ratios were $.99059,.98376$. These data are separate from the certificates. ZIP SHA256 by run and word:
6d81bed74fe3fdab6cbb84a9e42eeaa4c4d7dd86a7fbca603a139d477ed52ce2
bb495f4292a6bad5b114c23049d3689ccf3b81e8d9e76056f282a42ce2e6420b
48d022c889dea65897192bae5ea37f43ee8ea1704115f07139025832111ab069
0407c9d09b756b1e17636b8baabe8bdbc016434c1eda9c55f49d0dd6220de02c
4e4bbd057444f522071f0abeab82622510c8e4f6fa5ffc674115d9c7a5a7e18e
cf0e23fbe3628538797774ac25c3a876a0a9ad31a7eb56d89ae55d2ea2f0db6b
7199ab2256c4867df7eb45642c7767cb2a274ee8418a04b691b5c68d6cc39496
94cafd1fccd702dd7841828ee1ae294887d2ae7c35f761b388b5cf1056f185ea