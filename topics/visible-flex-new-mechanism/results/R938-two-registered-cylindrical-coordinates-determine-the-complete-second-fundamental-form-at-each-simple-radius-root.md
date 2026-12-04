# Two registered cylindrical coordinates determine the full shape at a simple radius root

**Proved.** At a simple radius root, each of the two formal slope branches gives an explicit test for agreement with the first derivatives of the prescribed metric and determines the curvature tensor if that test succeeds.

Fix a $C^2$ positive function $p$, the metric $g=ds^2+p(s)^2du^2$, and a $C^2$ local diffeomorphism $(\phi,\eta)$ of the material. Take $0<\lambda\le 1$. Write $e=(\cos\phi,\sin\phi,0)$, $j=(-\sin\phi,\cos\phi,0)$, $k=(0,0,1)$ and $X=R e+\eta R^\lambda k$, where $R>0$. This result tests one prescribed register. Changes of either registered coordinate change the data of the test.

Put $\rho=\log R$, $Z=\eta R^\lambda$, $V=R e+\lambda Zk$, $D=|V|^2$ and $a=\lambda\eta R^{2\lambda}/D$. In $(\phi,\eta)$ coordinates let $G$ represent the prescribed metric. At any point with the correct first fundamental form,
$$
G=H(R)+Dq\otimes q,
\qquad H(R)=\operatorname{diag}(R^2,R^{2\lambda+2}/D),
\qquad q=d\rho+a\,d\eta.
$$
Both diagonal entries of $H$ increase strictly from zero to infinity at fixed $\eta$. Hence $R$ equals the unique positive root of $\lambda_{\max}(G^{-1/2}H(R)G^{-1/2})=1$. The positive semidefinite matrix $G-H$ has rank at most one. When its rank is one, extract the two possible one-forms $q$ by taking either sign of the rank-one square root of $(G-H)/D$, and put $d\rho=q-a\,d\eta$. Pull both one-forms back to $(s,u)$. On a whole exact immersion the slope must also be that of the unique radius function. The calculations below test a formal second jet on each of the two branches independently. [Radius elimination](R938-the-horizontal-radius-of-an-isometric-wide-bridge-is-fixed-by-its-two-cylindrical-material-coordinates.md)

For material indices $i,j$ write $X_i=R\,j_0\,\phi_i+R^\lambda k\,\eta_i+V\rho_i$, with $j_0=(-\sin\phi,\cos\phi,0)$. Choose a unit normal $N$ to these two columns. Let $U=V-(N\cdot V)N$ be the tangential projection of the orbit velocity. Then
$$
 V\cdot X_i=Dq_i.
$$
Thus a simple root has $|U|>0$ for either slope branch. Define the symmetric vector tensor
$$
\begin{aligned}
 C_{ij}={}& R j_0(\nabla_g^2\phi)_{ij}
 +R^\lambda k(\nabla_g^2\eta)_{ij}-R e\,\phi_i\phi_j\\
 &+R j_0(\rho_i\phi_j+\rho_j\phi_i)
 +\lambda R^\lambda k(\rho_i\eta_j+\rho_j\eta_i)
 +(R e+\lambda^2Zk)\rho_i\rho_j .
\end{aligned}
$$
All entries depend on known quantities through order two. In material coordinates the nonzero connection coefficients are $\Gamma^s_{uu}=-pp'$ and $\Gamma^u_{su}=\Gamma^u_{us}=p'/p$. Direct differentiation of the displayed position gives
$$
  (\nabla_g dX)_{ij}= C_{ij}+V (\nabla_g^2\rho)_{ij}.
$$
Here the connection subtracts $\Gamma^l_{ij}X_l$ from the Cartesian second derivatives.

At a simple root set $v=(N\times U)/|U|$. A formal second jet with these first derivatives agrees with the prescribed metric and its first derivatives if and only if all three entries $v\cdot C_{ij}$ vanish. When they vanish, the entire log-radius Hessian and second fundamental form are unique:
$$
 w_{ij}=(\nabla_g^2\rho)_{ij}=-\frac{U\cdot C_{ij}}{|U|^2},
 \qquad b_{ij}=N\cdot C_{ij}+(N\cdot V)w_{ij}.
$$
Indeed in the two tangent directions $U/|U|$ and $v$, the equation that $C_{ij}+Vw_{ij}$ is normal first fixes $w_{ij}$ and then requires $v\cdot C_{ij}=0$. Conversely these two conditions construct the symmetric Hessian for a formal scalar second jet. Since $X_i\cdot X_j=g_{ij}$ already holds, the Christoffel formula is equivalent to this normality and first-derivative agreement. The normal orientation changes the sign of $b$ and preserves its spectral norm and determinant.

An actual $C^2$ isometry on an open set therefore satisfies, on its actual slope branch,
$$
 \frac{b_{ss}b_{uu}-b_{su}^2}{p^2}=-\frac{p''}{p},\qquad
 -B g\preceq b\preceq B g\quad\text{if }|\kappa_i|\le B .
$$
The first equality is the intrinsic Gauss equation, valid for $C^2$ immersions with this $C^2$ metric (equivalently by the distributional Gauss equation, whose two sides are continuous here). Each branch supplies a physical tensor and the entire mixed derivative. No third derivative of the prescribed register is needed.

At a repeated radius root $G=H(R)$, $q=0$ and $U=0$. First-derivative agreement requires the two tangential projections of each $C_{ij}$ to vanish. On that locus the tangential equations leave the symmetric $w$ free. Near a simple root with very small $|U|$, certified tests must enclose the division by $|U|^2$ or leave that branch unresolved. A sampled branch residual supplies a diagnostic until all input data and regularity assumptions for the claimed exclusion are enclosed. Uniform zeroth-order metric error alone gives no bound on the Christoffel symbols of the measured metric.
