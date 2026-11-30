# Releasing the stationary grip positions on a common rotation axis

The spatial positions of material points in the grip are fixed throughout each deformation. A different candidate may give that grip a different fixed embedding. This distinction leaves the material tensor unchanged and supplies two spatial degrees of freedom that vanish when the terminal cap poses are prescribed in advance. The application uses the retimed metric with SHA-256 `800ba02b033bfbff951208eb99f47e5c8c5e250292fad1b28f4d6ddecd1e89bb` and the original shallow marked cap shapes.

Let $k=(0,0,1)$ and write $R_\gamma$ for counterclockwise rotation about the original vertical axis through the origin. For an upper moving half with true coordinates $(y,p)$ put
$$
 Y=R_{\gamma(y)}X+a(y)k .
$$
Choose $C^2$ profiles $(\gamma,a)$ identically zero on an open waist collar and constant $(\gamma_e,a_e)$ on the entire return next to the grip. Apply the endpoint pose to the complete outer wing and upper static disk, including its marked material data. The lower half is reflected in $z=0$. Its horizontal rotation has the same angle, and its terminal axial translation is $-a_e k$. The two static disks are genuinely fixed between times, including their full positions and derivatives in their marked charts. Their new positions are distinct from their previous spatial placement when $a_e\ne0$ or $\gamma_e\ne0$.

The yaw law on moving material is $X_\beta(y,p)=R_{-\beta}X_0(y,p+\beta)$. Both axial translations and rotations about the same physical axis commute with this ambient action. Thus the new field satisfies the same law, while the new static caps keep the constant endpoint poses. All six weld traces agree whenever the original ones do. This follows also from the exact spatial derivatives, with $Jx=k\times x$,
$$
\begin{aligned}
Y_y &=R_\gamma(X_y+\gamma' JX)+a'k,&
Y_p &=R_\gamma X_p,\\
Y_{yy}&=R_\gamma(X_{yy}+2\gamma'J X_y+\gamma''JX+(\gamma')^2 J^2X)+a''k,&
Y_{yp}&=R_\gamma(X_{yp}+\gamma'JX_p),\qquad
Y_{pp}=R_\gamma X_{pp}.
\end{aligned}
$$
The two terminal pose integrals are free. Their derivatives through order two vanish on the constant end neighborhoods. No assumption of congruence between the new entire shell and its parent is needed.

## The metric and grip are evaluated for the same candidate

In the orthogonal material target $m^2 dy^2+D(y)^2dp^2$, the two normalized actual tangents in the common rotated frame are
$$
 U=\frac{X_y+\gamma'JX+a' k}{m},\qquad V=X_p/D .
$$
Thus $G$ is fixed pointwise on every latitude; $E$ and $F$ are the actual squared length $|U|^2$ and the dot product $U\cdot V$ in this normalization. For a chosen family of profiles, $U$ is affine in all their coefficients, including at finite amplitude, even though the spatial map is nonlinear. The earlier [finite commuting-latitude cone formula](R935-uniform-relative-Gram-cones-for-a-finite-commuting-latitude-motion.md) applies directly at the original physical samples for each signed branch. It is implemented here with the true variable $|V|$. The best possible uniform relative error for this restricted family is at least the largest measured $||V|^2-1|$. A real closed shell must still pass the other spatial conditions.

One can check the size of the grip without assuming the old cap-centre separation. Take the old common planar material point $(0,-1/10)$ on both marked disks. It lies inside the disks, outside the shallow relief centered at $(.15,0)$ and outside every microscopic mark. Its two new positions have the same horizontal coordinates under $R_{\gamma_e}$ and heights $\pm(47/40+a_e)$. Thus the union $H$ has diameter at least $2|47/40+a_e|$, and the complete initial spatial diameter $D_0$ is at least this quantity. For any specified interval $a_e\ge a_{\min}>-47/40$ this gives a common lower bound $\tau_*= (47/40+a_{\min})/5$ on the required reach $.1D_0$. The Laplacian and weak curvature-measure tests may use this smaller constant where their hypotheses apply. In particular $1/\tau+\tau K$ is nonincreasing for $0<\tau\le .1D_0$ when $K\le 1/(.1D_0)^2$, as required by reach at an exact isometry. Each actual normal-ball test uses $\tau=.1D_0$ with the diameter measured for the new candidate. The old constant $37/125$ and the old fixed grip separation give no general bound for this enlarged family.

The same fixed outer wings provide a stronger necessary radius budget for this whole spatial family. At phase zero use the upper point $(x,y)=(0,3/4)$ in the planar part of the true folded wing and its lower opposite point $(0,-3/4)$. Both are in the annulus $.305<r<.80$ and in the flat strip $|x|<.31$ of the physical bend; its tangent plane is horizontal there. Once the common angular pose is applied their horizontal separation remains $3/2$ and the two heights are $\pm Z$, where $Z=47/40+a_e$. Thus $D_0\ge\sqrt{(3/2)^2+4Z^2}$ without a reach assumption. If the required rolling balls exist, the two closed inward balls are contained in the bounded region. The region's diameter equals its boundary diameter by maximization of linear support functions. Their centers have opposite vertical normal offsets; either consistent choice of orientation separates them vertically by at least $|2Z-2\tau|$. It follows that
$$
 (D_0-2\tau)^2\ge(3/2)^2+(2Z-2\tau)^2,\qquad \tau=D_0/10.
$$
Equivalently $15D_0^2+20ZD_0-100Z^2-100(3/4)^2\ge0$. Its positive root is $[-20Z+\sqrt{6400Z^2+6000(3/4)^2}]/30$, increasing for $Z>(3/4)/4$. The experiment obtains a dyadic lower bound on one tenth of this root at the smallest allowed $Z$ and records the inward-ball hypothesis. This is a necessary search row for a qualifying shell. Neither that row nor the weaker plain spatial chord certifies that the actual candidate has the specified reach.

For complete sampled body data write $X_i$ for a moving source, $C_j$ for a static target and $\tau=.1D_0$. At a genuine half-turn minimizing angle $\beta$ for that ordered pair, the displacement from a rotating ball center to a stationary point is $d=R_{-\beta}(X_i+\sigma\tau n_i)-C_j$. For a stationary center take $d=R_{-\beta}X_i-(C_j+\sigma\tau n_j)$. Varying the spatial candidate at fixed active angle uses the actual derivatives of *both* terms, the point, unit normal and $.1\,\delta D_0$ wherever it occurs. In particular $\delta C_j$ is generally nonzero even though the entire marked disk is stationary in physical time; its azimuthal variation can also change $\delta n_j$. At a tie this computes the derivative of the chosen branch and the finite trial must reselect the true minimum. All-time optimization in $\beta$ for these finite spatial sampled pairs uses the published [two-order half-turn result](R935-both-ordered-normal-balls-throughout-the-entire-physical-half-turn.md). The sampled diameter, actual grip inequality, complete triangle-image comparisons in both directions, both ball orders, curvature and all three Gram components belong to the same new candidate. Time elimination for a sampled pair gives no automatic continuous spatial reach or isometry certificate.
