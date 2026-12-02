# R935. Recovering the common reference from an entire rational rotation path

Let $Q_t=(D_t,N_t)$ be a spatially varying quaternion polynomial of time degree $d$ on the unit parameter sphere. Assume $Q_0=(1,0)$, the fields are spatially $C^3$, and $S_t=D_t^2+|N_t|^2$ is positive everywhere on the compact time interval. Write $R_t$ for the rotation. Set
$$
 M_t=D_t\,dN_t-N_t\,dD_t-N_t\times dN_t=\sum_{k=1}^{2d}t^k M_k .
$$
For vector-valued one-forms write $(A\times\wedge B)(u,v)=A(u)\times B(v)-A(v)\times B(u)$. At each point the linear map on the six-dimensional space of vector-valued one-forms is
$$
 L(B)=\bigl(M_k\times\wedge B\bigr)_{k=1}^{2d}.
$$
Quaternion differentiation gives $d(R_t\,dX)=2R_t(M_t\times\wedge dX)/S_t$. Thus a common immersed reference $X$ for these prescribed rotations must satisfy $L(dX)=0$. This is a finite pencil for an exact condition at every time.

## Exact rank-five reconstruction

Suppose $L$ has rank five everywhere. Its kernel line bundle has a global nowhere-zero $C^2$ section $\beta$, since $H^1(S^2;\mathbb Z/2)=0$. Require $\beta:T_pS^2\to\mathbb R^3$ to have rank two everywhere. In an oriented round orthonormal frame $u,v$ put $a=\beta(u)$, $b=\beta(v)$ and $C=d\beta(u,v)$. The first scalar condition is
$$
 (a\times b)\cdot C=0. \tag{1}
$$
Under (1) there is a unique scalar one-form $\alpha$ satisfying
$$
 \alpha(u)b-\alpha(v)a=-C. \tag{2}
$$
These tests are intrinsic since (2) is the two-form equation $\alpha\wedge\beta=-d\beta$. The second scalar condition is $d\alpha=0$.

These conditions are necessary and sufficient for an immersed common reference. Integrate $\alpha=d\psi$, then integrate $dX=e^\psi\beta$. The latter is closed by the product rule, and both primitives are globally defined on the simply connected sphere. Conversely, $dX$ of any immersed common reference is a nowhere-zero multiple of $\beta$. After choosing the sign it is $e^\psi\beta$, so closure gives (1), (2) and $d\alpha=0$. Under $\beta\mapsto h\beta$ for positive $h$, $\alpha$ becomes $\alpha-d\log h$. For the fixed quaternion field and its material labels, the rank-five case determines common immersed references up to a global nonzero scalar and translation. Finally integrate $dF_t=R_t dX$, now closed and globally exact. Fixing the integration constant at a base point gives a continuous spatial $C^2$ path of isometric immersions of the single metric $X^*e$.

Rank may drop on a closed exceptional set if the kernel line on its dense rank-five complement extends as a $C^2$ line subbundle on the entire sphere, generated everywhere by a rank-two map. The pencil and scalar equations extend by continuity. An interior rank calculation alone does not establish this extension or global embedding.

A separate quick test uses three columns. Choose a material frame whose $dX$ images are orthonormal $e_1,e_2$. The vector equation $M_k(u)\times e_2-M_k(v)\times e_1=0$ makes both normal components of $M_k$ vanish and the sum of its diagonal tangential coefficients zero. All $4d$ vectors $M_k(u),M_k(v)$ must therefore have a common normal.

## Quantitative construction from an approximate pencil

Take a smooth rank-two trial one-form $\beta$. Define $\alpha$ by (2) in least squares, using the tangential projection of $C$ in place of $C$. Put
$$
 \nu=*(d\beta+\alpha\wedge\beta),\qquad h=*d\alpha .
$$
The first expression is the remaining normal component. Using the round sphere and mean-zero position constants, construct
$$
 d\psi=\operatorname{proj}_{\mathrm{exact}}\alpha,\qquad
 dX=\operatorname{proj}_{\mathrm{exact}}(e^\psi\beta).
$$
Write $c=\pi/2$. The whole-sphere error obeys
$$
 \|dX-e^\psi\beta\|_\infty\le
 B:=c\|e^\psi\|_\infty\bigl(\|\nu\|_\infty+c\|h\|_\infty\|\beta\|_\infty\bigr). \tag{3}
$$
Indeed the sphere has no harmonic one-forms, and its scalar Green kernel gradient has integral norm $c$. Thus $\|d\psi-\alpha\|_\infty\le c\|h\|_\infty$. For a scalar one-form $\gamma$, $*(\gamma\wedge\beta)$ evaluates $\beta$ on a quarter turn of $\gamma^\sharp$, so its norm is at most $|\gamma|\|\beta\|_{\mathrm{op}}$. Apply the same Green bound to the product $e^\psi\beta$ to obtain (3). With mean-zero $\psi$, the average spherical distance $\pi/2$ gives $\|\psi\|_\infty\le c(\|\alpha\|_\infty+c\|h\|_\infty)$.

If $m=\inf_p e^{\psi(p)}\sigma_{\min}(\beta(p))-B>0$, the result is a global immersion. Define
$$
 A=\sup_{t,p}|*(dR_t\wedge\beta)|,\qquad
 T=\sup_{t,p,\,|u|=1}\|dR_t(u)\|_{\mathrm{op}} .
$$
Here $(dR_t\wedge\beta)(u,v)=dR_t(u)\beta(v)-dR_t(v)\beta(u)$. In particular $A$ uses the true quaternion denominator. The actual rotated coframe of $X$ satisfies
$$
 \sup_t\|*d(R_t dX)\|_\infty\le \|e^\psi\|_\infty A+2TB=:J .
$$
Define $dF_t=\operatorname{proj}_{\mathrm{exact}}(R_t dX)$. A third application of the Green bound gives
$$
 \sup_{t,p,\,v\ne0}
 \frac{\big||dF_t(v)|^2-|dX(v)|^2\big|}{|dX(v)|^2}
 \le \frac{2cJ}{m}+\left(\frac{cJ}{m}\right)^2 . \tag{4}
$$
This constructs the material before its time-dependent positions. Exact closure follows when $A=\nu=h=0$. Finite nonzero bounds certify approximation to the resulting metric at the stated accuracy; convergence to an exact moving family requires additional estimates.

The accompanying computation uses a weak alternative to differentiating the provisional line field globally. For fixed $\beta$ it minimizes $\|\rho\beta-dX\|_{L^2}$ over positive scalar integrating factors and common Cartesian positions. The zero set in the complete space is precisely the closedness condition for $\rho\beta$. A finite angular trial space also leaves unresolved exact spatial modes. Around the received meridian and normal graph the code admits all Cartesian harmonic corrections of its chosen degree and reflected parity. Local probes of the two scalar curls, held-out Gram defects, registered point clouds and tangent-ball readings are numerical quantities until enclosed on the whole parameter and time domains.
