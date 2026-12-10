# The complete physical pressure and the strong norm of the five cap waves

Use the five actual R607 cap incidences on each side, in normalized material angle $X=3\theta$. The signed incident pressure in its own outward orientation is $\Lambda_e e_j$, with the full positive wing and regular polar disk. Denote the original literal projection of the free pressure through degree 128 by $P_j$ and set $d_j=\Lambda_e e_j-P_j$. The following are complete physical $L^2(dX/2\pi)$ prices for this error and complete strong energies at the true middle latitude for the wave launched with zero height and error pressure. The numbers here include every angular frequency.

| End and mode | $\|d_j\|_2$ | $E_1(0,d_j)$ at the middle |
|---|---:|---:|
| South 0 | .424428 | 1820.265 |
| South 1 | .090878 | 384.303 |
| South 2 | .068819 | 284.285 |
| South 3 | .053432 | 213.464 |
| South 4 | .046392 | 179.116 |
| North 0 | .097267 | 277.235 |
| North 1 | .042143 | 119.908 |
| North 2 | .040774 | 115.475 |
| North 3 | .045830 | 129.331 |
| North 4 | .049530 | 139.334 |

### The physical strip for the actual incident pressure

At the true turn let $\phi$ be the normalized curvature angle. Its derivative in $X$ is $t=Q/q$. On $|\Im X|\le.0004$ one has $|t|<M=5.227/.91952$, while on the real axis $t>m=(1.977(1.008))^{-1}$. Integration on a vertical line gives $|\Im\phi(X)|<.0004M<.00264$. The actual pressure as a density is $p_X=t(p_\phi\circ\phi)$. Composition between the averaged two-edge Hardy spaces costs $m^{-1/2}$. In fact the harmonic majorant of $|p_\phi|^2$ composed with the degree-one holomorphic lift is still harmonic and periodic. Its two horizontal means average to its real-axis mean. Changing variables on the real circle bounds that mean by $m^{-1}$ times the original one. The exponential Fourier norm of the output costs an additional $\sqrt2$ to combine the two signs. The input exponential norm bounds its own two-edge norm.

The earlier complete curved-collar estimate at launch, before the material normalization $\sqrt{wW}$, gives
$$
 \|e^{.00264|D_\phi|}p_\phi\|_2
 \le \sqrt2\, {\rm MU}_e\, L_e(A_e-.00264)
       \sqrt2e^{.009j}T_e(l_e,3(2.011)j).
$$
Here $A_S=.00288,A_N=.00270$; the evaluation uses the original cap form, energy coercivity, and improved test tent from the 24576 calculation. Multiplying by $\sqrt2M/\sqrt m$ bounds $H_{ej}=\|e^{.0004|D_X|}\Lambda_e e_j\|_2$. The five southern values are below 509057, 513663, 518320, 523027, 527786. The five northern values are below 870168, 878305, 887061, 896450, 906485. The return to the physical material density includes the true measure derivative exactly once. [Actual complex curvature coefficient](2026-12-09-e68bc6c3-R634-two-contour-hardy-propagation-on-the-physical-clock.md) · [Original two physical coordinates](2026-12-10-e68bc6c3-R634-two-physical-coordinates-through-all-exterior-histories.md)

### The complete strong pressure correction

Put $K=65536$, $l_n=\min(.00589998,(6D_e/(9c_e n^2))^{1/3})$, and retain the prior cap majorant $k_e(n)=R_e+J_e(D_e/l_n+9c_e n^2l_n^2/12+100l_n)$. An arbitrary test of degree at most $K-1$ has cap energy at most $k_e(K-1)$ times its squared physical norm. The original free-pressure functional bound then gives
$$
 \|d_j\|_2^2\le (r_{ej}\sqrt{k_e(K-1)}+b_{ej}+.000003)^2
                       +H_{ej}^2 e^{-.0008K}.
$$
Above $K$ the named pressure vanishes identically. On the singleton zero and the sixteen dyads ending at $1,3,\ldots,65535$, put the same mode-dependent tents into the genuine positive cap form. Diagonal duality bounds the squared pressure after division by the band weights $2r_{ej}^2k_e(n)+2(b_{ej}+.000003)^2$ by one. Thus the entire strong price from these bands is at most the square root of the sum of these weights times the squared original strong impulse cost $T^{\rm imp}_e(n)^2$. For each remaining band $n\le|j|<2n$, $n=2^kK$, the admissible fixed drift switch .00029 gives $T_e^{\rm imp}(2n)\le1500+2n$. Its actual pressure norm costs at most $H_{ej}e^{-.0004 n}$. Summing the dyads adds at most
$$
 H_{ej}(1500+2K)e^{-.0004K}/(1-2 e^{-.0004K})<1 .
$$
The upper bounds in the first table include this tail for each side and mode independently. [Original strong and primitive impulse comparison](r508_physical_material_integral/r634_critical_cap_residuals.py)

### The strong wave and the full physical reaction

For the original literal at the common material latitude let $y^0,p^0$ be its two saved Fourier vectors. A signed upper endpoint $u$ of the native zero potential mode at this exact latitude gives $\kappa_m\ge-u/4-2\,10^{-7}>0$ by $V_b=-2\kappa_bJ_b$ and $J_b<2$. In the real strong square use $D=1/(wWQ)<4.7$, $a_m<3.099$, and $4/a=4Q/(wW)<40$. Therefore
$$
 l_{ej}^2=4.7\|y^0_\theta\|^2+(3.099/\kappa_{m,-})\|p^0\|^2+40\|y^0\|^2
$$
bounds the genuine literal middle energy. Add the original complete inward $G_{1,e}$ times the full strong forcing integral on that half, and the corresponding pressure correction in the first table. This gives $Z_{ej}$ for the actual homogeneous cap wave. With the unrestricted primitive test cost $U_{1-e}$ proved below, the entire physical opposite conormal mismatch in curvature coordinates has $H^{-1/3}_\phi$ norm $M_0=.396 Z_{ej} U_{1-e}$.

The original transferred positive-wing estimate gives the full opposite density $\|e^{C|D_\phi|}\rho_\phi\|_2\le M_1$ at the receiving curvature width $C=(.00264-.00002)\exp(-g_e)-.00004$, with $g_S=.168,g_N=.100$. The signed conormal of the arrived height and its genuine Poisson image occur in this same density. For every integer $h\ge1$,
$$
 \|\rho_X\|_2^2\le M\left[(1+h^2)^{1/3} M_0^2+M_1^2 e^{-2C(h+1)}\right].
$$
This follows from splitting the orthogonal curvature modes and changing the real measure. On the complete material frequency tail above 262144, the same argument as at launch with physical width .00035 and $.00035M<C$ gives $\|P_{>262144}\rho_X\|_2\le\sqrt2 M M_1e^{-.00035(262145)}/\sqrt m$. It is below $8.165\,10^{-24}$ on all ten original incidences. The strong energy and unweighted full reaction use actual full material waves, independently of the later boundary inverse. The complete low and high exterior arm prices can also be read from $M_0,M_1$ by the same R634 locked-label transfer.

### All ten measured middle energies and both complete physical ends

The middle vectors from the two literal cap incidences give the following outward bounds. The last two columns group all standardized optical orders starting at 24576 and 64000, respectively. Each reaction is for the whole opposite wing and regular disk after the actual negative propagation. The real unweighted column uses normalized physical angular measure.

| Launch | Literal middle $E_1$ | True middle $E_1$ | Full physical reaction $L^2_X$ | Whole first exterior arm | Remainder from 64000 |
|---|---:|---:|---:|---:|---:|
| South 0 | 5.05059 | 1825.32806 | 171831130 | 2.42964 | 2.06e−24 |
| South 1 | 16.57034 | 401.17145 | 37931113 | 1.81202 | 2.06e−24 |
| South 2 | 35.20609 | 320.08947 | 30264742 | 1.74524 | 2.06e−24 |
| South 3 | 61.81769 | 276.23380 | 26118150 | 1.70730 | 2.06e−24 |
| South 4 | 96.46988 | 277.10415 | 26200443 | 1.72081 | 2.06e−24 |
| North 0 | 8.43732 | 285.69233 | 42587488 | 86.74918 | 7.49e−23 |
| North 1 | 21.56482 | 141.84692 | 21144789 | 84.37641 | 7.49e−23 |
| North 2 | 41.61996 | 157.91140 | 23539484 | 85.65185 | 7.49e−23 |
| North 3 | 51.61023 | 182.16506 | 27154920 | 87.15860 | 7.49e−23 |
| North 4 | 52.71719 | 193.62408 | 28863090 | 88.36411 | 7.49e−23 |

For the three original rows 2,3,4 the two complete exterior arms therefore change any of the nine bare entries by less than .133. This follows from the same nonsymmetric twelve-group bound  .000858 on the two first groups and 29 on the tail interactions: take .000858 times the corresponding two first arm bounds, plus 29 times each of the two first-arm/tail products and 29 times the tail/tail product. The signed three-dimensional interior action and its uncertainty must still be included before claiming a third eliminated physical coordinate.


Run [the directed calculation](r508_physical_material_integral/r634_complete_five_incident_wave_norms.mjs) with Node and physical-middle.json as its only argument. Use run 48549509251, artifact 16407712856, archive SHA-256 9573b5b5218cd36809f169a1a04325aab2ebf6c1554631bd86a3b062356ec7be. The generating computation uses the original middle arrays in artifacts 16340946012 and 16341481887 of run 48417218118. For each column the three norms of the 129-vectors y, 3j y and p are multiplied by 1.00000001 and increased by 1e-80. The lower kappa at the material middle is minus one fourth the largest upper bound on the signed mean potential over the incident slabs there, minus 2e-7.
