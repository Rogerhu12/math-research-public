# Four fixed rotations give uniform even coordinates for the whole metric motion

## Quantitative covering

**Proved.** The [square-root formulation](./R940-the-even-cartesian-position-and-two-square-roots-determine-an-exchange-motion.md) uses an immersed even position. One can dispense with that global hypothesis while retaining bounds for every reconstructed differential. Use only these four constant proper rotations of space,
$$
 Q_0=I,\qquad Q_1=\operatorname{diag}(1,-1,-1),\qquad
 Q_2=\operatorname{diag}(-1,1,-1),\qquad Q_3=\operatorname{diag}(-1,-1,1).
$$

Let $F_+,F_-$ be any two $C^2$ immersions of an oriented surface with the same metric $g$. At each point put
$$
 A_i=\tfrac12(dF_++Q_i dF_-),\qquad B_i=\tfrac12(dF_+-Q_i dF_-),
 \qquad W_i=A_i^\top A_i .
$$
Then
$$
 0\le W_i\le g,\qquad \sum_{i=0}^3 W_i=2g,\qquad
 \max_{0\le i\le3}\lambda_{\min}(W_i,g)\ge 1/4 .                        \tag{1}
$$
Here the minimum is over directions. The constant $1/4$ for this four-element set is sharp. In particular there is a fixed four-set open cover of space and time on each of whose sets the selected $A_i$ is an immersion differential with $W_i>g/5$. The sets are allowed to be disconnected. This includes material labels where $dF_+$ and $dF_-$ are exact opposites in a nonzero direction.

To prove (1), complete each oriented isometric differential by its unit normal. There is a unique $R\in SO(3)$ taking the minus frame to the plus frame. Thus
$$
 A_i=\tfrac12(I+Q_iR^\top)dF_+.
$$
For a rotation $S$ of angle $\theta$, $(I+S)/2$ preserves the component along its axis and scales lengths in the perpendicular plane by $|\cos(\theta/2)|$. Every tangent plane meets this perpendicular plane in a nonzero line. Consequently the minimum squared stretch on any tangent plane is exactly $(1+\operatorname{tr} S)/4$, including the identity. Summing these four numbers for $S=Q_iR^\top$ gives one, since $\sum Q_i=0$. Expanding each $W_i$ proves the other identities. A cyclic permutation of the three axes as $R$ has diagonal zero and gives equality for each of the four minima. It is attained already by two positions differing by this rigid rotation.

There is also a stable version needed in a numerical solve. If both induced tensors lie between $(1-e)g$ and $(1+e)g$ for $0\le e<3/4$, then
$$
 \max_i\sqrt{\lambda_{\min}(W_i,g)}\ge
           \tfrac12-(1-\sqrt{1-e}) .                                   \tag{2}
$$
Indeed polar normalization makes each differential an isometry from $g$, moving it by at most $1-\sqrt{1-e}$ in operator norm. The same bound holds for the change of each half-sum. Apply (1) to the normalized maps at the point, without differentiating them. For instance a true global bound of $74.7482$ ppm for an exchanged pair gives on at least one chart minimum stretch $>.4999626$ at every label and time, even before solving the exact equations. The [twelve-region physical motion](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#a-whole-motion-price-below-the-exact-lower-bound-of-the-preceding-physical-family) satisfies this hypothesis after averaging the comparison over the material symmetries.

## Local unknowns and overlap equations for a prescribed metric

On the material sphere, for one fixed $g$ over the whole clock, the following system is necessary and sufficient for a pair of continuous paths of spatial $C^2$ isometric immersions, up to their respective translations. Continuity in time of the differential data is in spatial $C^1$ on compact chart subdomains. Time derivatives are unnecessary.

1. Use open sets $O_i$ in the product of the sphere and the compact time interval covering that product. On each use one vector-valued one-form $A_i$ with $dA_i=0$ and
$$
                   g/5<W_i=A_i^\top A_i\le g.
$$
All differentials of forms below are in space only. Locally $A_i$ can equivalently be parametrized as the derivative of one $C^2$ position.
2. With $M_i=g-W_i$ and $\mu_i\le\nu_i$ its eigenvalues relative to $W_i$, choose the two roots
$$
 \beta_i\otimes\beta_i=\nu_i W_i-M_i,\quad a_i^2=\mu_i,\qquad
 \omega_i=A_i W_i^{-1}\beta_i+a_i N_i,\qquad B_i=\omega_i\times A_i .
$$
Here $N_i$ is the oriented normal of $A_i$. As in the original formulation the choices must yield a spatial $C^1$ vector field $\omega_i$ through all degeneracies. There are at most four pointwise choices on each set and $|\omega_i|^2=\nu_i<4$. Require $dB_i=0$.
3. On overlaps put $T=Q_j Q_i^\top$. Impose only the algebraic equalities
$$
 \begin{aligned}
 2A_j&=(I+T)A_i+(I-T)B_i,\\
 2B_j&=(I-T)A_i+(I+T)B_i .
 \end{aligned}                                                         \tag{3}
$$
No independent translations on the components of the overlaps are needed.

Indeed the exact pair gives the open sets $\{W_i>g/5\}$ by (1). The two squared norms $(A_i\pm B_i)^\top(A_i\pm B_i)$ are $g$. By the pointwise argument of the square-root formulation the cross term vanishes and $B_i=\omega_i\times A_i$ with exactly the stipulated roots. Equation (3) follows by addition and subtraction.

Conversely, $A_i+B_i$ and $Q_i^\top(A_i-B_i)$ each define a single global closed vector-valued one-form by (3). Their two squared norms are $g$ by the root formulas. The simply connected sphere gives primitives $F_+,F_-$ after normalizing each to have zero average for the material round measure. Continuity in time in spatial $C^1$ of the glued forms follows by covering each compact time slice by finitely many smaller chart neighborhoods. Integrate along paths of bounded length from a base point and subtract the mean. The primitives then vary continuously in spatial $C^2$. This proves sufficiency including all periods even if one of the individual $O_i$ has holes.

For a reflection-symmetric exchange impose on the two global forms $\alpha_\pm$ just recovered
$$
 R_0^*\alpha_\pm=R_0\alpha_\pm,\qquad \alpha_-=Jj^*\alpha_+ ,
$$
where $R_0$ ranges over the common material and world coordinate reflections, and $j,J$ are the material and world horizontal swaps. On the first half-clock require $\alpha_+=\alpha_-$ at its last time. Mean normalization gives the same position equations, so $F_+$ followed by the time-reversed $F_-$ is the desired full path of immersions. These conditions allow a constant symmetric middle interval as well. As in the earlier formulation, reach, embeddedness and amplitude of the resulting immersions still require geometric checks.

## Differential defect on the real physical fields

For general measured differentials with common error at most $e$ put
$$
 D=\tfrac12(dF_+^\top dF_+-dF_-^\top dF_-).
$$
On a chart with $W_i\ge c g$, define
$$
       L_i=\tfrac12 A_i W_i^{-1}D .
$$
Then $B_i-L_i$ is **exactly** $\omega_i\times A_i$ for a unique $\omega_i$. Indeed $A_i^\top B_i+B_i^\top A_i=D$, so subtraction removes the symmetric part, leaving the usual skew component and both normal components. Moreover
$$
           \|L_i\|_{g\to\mathbb R^3}\le \frac{e}{2\sqrt c}.
$$
The inequality follows from $\|D\|_g\le e$ and $L_i^\top L_i=D W_i^{-1}D/4$. If the measured data are $C^2$ positions then $d(\omega_i\times A_i)=-dL_i$. In particular on any contractible oriented chart region with piecewise smooth boundary, the Euclidean norm of the integral of this closure defect is at most $e/(2\sqrt c)$ times the $g$-perimeter, by Stokes. There is no need to estimate a third derivative of a sampled or fitted field. This integrated bound gives no pointwise bound on $dL_i$.

For the same physical example, the four sets with $c=.24996$ cover by (2). On them the norm of $L_i$ is below $74.755$ ppm. Thus one can evaluate the closure equations and transition relations in quantitatively regular charts throughout this macroscopic motion. These statements control the representation and the indicated defects. They do not turn a small nonzero defect into a solution of the prescribed-metric system.
