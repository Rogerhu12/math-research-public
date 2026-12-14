# Finitely many measured stresses control uniform angular error on the entire physical cap

Let $\sigma$ be the round unit sphere, with normalized area $d\omega=dA_\sigma/(4\pi)$. On a closed time interval take smooth positive material metrics $H$, all equal to $\sigma$ on the same open auxiliary disk. Let $A=F^*\sigma$ be their actual round developments with $H=e^{2w}A$. Require the chosen maps and factors to vary continuously, and $\|w(0)\|_\infty<\eta$ for the prescribed tolerance $\eta>0$. An identity development at the initial time supplies this last condition. The test below uses finitely many measured stress and disk moments at each time, together with upper bounds derived from $H$. A successful strict test gives $\|w\|_\infty<\eta$ on the entire time interval.

The spherical stress tensors and their normalization are those of the [exact stress identity](./R940-the-exact-nonlinear-spherical-stress-equations-on-the-full-moving-physical-cap.md). Their [finite matrix inverse](./R940-a-finite-matrix-gives-a-certified-full-spectrum-stress-inverse-on-the-physical-cap.md) bounds the scalar error in $L^2$ given its full stress sequence. Here curvature and derivatives of the material metric pay for the high harmonic modes directly. The argument also quantifies how large the $L^2$ error must become before a point can reach the tolerance.

## Data at a possible first crossing

All material tensor norms, derivatives and integrals below use $\sigma$ unless another metric is specified. Set
$$
 q=\tfrac12\operatorname{tr}_\sigma H,\qquad T=H/q-\sigma,\qquad
 b=q(1-e^{-2w}).
$$
Then $H-A=b(\sigma+T)$. Let $q_-,q_+$ bound $q$ from below and above, $D_-,D_+$ bound $\sqrt{\det_\sigma H}$ from below and above, and let $l,u$ bound the eigenvalues of $H$ from below and above. The three lower bounds must be positive. Define
$$
 \Gamma=\sup\frac{\lambda_{\max,\sigma}(H)}{\sqrt{\det_\sigma H}},
 \quad J=\|1-K_H\|_\infty+(e^{2\eta}-1)\|K_H\|_\infty,\quad
 G_2=\sqrt{\Gamma\eta J}.
$$
At a first crossing $\|w\|_\infty=\eta$ the round development satisfies
$$
 \Delta_Aw=1-e^{2w}K_H,\qquad |\Delta_A w|\le J .
$$
Integration by parts, together with two-dimensional conformal invariance of Dirichlet energy, gives
$$
 \|dw\|_2^2\le \Gamma\int |dw|_A^2\,dA_A/(4\pi)\le \Gamma\eta J .
$$

Consider geodesic circles of radius $s$ for $A$ about a point where $w=\pm\eta$. For the circular mean $m(s)$, the polar Laplacian implies $|(\sin s\,m'(s))'|\le J\sin s$. Thus $|m(s)-m(0)|\le-2J\log\cos(s/2)$. Up to $s=2\arccos(e^{-\eta/(4J)})$ each mean has magnitude at least $\eta/2$. Jensen's inequality and the round cap area formula give
$$
 \int |w|^2\,dA_A/(4\pi)\ \ge\frac{\eta^2}{4}(1-e^{-\eta/(2J)}).
$$
Since $dA_A\le e^{2\eta}D_+dA_\sigma$ and $|1-e^{-2w}|\ge(1-e^{-2\eta})|w|/\eta$ in this range, every crossing costs
$$
 \boxed{\displaystyle \|b\|_2\ge B_*=
 \frac{q_-(1-e^{-2\eta})}{2e^\eta\sqrt{D_+}}\sqrt{1-e^{-\eta/(2J)}}.}
 \tag{1}
$$
For $J=0$ use the limiting factor $1$. A harmonic $w$ on the round sphere is then constant.

## An explicit remainder after finitely many harmonics

Let $P_L$ project onto all round material harmonics of degree at most $L$ and $\nu=(L+1)(L+2)$. Differentiating $b$ yields
$$
 \|(I-P_L)b\|_2 \le V_1/\sqrt{\nu},\qquad
 V_1=(e^{2\eta}-1)\|dq\|_2+2q_+e^{2\eta}G_2 .
 \tag{2}
$$
A second derivative of $H$ permits the sharper remainder $V_2/\nu$ as follows. Put
$$
 G_\infty=\sqrt{e^{2\eta}u}\,\pi J/2,\quad
 c_\nabla=\sup|\nabla^H-\nabla^\sigma|_{\sigma,\mathrm{HS}},
$$
$$
 S_2=\sqrt2\left(\frac{e^{3\eta}u}{\sqrt{D_-}}J+
 [c_\nabla+(2+\sqrt2\,u/l)G_\infty]G_2\right).
$$
The normalized round Green kernel has gradient of magnitude $\cot(s/2)$ and its integral in absolute value is $\pi/2$. Hence $|dw|_\sigma\le G_\infty$. The integrated Bochner identity on $A$ gives $\|\nabla_A^2 w\|_{L^2(A)}\le J$ using normalized area for $A$. Changing both slots and the measure gives $\|\nabla_A^2w\|_{L^2(\sigma)}\le e^{3\eta}uJ/\sqrt{D_-}$. The conformal connection formula reads
$$
 \nabla_A^2w=\nabla_H^2w+2dw\otimes dw-|dw|_H^2 H .
$$
Changing the remaining material connection to $\sigma$ and taking the trace now gives $\|\Delta_\sigma w\|_2\le S_2$. Applying the scalar Laplacian to $q(1-e^{-2w})$ proves
$$
 \|(I-P_L)b\|_2\le V_2/\nu,\qquad
 V_2=(e^{2\eta}-1)\|\Delta_\sigma q\|_2+
 4e^{2\eta}\|dq\|_\infty G_2+
 2q_+e^{2\eta}S_2+4q_+e^{2\eta}G_\infty G_2 .
 \tag{3}
$$
Either remainder uses only material input and the proposed tolerance. In particular $K_H$ can vary substantially on a small region.

## Finite observations and the uniform conclusion

Take real orthonormal material harmonics $Y_i$. For degrees through $R\ge L$, form the column $\mathcal B$ whose first block is $Y_i+2Z_i^\circ:T$ for degrees different from one and whose second block is $\mathbf1_UY_i$ for all degrees. Here $U$ is a fixed smaller open disk compactly inside the round material disk. Form the measured vectors
$$
 m_i=\int Z_i:(H-A)\,d\omega,\qquad
 d_i=\int_U (1-\lambda)Y_i\,d\omega,\qquad A|_U=\lambda\sigma .
$$
The exact stress identity gives $\langle b,\mathcal B\rangle=(2m,d)$. For any matrix $D=(D_m,D_U)$ with one row per harmonic through degree $L$, including degree one, set
$$
 d_*=\lambda_{\max}\int(Y_{\le L}-D\mathcal B)(Y_{\le L}-D\mathcal B)^T\,d\omega .
$$
All entries of this matrix depend on $H$ and the chosen tests. The measurement appears only in $(2m,d)$. The definition of the operator norm gives
$$
 \|P_Lb\|_2\le |2D_m m+D_U d|+\sqrt{d_*}\,\|b\|_2 .
$$
Consequently a sufficient strict condition at every time is
$$
 \boxed{\displaystyle
 |2D_m m+D_U d|+\min(V_1/\sqrt{\nu},V_2/\nu)
       <(1-\sqrt{d_*})B_* .}
 \tag{4}
$$
At a first crossing the triangle inequality and (2) or (3) contradict (1). This proves the stated uniform result. The relative squared-length error of $A$ against $H$ is at most $e^{2\eta}-1$. For $\eta=4.9\cdot10^{-7}$ this is less than $0.981$ ppm. The same bound transfers to radial position metrics $dr^2+r^2A$ against $dr^2+r^2H$.

On a compact smooth positive family, the lower bound in (1) is uniform and the tails in (2) and (3) tend uniformly to zero. Choose $L$ first. For each metric the complete stress and disk rows have dense span by the adjoint elliptic uniqueness argument of the linked finite matrix theorem. Hence $D,R$ may be chosen to make $d_*<1/16$. By continuity a finite collection of these choices covers the family. This guarantees that the matrix and remainder can be chosen with positive budget for the measured term. It gives no upper bound on the degree needed or on the physical measurements themselves. On the thick 142-link family, the finite integrals over the entire motion, the seam recovery and the restored physical tube still require verification.
