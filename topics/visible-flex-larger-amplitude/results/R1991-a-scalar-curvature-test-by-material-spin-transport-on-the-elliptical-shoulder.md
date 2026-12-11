# A scalar curvature test by material spin transport on the physical elliptical shoulder

**Status.** Proved for the smooth static physical shoulder with the cylindrical clock of R1979. Both tested shape families failed. The computation also gives the finite material flow and its full spatial derivative. The closed flex sought in the problem remains open.

## A three-component initial value problem

Use coordinates $(s,q)$ from the actual elliptical cylinder across one shoulder to its open planar receiving collar. Choose their orientation and let $J$ denote positive rotation by $\pi/2$ in the induced metric. Let $K$ be its Gauss curvature. If $V$ is a tangent field and $b$ a scalar, define the connection
$$
 D_X(V,b)=(\nabla_XV-bJX,\ Xb-K\langle JV,X\rangle).
$$
A parallel section is a Killing field with its actual local spin. Conversely the Killing equation gives $\nabla_XV=bJX$ in dimension two. Commuting covariant derivatives gives $\nabla b=KJV$, with $R(X,Y)V=K(\langle V,Y\rangle X-\langle V,X\rangle Y)$. This proves the converse. For every section the curvature of $D$ is
$$
 R^D(X,Y)(V,b)=(0,-dK(V)\,dA(X,Y)).
$$
To verify this, extend $(V,b)$ locally with $D(V,b)=0$ at the point of evaluation. In the first row the Riemann curvature term cancels the two derivatives of $b$. In the second row $d(JV)^\flat=0$ at the point since $\nabla_X(JV)=-bX$. The term left is $-dK\wedge(JV)^\flat=-dK(V)dA$.

Start on the true cylinder with $V$ equal to the constant-speed material clock of norm $\rho_0$ and $b=0$. Transport the three real components by $D_s(V,b)=0$ along each full coordinate meridian. These are linear ordinary differential equations and give a unique periodic section $S$ including at $K=0$. With $W=D_qS$ the commutator gives
$$
 W(0,q)=0,\qquad D_sW=(0,-V(K)\sqrt{\det g}).
$$
Consequently $V(K)=0$ throughout the shoulder is necessary and sufficient for the transported field to be Killing. This is a scalar condition on the actual shape after the propagated field has been determined. It remains well-defined at curvature extrema, folds in the curvature level sets, and planar open sets.

Write $e_1=X_s/|X_s|$, $X_q=w e_1+\ell e_2$, with $\ell>0$ and $Je_1=e_2$. If $W_1$ is the tangent component of $W$, let $A=\langle W_1,e_1\rangle/\ell$, $B=\langle W_1,e_2\rangle/\ell$. The actual metric strain in this frame is
$$
 \mathcal L_Vg=\begin{pmatrix}0&A\\ A&2B\end{pmatrix},\qquad
 |\mathcal L_Vg|_{\rm op}=|B|+\sqrt{A^2+B^2}.
$$
In particular the meridional entry vanishes identically before the scalar condition is solved. For an integral bound choose $\kappa>0$ with $|K|\le\kappa$ and norm $|(v,b)|_\kappa^2=|v|^2+b^2/\kappa$. On a unit-speed meridian, differentiating that norm squared on $D$-parallel sections bounds its logarithmic derivative in absolute value by $2\sqrt\kappa$. Thus propagation from time $\sigma$ to $s$ has operator norm at most $\exp(\sqrt\kappa\,\mathrm{length}[\sigma,s])$. In an arbitrary meridian parameter,
$$
 |W_1(s,q)|\le\int_0^s
 e^{\sqrt\kappa\,\mathrm{length}[\sigma,s]}
 \frac{|V(K)|\sqrt{\det g}}{\sqrt\kappa}(\sigma,q)\,d\sigma .
$$
The local strain norm is at most $2|W_1|/\ell$. A checked uniform bound can therefore be passed to the R1987 all-phase estimate on regions where the chosen receiving clock actually applies.

## Receiving the clock on a full plane disk

Both tested actual shape classes retain simultaneous half-turn symmetry about the vertical axis. For an exact Killing field from the belt, the half-turn pushes $V$ to the same Killing field by equality on the open belt and uniqueness of the prolonged ordinary differential equations. On a planar collar each Euclidean Killing field has the form $c+\lambda J_0 x$ in fixed horizontal coordinates. The half-turn sends $c$ to $-c$ and preserves $\lambda$, so $c=0$. The expression extends over the flat center disk. Apply the same construction on both sides to obtain a smooth field on the entire compact sphere with unmarked disks. Its flow has least positive period $2\pi$ by the open cylindrical clock. At either cap center the time-$2\pi$ derivative gives $\lambda\in\mathbb Z$. The value $\lambda=0$ would fix an open disk for all times and force the whole Killing field to vanish. If $|\lambda|\ge2$, time $2\pi/|\lambda|$ would fix that disk and hence the whole sphere, contradicting the belt period. Thus $|\lambda|=1$. In particular a prescribed unit angular speed in both flat disks can be replaced by the appropriate actual signed rigid actions.

To use a single marked receiver, place four tiny features distinguished by their separate orders of Hölder continuity of the second fundamental form in one cap. Their four centers can be affinely independent by choosing small different heights of otherwise smooth bump plateaus under the four features. Apply that cap's inverse rigid rotation to the whole moving surface and the four marked material sites stay fixed. The opposite cap may be left flat and unmarked. Any congruence then has to fix all four sites. The waist ellipse turns through a quarter turn while keeping a spatially different waist section. The intrinsic cylinder marks still give the R1979 displacement bound. The true quantitative geometry of each chosen shape is a separate requirement.

## Original and recovered physical words

Both words restored the actual R1983 geometry and R1987 coefficients with matching hashes. On starting multipliers $0,.3,1$ the independent peak strain norms were $40.4669,44.4137,56.5684$ for mirror, and $40.4669,42.7297,47.6409$ for free. The original run 48788215874, free job 149994025365 and mirror job 149994025866, finished its first optimization call in each word. The Gram readback overflowed in the variational Jacobian. JSON rejected the resulting nonfinite value before the coefficient checkpoint. The coefficients of that first stage were lost. The recovery retained its original return and did not repeat this optimization. It applied the previously unexecuted 70-step budget from the selected archived starting shape, saved the result before reporting, and renormalized the numerical Jacobian with an explicit accumulated logarithm. This changes the start of the second stage. Both words reached the optimizer's recorded convergence condition within budget.

| Word | Iterations | Refined strain norm | Peak absolute $V(K)$ | Absolute curvature | Last-rim axial speed error | Range of last-rim angular speed |
|---|---:|---:|---:|---:|---:|---|
| mirror | 33 | 37.6797 | 16.2452 | 1.62135 | 1.73386 | $[-16.0296,6.2178]$ |
| free | 10 | 40.4167 | 4.75898 | 1.60308 | 1.71994 | $[-17.1547,6.2342]$ |

The phase readback interpolated the transported field and cut it to the actual unit clock on the last flat collar. The natural logarithms of its three largest component errors at the end were $(958.24,897.33,858.81)$ and $(957.01,894.79,856.28)$. These extremely stiff numerical readbacks are diagnostics, without validated integration errors. The uncut rim speed and refined static strain checks already fail by large margins.

Run 48789682156 completed mirror job 149999118841 and free job 149999118425. The original and recovered run revisions both contain their entire producers and environment under `.github/workflows/larger-6b811939-killing-transport-elliptical-shoulders.yml`. Each workflow restores the exact two earlier returned input artifacts. The recovery outputs are as follows.

| Word | Output | Bytes | SHA-256 |
|---|---|---:|---|
| mirror | transport-ellipse.json | 3663 | 21a9299dd41115dd06abe7ef0cbd863c53aaa21c46a6b1b5eab0156f042e6418 |
| mirror | transport-ellipse.npz | 1384 | 0c337c28df0df33d890177fbf4408f1e67ee78d8caa1c43196ac8116478f792d |
| free | transport-ellipse.json | 3649 | ece0900fcf8d687a54793038328d07af20d202690bc2fa3697f42d0c3d4fd147 |
| free | transport-ellipse.npz | 2629 | 306ea832ee063b3d6e96aedbe8b8c2bb000beb08cd929b4732b6cc5689076456 |
