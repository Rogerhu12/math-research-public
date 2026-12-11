# Integrated three-component rotation fields on the deformed two-mode spheres

**Status: proved for the reconstruction identities. Numerical for the four complete fixed-reference searches.** The best sampled error of the reconstructed Cartesian positions is $.0080492$. The unintegrated rotated coframe has exactly the prescribed pointwise metric for every parameter value.

## Free rotations and the actual positions

Use the four frozen inputs of [R1739](R1739-preserving-two-low-modes-while-changing-the-closed-reference.md), with reference $X$ and $F_\pm=X\pm Y$. Since $dX^\top dY$ is skew, there is a unique pointwise $W$ with $dY=W\times dX$. In cylindrical components it is read directly from the two tangents:
$$
 W_r=Y_{q,z}/r,\quad W_z=-Y_{q,r}/r,\quad
 W_\theta=(Y_{y,r}z'-Y_{y,z}r')/(r'^2+z'^2).
$$
Differentiating gives $W_j\times X_i=Y_{ij}-W\times X_{ij}$, with the derivatives taken in ordinary world coordinates. For the matrices $[c]v=c\times v$ and $R(c)=(I+[c])(I-[c])^{-1}$ one has $R(-W)dF_+=dF_-$. The interiors allow **all three components** of $c$ to vary independently in $(y,q)$ and time. Put $\omega_i=R(c)\partial_i F_+$ and $b_i=2(c_i-c\times c_i)/(1+|c|^2)$. Direct differentiation, or multiplication of the two Cayley matrices, gives
$$
 \partial_y\omega_q-\partial_q\omega_y
 =R(c)[b_y\times\partial_q F_+-b_q\times\partial_y F_+].
$$

The reconstruction corrects the polar period of the integrated meridians. Write $F^\ell=(1-\lambda)F_++\lambda F_-$ with $\lambda=(1-\cos(\pi t))/2$. For a smooth cutoff $\chi$ in the meridian, put $a=\chi(\omega_y-F^\ell_y)$, $I_s=\int_{-\infty}^y a\,dy$, $I_n=\int_y^\infty a\,dy$, $A(q)=I_s+I_n$. Denote the angular mean in a **fixed Cartesian frame** by $\bar A$. With a smooth scalar $\xi$ equal to zero at the south end and one at the north end, define
$$
 P=F^\ell+(1-\xi)I_s-\xi I_n+\xi\bar A .
$$
Both ends of the new sphere are genuine points. The sphere agrees with $F^\ell$ up to a constant translation near either pole when $\chi$ has compact support. The actual derivatives are
$$
 P_y=F^\ell_y+a-\xi'(A-\bar A),\qquad
 P_q=F^\ell_q+(1-\xi)\!\int_{-\infty}^y a_q\,dy-\xi\!\int_y^\infty a_q\,dy.
$$
Here $\partial_q\omega_y=R(c)(\partial_{qy}F_++b_q\times\partial_y F_+)$. The program evaluates those integrals by cumulative Simpson quadrature, using independent left and right integrals to avoid subtracting almost equal full-period integrals at either pole. It also differentiates the actual sampled $P$ in angle independently. Since $a=0$ identically at the two endpoint times, both original complete embeddings, if embedded, are preserved as positions. Equivalently the construction preserves the specified endpoint immersions without requiring an embedding assumption.

At the equatorial marks $q=0,\pi$ both modes have unit horizontal factor and zero vertical displacement. Thus their Euclidean chord is exactly $2(1+e_2+e_8)$ initially and $2(1-e_2-e_8)$ finally. Half their difference is a rigorous full-$E(3)$ material lower bound $2(e_2+e_8)$, equal to $.64607$ or $.66007$. It follows also that every exact continuous joining movie must contain a position with this labelled chord exactly $2$. This is a spatially rigid-motion invariant condition for an intermediate state.

## Complete numerical searches

The independent cylindrical components have angular sine and cosine coefficients and a pole-vanishing factor $r^2/(1+r^2)$. Each time correction is $\sin(\pi t)$ times a cosine series, added to the initial interpolation $-\lambda W$. Stages use $160,280,380$ L-BFGS-B iterations, in every case reaching the allotted count. The three training arrays $(y,q,t)$ are $43\times40\times5$, $61\times64\times7$, $81\times80\times9$. Fine verification doubles spatial resolution with $17$ phases. The data below come from actual $P_y,P_q$, with the final spatial grid $161\times160$. The table uses the R1739 parameter values with $L=.78,e_8=.000035$.

| $s,e_2$ | Largest row in the three stages | Final $(yy,yq,qq)$ maxima | Scaled curl peak | Minimum area ratio |
|---|---|---|---:|---:|
| .12,.323 | .032389,.013821,.008050 | .006181,.007471,.008050 | .041725 | .994024 |
| .12,.330 | .033908,.014592,.008510 | .006704,.008219,.008510 | .044084 | .993188 |
| .32,.323 | .033833,.013882,.008414 | .006045,.007274,.008414 | .043934 | .993935 |
| .32,.330 | .035669,.014231,.008976 | .006630,.008032,.008976 | .045514 | .993313 |

At the final evaluation the endpoint errors were below $6\times10^{-16}$. On $r>.08$ the independent angular derivative of $P$ agreed relatively to below $4.0\times10^{-13}$. The three-grid improvement changes the fitted coefficients and search dimensions, so it supplies no fixed-physical convergence certificate. No sphere here has a certified whole-time metric or tube. The seeds start with zero free coefficients. Reflection symmetries of the objective and seed may confine these searches even though the space of rotational fields allows unrestricted angular parity.

The exact producer [three_component_rotations.py](../scripts/r1743/three_component_rotations.py) has Git identity 8c73b2b50171c0f2da40aa1ffa355916e47e1edd. Trigger 1edba056e25633d1601821abf30677f67a0200ca, native run 48704781731. Every job wrote all stage coefficients and reports.

| SO3_MOVIE | Job | three_rotations.json SHA-256 | three_rotations.npz SHA-256 |
|---|---:|---|---|
| narrow323 | 149713083050 | 4cd4f41742781abef274984246f43efa33969a3b624d2b834764e4567d0b271c | 76767b341f3a8d55f440d782e30f9a93e031ff989b9b25bd73bd4d85e38f1e83 |
| narrow330 | 149713083108 | 4d61997b8d2159b86e43e79e111ffeb7542f1b914c836bde07e74e213394d229 | 2c73bafa7f76aa835fd404a4a9b7783310ec72966b3aad1c052c7fda17e2b8f9 |
| middle323 | 149713082809 | e10ae17e29881e0a3eda764003d59d3dc5d8ec05399dee0892a48caf109c0344 | 7aaa65febb04d668c4572c810d2223a436e4a0a0e01c31101b0cbfbf2b6f3cd8 |
| middle330 | 149713083179 | 7dc608d85444ed7635ceac704308a831af148b1b944d1fb55a5915bd0d7d5aa1 | 6f4023e9f15ed86112ce33dc6438565df6dfacd0ad434a9fe0405248e7e7820a |
