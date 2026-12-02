# R212. One fixed marked metric and exact transport of the exterior refinement error

Fix once the original keep metric $g$ with identity `c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159`, its original material surface and physical angular flow, and the four marker graphs of R205. Define the new target $g_*$ below independently of every numerical layer and of time. Its canonical defining-data identity is

`8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991`.

This is an explicit change of the target input. All subsequent marked refinement layers use this one target. The previous unmarked $g$ certificates retain their original identities. The exact tensor identity proved here transfers their actual exterior errors to the marked $g_*$ family. It supplies no missing exterior convergence theorem.

## The fixed disks and definition

R209 proves that the original physical metric has genuinely Euclidean Cartesian charts $q=(r\cos\theta,r\sin\theta)$ on its north and south cuffs at least up to radius

$$
r_{\rm flat}=2.20232948509\,10^{-35}.
$$

This is a lower bound for the original flat cuff, not the larger approximate disk formerly used by R205. All original thirteen macro windows, fifty-nine logarithmic windows and the original deep micro-template remain part of $g$.

Set $r_m=10^{-36}$, $r_b=r_m/32$, and

$$
k_j=\frac{3326396+j}{10^6},\qquad
r_j^2=r_b^2\frac{k_1}{k_j},\qquad h=\frac{k_1r_b^2}{8},\qquad j=1,2,3,4.
$$

Take the first three centers $(r_m/4,0),(0,r_m/4),(-r_m/4,0)$ on the north chart, and the fourth center $(0,0)$ on the south chart. Define

$$
b_j(q)=h\left(1-\frac{|q-p_j|^2}{r_j^2}\right)_+^4.
$$

The centers, squared radii and height are exact rational parameters, recorded in [definition.json](../scripts/resume_980f70e5/parameters/keep-fixed-marked-metric/definition.json). The four supports are pairwise disjoint. For the three northern supports, the center separation squared is at least $r_m^2/8$, whereas $(r_i+r_j)^2\le4r_b^2=r_m^2/256$. The southern chart is disjoint from the northern chart. Each support lies in the actual flat cuff because

$$
|p_j|+r_j\le r_m/4+r_b=2.8125\,10^{-37}<r_{\rm flat}.
$$

Extend every $b_j$ by zero outside its chart and define on the whole fixed material surface

$$
                         g_*=g+\sum_{j=1}^4db_j\otimes db_j.                 \tag{1}
$$

The positive-part quartic vanishes through derivative order three at its support boundary, so $b_j$ is $C^3$ and the added tensor is $C^2$. Formula (1) is consistent across all chart overlaps and defines a positive definite metric. On a support, it is exactly $I+db_j\otimes db_j$. Outside the four supports it is exactly the original $g$. Neither the definition nor any of its numerical parameters refers to a current shoulder, cap, frequency, radial mesh, fitted residual or time sample.

## The positive floor for the old marked target

The distinction of the targets has a strict mathematical consequence. Write $\rho=|q-p_j|$. Because $8h/r_j^2=k_j$, inside a support

$$
 b_j'(\rho)=-k_j\rho(1-\rho^2/r_j^2)^3.
$$

For a graph $(q,Z+b_j(q))$ above the original Euclidean cuff, the original-$g$ relative metric error is $|db_j|^2$. At $\rho=r_j/2$ it is exactly

$$
             \left(\frac{27k_jr_j}{128}\right)^2>0.                       \tag{2}
$$

For the first marker (2) is at least $4.807904061182118\,10^{-76}$. It is independent of the exterior spatial approximation and of $Z$. Thus a family retaining these fixed nonzero markers cannot have marked metric error tending to zero against the original flat $g$. The microscopic size of this number does not remove the positive floor. Formula (1) fixes the target of the marked problem explicitly.

The maximum of $u(1-u)^6$ on $[0,1]$ occurs at $u=1/7$, by direct differentiation. Hence the exact global relative tensor perturbation from $g$ to $g_*$ is

$$
 \sup_M\|g_*-g\|_g
  =\max_j\frac{6^6}{7^7}k_j^2r_j^2
  \le6.121668638585964\,10^{-76}.                                         \tag{3}
$$

The script [fixed_marked_metric.py](../scripts/resume_980f70e5/fixed_marked_metric.py) computes (2), (3), support inclusion and disjointness with rational arithmetic and outward binary64 display endpoints. These are defining-data checks; the error-transport theorem is the exact argument that follows.

## Exact all-time error transport

Let $Y_n$ be any of the actual unmarked closed material maps under consideration, with its exact planar realization $(q,Z_n)$ on the fixed northern cuff and $(q,-Z_n)$ on the southern cuff. The same proof permits separate fixed heights on the two cuffs. Within one layer those heights are independent of material angle and of time. The R205 plane disk has this property on the true cuff. The exact original rotational replacement in R209 also has it. A constant height can be an embedding unknown at different spatial layers while the intrinsic metric (1) stays fixed.

Let $P_\alpha$ denote the original physical material rotation, and $R_\alpha$ the spatial rotation about the same vertical axis. In the cap chart $P_\alpha(r,\theta)=(r,\theta+\alpha)$. On the shoulder it is the physical angular flow from the material-phase definition of R199/R205. That definition gives $P_\alpha^*g=g$. The two true cuffs are invariant under $P_\alpha$.

For $\alpha=\pi t/2$ define the unmarked compensated family

$$
 B_{n,\alpha}=R_\alpha Y_n\circ P_{-\alpha}.
$$

On a cuff, the rotations cancel exactly and $B_{n,\alpha}(q)=(q,\pm Z_n)$ for every $\alpha$. Add the fixed graphs there:

$$
 F_{n,\alpha}(q)=B_{n,\alpha}(q)
             +\sum_j\eta_j b_j(q)e_z,                                   \tag{4}
$$

where $\eta_j=1$ on the north chart and $\eta_j=-1$ on the south chart. The sum is zero off the four supports. On each support the derivatives of $B_{n,\alpha}$ are horizontal. Therefore all cross terms between $dB_{n,\alpha}$ and $db_j e_z$ vanish. Supports are disjoint, so (4) gives the global exact tensor identity

$$
 F_{n,\alpha}^*\langle\cdot,\cdot\rangle-g_*
       =P_{-\alpha}^*(Y_n^*\langle\cdot,\cdot\rangle-g).                  \tag{5}
$$

Indeed the added tensors on the two sides of (1) and (4) cancel, and $P_{-\alpha}^*g=g$. This reasoning uses the rotational symmetry of the original $g$. No invariance of $g_*$ under $P_\alpha$ is required; its four prescribed off-axis markers generally break that invariance.

For a symmetric tensor $A$ write $\|A\|_g=\sup_{v\ne0}|A(v,v)|/g(v,v)$. The unmarked error in (5) is identically zero on the whole invariant flat cuff, including all rotations of the marker supports. On each marker support the left side of (5) is also identically zero. Everywhere else $g_*=g$, and pullback by the $g$-isometry $P_{-\alpha}$ preserves the relative norm. Since it maps the complement of the cuffs onto itself, we obtain the exact global equality

$$
 \sup_{p\in M}\|F_{n,\alpha}^*\langle\cdot,\cdot\rangle-g_*\|_{g_*}
  =\sup_{p\in M}\|Y_n^*\langle\cdot,\cdot\rangle-g\|_g                 \tag{6}
$$

for every $\alpha\in[0,\pi/2]$ and every such layer $n$. In particular, an actual exterior approximation sequence whose original-$g$ error tends to zero has marked error tending to zero against this one fixed $g_*$. Its exterior error sequence is preserved exactly. If an exact exterior isometry with these planar cuffs is eventually obtained, (4) produces an exact marked $g_*$ family. Those existence/convergence premises still have to be established for the full actual surface.

## Present finite families and remaining work

The actual geometric maps and marker graphs of R205 are unchanged by evaluating them against (1). R205 and R209 therefore already give a closed all-time $C^2$ embedded family, continuous in the $C^2$ topology, with

$$
\begin{aligned}
 \sup_{t,p}\|F_{n,t}^*\langle\cdot,\cdot\rangle-g_*\|_{g_*}
       &\le1.998203182086621\,10^{-7},\\
 D&\le2.9891218041566283,\\
 \operatorname{reach}/D&\ge.10057311823400959,\\
 \delta_{\rm mat}/D&\ge.10026721532477255,\\
 0<\delta_{\rm E}&\le8.121086425781251\,10^{-76}.
\end{aligned}
$$

The last three are unchanged geometric assertions from R205/R200; the target metric definition does not change the maps. The four distinct positive Gaussian-curvature peaks, above the unmarked curvature bound, identify four affine-independent spatial points. They fix every possible Euclidean congruence, including reflections; the noncircular rotating equator then gives the strictly positive Euclidean quotient as proved there.

The newer actual exterior point comparisons in R211 and its successors also keep their values, since their witnessing points lie far outside the fixed microscopic supports. Each new full-surface layer must retain its own complete metric and geometric bounds. The finite assertions above and the transfer identity (6) do not establish the topic's required spatial convergence down to solver or machine tolerance. That calculation and the original-equation continuation remain in progress. Future marked deliverables must name the fixed target identity at the start of this result; original-$g$ component certificates are combined using (5), not relabeled as certificates of a different underlying input.

## Reproduction identities

Run from the topic scripts directory:

```sh
python resume_980f70e5/fixed_marked_metric.py --out fixed-marked-metric.json
```

The parameter file is the fixed metric definition. Generated verification output remains outside the repository. The canonical target identity uses sorted-key, compact ASCII JSON of that definition, independently of file indentation.

- Definition file SHA256: `8b218d131181db07daaa61b7ad462ce0d2f0abd4e64c57ee8b48ce41e0f4a1d0`.

- Source SHA256: `c668662e62678a1a96e92eeab9ec3d1960aebc44875dfb0fc5cbc0bddd5b55b8`.

- Generated output SHA256: `f3b7eaba524e8c175d2d54b7f31288b0e090a28dddd225a319b1b1c4d881dc43`.
