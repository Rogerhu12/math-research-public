# Bounded moving shape operators with the two disk poses solved from the actual developed frames

**Status.** The pointwise bound on each trial shape operator, the rigid-pose elimination and the moving-port check are proved. Both full numerical developments completed with small formal curvature and nonzero frame correlations. They failed the actual global metric and tube tests, including the initial radius.

## A relative pose can be left free

Fix a common smooth first form on the belt, shoulders and disks. If second forms match on the two hard collars and satisfy Gauss--Codazzi everywhere, normalized development from the belt determines the physical pose of each disk. Along a connected rim the prescribed shape tensor and the intrinsic geodesic curvature give the same Darboux-frame ODE as on the true disk, hence the frames and positions differ by one common Euclidean motion on the entire rim. The connected hard disk then has that same relative pose. On our half-turn-equivariant branch the relative orientation commutes with the spatial half-turn around the vertical axis. Indeed the labeled rim contains three noncollinear points, and the two Euclidean actions agree there after applying the physical material half-turn. On the component preserving the vertical direction, the centralizer consists of an axial rotation and an axial translation. The numerical trial releases both. It does not obtain hard separation or the initial radius from the old fixed-height proof.

Let $P,T,V$ and $Q,S,W$ denote the two position and orthonormal tangent-frame arrays in the middle overlap, with averaging over all labels in that overlap at a given phase. For unit weights on the three pairings, define
$$
 z=\langle P_z-Q_z\rangle,\qquad
 c+id=\big\langle(P_x+iP_y)(Q_x-iQ_y)
 +(T_x+iT_y)(S_x-iS_y)+(V_x+iV_y)(W_x-iW_y)\big\rangle .
$$
The least squares pose translates the disk template by $z$ and rotates it by $\arg(c+id)$. This follows by completing the vertical square and maximizing the real part of $(c+id)e^{-i\theta}$. Height clipping to $[1.3,7.5]$ is the exact constrained one-dimensional minimization. If $c=d=0$ any angle has equal error; both recorded runs had correlation modulus above $4.62$ on the final nine-node time audit. Motion through unmeasured times would require its own check. The identical transformation is applied to every upper disk point and normal; the lower copy is taken under $J$.

## Actual shape data at both ports

Each word reads its own completed oblique common-width state in R1903. The shared angular width coefficients can still change inside the same two-small-control family, preserving the established intrinsic curvature and area bounds. The three free entries of the trial tensor are independent real time-angle-arclength splines. A pointwise spectral function caps the interior eigenvalues by $1.1$: for a symmetric matrix $M$, use the matrix function with eigenvalues $1.1\tanh\lambda_i(M)$. Convex interpolation with the actual port data therefore respects this bound.

At the outside, extend the four actual rank-one cylinder tensors as translated stripes in the flat developed variables $X,Y$. Their directions are $(c,-s_j)$ and their scalar cutoffs are the original $\epsilon=.0002$ profiles $k_j=\phi'_j\in[0,1]$. On a single actual turn the signed tensor equals the negative projector multiplied by $k_j$ in the chosen $F_q\times F_s$ orientation. In regions of the predictor where continued stripes overlap, use the weights
$$
 w_j=k_j\int_0^1\prod_{i\ne j}(1-zk_i)\,dz.
$$
These are nonnegative and sum to $1-\prod(1-k_j)\le1$ by integrating the derivative of the product. On each protected single turn they give precisely its true tensor. Two-point Gaussian quadrature is exact for the cubic integrand. The extension beyond the actual belt supplies tensor data to the trial and does not assert that the extended strips form a common isometric sheet. At the real disk rim the three true entries are used. Smooth scalar weights connect both end predictors to the bounded interior fields.

Both forms are developed along true common arclength in the forward and backward frames. The whole reconstructed position uses a smooth overlap, with the solved upper rigid pose and its lower copy. Every physical metric defect and ordered normal-chord statistic is measured again from these actual positions. The formal shape in that march will coincide with the actual shape only after the compatibility equations and the overlap are solved.

## Full returns

Original run 48750620094 completed both words. Each fit used $4\times24\times25$ then $5\times32\times33$ nodes, with two damped passes of 14 and 18 steps, respectively. Both final independent audits used $9\times64\times65$. The shape data on the actual outer port matched within $3.4\cdot10^{-16}$, and both developed hard port position discrepancies were zero. The total areas of the final common metrics were $345.934$ and $345.909$ to three decimals.

| Quantity | Arc | Long |
|---|---:|---:|
| Maximum formal principal curvature | 1.099990 | 1.099997 |
| Maximum formal Gauss error | .955 | 1.011 |
| Two maximum Codazzi errors | 7.984, 6.169 | 8.106, 6.173 |
| Recovered initial and terminal disk heights | 6.239, 1.618 | 6.182, 1.488 |
| Recovered initial and terminal physical yaw | .01729, −.03229 | −.04177, .01506 |
| Maximum overlap difference in the pose and frame diagnostic | 5.695 | 5.436 |
| Initial radius of the actual closed point cloud | 7.167 | 7.115 |
| Initial three actual Gram errors | 4.543, 9.578, 99.053 | 4.475, 9.334, 98.885 |
| Maximum actual ordered tube ratio | 234.7 | 735.1 |

The optimizer drove the disk to the upper permitted height at one sampled intermediate phase in each word. Initial actual radius already exceeded the permitted numerical target. At the fine audit the physical shoulder curvature rose above 71000 and 9400, respectively, despite the rigorous bound on the input tensors. These two original and reproducible returns give no isometric intermediate or quantitative whole-sphere normal tube.
