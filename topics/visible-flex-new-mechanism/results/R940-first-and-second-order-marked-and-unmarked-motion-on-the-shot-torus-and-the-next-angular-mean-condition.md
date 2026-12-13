# Marked and unmarked motion on the shot torus and a scalar condition on the next order

**Proved.** Let $X_0,U,W_2,g_\epsilon$ be the [validated fields](R940-a-validated-second-and-fourth-angular-return-on-one-thick-nonconvex-torus.md) and let $A_*=A_+(1)>15$ be the outer waist coefficient. There is a continuous family on the whole closed torus for every sufficiently small fixed $\epsilon>0$ with
$$
 \operatorname{reach}(F_t)>.1D_0,\qquad
 \sup_{t}\|F_t^*e-g_\epsilon\|_{g_\epsilon}=O(\epsilon^3).
$$
At the last time, even allowing improper Euclidean motions,
$$
 \delta_{\rm mat}\ \ge (2\epsilon+\epsilon^2)A_*,
 \qquad \delta_{\rm E}\ \ge \epsilon^2 A_*-O(\epsilon^4).
$$
Here $D_0$ refers to the actual first image at this $\epsilon$. The changed physical amplitude responsible for the second estimate meets an obstruction in the **third** metric coefficient. We derive a condition for changing the mechanism. No claim of macroscopic amplitude or fixed-input convergence follows from these orders.

## The whole family

Write $\alpha=\pi t/2$, $\tau_\alpha$ for longitude translation by $\alpha$ and $R_\alpha$ for the corresponding spatial rotation. Put
$$
 F_t=R_{-\alpha}\big(X_0+(\epsilon+t\epsilon^2)U+\epsilon^2 W_2\big)\circ\tau_\alpha .
$$
The extra term $t\epsilon^2 U$ is in the kernel of the first metric differential at $X_0$. Thus (2) of the preceding proof gives the stated estimate since $g_\epsilon$ is longitude invariant. All higher terms are bounded uniformly by compactness. The whole family tends to $X_0$ uniformly in $C^2$. For example the base normal map on the compact product with $[-1.186,1.186]$ is an embedding with invertible differential by [the single-offset proof](R940-a-single-quartic-separates-all-normal-graphs-of-the-new-nonconvex-generating-curve-through-the-coupled-shooting-box.md). The corresponding maps stay embedded under sufficiently small $C^1$ perturbation. This follows from a uniform lower Lipschitz bound on small coordinate balls and a positive separation on the complementary compact set of pairs. The first diameter tends to a value below $11.852$, so the tube assertion follows. The original opposite outer waist marks at longitudes $0,\pi$ remain opposite. At the last time the second harmonic reverses and the fourth agrees, giving a difference of pair lengths exactly $2(2\epsilon+\epsilon^2)A_*$. Half the difference survives any rigid alignment.

## Detecting the physical change after every rigid alignment

Discard the overall rotations and parametrizations and write $S_0,S_1$ for the images of $X_0+\lambda U+\epsilon^2 W_2$ at $\lambda=\epsilon,\epsilon+\epsilon^2$, respectively. Their Hausdorff distance without alignment is $O(\epsilon^2)$ by the common parametrization. Each is centrally symmetric and invariant by reflection in $z=0$. The outer waist's maximum cylindrical radius is exactly
$$
 M_i=r_*+\lambda_i A_*+\epsilon^2 P_*.
$$
Indeed its squared radius as a function of $c=\cos(2u)$ is
$$
 \big[r_*+\lambda_i A_* c+\epsilon^2 P_*(2c^2-1)\big]^2
 +(1-c^2)\big[-\lambda_i A_*/2+2\epsilon^2Q_* c\big]^2 .
$$
Its derivative is $2r_*\epsilon A_*+O(\epsilon^2)>0$ on the full interval. At $c=1$ there is an opposite pair at the displayed radius. All points of $S_i$ with height of absolute value at most $d$ have cylindrical radius at most $M_i+O(d^2)$ for small $d$, uniformly. Both waist circles are transverse to the height coordinate in the meridian direction and exhaust the zeros at the base. On fixed neighborhoods the perturbed absolute height is bounded below by a positive multiple of meridian distance from the waist, and radius is even across the waist with bounded second derivatives. The inner waist stays separated below the outer one.

Let $Q S_1+a$ give a minimizing alignment to $S_0$, with distance $d=O(\epsilon^2)$. A minimum exists by compactness after bounding the translations. Central symmetry implies $|a|\le d$: reflection through zero sends the aligned surface to its translate by $-2a$, also within $d$ of $S_0$, and translation of a compact set has Hausdorff distance equal to the length of the translation. Thus $Q S_1$ alone is within $2d$. The acute angle $\beta$ of $Q\mathbb R e_z$ to the original axis tends to zero. Any limiting orthogonal alignment preserves the base torus, whose full group of rotations about $e_z$ would otherwise be supplemented by a full group about a second axis. These two generate a dense subgroup of $SO(3)$, since the corresponding infinitesimal rotations and their bracket span its Lie algebra. A torus cannot be invariant under the full group: every nonzero point would give a whole sphere open and closed in the surface.

In fact $\beta=O(d)$. Reflection in the plane perpendicular to $Qe_z$ preserves $Q S_1$, and its product with horizontal reflection is a rotation through $2\beta$ about a horizontal line through the origin moving $S_0$ by at most $4d$ in Hausdorff distance. If a sequence had $d/\beta\to0$ with $\beta>0$, take a subsequence of oriented horizontal axes converging to a common axis. For any prescribed angle take integer powers approximating it with $O(1/\beta)$ factors. Their total displacement tends to zero. This gives a second full rotation group on the base torus, a contradiction.

The opposite pair of radius $M_1$ on $S_1$ therefore projects horizontally after alignment to a chord of length at least $2M_1\cos\beta$, and both heights are $O(d)$. Nearest points on $S_0$ have heights $O(d)$ and projected separation at most $2M_0+O(d^2)$. Consequently
$$
 d\ge M_1-M_0-O(d^2)=\epsilon^2 A_*-O(\epsilon^4).
$$
This proof uses the entire images and leaves the azimuthal registration free.

## Which third-order loads this motion needs

At the upper turning circle use the same transverse parameter $s$ as in the shooting proof, with $p=r'(0)\ne0$, $z'(0)=0$. Denote angular averaging by brackets. For any symmetric tensor $h$ sufficiently regular there define
$$
 \mathcal L(h)=
 \left[\langle h_{ss}\rangle-p\,\partial_s
                       \left(\frac{\langle h_{uu}\rangle}{r}\right)\right]_{s=0}.
$$
For any $C^2$ spatial field $V$ write $\mathcal D V_{ij}=X_{0,i}\cdot V_j+X_{0,j}\cdot V_i$. Its averaged angular entry is $2r\langle V\cdot e_r\rangle$, while its averaged transverse entry at zero is $2p\,\partial_s\langle V\cdot e_r\rangle$. Hence $\mathcal L(\mathcal D V)=0$. The functional is also invariant under angular shifts.

For the first bending $U$ the angular mean of its squared differential is $M/2$, and the transverse mean at zero is $(Y'(0))^2/2$. Using $A(0)=A'(0)=0$, $Y(0)=1$, $Y'(0)=4p/R$ gives
$$
 \mathcal L(dU\cdot dU)=-6p^2/R^2 .
$$
The averaged mixed product between $dU$ and $dW_2$ vanishes identically by orthogonality of the second and fourth harmonics. In particular the third metric coefficients at $t=1$ and $t=0$ have difference under $\mathcal L$ equal to $-12p^2/R^2$, unaffected by **any** added order-three spatial fields or a shared static metric coefficient. This excludes a common third-order continuation of the displayed two jets in this amplitude parameter. It says nothing by itself about a separately re-solved finite-amplitude model.

More generally, in a phase-aligned meridian frame one can add a spatial infinitesimal bending $V_t$ at order two. For a third-order continuation the values of $\mathcal L(dU\cdot dV_t+dV_t\cdot dU)$ must be independent of $t$, where the sum denotes the two transposed products. A varying coefficient in phase with $U$ fails the test. A second bending of a different angular frequency passes this scalar test by orthogonality. It must still pass the remaining forced angular equations and both waist matches. This distinction motivates searching for another mode on the same generating curve or changing the leading position.
