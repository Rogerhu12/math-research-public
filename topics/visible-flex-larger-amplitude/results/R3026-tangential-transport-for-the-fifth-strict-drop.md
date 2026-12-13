# R3026. A fifth strict whole-time drop on the changed initial sphere by tangential transport

Use the thirteen prescribed positive positions of R2970, or the ten of R3022. In either version take the R2994 quartic throughout $[.697,.703125]$ if desired. Keep these choices in all six motions. On the **same marked sphere, same initial map, same induced metric $g'$ and same time interval** the true whole-material whole-time spectral peaks in ppb satisfy
$$
\begin{aligned}
 M'(X_1)&>18506>11917>M'(X_2)>7619>2314>M'(X_4)\\
 &>1377>1098>M'(X_8)>567>517>M'(X_{16})>125.77\\
 &>113.2>M'(Z_R).
\end{aligned}
$$
The last improvement uses rational interpolation **and** an additional tangential motion of the material. It preserves every image of the respective rational path, the prescribed maps and the R2798 displacement bounds. In particular for ten positions $Z_R$ has reach $>.3307>.1D'_0$ throughout. All paths are continuous into spatial $C^2$ and embedded.

**Comparison before transport.** Use R2878, R2946 and R2970 for the first five paths. Removing three changes also works since all five witnesses are outside every support. No witness lies on the optional quartic, whose entire price is below $.00870$ ppb. For the last path let $X$ be the B initial map, $W$ its R2698 change,
$$
 A_s=X+sW,\qquad g_s=A_s^*e,\qquad g_0=g,\qquad g_1=g'.
$$
Write $M(t)=Y_R(t)+sD_i$ for the R2878 rational construction with our chosen changes, including zero. Take $s=s(t)$ the active weight, zero off all supports. For the optional quartic take $s=1$ and $M=Q_4$ throughout its interval. This is continuous at both ends.

At a $g$-unit vector outside the quartic put $G(U)=|dU v|^2$. For $Y=Y_R(t)$ we have
$$
 G(M)-G(A_s)=(1-s)(G(Y)-1)+s(G(Y+D_i)-G(A_1))
              -s(1-s)(G(D_i)-G(W)).
$$
Omit the terms with zero coefficients. R2818 gives $G(W)<10^{-14}$ and $|g'-g|_g\le1/6000000$. By R2878 through R2970 the middle discrepancy on the active support costs below $.12$ ppb and $G(D_i)<.000121^2$. Thus by R2874 the price in ppb is bounded by
$$
 (1-s)16.2+.12s+14.65s(1-s)\le16.2.
$$
Dividing by $g_s(v,v)\ge 1-1/6000000-10^{-14}$ gives less than $16.201$ ppb, now relative to $g_s$. This also covers the optional quartic directly.

**Transport with regularity.** For a consistent unit normal $n_s$ of $A_s$, put
$$
 V_s=-g_s^{-1}(dA_s)^T W,\qquad W+dA_s V_s=(n_s\cdot W)n_s .
$$
Differentiate the last vector field against each tangent, then symmetrize. With $\mathrm{II}_{ij}=n_s\cdot\partial_{ij}A_s$ this gives
$$
 \partial_s g_s+\mathcal L_{V_s}g_s=-2(n_s\cdot W)\mathrm{II}_s .
$$
R2830 bounds absolute curvatures along this very segment by $3.02388$, and R2798 gives $|W|<16\cdot10^{-9}$. The right side costs below $96.765$ ppb relative to $g_s$.

The raw field is only assured spatial $C^1$. Choose a smooth-in-space field $U_s$, continuous in $s$ into $C^2$, with
$\|\mathcal L_{U_s-V_s}g_s\|_{g_s,\infty}<10^{-10}$.
Indeed take a smooth finite partition supported in precompact material charts. Extend the components of each localized field by zero and convolve spatially with a smooth compactly supported unit mollifier. Their values and first derivatives are jointly uniformly continuous on compact supports, hence converge uniformly in $s$ under this smoothing. For small radii the supports stay within their charts. The Lie derivative estimate follows by uniform nonsingularity and the bounded first jets of $g_s$. If desired average over the finite material symmetries, which preserve $g_s$ and $V_s$.

Integrate $\partial_s\phi_s=U_s\circ\phi_s$ from $\phi_1=\mathrm{id}$ backwards. Compactness yields spatial $C^2$ diffeomorphisms on the full interval, continuous into $C^2$ by the two variational equations. Differentiating $\phi_s^*g_s$ and integrating the logarithmic bound along each fixed nonzero vector gives
$$
 e^{-a(1-s)}g'\le\phi_s^*g_s\le e^{a(1-s)}g',\qquad a=96.9\cdot10^{-9}.
$$
Finally put $Z_R(t,p)=M(t,\phi_{s(t)}(p))$. Its error in ppb is at most
$$
 10^9\max\{(1+b)e^a-1,1-(1-b)e^{-a}\}<113.2,\qquad b=16.201\cdot10^{-9}.
$$
At zero, one, the other prescribed positions and on the optional quartic this flow is the identity. Elsewhere it changes actual trajectories on a fixed material domain. Surjectivity preserves thickness. The old interior mesh images still represent the same sets, but meshes sampled at the same material labels must be regenerated. This is an existence and error estimate for a correction, with no claim of an implemented flow or convergence to solver tolerance.
