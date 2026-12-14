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

## Certifying the measurements with an explicit trial map

The true map $F$ in the observations can also be eliminated. Choose its Hersch normalization $\int F\,dA_H=0$. Let $\Phi:S^2\to S^2$ be any specified smooth map of degree one with the same normalization, and set $P=\Phi^*\sigma$. In this application the two angular mirrors fix the horizontal components of the mean. A trial map with those symmetries can be normalized by an axial Möbius transformation. Its vertical coordinate changes from $z$ to $(z+t)/(1+tz)$; the integral is strictly increasing from negative to positive for $-1<t<1$, since its derivative is $(1-z^2)/(1+tz)^2$ away from the poles. This scalar root and any error in the normalization can be enclosed.

Define the nonnegative conformal energy excess
$$
 {\cal E}=\frac1{8\pi}\int\operatorname{tr}_H P\,dA_H-1.
$$
For a sense-preserving degree-one trial diffeomorphism this equals $\int(\sigma_1-\sigma_2)^2\,dA_H/(8\pi)$, where $\sigma_1,\sigma_2$ are the singular values from $H$ to the unit sphere. This expression avoids cancellation when the excess is small. Put
$$
 C=\sqrt{15/4}\,(1+\sqrt3),\qquad C_0^2=1/2+C^2/3,\qquad
 C_1^2=3+2C^2/3,\qquad \delta=e^{2\eta}-1.
$$
At a first crossing, if $3 C_0^2\delta^2<1$, the material tensor discrepancy satisfies
$$
 \boxed{\displaystyle \|P-A\|_{L^1(\sigma),\mathrm{HS}}
 \ \le\ \Gamma(\sqrt{2+2{\cal E}}+\sqrt2)\,
       C_1\sqrt{\frac{{\cal E}}{1-3C_0^2\delta^2}}.}
 \tag{5}
$$

To prove (5), use true round coordinates $x=F(p)$ and write the spherical harmonic decomposition $f=\Phi\circ F^{-1}=a+Lx+U$, where $a$ is constant and $U$ contains all degrees at least two. Conformal invariance gives $\int |df|^2\,d\omega=2+2{\cal E}$. Since $|f|=1$, the gap from eigenvalue $2$ to $6$ gives
$$
 \|U\|_2^2\le({\cal E}+|a|^2)/2,\qquad
 \|dU\|_2^2\le3({\cal E}+|a|^2),\qquad \|L\|_{\rm op}\le\sqrt3 .
$$
For every symmetric $3$-by-$3$ matrix $S$,
$\int(x^TSx)^2\,d\omega=(2|S|_{\mathrm{HS}}^2+(\operatorname{tr}S)^2)/15$.
Use $S=L^TL-I$ and $||Lx|^2-1|\le(\sqrt3+1)|f-Lx|$.
The polar decomposition supplies an orthogonal $O$ with
$$
 |L-O|_{\mathrm{HS}}\le |L^TL-I|_{\mathrm{HS}}
          \le C\sqrt{{\cal E}+3|a|^2}.
$$
Orthogonality of the harmonics and of their gradients now yields
$$
 \|f-Ox\|_2\le C_0\sqrt{{\cal E}+3|a|^2},\qquad
 \|d(f-Ox)\|_2\le C_1\sqrt{{\cal E}+3|a|^2}.
$$
Both means with respect to $e^{2w\circ F^{-1}}d\omega$ vanish. Subtracting them gives $|a|\le\delta\|f-Ox\|_2$. Absorption proves the displayed bound on the derivative difference. Pair the difference with $df$ and $d(Ox)$ in the difference of their Gram tensors, using Cauchy–Schwarz. Transferring the resulting tensor $L^1$ norm from $A$ to $\sigma$ costs at most $\Gamma$, because $\lambda_{\max,\sigma}(A)/\sqrt{\det_\sigma A}=\lambda_{\max,\sigma}(H)/\sqrt{\det_\sigma H}$. This proves (5); either determinant of $O$ gives the same comparison metric.

For a trial map whose numerical centering leaves $a_*=\left|\int\Phi\,dA_H/(4\pi)\right|$, the proof gives $|a|\le a_*+\delta C_0\sqrt{{\cal E}+3|a|^2}$. In (5) one may replace its last square root by
$$
 \frac{\sqrt{\cal E}+\sqrt3\,a_*}{1-\sqrt3\,\delta C_0}.
$$

Compute $\widetilde m,\widetilde d$ from $P$ in place of $A$, with $\lambda$ replaced by $\operatorname{tr}_\sigma P/2$ on $U$. In row $j$ of the matrix estimate set
$$
 W_j=2\sum_i(D_m)_{ji} Z_i+
       \tfrac12\mathbf1_U\sum_i(D_U)_{ji}Y_i\,\sigma,\qquad
 K_D=\operatorname*{ess\,sup}_p\sup_{|S|_{\mathrm{HS}}=1}
         \left(\sum_j (W_j:S)^2\right)^{1/2}.
$$
The measurement term in (4) has the explicit upper bound
$$
 |2D_m\widetilde m+D_U\widetilde d|+K_D
     \left[\text{right side of (5)}\right].
$$
The replacement follows directly by integration. Condition (4) now uses $H$, an explicit trial $\Phi$, its first derivatives and finitely many material observations. Every term has a numerical target even before a true round map has been constructed. This is a sufficient test; the physical motion still needs actual upper bounds for these observations.
