# An integer spatial slab certifies the complete analytic entropy reference of the asymmetric cap

For the 26,904 stored binary sites of the long asymmetric cap, take $R_i=181/200$, $R_o=199/200$, $c=181/380$. Define
$$
  2R_i F(x)=\min_{\mu}\{\lVert x-\bar a\rVert^2+c\operatorname{Var}_{\mu}(a)-R_i^2\}.
$$
The entropy reference adds $10^{-5}\sum_i\mu_i\log\mu_i$ inside the minimum. For the original function, the specific registered computation proves
$$
  0\le F(x)\le 56354/10^9\quad\Longrightarrow\quad
  R_i|\nabla F(x)|\ge 5486183/6553600\ge R_i(37/40).
$$

The checked octree starts at the cube of half-width eight. The sites have each coordinate bounded in magnitude by six, so points outside this cube exceed the tested level by the distance to their convex hull. Every retained cube is classified by one of three exact inequalities. Its entire range lies below zero, its entire range lies above the upper level, or its entire gradient exceeds the required lower bound. The upper level rounds outward to $370/6553600$. The lower and upper bounds on the quadratic envelope and the bound on its barycenter error come from independent exact dual and primal witnesses. The actual site error is at most one lattice unit in Euclidean norm in each direction. The gradient of $R_iF$ is 1-Lipschitz, so the cube-center lower bound loses at most its circumradius on the cube. The 338,305 cubes required depth at most eleven and left zero unresolved cubes. The previous zero-level certificate has a different predicate.

Write $F_e$ for the entropy reference and $\delta=56354/10^9$. The 60-term positive exponential sum verifies $10^{-5}\log(26904)/(2R_i)<\delta$ over the rationals. Thus $0\le F-F_e<\delta$ everywhere. Both Hessians lie between $-I/R_o$ and $I/R_i$, in the almost-everywhere sense for $F$. Put $L=1/R_i+1/R_o$. Along the gradient of $F-F_e$, positive and negative Taylor bounds at distances (t=|\nabla$F-F_e$|/L) give a separation at least (|\nabla$F-F_e$|^2/L). The range has width at most $\delta$, hence
$$
  |\nabla$F-F_e$|\le\sqrt{L\delta}.
$$
Every zero of every $F_t=(1-t)F+tF_e$ belongs to the certified slab. There $|\nabla F_t|\ge37/40-\sqrt{L\delta}$. The globally $1/R_i$-Lipschitz gradient and the two-point Taylor inequality give reach at least $R_i(37/40-\sqrt{L\delta})>0.82725$ for each complete zero set. Compactness and the vector field $-(F_e-F)\nabla F_t/|\nabla F_t|^2$, localized to a regular neighborhood, carry corresponding level components homeomorphically between the endpoints. The entropy endpoint is real analytic. Its diameter is at most the site diameter plus $2\sqrt{R_i^2+2R_i\delta}$, since a zero lies within that radius of the convex hull. With the prior site-diameter certificate this gives $D<8.133352$. This result concerns the entropy reference with finite sites. The separately registered closed initial surface containing the entire analytic hard donor uses continuum sites and a relative smoothing.

Run `47774632011`, job `146478859341`, spent 33.843159921 seconds in the registered scientific entry. Artifact `16039552078` has 1,521 bytes and SHA-256 `2e3ef2e56607dfa89fbb0ae6c81d071b7c1128d6e53b1e1270d3a711cc457c80`. The parameter file has git blob `d1fc56ffa7fcb9e676ac7e37e476e2e6510a2f0b`, the integer classifier `66c86c83b7fd20c06c7c18cd6414afbc4a1f9eb9`, and the driver `f160a0aa41d72491f13bbfd7c50f51f73571bdbe`.

[Original asymmetric reference](R940-the-asymmetric-long-cap-has-whole-space-reach-at-least-084-and-its-registered-free-disk-has-no-detected-terminal-shortcut.md)
