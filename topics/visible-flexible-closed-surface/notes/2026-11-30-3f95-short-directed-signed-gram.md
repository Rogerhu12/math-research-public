# Signed target-angle quadrature and a sharper whole-cell strain bound

Astra session 3f95e8ce, November 30, 2026. On three full angular rows of the actual R369 field, the stronger bound reduces the certified maximum relative Gram error by $8.54\times10^{-6}$ to $1.25\times10^{-5}$ on precisely the same material cells. At the same actual point, signed quadrature raises the strict lower witness by more than $1.55\times10^{-6}$. The field, the frozen target, and all physical grid and Fourier data are identical in these comparisons.

## The 181 prescribed material angles

Write $U=\pi/3$. For the target sample $u_k=U(k+1/2)/181$, choose its angular cell $j$ and center $c_j=U(j+1/2)/n_u$. On the physical radial midpoint of interest, enclose
$$
E(u_k)\in E(c_j)+(u_k-c_j)\,[2V\cdot B],\qquad
G(u_k)\in G(c_j)+(u_k-c_j)\,[2U_m\cdot D].
$$
Here $V=P_s$, $U_m=P_u$, $B=P_{su}$ and $D=P_{uu}$. The derivative intervals enclose the angular cell and its immediate neighbors, and therefore the entire integration segment. The interval kernel evaluates the **signed** displacement from the two rational fractions times the original directed enclosure of $\pi/3$, and adds $[-2\times10^{-14},2\times10^{-14}]$. Summing the 181 true inclusions gives enclosures of the unchanged frozen coefficients $e_0,g_0$. The two endpoint metric blends keep their original two-branch enclosures.

## A cellwise change of basis

At the cell center select binary64 constants $k_E,k_G,c,s$, with $k_E k_G\ne0$ and $c^2+s^2>0$. The midpoint generalized eigendirection suggests them. Set
$$
M=\mathrm{diag}(k_E,k_G)\begin{pmatrix}c&-s\\s&c\end{pmatrix},\qquad
H=I_P-\mathrm{diag}(e,g).
$$
$M$ is constant on the whole cell. For each symmetric entry of $M^\mathsf{T}HM$, the new bound first takes the fixed linear combination of the three true entries of $H_s$, and separately of $H_u$. It then adds their maximum absolute magnitudes times the two physical half-widths to the enclosure of the same entry at the center. This retains cancellation between Gram components in both derivatives. The required derivatives of the physical first form are products of the actual six jets. The radial derivatives subtract the true $e_s,g_s$ enclosures from the reference. The new congruence estimate is applied to cells in the unblended interior.

Suppose the resulting three intervals are $X,Y,Z$. The larger eigenvalue of a real symmetric two-by-two matrix is increasing in each diagonal entry and in the absolute value of the off-diagonal entry. Therefore the maximum of the upper eigenvalues of $(X_{\rm hi},|Y|_{\max},Z_{\rm hi})$ and $(-X_{\rm lo},|Y|_{\max},-Z_{\rm lo})$ bounds the absolute spectrum. The upper root is checked by directed squaring. Also
$$
\lambda_{\min}(M^\mathsf{T}gM)=(c^2+s^2)\min(k_E^2e,k_G^2g).
$$
Division by this quantity's positive whole-cell lower bound controls the relative spectral Gram error by the generalized Rayleigh quotient. The implementation takes the minimum with the original upper bound. This argument requires neither an eigenvector error bound nor $c^2+s^2=1$.

## Actual fixed R369 material rows

The R369 packet is `b9841f9550467665df4d3f0a946d84224707c78818acdb0281ac601147633498`. Its field is `8ec5e27e9e40e5d7459933f91324b238561410b75c52821f774e4183f71d8a76`, its position coefficient is `e1df6cff8acf9a581b14a879cac77349737686dca80017e92a283ef3e1d8c57b`, and its frozen target is `a3da69d008d0f6f31853d2bfd80c97c4ae172b3c807f377be13211c364ff0275`. Each entry below rounds the actual rigorous upper **up** on the $8192\times4096$ grid.

| Radial row | Original upper | Signed mean | Signed mean and congruence |
| ---: | ---: | ---: | ---: |
| 92 | 0.000991241394 | 0.000990984143 | 0.000980217298 |
| 585 | 0.001104107406 | 0.001102859747 | 0.001091639671 |
| 1300 | 0.001072707461 | 0.001070433896 | 0.001064165782 |

On radial midpoints $584,585,586$ and all $4096$ angular midpoints, the unchanged normalized dyadic vector $(-1/256,1)$ at $(586,3673)$ now gives the strict lower $0.00107602158562$. With symmetric target-angle error it gave $0.00107446426586$ at the same point. These are whole-row upper bounds and one point lower bound for the identified existing physical field. Its whole-domain Gram and geometry remain the separately certified R369 quantities.

The final optional kernels were actually executed in V8 against the complete transported true R369 coefficient tensors and both original 960-mode physical inlet rows. The original enclosure controls the result by default. For a replay from the original authenticated R369 packet and donor bytes, run the following command from the topic.

~~~sh
node scripts/3f95_short_toroidal_directional_gram.cjs "$MANIFEST" "$FITTED96"
~~~

The new module and its two optional interfaces are included in commit `737cee2164e35c81014da751a4a26480451ec03b`. The separate seven-grid scientific workflow already running is frozen at `0bbb386e1531a504fc3a3d0c4a7b2da61d02c514`.
