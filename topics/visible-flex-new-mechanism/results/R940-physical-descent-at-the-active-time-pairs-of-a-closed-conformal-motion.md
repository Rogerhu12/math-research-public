# Moving the physical spheres at all active pairs of times

**Proved, conditional on the stated peak geometry.** This gives descent of the *full temporal supremum* on the [common conformal class](./R940-one-common-conformal-class-on-the-entire-66-chord-motion-and-the-optimal-scalar-window.md). It includes shifting the level of the embedded sphere while solving the nonlinear angular equation exactly. In particular a positive local minimum among strict feasible geometries cannot have only finitely many extremizing labels per time, all with nonzero second form. Finiteness may also be replaced by the local curve hypothesis below. The result does not assert that this hypothesis persists, or that the sum of possible decreases reaches the present error.

## Setting

Use the three normalized mirrors. Let $X_t$, $0\le t\le 1$, be continuous into $C^{2,\alpha}$ for some $0<\alpha<1$ on the round material sphere with metric $\sigma$. Assume
$$
     G_t=dX_t^t dX_t=e^{2w_t}\sigma,\qquad
     (T X_t)\cdot N_t>0
$$
as in the [ellipsoid chart](./R940-an-ellipsoidal-level-replaces-the-failed-star-coordinate-on-all-the-real-cylindrical-disk-families.md). Use the sign $b=dN\cdot dX$ for the second form. Put
$$
   D=\max_{t,s,x}\{w_t(x)-w_s(x)\}>0 .
$$
The optimal relative spectral error over static metrics is $\tanh D$. Write $P_t$ for the labels $x$ attaining this maximum at the first time $t$ with some second time, and $Q_t$ for those attaining it at the second time $t$ with some first time. Their graphs are compact by projection. At each time these compact sets are disjoint, since membership of a label in both would give a difference $2D$.

Suppose that at each $t$, locally at each point of $P_t\cup Q_t$, the set is contained in a smooth embedded curve with $b_t(\tau,\tau)\ne 0$ for its tangent. No continuous choice of curves in time or uniform bound on their number is required. For an isolated point choose any such tangent if $b_t\ne0$.

Then there is a differentiable deformation in a parameter $h$ through such conformal paths (without requiring the peak hypothesis for the new paths), starting at $X$ and continuous into the same spatial norm in time. For all small enough $h>0$ it satisfies
$$
                              D(h)\le D-h .
$$
All strict geometric tests with uniform slack persist. These include the strict offset inequalities in the ellipsoid chart with $R>.1D_0$, and simultaneous strict displacement witnesses. Here $D_0$ is the initial diameter, measured for the relevant path. If desired, rescale the entire new path by one constant to restore $D_0$, which changes neither the differences of $w$ nor the normalized geometric tests.

## Producing the velocity at one time

Fix a time and suppress its index. Write
$$
             E(W)=\tfrac12(dW^t dX+dX^t dW).
$$
The derivative of $w$ for a conformal variation is $\tfrac12\operatorname{tr}_G E(W)$. For $W=fN+dX Z$ we have $E(W)=fb+\operatorname{sym}\nabla Z^\flat$, using $G$. We first produce approximate strains, then remove the trace-free error by the angular inverse.

Use a finite smooth partition near $P\cup Q$ subordinate to the curve neighborhoods, separated by sign. For one member take its weight $a$, **negative** on the $P$ side and positive on the $Q$ side, so the sum is $-1$ on $P$ and $+1$ on $Q$. Shrink the neighborhoods so that there is a smooth local defining function $r$ for the curve with $dr\ne0$, and in the orthonormal frame $\nu=\nabla r/|dr|_G$, $\tau\perp\nu$, the component $b_{\tau\tau}$ stays nonzero on each closed support. Define
$$
   F=\frac a{b_{\tau\tau}},\qquad
   A=\frac{(a-F b_{\nu\nu})\nu-2F b_{\nu\tau}\tau}{|dr|_G}.
$$
Extend by zero away from the patch. Take a smooth compactly supported $\chi$ on the line equal to one near zero with integral zero, and its compactly supported primitive $\zeta$. For $\delta>0$ choose smoothings $F_\delta,A_\delta$ at scale $\delta$ in local coordinates, and take
$$
          f=F_\delta\chi(r/\delta),\qquad
          Z=\delta\zeta(r/\delta) A_\delta .
$$
In the part without coefficient derivatives, replacing the smoothings by the original coefficients gives exactly $a\chi(r/\delta)G$, since the extra strain is $\chi(r/\delta)\operatorname{sym}(dr\otimes A^\flat)$.

Here the coefficients being smoothed are $C^{0,\alpha}$. Their smoothing errors are $O(\delta^\alpha)$ in supremum and bounded in $C^{0,\alpha}$. The same estimates apply to $\delta\nabla A_\delta$ by convolution, including the connection term. Fix $0<\beta<\alpha$. Interpolation and multiplication by the bounded cutoffs with $\beta$-seminorm $O(\delta^{-\beta})$ give
$$
     \|E(W)-a\chi(r/\delta)G\|_{0,\beta}
                       =O(\delta^{\alpha-\beta}).
$$
At every active label inside the support of $a$, $r=0$. Thus the sum over this finite cover has trace-free part tending to zero in $C^{0,\beta}$ and its half trace converges on the active sets to the assigned signs. One can average over the mirror group, which preserves the sets and these conclusions. The sum may only be $C^{1,\alpha}$, so after fixing $\delta$ approximate it arbitrarily closely in $C^{1,\beta}$ by a smooth equivariant ambient field $U$ along the material sphere.

The operator $L_X=\operatorname{tf}_\sigma E$ on sections of $(TX)^\perp$ is an isomorphism both from $C^{2,\alpha}$ to $C^{1,\alpha}$ and from $C^{1,\beta}$ to $C^{0,\beta}$ in the indicated symmetry spaces. For the latter use the same elliptic index argument in the ellipsoid chart one order lower. The kernel is unchanged by first order elliptic regularity, since coefficients in local plane frames are $C^{1,\alpha}$ (one may first bootstrap to $C^{2,\beta}$, then to $C^{2,\alpha}$). Hence
$$
      W_* = U-L_X^{-1}\operatorname{tf}_\sigma E(U)
$$
is $C^{2,\alpha}$, with the correction small in $C^1$ by the lower order inverse. In particular we can achieve half trace below $-.9$ on $P$ and above $.9$ on $Q$. This construction allows the $C^{2,\alpha}$ norm to be large.

## Integrating and taking the true maximum

For times near the chosen one keep $U$ fixed and take the indicated projection using $X_t$. The inverse depends continuously in operator norm locally, identifying the nearby plane bundles by orthogonal projection. Continuity of the half trace and closedness of the active graphs then give bounds $-.8$ and $.8$ in place of $-.9$ and $.9$ for all nearby times. This includes empty sets, which remain empty locally if empty at the central time. Use a finite partition of unity in time to combine the projected fields. The resulting velocity $W_t$ lies in the kernel of the unrestricted trace-free strain and has the bounds at every active pair.

Finally add to $X_t+hW_t$ a section in $(T X_t)^\perp$ solving the zero trace-free metric equation. The derivative in that section at zero is $2L_{X_t}$, with uniformly bounded inverse on the compact path. Equivalently, act on continuous families of sections using the pointwise inverses. The implicit function theorem gives a correction $O(h^2)$ in the path norm since the first variation already has zero trace-free part. The corresponding logarithms have a uniform expansion to first order. The upper right derivative of the maximum is at most $-1.6$: take maximizing triples along a sequence $h\downarrow0$, pass to a convergent subsequence, and use that the limit triple is active initially. This proves the asserted decrease. Strict geometric constraints persist by compactness and $C^2$ continuity, including strict inequalities for the two distances since a uniform perturbation alters the corresponding rigid-motion infima by at most twice its size. This is a change of the physical first forms in a fixed conformal class. A convergent iteration at one frozen reference metric remains a separate problem.
