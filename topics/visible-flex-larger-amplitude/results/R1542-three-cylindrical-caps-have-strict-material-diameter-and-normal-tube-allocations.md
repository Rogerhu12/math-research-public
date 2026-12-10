# Continuous placement, normal tubes and five material marks for three hard cylindrical caps and their receivers

Three specified upper material disks and complete fixed convex backing bodies admit a common diameter allocation, a disjoint pair of two-sided normal tubes of the required radius, and a common witness of material displacement exceeding one fifth of that allocation. The connecting annulus is still missing. Write $D_*$ for the allocation and $\tau_*=D_*/10$. These are design parameters. A future connecting annulus must satisfy the same radius, embedding, and fixed-metric requirements.

**The bodies.** In each word $a=1$ and the flat material disk has cylindrical position $((\sin Ax)/A,y,(\cos Ax-1)/A)$ for $x^2+y^2\le1$. Rotate first about the $y$ axis by $\zeta$, then translate by $(d_x,0,H)$. For phase $h$ use a disk reparameterization by planar angle $h$ before this map and a spatial rotation by $-h$ about $z$ afterward. The pullback metric is Euclidean for all phases. The actual set is the rigid $z$-rotation of the original curved disk. The two signed normal offsets before placing are
$$
 ((A^{-1}+t)\sin Ax,\ y,\ (A^{-1}+t)\cos Ax-A^{-1}).
$$
The entire normal map has unique parameters for $|t|<A^{-1}$, since $2A<2\pi$. The principal curvatures have magnitudes $A,0$.

The fixed backing is the convex receiver of R1525 with a stationary flat bottom, an upper rotational side, and an artificial flat top disk ending at the intended shoulder cuff. Let $R,b,b_l,\Delta,\psi$ be the outer circular cuff radius, rotational side fillet scale, lower scale, positive absolute horizontal asymmetry, and its azimuth. Set $\alpha=.05,\eta=.10$. Then $w=R+b(1+\alpha\pi/2)$ is the side's equatorial radius, $z_R=b(1+\alpha\pi/2)$ the top height and $h_l=b_l(1+\eta\pi/2)$ the bottom depth. The actual bottom disk has radius $w-h_l$ and center $(\Delta\cos\psi,\Delta\sin\psi,-h_l)$. The lower support expression and both geometric $C^2$ joins are precisely those of R1525. Its principal radii are bounded below by $(1+\eta)b_l-2\Delta$. On the rotational side the meridian radius is $b(1+\alpha/\sqrt{\sin2\lambda})$, and the azimuthal one is $r/\sin\lambda\ge R+b$ since $r\ge R+b\sin\lambda$. The top and bottom disks are flat. Hence the convex backing has inner and outer regular normal offsets through each radius strictly less than
$$
 \rho_*=\min(A^{-1},(1+\alpha)b,R+b,(1+\eta)b_l-2\Delta).
$$
Every inner tangent ball of this radius for its exposed stationary pieces lies inside this convex body, by the rolling-ball property for a convex body with these principal radii (also the support-function inner parallel construction in R1525).

**Physical separation and enclosure.** All three exact words in the kernel satisfy $2\Delta<b_l$ (in fact $2\Delta<.035$ and $b_l>.477$). The backing has $z\le z_R$ including its asymmetric lower piece. Its base lower height is at most $-b_l\sin\lambda$; the perturbation's vertical magnitude is at most $2\Delta\sin\lambda$, which keeps it below zero. The rotating disk has
$$
 z\ge H-(1-\cos A)/A-|\sin\zeta|/A .
$$
Here $0<A<\pi$ and $\cos\zeta>0$. The kernel verifies that the gap between these two bounds exceeds $2\tau_*$. The two complete physical normal tubes are therefore disjoint at every phase and at every pair of signed offset distances in $[-\tau_*,\tau_*]$.

Use center $o=(0,0,z_c)$ with $z_c\ge z_R$. For the upper disk put $(p_x,0,p_z)=R_y(-\zeta)(d_x,0,H-z_c)$, with $p_z\ge A^{-1}$. For an inner normal-ball center use $\rho=A^{-1}-t$ with $0\le t\le\tau_*$. Its distance squared to $o$ is at most
$$
 1-x^2+p_x^2+(p_z-t)^2+
 2\rho(\rho-p_z+t)(1-\cos Ax)+2\rho p_x\sin Ax
 \ \le\ 1+p_x^2+(p_z-t)^2+(1-At)^2p_x^2 .
$$
The first bound uses $y^2\le1-x^2$. The cosine term is nonpositive, and $|\sin Ax|\le A|x|$ completes the last square. At $t=0$ this encloses the whole disk. At $t=\tau_*$ add $\tau_*$ to the resulting radius to enclose every required interior tangent ball. All phases have these same bounds because the enclosing sphere is coaxial.

The entire side and artificial top are within radius $\sqrt{w^2+z_c^2}$. The unperturbed lower angular radius and depth are at most $w-b_l+b_l\cos\lambda$ and $b_l\sin\lambda+\eta b_l\pi/2$. The support-function displacement in Euclidean position has length at most $2\Delta$ by its explicit expression in R1525. Thus the entire lower body is within radius
$$
 b_l+\sqrt{(w-b_l)^2+(z_c+\eta b_l\pi/2)^2}+2\Delta .
$$
This includes the flat bottom by convexity. Together these bounds enclose the artificial backing, hence also its interior tangent balls. The artificial top is a device for checking its fixed pieces. A completed surface replaces that top by the actual annulus and curved cap.

**Five material points.** Use the upper disk's four material points $(1,0),(0,1),(-1,0),(0,-1)$ and the actual fixed bottom center. Their target positions at the quarter phase follow the cyclic permutation on the four material axes followed by the spatial inverse quarter turn. Fix weights $w_m/4$ on each upper point and $1-w_m$ on the bottom center. Center each point set by its own weighted centroid. If $P_i,Y_i$ are the two centered configurations and $C=\sum w_i P_i Y_i^T$, the minimum of the mean-square distance over all Euclidean registrations is $\sum w_i(|P_i|^2+|Y_i|^2)-2\|C\|_*$. This is a lower bound for the squared maximum material error. For every auxiliary symmetric positive definite $T$, the elementary squared-norm inequality gives
$$
 2\|C\|_*\le {\rm tr}(T)+{\rm tr}(T^{-1}CC^T).
$$
The trial $T$ is generated in binary64, its entries are then frozen as exact dyadics, and the kernel proves its positive leading minors and evaluates the displayed dual bound by outward arithmetic. Reflections and all translations are included.

**Directed results.** The complete original run 48452470571, job 148831904436, checked all three frozen words. The table uses outward-rounded weaker strict values. $r_\mathrm{enc}$ is the maximum of the four radius bounds for the actual upper disk, its requisite inner tangent balls, the side, and the lower body.

| $A$ (display) | $D_*$ | $z_c$ | five-point lower | $\rho_*$ lower | vertical separation lower | $r_\mathrm{enc}$ upper |
|---|---:|---:|---:|---:|---:|---:|
| 1.83565 | 3.82 | .500 | .822827 | .412894 | .806484 | 1.842415 |
| 1.76673 | 3.72 | .500 | .797160 | .396997 | .846852 | 1.848420 |
| 1.70622 | 3.68 | .535 | .777033 | .393202 | .841912 | 1.839791 |

The raw radius certificate in the third row is $1.83979016$, still below $D_*/2=1.84$. Each row uses $w_m=.97$. All input geometry and the $112$-bit integer interval kernel are in 3e5123f845687b8a56100e2c2ecbc97200b0690d. The program encloses both exact decimal and native binary64 choices of the two constant coefficients $.05,.10$. Its elementary $\pi$ enclosure uses Machin's identity; each trigonometric Taylor sum includes a rigorous first omitted term. The search for trial SPD matrices or centers does not replace any of its directed inequalities.

If a future fixed-radial-metric connecting annulus produces a regular closed upper disk, and its rotation remains embedded with the actual backing, then the noncongruence argument of R1525 applies. The upper disk cannot have full axial $S^1$ stabilizer: a point in this open curved cylindrical patch has a neighborhood where the unique zero-curvature line is the constant horizontal line $\mathbb R e_y$. For all sufficiently small rotations a point inside that open patch remains in it, while its differential sends the line to $\mathbb R R_h e_y$, a contradiction. The fixed asymmetric lower positive-curvature component supplies the finite-isometry anchor of R1525. This is conditional on a genuine joined body. The proofs in the table do not estimate normal crossings, curvature or position of the missing annulus.
