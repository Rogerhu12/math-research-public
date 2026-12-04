# Fixed targets constrain the transverse slope and meridian curvature of a physical radius graph

Let a physical annulus at positive radius be given by a single $C^2$ map
$$
Y(\phi,\eta)=r(\phi,\eta)e_r(\phi)+\eta r(\phi,\eta)^\lambda e_z .
$$
Fix a desired tube radius $b>0$ and any specified set of material points on its fixed portions. At one moving source site, knowledge of $r$ and $v=r_\eta$ reduces the two normal-ball conditions against **every fixed target** to an explicit one-dimensional set of possible transverse slopes $w=r_\phi$. The necessary bound for the second meridian derivative $r_{\eta\eta}$ is then an interval at every surviving slope. This statement concerns the physical image in world azimuth and height. A subsequent change of material labels does not alter these conditions.

Put $c=r^\lambda+\lambda\eta r^{\lambda-1}v$, $V=\sqrt{v^2+c^2}$ and $n_0=(ce_r-ve_z)/V$. Here $V>0$ even if $c=0$, since $v=c=0$ would require $r=0$. Direct differentiation gives
$$
Y_\phi\times Y_\eta=rV n_0-r^\lambda w e_\phi,\qquad
n=n_0\cos\psi+e_\phi\sin\psi,\qquad
\tan\psi=-\frac{r^\lambda w}{r V},\quad -\frac\pi2<\psi<\frac\pi2 .
$$
The normal is unambiguously determined by this choice of orientation. In particular its dot product with $e_r+\lambda\eta r^{\lambda-1}e_z$ is positive. Reverse orientation simply interchanges the two normal balls.

For each fixed target $H$ put $D=H-Y$, $d_0=D\cdot n_0$ and $d_1=D\cdot e_\phi$. Expanding $|D\pm b n|^2\ge b^2$ gives the exact inequalities
$$
|d_0\cos\psi+d_1\sin\psi|\le |D|^2/(2b).
$$
Intersect these closed inequalities in the open range of $\psi$. Each target removes the open angular arcs on which the absolute sinusoid is too large. Zero amplitude removes no angle. The strictly monotone inverse $w=-r^{1-\lambda} V\tan\psi$ gives every transverse slope meeting both rolling-ball tests at this source against the prescribed targets. For infinitely many target points take the full intersection. This test must accompany the different test which places the centers on the **fixed** source points and requires the moving point to stay outside their two balls. [Fixed-source radial corridors](R938-finite-world-radius-intervals-preserve-both-signed-normal-balls-from-fixed-sources.md)

Let $q=r_{\eta\eta}$. On the fixed-azimuth meridian the signed planar curvature in the $n_0$ orientation is
$$
k_m=\frac{r^\lambda q-2\lambda r^{\lambda-1}v^2
-\eta\lambda(\lambda-1)r^{\lambda-2}v^3}{V^3}.
$$
Its spatial normal curvature is exactly $k_m\cos\psi$: the planar unit acceleration has no $e_\phi$ component. Thus any $C^2$ embedded annulus of reach at least $b$ must, for each allowed finite slope, also satisfy
$$
\left|r^\lambda q-2\lambda r^{\lambda-1}v^2
-\eta\lambda(\lambda-1)r^{\lambda-2}v^3\right|
\le \frac{V^3}{b\cos\psi}.
$$
If the surviving slope set is bounded, its least possible cosine is positive and gives a uniform second-derivative bound at that state. If every angle has been removed then no choice of the second derivative or smooth azimuthal registration can repair that physical state. On a retained vertical mirror the transverse slope vanishes, so only $\psi=0$ is admissible and the planar curvature itself must respect the budget.

These formulas distinguish a physical obstruction from a restriction of a particular numerical basis. They can be used to design a new meridian while retaining both its incoming position and tangent. A full annulus additionally requires all these slopes and second derivatives to arise from one periodic radius function, with the hard jets, all free-to-free directed pairs, and both principal curvatures controlled. Finite target and meridian samples provide finite constraints; an exclusion on a whole region requires an enclosure of that whole region.
