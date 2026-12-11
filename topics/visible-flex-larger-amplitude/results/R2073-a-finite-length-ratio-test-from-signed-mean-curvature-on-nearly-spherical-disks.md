# R2073 A finite length-ratio test from signed mean curvature on nearly spherical disks

The initial high corner in R2069 can be excluded already at length ratio
$$
 L=1.0000012 .
$$
The other end needs just the reverse arm with its normals to accuracy $.005$. The argument also gives a local test for motions on other nearly spherical disks. It uses a radial second difference of areas to control the **signed** mean curvature, with its sign propagated through time.

## A weighted disk estimate

Throughout take reach at least $.95$, $M=1.06$, so the norm of the outward normal derivative S on tangent planes is strictly below M. Put $H_m=\operatorname{tr}S/2$. Use actual geodesic distances and areas at each time, with
$$
 R=.050,\quad h=.024,\quad T=R+h,\qquad
 \nu(r)=(h-|r-R|)_+/h^2,\qquad W(s)=\int_s^\infty \nu(r)\,dr .
$$
Write $\mathbb E$ for integration against $\nu$, $D=\mathbb E r^2=.002596$, $A_0=\pi D$. At a material centre suppose the actual metric is L-bilipschitz in length to a unit-sphere chart, with chart boundaries beyond distance $LT$ in the model. Use the same reference for every time.

Let $A(r)$ be actual disk area. At each of $R,R\pm h$ it differs from unit-sphere area by at most $5.1\cdot10^{-6}\pi r^2$, by using the model radii $r/L,Lr$ and area factors $L^{\mp2}$. The same comparison holds at intervening radii. Geodesic polar coordinates are valid up to T. For smooth surfaces use the short geodesic uniqueness and minimizing argument of R1933 and the Jacobi equation since $|K|\le M^2$. The polar density J satisfies
$$
 |J/r-1|<.0011
$$
by comparison with $\sin(Mr)/M,\sinh(Mr)/M$. Gauss-Bonnet on the disks gives $A''(r)=2\pi-\int_{B_r}K$. Integrating with the triangular density,
$$
 \int WK\,dA=2\pi-\frac{A(T)-2A(R)+A(R-h)}{h^2}>.958 A_0 .
$$
Indeed the normalized sphere value is at least $1-T^2/12$, and the normalized second difference error is at most $5.1\cdot10^{-6}(T^2+2R^2+(R-h)^2)/(h^2D)<.039$.

Take positively oriented orthonormal axes in the central tangent plane. In exponential coordinates of the flat disk write Y for the outward unit normal projected onto these axes. Identify the plane with the complex numbers and write $c_j(r)$ for the Fourier coefficients on each circle with exponent $ij\theta$. The oriented area formula and Parseval give
$$
 \pi\sum_j j|c_j|^2=\int_{B_r} K(N\cdot N_c)\,dA,\qquad
 \sum_j j^2|c_j|^2\le M^2(1.0011)^2r^2
$$
where $N_c$ is the central normal. The first equality is signed, by integrating $\operatorname{Im}(\overline Y\,dY)/2$. Since $1-N\cdot N_c\le M^2T^2/2$, the normalized weighted loss in the first formula is below $.004$. From $2j-j^2\le0$ except at $j=1$ we get
$$
 \mathbb E |c_1|^2/D\ge 2(.958-.004)-M^2(1.0011)^2 .
$$

To recover the sign, radially parallel transport the tangent frame. Its projection back to the central plane differs from identity in norm by at most $M^2r^2/2$. Indeed a parallel unit field has ambient derivative normal to the surface of magnitude at most M, and the current normal projects with norm at most $Mr$. The differential of the exponential map in the transported frame has factors 1 and $J/r$ in polar orthogonal directions. Thus $DY$ differs from the symmetric matrix of S in that frame by at most
$$
 M\big(1.0011\,M^2T^2/2+.0011\big)<.0046 .
$$
On the flat disk the integrals of divergence and scalar curl of Y are $2\pi r$ times the real and imaginary parts of $c_1$. Consequently $|\operatorname{Im} c_1|\le.0046 r$. With $C(r)=\operatorname{Re} c_1(r)$ one has
$$
 \mathbb E C^2>.780 D,\qquad
 \left|\frac{\mathbb E(r C)}D-\frac{\int W H_m\,dA}{A_0}\right|<.006 ,
$$
the last error including the density change $.0011 M$.

Now C is M-Lipschitz along the radii. Thus $\operatorname{Var} C\le M^2 h^2/6$ by taking two independent radii. This gives $|\mathbb E C|>.0437$ and
$$
 |\mathbb E(r C)|\ge R|\mathbb E C|-M h^2/6>.802D .
$$
In particular the absolute weighted integral of $H_m$ in the sense $|\int W H_m\,dA|$ exceeds $.79 A_0$. These integral bounds hold also at spatial regularity $C^2$. Approximate each fixed immersion in $C^2$ by smooth ones, using the strict curvature margin and reach slightly below $.95$ by the local and separated pair tests of R1929. Lengths, areas, normal derivatives and the weighted integrals converge, and the numerical margins above permit arbitrarily small losses in L.

For a continuous motion the signed integral varies continuously. If initially positive, it stays positive. With $S$ as above, the gap to the positive scalar operator then satisfies
$$
 \int W\|M I-S\|\,dA <.36 A_0 .                                      \tag{1}
$$
Indeed the eigenvalue difference is at most $(M^2-K)/M$ by multiplying the two nonnegative factors formed from M minus the larger eigenvalue and M plus the smaller one. Use the integrand bound $M-H_m+(M^2-K)/(2M)$, $\int W\,dA\le1.0011 A_0$ and the preceding estimates. Replacing W and area in (1) by their **model** versions costs less than $.001 A_0$, since distances on the union of supports differ by at most $(L-1)LT$, W is $1/h$-Lipschitz, the model area there is below $2.2A_0$, and the gap is at most $2M$.

## The actual longer arc

Use R2069 at $q=.67$. Its cylinder and spherical chart is available on $.107<s<1.43$ up to $z=y-B=.150$. Indeed the long angle has $\cos\beta>3.07/3.84$, by the data there and $b<3.84$, hence $\psi-\beta>1.43$. To remain in the cone of R2065 subtract the y generator with coefficient $\sin z/h_q$, where $h_q=\sqrt{1-q^2}$. The lower x-plane condition reduces to $\sin s\ge q\tan z$, strict in this rectangle. The upper one follows from $\psi-s>\beta$.

For the short reversal one needs a better bound than $r-P\ge q$ in the arm equations of R1993. In fact $j>2.30$. At the trial $j=2.30$ we have $r=j$, $1.976<d_1<1.99$, $O<2.565$, $X_1>.39$, $\eta<.002$, $.745<\sin j<.746$ and $-.667<\cos j<-.666$. The formula
$$
 e=\frac{d_1\cos\eta-O+X_1-\sin\eta+2\sin r}{\cos\eta-\cos j}
$$
gives $e>.77$ with $t>0$. Thus the short predicted height exceeds $3.36+.999+.77\cdot.745>4.93$. The actual long height is below $4.86$ by $C<1.538$, $b\cos\beta>3.07$ and $b<3.84$. The monotonicity of R1993 proves the claim, and $P<.84$ gives $r-P>1.46$.

## Testing a row of material disks

Suppose the actual chart throughout the motion has length ratios in $[1/L,L]$ to this reference cylinder and sphere, the initial signed disk tests are positive, and reach is at least $.95$. Take centres at $(s,z)=(c,.075)$ for $.19\le c\le1.34$. The model disks of radius $LT$ stay strictly inside the spherical chart, since their s change is at most $LT/\cos(.150)$. These centres qualify for (1). The initial sign holds on sufficiently close R1997 smoothings since the compact disks lie strictly inside the spherical portion. The two poles give the stated reach threshold as in R2069.

At the exchanged end set $G=M F-N$. Its derivative on unit vectors is bounded by $\|M I-S\|$. Translate the model disk in s by moving c. The weights and area in $(s-c,z)$ do not change. Integrating the s derivative and using (1) with the model replacements, the norm of the difference of the two endpoint weighted averages of G, normalized by $A_0$, is less than
$$
 1.15 L\cdot .361<.42 .                                               \tag{2}
$$
This uses $|\partial_s|=\cos z$ in the model. Length-bilipschitz labels suffice by integration on almost all horizontal segments.

Instead first take G at the same s labels on the arm $y=0$. In a single ambient frame require each terminal position and normal there within $.005$ of the R2069 reverse-arc data. For each translated pair of s labels the projection of their G difference on the fixed direction of the ideal central arm chord is at least
$$
 2(M+1)\sin(.575)\cos(.075)-.01(M+1)>2.20 .
$$
Indeed the ideal G difference is $M+1$ times the arm chord and its direction rotates by $s-c$. From the arm to the actual points at height $B+z$ each value of G changes by at most $2ML(B+z)$. The mean z in the model weights is at most $.075$. This follows from $\Delta z=-\tan z<0$ on the unit-sphere chart, by integrating first on concentric disks to bound the derivative of each circle mean. Since $B<.325$ and the model mass exceeds $.999A_0$, the projected difference in (2) is greater than
$$
 .999(2.20-4ML\cdot .400)>.50 .
$$
This contradiction proves the finite test.

In particular a common reference metric with relative Gram spectra in $[1-10^{-6},1+10^{-6}]$ would give intertime length ratios bounded by $\sqrt{(1+10^{-6})/(1-10^{-6})}$. On sufficiently close initial chart approximations this still leaves room in L. The exclusion uses no information about the other terminal areas or their normal directions. It requires the stated initial cylinder and spherical approach or their controlled approximations.
