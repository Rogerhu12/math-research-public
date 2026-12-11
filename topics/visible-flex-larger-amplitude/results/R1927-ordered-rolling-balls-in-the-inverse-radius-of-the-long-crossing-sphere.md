# Ordered rolling balls as linear tests on the inverse radius of the physical initial sphere

**Status.** Exact identities and sufficient inequalities are proved. Two independent seven-step constructions on the yawed saddle input reduced the observed violations on the fitted directions. Both failed independent initial curvature and normal-chord tests. A subsequent isometric movie cannot certify the required initial reach merely by keeping either returned physical embedding fixed.

Let the actual closed radial graph be $P(\omega)=\omega/f(\omega)$ with $f>0$ of class $C^2$ on the unit sphere. Use its round metric $\sigma$, spherical gradient $v=\nabla_\sigma f$ and $W=(f^2+|v|^2)^{1/2}$. The outward normal is $n=(f\omega+v)/W$. For two directions $i,j$, put $c=\omega_i\cdot\omega_j$. The exact ordered test $2r|(P_j-P_i)\cdot n_i|\le |P_j-P_i|^2$ reads
$$
 |f_ic+v_i\cdot\omega_j-f_j|
 \le {W_i(f_i^2+f_j^2-2c f_if_j)\over2r f_i^2 f_j}.
$$
This follows by multiplying by $f_i^2 f_j W_i$: the unnormalized normal paired with $P_j-P_i$ gives $(f_i c+v_i\cdot\omega_j-f_j)/f_j$. The inequality in all ordered directions implies reach at least $r$. Indeed for a nearest point $P_i$ at distance $|s|<r$, the displacement of the ambient point from $P_i$ is $sn_i$; if another $P_j$ were equally close the squared-distance equality would contradict the ordered inequality and $|s|<r$. Conversely any smaller-than-reach test radius gives these ordered inequalities by the empty normal balls. In the infinitesimal limit the upper and lower inequalities are
$$
 -T\preceq \operatorname{Hess}_\sigma f+f\sigma\preceq T,\qquad
 T={W\over rf}\big(\sigma+df\otimes df/f^2\big).
$$
For example differentiating $P=\omega/f$ gives first form $f^{-2}(\sigma+df\otimes df/f^2)$ and outward-normal second form $-(f\sigma+\operatorname{Hess} f)/(fW)$. These expressions include the full direction chart and do not require the support itself to exceed $r$.

Freezing the positive right sides makes all signed tests linear in the new field and its derivatives. A *sufficient* linear inner approximation can instead use explicit guards on the unknown field. The right side of the separated-point inequality equals
$$
 {1\over r}\sqrt{1+|\nabla\log f_i|^2}\,
      [\cosh(\log f_i-\log f_j)-c].
$$
If fixed unit $e_i$, $m_i\ge0$, and $d_{ij}\ge0$ are specified, impose $e_i\cdot v_i\ge m_i f_i$ and one of the two fixed ordered choices $f_i\ge e^{d_{ij}}f_j$ or $f_j\ge e^{d_{ij}}f_i$. The last comparison can be omitted for $d_{ij}=0$. Then $\sqrt{1+m_i^2}(\cosh d_{ij}-c)/r$ is a genuine lower bound on the right side. The slope comparison can likewise be omitted for $m_i=0$. Using this smaller right side yields a sufficient test even after changing $f$. In particular the universally available bound $(1-c)/r$ is sufficient. It follows throughout the sphere if the actual round-sphere Hessian satisfies $-\sigma/r\preceq\operatorname{Hess}f+f\sigma\preceq\sigma/r$. Along a shortest unit great-circle arc of length $\ell\le\pi$, integrate $f''+f$ against $\sin(\ell-s)$, whose integral is $1-\cos\ell$. This proves the full two-point inequality including antipodal directions. The stronger local bound need not hold on the already tilted cylindrical hard pieces.

## Original nonlinear tests

The two words used R1919's actual four-turn belt, radius-$1.2$ saddle disks at height $4.795$, and the physical direction charts of R1923. Only the initial shape was being determined. The unknown inverse radius used clamped radial splines with extra near-seam degrees of freedom and periodic cubic angular splines. Corrections and their first two jets vanished on the hard interfaces. The LP included the real initial-radius ceiling and inequalities preventing short cuts on the selected rays. It used the frozen-weight test rather than the stronger guarded inner approximation. Each candidate step was compared in its actual updated geometry, and both complete independent audits added angular directions at the true turn transitions.

| Word | Accepted trial weights | Independent radius | Independent maximum absolute curvature | Ordered ratio at $.997$ | Slab samples, whole / upper |
|---|---|---:|---:|---:|---:|
| coarse | 1, 1, .25, .55, .1, .25, .25 | 4.9902 | 2418.46 | 6775.07 | 3.4706 / 3.8538 |
| fine | 1, .55, .25, .55, .25, .25, .25 | 5.0007 | 6446.36 | 12389.18 | 3.4643 / 3.8979 |

The first coarse fit brought the sampled curvature from $19.21$ to $4.34$ and the ordered ratio from $55.89$ to $12.15$. The finer physical evaluations invalidate the apparent gain as a global tube certificate. In particular the initial material marks alone have diameter above $8.5$, forcing absolute curvature below $1.18$ at any admissible initial state with this hardware. Finite slab samples alone also do not establish a lower bound on the complete intrinsic distance of either optimized surface. Run 48761465120 completed both original jobs. Reproduction uses the original fixed sources, settings and output checksums in the [restoration ledger](../notes/r1927-inverse-radius-initial-restoration.json).
