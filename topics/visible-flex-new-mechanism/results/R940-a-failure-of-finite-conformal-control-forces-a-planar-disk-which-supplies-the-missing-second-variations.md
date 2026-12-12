# A failure of finite conformal control forces a planar disk, which supplies the missing second variations

**Proved.** Let $F$ be a conformal $C^{1,1}$ embedded sphere in $\mathbb R^3$, equivariant for the three coordinate reflections of the round material sphere and the three ambient coordinate reflections. Write $G=F^*e=e^{2w}\sigma$ with $\sigma$ the round metric. Choose any finite nonempty list of distinct orbits of material points. Record $w$ at one point per orbit, after returning each nearby embedding to conformal coordinates by the near-identity equivariant diffeomorphism. Allow composition with small smooth equivariant ambient perturbations of the identity.

* If the differential of these observations is not onto, $F$ has an open planar disk. More precisely every point carrying a nonzero weight in a relation among their differentials has a planar neighborhood.
* On **any** open planar disk there are smooth normal perturbations supported, up to reflection, strictly inside it away from all observations, whose first metric variations vanish identically and whose observation changes at order two positively span the whole observation space. One can take a finite collection with disjoint supports, with arbitrarily many nearby copies of each response.
* Consequently the observations contain an open neighborhood of their original values, using arbitrarily small ambient changes. In particular a nonzero second form at each observation is unnecessary in the [finite active point case](./R940-physical-descent-at-the-active-time-pairs-of-a-closed-conformal-motion.md).

This statement concerns control at specified points. It does not keep an entire exact collar fixed and does not give a uniform admissible step when the tube has no slack.

## Normalization and the derivative

There are no invariant infinitesimal conformal automorphisms. Indeed a vector field invariant under the mirrors vanishes at the six axis points by the two stabilizing mirrors, and a holomorphic vector field on the sphere is quadratic in one stereographic coordinate. For $0<\alpha<1$, the trace-free conformal Killing operator on equivariant $C^{1,\alpha}$ fields is an isomorphism onto invariant $C^{0,\alpha}$ trace-free symmetric forms. To see existence directly, the equation in an oriented conformal chart is a $\partial_{\bar z}$ equation. Split its right side by a finite smooth partition, use the Cauchy transform on each plane chart with support compact there, and add the solutions. Each solution behaves as $O(1/z)$ at infinity, holomorphic outside the support, and thus extends as a vector field. The usual Hölder estimate for the Cauchy transform also follows from the interior Poisson Schauder estimate on the logarithmic potential of the compactly supported data and one differentiation. Average the result over the group. Uniqueness and bounded inversion follow.

For a metric $H$ near $G$ solve for $\phi$ near the identity with $\phi^*\sigma$ proportional to $H$. In taking the trace-free part with respect to $H$, project the result onto the trace-free tensors for $\sigma$, an isomorphism on the nearby two-planes. At $G$ the linearization in $\phi$ is precisely the preceding operator up to a factor of two. The Banach space implicit function theorem gives smooth dependence $C^{0,\alpha}\to C^{1,\alpha}$; one pulls back the **smooth fixed** $\sigma$. The map is a diffeomorphism by $C^1$ smallness. If $w_H$ is the new log factor, the function
$$
           w_H\circ\phi=\tfrac14\log\det_\sigma H
                                  -\tfrac12\log J_\sigma\phi       \tag{1}
$$
depends smoothly in $C^{0,\alpha}$. Moreover $w\in C^{1,\alpha}$ for every $\alpha<1$. In a plane chart $G=e^{2u}|dz|^2$, the weak Gauss equation $-\Delta u=K e^{2u}$ has bounded right side, so this follows by interior $W^{2,p}$ estimates. The equation at this regularity follows by local smoothing of the immersion, using convergence in $W^{2,p}$ for each finite $p$, strong convergence of the Christoffel symbols in $L^p$, and the distributional intrinsic curvature formula. Equivalently take the exterior derivative of the tangential connection of the Lipschitz orthonormal frame.

Let $B$ be the metric velocity, $v$ the complex coordinate of the velocity of $\phi$. The resulting observation derivative is given in this chart by
$$
 \partial_{\bar z}v=\mu=\frac{B_{11}-B_{22}+2i B_{12}}{4 e^{2u}},
 \qquad
 \dot w=\tfrac14\operatorname{tr}_{G} B
             -2\operatorname{Re}(u_z v)-\operatorname{Re}\partial_z v .
                                                                    \tag{2}
$$
The round density cancels because we evaluate at a fixed **new** label. The derivative follows even for metric data only in $C^{0,\alpha}$ along a differentiable variation: in (1) the zeroth-order function is $C^1$, and shifting the argument of the first variation by $O(s)$ changes its contribution by $O(|s|^{1+\alpha})$.

## The meromorphic differential at an obstruction

Suppose a nonzero real combination of the observation derivatives vanishes for all allowed changes. Distribute weights equally over orbits, writing them as $c_a$ at individual marked points $a$. Choose stereographic infinity away from all marks. For a variation supported off the marks we may compute the combination **before** mirror averaging by using
$$
                     v(z)=\frac1\pi\int\frac{\mu(\zeta)}{z-\zeta}\,dA(\zeta)
$$
for compactly supported data in this chart. Indeed averaging the variation and this solution by conjugation gives exactly the normalized solution; the point functional is invariant under conjugation. Any holomorphic ambiguity averages to zero. Equations (2) thus give the functional
$$
 \frac1\pi\operatorname{Re}\int q(z)\mu(z)\,dA(z),\qquad
 q(z)=\sum_a c_a\left(\frac1{(a-z)^2}-\frac{2u_z(a)}{a-z}\right).    \tag{3}
$$
In particular every nonzero $c_a$ gives a real nonzero double-pole coefficient. The pairing transforms as that of a quadratic differential with a Beltrami differential, as also follows by changing the tangent coordinates in (2). We will only need the plane formula and changes of local coordinate there. There is no pole at the chosen infinity: testing the point functional on $v=1,i,z,iz,z^2,iz^2$ gives vanishing of the first three Laurent coefficients by expansion of (3).

Testing with normal velocities $fN$ supported off the marks gives
$$
                 \operatorname{Re}\big(q(b_{11}-b_{22}+2i b_{12})\big)=0
                           \quad\text{almost everywhere},        \tag{4}
$$
where $b$ is the second form, with either normal convention. Indeed their metric velocities are $\pm 2f b$. This use of Lipschitz velocities is legitimate: extend them locally by projection to the graph coordinates of the $C^{1,1}$ surface, smooth in those coordinates and cut off in ambient space away from the marks. On the surface the velocities converge in $W^{1,p}$ for finite $p$ and (3) on their supports is a bounded integral. The embeddedness permits such local extensions.

## Rigidity at a real double pole

Near a charged mark use a holomorphic coordinate $\zeta$ in which $q(z)dz^2=c_a(d\zeta/\zeta)^2$. Indeed the square root after division by $c_a$ has a branch with residue one. Subtract $dz/(z-a)$, integrate the regular remainder and exponentiate, multiplying by $z-a$. In logarithmic coordinates $s+i\theta=\log\zeta$, (4) gives
$$
       G=e^{2\Omega}(ds^2+d\theta^2),\quad \Omega=s+\lambda(\zeta),
       \qquad b=e^{2\Omega}\begin{pmatrix}H&T\\T&H\end{pmatrix}.
$$
Here $H,T$ are bounded all the way towards $s=-\infty$ and $|\lambda_s|+|\lambda_\theta|\le C e^s$. The two weak Codazzi equations are
$$
       H_s=T_\theta+2\lambda_\theta T,\qquad
       T_s=H_\theta-2T-2\lambda_s T .                              \tag{5}
$$
They follow by substituting the conformal connection into $\nabla_s b_{\theta j}=\nabla_\theta b_{s j}$, valid distributionally by the same smooth approximation as for Gauss.

Remove the angular mean of the first entry and write $U=(H-\overline H,T)$. The inhomogeneity in (5), after this projection, has $L^2(S^1)$ norm at most $C e^s\|U(s)\|_2$. The constant part has Fourier matrices
$$
                A_k=\begin{pmatrix}0&ik\\ik&-2\end{pmatrix}
$$
on $k\ne0$ and the scalar $-2$ on the remaining zero mode. Its forward semigroup has norm $\le C(1+t)e^{-t}$ for $t\ge0$. For $|k|=1$ the square of $A_k+I$ is zero; for $|k|\ge2$ that square equals $(1-k^2)I$, with $(A_k+I)/\sqrt{k^2-1}$ uniformly bounded. Integrate the absolutely continuous Fourier coefficients from a common earlier Lebesgue time by variation of constants. Parseval and the uniform matrix estimate allow summation. Send that time to $-\infty$ using boundedness. Thus
$$
      \mathop{\rm ess\,sup}_{s\le S}\|U(s)\|_2
           \le C'e^S\mathop{\rm ess\,sup}_{s\le S}\|U(s)\|_2 .
$$
It follows that $T=0$ and $H$ depends only on $s$ sufficiently far down the cylinder. Equation (5) then gives a constant $H$. The Weingarten equation integrates to a planar or spherical patch, including the center by continuity.

On a nonflat spherical patch take a smooth ambient normal velocity supported there whose normal component is nonzero at the mark. It exists by using the radial field about the sphere center and a cutoff. Its first metric variation is pure trace, so $v=0$ after reflection averaging. The normal speed can be taken invariant using the globally outward normal; equal contributions then add on the orbit. The first term in (2) contradicts the nonzero coefficient at that orbit. This proves planarity.

## Quadratic responses on a single flat disk

Take a smaller plane disk with closure disjoint from the observations and the mirror loci and with pairwise disjoint reflected copies. Use a normal speed $\psi$ of compact support there, reflected to the other copies using the outward normal. It can be realized by a smooth ambient field constant in the normal coordinate near its support on the plane. With perturbation parameter $s$ the metric is exactly $G+s^2 d\psi\otimes d\psi$ on the disk, and similarly on the copies. By (2) the vector of second-order **coefficients** is a linear functional of these metric increments. For every nonzero real covector on the observations, (3) applies to its pairing with these coefficients even without a first-order relation. The corresponding rational function is nonzero on a subdisk by its principal parts.

Choose a unit two-vector $\xi$ so that
$\operatorname{Re}(q(z)(\xi_1+i\xi_2)^2)$ is strictly positive on a smaller disk. A rotation by $\pi/2$ gives the other sign. For a nonzero smooth cutoff $\chi$ supported there take
$$
                    \psi_k(z)=\chi(z)\sin(k\,\xi\cdot z)/k .
$$
The reflected contributions are equal in the invariant pairing. In the integral (3) the leading term of the trace-free component is proportional to $\chi^2(\xi_1+i\xi_2)^2\cos^2(k\,\xi\cdot z)$, with positive factor $e^{-2u}/4$; other terms tend to zero. The squared cosine can be replaced in the limit by $1/2$ by integration against continuous compactly supported coefficients. On a planar patch the conformal coordinates are smooth, since the map in plane coordinates satisfies the Cauchy–Riemann equations up to orientation. These are therefore admissible ambient tests.

For clarity about disjointness, consider the ideal vectors obtained by point evaluation of the continuous kernels in (3) at each location and orientation in the disk, with the mirror contributions included. No nonzero covector is nonnegative on all those vectors. Compactness of the unit covector sphere gives finitely many whose convex hull contains zero in its interior, and this persists under small perturbations. Each ideal vector is approximated by the above localized oscillations, normalizing the scalar mass of the squared gradient in the chosen chart. For a prescribed finite number of repetitions, take nearby distinct centers and sufficiently small mutually disjoint disks before choosing the frequencies. This proves the second assertion.

Finally if the ordinary differential is onto, restrict to a finite set of perturbations giving an invertible derivative. Differentiability at zero with continuous observations suffices for openness by the elementary ball degree argument. Otherwise take disjoint plane tests with vectors $v_j$ as above. The observation change for coefficients $s a_j$ is
$$
                          s^2\sum a_j^2 v_j+o(s^2)
$$
uniformly on bounded parameter sets by (1) and the exact quadratic metric change. There are strictly positive coefficients $\gamma_j$ with $\sum\gamma_j v_j=0$: represent the negative sum of all $v_j$ by a nonnegative combination and add one to every coefficient. Near $a_j=\sqrt{\gamma_j}$ the quadratic model has a zero with surjective derivative. On an invertible slice use the model value itself as parameter on a small closed ball about zero. The rescaled true map is uniformly close to the identity there, so its image contains the ball of half the radius by Brouwer's fixed point theorem applied to the difference from the identity plus the desired value. This proves local openness.

The finite-point conclusion has no analyticity hypothesis on the sphere and uses no second derivative at a prescribed point of a $C^{1,1}$ limit. Passage to a whole moving family requires controlling nearly singular first variations and mixed quadratic terms simultaneously.