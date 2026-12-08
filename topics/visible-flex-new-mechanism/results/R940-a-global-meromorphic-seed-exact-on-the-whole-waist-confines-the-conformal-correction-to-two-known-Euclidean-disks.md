# An exact meromorphic seed on the complete material waist

Let $q:M\to S^2$ be a smooth sphere diffeomorphism and choose the orientation in which $s+iy$ is positive. On the genuine flat band $|y|\le h$ require
$$
 \zeta=(q_x+iq_z)/(1+q_y)=\zeta_3 e^{i\sigma(s-s_3+iy)},\qquad \sigma=2\pi/P,\quad|\zeta_3|=1 .
$$
Set $t=\sigma/2$. The smooth sphere seed $w=it(\zeta+\zeta_3)/(\zeta-\zeta_3)$ restricts to $t\cot(t(s-s_3+iy))$, with unit residue at $p_3$. The two free caps map exactly to the Euclidean disks of radius $R=t/\sinh(\sigma h)$ centered at $\pm it\coth(\sigma h)$. Indeed $|(w+it)/(w-it)|=|\zeta|$ and the circles at the two band edges have modulus $e^{\mp\sigma h}$. The two bounded components contain $\pm it$. The complement of the disks is the holomorphic flat band.

Write $W$ for the genuine conformal meromorphic coordinate with the same principal part and $D=e_1+i e_2$ for an oriented orthonormal physical frame. The regular error $W-w$ is single-valued on the whole sphere. Therefore
$$
 \|d(W-w)\|_2^2=\int_{\rm soft}|Dw|^2\,dA
 =\int_{\rm two\ disks}(\mathcal K+1/\mathcal K-2)\,dA_{\mathbb C},
$$
where $\mathcal K$ is the singular-value ratio of $dw$ in the physical metric. The first identity is the closed-sphere regular-error identity. The second uses $|Dw|^2=(s_1-s_2)^2$ in positive orientation and the area formula. A continuous bound $\mathcal K\le e^\delta$ gives $2\pi R^2(2\cosh\delta-2)$ as an upper bound for the squared energy. [Regular-error identity](R940-the-exact-total-energy-of-the-meromorphic-regular-part-controls-the-whole-sphere-registration-error.md)

The retained 26-step $P=18.881051973846255$, $h=1.08$ field gives $\zeta_3=-i$ to roundoff, a maximum checked waist clock discrepancy $1.12\,10^{-15}$ and maximum checked waist derivative discrepancy $5.62\,10^{-15}$. The disk area sum is $1.2901887239978282$. A continuous $\delta=.24808720228633505$ would give the bound $.0798156938274$. The current metric and geometry tests are finite.

The new full physical computation interpolates the actual anti-holomorphic covectors after rotating their true tangent planes to each physical face. The integrated squared norm was $.01878448748$; nodal quadrature gave $.01889360500$. Two newly solved regular Ritz equations left an interpolated squared residual of $.00007704474042$. This discretized residual still needs a genuine geometry and integration error estimate. With the three-mirror gauge, the order-six objective was $.00926168381$ on the seed and $.60173802467$ on the corrected field. Both registered vertex maps give zero reversed chord triangles and degree $-1$ in the stored ordering. The independent full PL pole solve gave $.60531936122$. Neither the small uncorrected value nor the vertex orientation test certifies a conformal diffeomorphism of the true material.

Native run 47956231243, job 147106786309, took 18.854 seconds. Artifact 16121905926 is 37027957 bytes, SHA-256 23ef0895033d26553d88933132be6c8e9cd651fcf882827a77276dbc70b2556e. It retains the new corrected scalar field plus the full PL third load with its exact material scatter, copied from the completed full-mesh solve. [Native configuration](../computations/20261208-audit-the-global-smooth-meromorphic-seed-and-two-enriched-polar-corrections-on-all-physical-stations.json) · [Two anchor means](R940-three-material-mirrors-recover-the-exact-two-pole-sphere-gauge-from-two-regular-flat-waist-disk-means.md)
