# A nonumbilic positive-curvature disk and a fixed asymmetric backing with strict normal-tube, diameter and material margins

There is a specific disk with radial material metric, strictly positive Gaussian curvature throughout, and strictly positive smaller principal curvature in magnitude. Its compensated material rotation and one fixed asymmetric convex backing admit the diameter allocation $D_*=4.112016593091782$ and normal radius $\tau_*=D_*/10$. The initial union, including all compulsory inward rolling balls on the disk, has diameter below $3.93520265$. At two specified phases seventeen material marks have Euclidean-registration cost above $.86321738>.2D_*$. The two signed normal maps on the prescribed pieces are injective and disjoint at every phase. A connecting annulus with these geometric and metric properties remains to be constructed.

### The moving material disk

Use $b=15/16$, $d=5/3$, $(c_0,z_0)=(24/25,7/25)$, $s_c=\arccos z_0$ and $e=\arccos(4/5)$. For $0\le\ell\le e$ put
$$
 (X,Y,Z)=\cos\ell(c_0,0,z_0)+\sin\ell[\cos q(z_0,0,-c_0)+\sin q(0,1,0)] .
$$
Set $s=\arccos Z$, $\phi=\operatorname{atan2}(Y,X)$, $v(s)=\sqrt{1-b^2\cos^2s}$ and $v_0=v(s_c)$. The physical map before placing is
$$
 P=d\left(b[\sin s\cos(\phi/b)-c_0],\ b\sin s\sin(\phi/b),\
                  \int_{s_c}^s v(u)\,du\right).
$$
The corresponding unit normal is $N=(v\cos(\phi/b),v\sin(\phi/b),-b\cos s)$. Apply to both fields the orthogonal map $(x,y,z)\mapsto(bz_0x+v_0z,y,v_0x-bz_0z)$, then send $(x,z)$ to $(x\cos\theta-z\sin\theta,x\sin\theta+z\cos\theta)$. Add $(d_x,0,H)$ to the position only. The exact placement and backing inputs are the binary64 numbers read from the following literals.

| $R_c$ | $b_s$ | $b_l$ | $H$ | $d_x$ | $\theta$ | $\Delta$ | $\psi$ |
|---|---|---|---|---|---|---|---|
| .84 | .4178943293233041 | .46654675858358885 | 2.25 | .005641713809299188 | .7633844628698925 | .037206188721582295 | .72 |

The same convention applies to $D_*$ and the two weights below. Differentiation gives $I=d^2(ds^2+\sin^2s\,d\phi^2)=d^2(d\ell^2+\sin^2\ell\,dq^2)$. In particular the rim radius and its proper outward derivative are exactly $1$ and $4/5$. The principal curvature magnitudes are
$$
 k_1=\frac{b\sin s}{dv(s)},\qquad k_2=\frac{v(s)}{db\sin s}.
$$
They have the same sign, $k_1k_2=1/d^2$ and $k_1<k_2$ everywhere because $b^2<1$. The directed lower bound on $k_1$ is $.50701118$. The actual normal curvature of the entire rim in its tangent direction is therefore separated from zero. In disk polar coordinates the center is a regular point, as follows from the original spherical coordinate embedding into the displayed interior chart $X>0$.

For $0\le h\le\pi$ use $F_h(\ell,q)=R_{-h}F_0(\ell,q+h)$ where $R$ rotates about the fixed vertical axis. Pullback by the angular translation preserves the displayed disk metric. Its physical image undergoes a rigid rotation. Intrinsic polar coordinates at $\ell=0$ implement a smooth disk action.

### Fixed pieces and normal tubes

Use the top fillet and flat-bottom asymmetric backing of R1525, with *rational* fillet constants $\alpha=1/20$ and $\eta=1/10$. Write $w=R_c+b_s(1+\alpha\pi/2)$, $z_R=w-R_c$ and $h_l=b_l(1+\eta\pi/2)$. A horizontal disk at $z=z_R$ closes the backing for this proof. The actual bottom disk, of radius $w-h_l>.75088391$, has center $(\Delta\cos\psi,\Delta\sin\psi,-h_l)$. The upper side has meridional radius at least $(1+\alpha)b_s$ and azimuthal radius at least $R_c+b_s$. The nonround lower side has both principal radii at least $(1+\eta)b_l-2\Delta$ by the R1525 support-function calculation. These pieces form the convex backing with $C^2$ seams. Its two-sided normal offsets are single-valued for thickness below all these radii, and its inward balls are contained in it. Its heights are at most $z_R$: on the lower piece the rotational height is at most $-b_l\sin\lambda$ and the perturbation's vertical magnitude at most $2\Delta\sin\lambda$, with $2\Delta<b_l$.

The disk before placement has signed offsets with meridional radius $d b\sin s+t v(s)$ and vertical coordinate $d\int_{s_c}^s v-t b\cos s$. The former is positive for $|t|\le\tau_*$ because $1/k_2>\tau_*$. The latter increases strictly in $s$, with derivative $dv+t b\sin s>0$ since $1/k_1>\tau_*$. On an enlarged rectangular strip of the same $s$ range and longitudes $|\phi|\le\pi/4$, a fixed height admits an interval of $t$ by the two endpoint height inequalities. At that height the derivative of the offset radius in $t$ equals $1/v>0$. The physical longitude $\phi/b$ ranges over an interval of length less than $2\pi$. These facts prove injectivity of the full signed normal coordinates including different offset distances. The directed minimum of the disk and backing radii exceeds $\tau_*+.02758737$. The lower bound on the disk-to-backing vertical gap exceeds $.86723706>2\tau_*+.04483374$. The gap holds through all phases, including all pairs of signed offset distances.

### Width of the initial union

For $v=(v_h,v_z)$ write $u=|v_h|$ and $m=|v|$. The support of the artificial backing is bounded above by
$$
 H_B(v)\le\begin{cases}
 R_c u+b_s m+\alpha b_s(\pi/2)(u+v_z),&v_z\ge0,\\
 (w-b_l)u+b_l m+\eta b_l(\pi/2)(-v_z)+\Delta u,&v_z<0 .
 \end{cases}
$$
Indeed the side with outward normal $(\sin\lambda\,e_q,\cos\lambda)$ has radial and vertical coordinates bounded by $R_c+b_s(\sin\lambda+\alpha\pi/2)$ and $b_s(\cos\lambda+\alpha\pi/2)$. These follow by integrating its meridian radius, using $0\le\int_0^\lambda \cos t/\sqrt{\sin 2t}\,dt,\int_0^\lambda\sin t/\sqrt{\sin 2t}\,dt\le\pi/2$. For the lower normal $(\cos\lambda\,e_q,-\sin\lambda)$ the rotational radius is bounded by $w-b_l+b_l\cos\lambda$ and depth by $b_l(\sin\lambda+\eta\pi/2)$. Its support perturbation is $\Delta(v_h\cdot e_\psi)\sin^2\lambda$. This also covers the flat top and bottom normal directions. For the disk plus its inward balls use $H_A(v)=\max(P-\tau_*N)\cdot v+\tau_*m$ in the placed coordinates. These balls include their contact points.

The certificate encloses $y=\cos s$ in $[-.352,.8]$, by the spherical cap formula, and $|\phi|\le\pi/4<.8$ since $X\ge.6$ and $|Y|\le.6$. It splits the $y$ interval into 288 slabs of width $.004$ and the positive longitudes into 144 intervals, using the true reflection in longitude. It discards 12,851 boxes whose upper bound for $c_0\sqrt{1-y^2}\cos\phi+z_0y$ is strictly below $4/5$, and covers the disk by the remaining 28,621 boxes and their reflections. It encloses the height via complete interval sums on steps of $.001$ for $\int_y^{z_0}\sqrt{(1-b^2t^2)/(1-t^2)}\,dt$. Each placed inward ball center lies in an outward-rounded integer box with unit $10^{-6}$. For each integer direction on the boundary of $[-18,18]^3$, interval bounds on $H_A,H_B$ give the width of the union. An explicit integer guard ensures the batched support dot products cannot overflow. For every unit direction, radially project to the cube and round its two free coordinates. The normalized directions then have distance at most $\sqrt2/18$ by $|x/|x|-y/|y||\le2|x-y|/|x|$. In the direction of a diameter-realizing chord the cosine with the corresponding grid direction is at least $1-18^{-2}$. Dividing the worst of the 7,778 sampled widths by this lower bound certifies initial hard-union diameter below $3.93520265$.

### Seventeen material marks and extendibility

Use eight points $q=j\pi/4$ at $\ell=e$, eight stationary points of the equator $(w\cos q,w\sin q,0)$, and the bottom center. At $h=\pi$ the upper marks are shifted by four slots and rotated in space by $-\pi$. The individual weights are $a/8$, $(1-a)(1-b_t)/8$, and $(1-a)b_t$, where $a=.8185585007260967$, $b_t=.95$. After subtracting each state's own weighted centroid put $C=\sum w_iP_iQ_i^T$. Minimization over all translations and $O(3)$ gives mean square $\sum_i w_i(|P_i|^2+|Q_i|^2)-2\|C\|_*$. Its square root lower bounds the maximum material error after any registration. For a positive definite $T$ the trace bound $2\|C\|_*\le{\rm tr}(T)+{\rm tr}(T^{-1}CC^T)$ follows from the positive matrix square inequality or weighted Cauchy–Schwarz. The kernel freezes a binary64 trial $T$, proves its positive minors and evaluates the bound outward. Seventeen marks suffice for a cost above $.86321738$.

An axially invariant completed upper disk would have to be locally invariant about the vertical axis at every interior point of the spindle. In an open patch with $s$ near $s_c$ the larger principal curvature is a strictly monotone function of $s$, because $0<b<1$ and $\cos s_c\ne0$. Small rotations of points in this patch would preserve the spindle latitude. The corresponding nontrivial orbit of any off-axis point would then belong both to a horizontal circle and a circle perpendicular to the spindle's own axis. Their planes cannot coincide: the transformed spindle axis has horizontal component $v_0\cos\theta+bz_0\sin\theta>0$. Hence the stabilizer in $S^1$ of such a completed upper disk is finite. The fixed positive-curvature component with unequal-radius, noncoaxial boundary circles supplies the finite rigid-isometry anchor of R1525. Its conclusion about noncongruent phases applies if the missing annulus and backing produce a closed embedded family with the specified open pieces and component. The diameter and signed tube of the completed body still require control on that annulus.

The 112-bit native calculation completed in run 48461375702, job 148862305130, following the actual pull at 03:03:29.528182731Z on 6f7afafa3bf74fa3c4091070bdafafa521a8220d. All three README comparisons matched. Pure certificate package a6eb20dd956a056e68e310bd19ab54019b9ee74b uses the interval kernel previously published with R1542. The complete compact integer output is fe5c87cb0e587989e8ca2cce05b7ad883d8ee67d. Numerical fitting and width searches selected the placement. The displayed bounds use the independently evaluated fixed word.

The [smooth curvature transition](R1547-a-smooth-curvature-sign-transition-from-the-mounted-spindle.md) and [fixed negative-curvature width](R1547-a-fixed-negative-curvature-width-on-the-mounted-spindle.md) extend precisely this physical disk through another genuine open annulus, with the same allocation and all material marks. The portion of the shoulder between that negative rim and the stationary flat circle remains to be constructed.
