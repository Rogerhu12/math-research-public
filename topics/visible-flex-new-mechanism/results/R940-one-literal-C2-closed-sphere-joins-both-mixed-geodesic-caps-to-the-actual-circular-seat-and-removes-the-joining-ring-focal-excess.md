# A closed physical sphere with two mixed caps and the registered circular seat

Use the world disk after the [second polar Jacobi step](R940-the-complete-pole-geodesics-and-four-directed-oblique-paths-test-the-mixed-cap-beyond-its-four-exact-axis-lengths.md). Keep the entire original generalized cylindrical waist
$$
 X(s,y)=\Gamma(s)+y e_y,\quad |y|\le1.08 ,
$$
including its $6.20$-long circular arc of radius $300$. Reflect the upper completed map in $y=0$ to form the lower half. This construction specifies one $C^2$ map of a closed material sphere. The spatial shape and metric of the connector belong to the new map. The incoming Cauchy solver's previously reported angular and mixed derivative discrepancies are not used as interface equalities.

Write $R=P/(2\pi)$, $u=s/R$, and $w=.45$. Let the upper collar parameter $v$ increase from the top of the physical cylindrical waist at $v=0$ to the actual polar cap at $v=w$. Its two endpoint triples are
$$
 (X,X_v,X_{vv})_{v=0}=(\Gamma(Ru)+1.08 e_y,e_y,0),\qquad
 (X,X_v,X_{vv})_{v=w}=(F_b,-F_\ell,F_{\ell\ell}).
$$
The three cap quantities are obtained by differentiating the same complete cap polynomial at its actual boundary. Take the quintic Hermite polynomial in $v/w$ on these triples. All angular derivatives of these functions are taken in the same angular chart. Consequently both pure and mixed world derivatives through order two match at both joins. Reflection in the horizontal equatorial plane matches all jets within the positive-width common cylinder. The regular pole two-jets are inherited from the Cartesian disk. The new target on the joining annulus is $dv^2+R^2J(v)^2du^2$. On $0\le v\le.43$ its value is the degree-44 shoulder polynomial defined by $a_0=1,\ a_i=(9/625)a_{i-1}/[(4i)(4i-1)]$, $J(v)=\sum_{i=0}^{11}a_iv^{4i}$. The final $.02$ matches $J,J',J''$ to the complete mixed cap by a quintic. At the upper boundary $RJ=L(1-7c/15)$, $RJ'=c-1$ and $J''=0$, where $L,c$ are the incoming profile constants. This gives a single $C^2$ radial target on the complete material sphere.

The first complete mesh had 190594 vertices and 381184 triangular faces. Its six raw interface errors were at most $1.24\times10^{-12}$. On 4096 angular stations the straight quintic connector had Gram eigenvalues in $[.996413,1.007564]$ but reached absolute curvature $17.39389$. The principal excess was angular, near $v=.269$, $u=4.702$. Its occurrence away from both boundary curves allowed a physical change preserving the full cap and waist.

## Mode-dependent extension with identical boundary jets

Subtract the exact cylinder at $v=w$ from the upper endpoint position, velocity and acceleration to obtain three physical functions $D_i(u)$, $i=0,1,2$. Let $H_i(v)$ be the quintic Hermite functions which vanish through order two at zero and have matching unit $i$th derivative at $v=w$. For the finite Fourier interpolant $\widehat D_{in}$ of each sampled function add the physical correction
$$
 \sum_{i,n} H_i(v)
 \left[e^{-d_n}(1+d_n+d_n^2/2)-1\right]\widehat D_{in}e^{inu},\qquad
 d_n=.75\,(|n|-6)_+(w-v)/R.
$$
Use the real Fourier convention for the terminal Nyquist mode. Each correction has two zero jets at both boundary circles. This identity holds for the literal physical map even though the finite Fourier interpolant of the original waist is only used in the correction. The waist itself is still defined by $\Gamma$.

| Region of the same completed physical sphere | Sampled Gram range | Sampled maximum absolute principal curvature | Twice maximum position radius |
|---|---:|---:|---:|
| Product waist | 1 within $5\times10^{-16}$ | 1.043092 | 8.553691 |
| Changed joining ring | .9980787 to 1.0034512 | 1.043098 | 8.824137 |
| Each mixed polar cap | .7427018 to 1.2751447 | 1.369105 | 9.435947 |

The changed ring was checked on 540 meridional stations and 4096 angles. The previous peak $17.39389$ is absent on this bank. Its sampled sharpest point now has $v=.21375$, $u=2.90229$ and angular and radial normal curvatures approximately $1.0430974$ and $-.0011281$. On this ring $N\cdot A(X-.955N)>.1428497$ for $A=\operatorname{diag}(.06731396848,.17568920714,2.75699682438)$. The saved cap already has a strictly positive sampled support for the same matrix. The main remaining focal excess is in the polar disk, which reaches $1.369105$ against the trial limit $1/.955$. The complete fixed metric, continuous rank, global normal tube and simultaneous visible motion still require proof.

Complete-source commit **13a51121ff4e5439d83b22b8ac9772e97b7d3c48**, blob **4cb26cd7bea7f347a131fbaec7e3eef371b4e4a9**, trigger **c81f0c9defd3bb207f57eb8e995bcd3cdbe1bd73**, run **48135266305**, job **147721934412**, artifact **16200792504** (1863080 bytes, SHA256 **7a1518a9a771f93f83acdcf3f1083a8a86f10bc4898f5bf6b7f376c2fcc0dcdf**). Screened-ring commit **14b0e3f316b0e91cccc0ef3f12cee7bbcfcf4341**, blob **4f9a9756ec5f40559e6e0d6fc94550abd1929630**, trigger **9e5bd1324e7dd938414d5fd7736e047dab1d5fdc**, run **48135868259**, job **147724057636**, artifact **16201337234** (288072 bytes, SHA256 **e6cb9a531a97a43372b8c62b51cf5db9c8c890c514c438f356f70a7a769a0efe**).
