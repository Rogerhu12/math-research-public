# An all-time area test on the thick rational torus

The fixed integer torus from native run 48034775267 has 96 by 32 quintic spatial patches and 47 linear time segments. Its whole normal reach and two genuine terminal displacements have already been proved. A phase-dependent material diffeomorphism preserves each total area, so the time range of this quantity must be checked before using registration alone. A second candidate rescales each image about the origin by $s(t)=\sqrt{A(0)/A(t)}$. Its total area is exactly constant. The initial surface is unchanged and all reaches and lengths scale by $s(t)$ at that phase.

## A polynomial envelope for the complete area function

On a unit patch write $N=X_u\times X_v$ and $f=N\cdot N$. The world position has spatial bidegree $(5,5)$ and time degree one. The cross product has spatial bidegree at most $(9,9)$ and time degree two. The calculation constructs a **specified dyadic polynomial** $a$ of spatial bidegree $(5,5)$ and time degree two by fitting the measured density; the fit is only a choice of approximating polynomial. Its lowest Bernstein coefficient must be strictly positive. At every fixed time,
$$
 \left|\int |N|-\int a\right|
 \le {1\over\min a}\int |f-a^2|.
$$
Let $r_k(u,v)$ be the five time Bernstein coefficients of $f-a^2$. Each $r_k$ has spatial bidegree at most $(18,18)$. Convexity of the time basis and spatial Cauchy–Schwarz give a uniform bound by the time polynomial with coefficients $\sqrt{\int r_k^2}/\min a$. The integral of $r_k^2$ is exactly a product Gauss–Legendre rule with 19 nodes per spatial axis. The full signed area integral of $a$ uses only sums of its integer control coefficients and the exact degree elevation from two to four in time. Summing the two envelopes over all spatial patches yields five rational upper and lower coefficients on every original closed time interval.

The kernel encloses the 19 roots of the Legendre polynomial in disjoint rational intervals by exact signs and bisection. At a root $x$ of $P_n$, the shifted Gauss weight is $(1-x^2)/(n^2P_{n-1}(x)^2)$; its binary upper bound is checked against the rational interval. Each of the actual Bernstein factors used to evaluate the two tangents is checked within $2^{-51}$ of its floating value. If $M$ bounds the absolute tangent control components, every evaluated tangent component has error less than $2^{-40}M$: there are at most 36 terms, the true nonnegative factors sum to one, and both basis products and floating additions are included. Each mixed cross component then has error below $2^{-36}M^2$. For the time polynomial coefficients the allowance $2^{-29}M^4+2^{-34}\max|a|^2$ covers all component products, middle Bernstein coefficients and the subtraction. The positive sum of 361 squares uses an additional relative allowance $2^{-35}$. Each patch error is rounded **up** to an integer number of $2^{-40}$ units before summing patches.

If the resulting all-time lower bound for $0.9482\,s(t)$ exceeds one tenth of the certified initial diameter, the rescaled movie is a fully thick, closed, exactly equal-area family. The same terminal scaling is applied to the two certified marked chords and to the independent lower bound on the terminal image diameter. All comparisons use the original material marks. Equal total area would still leave the conformal class and local Gram tensor to be tested.

[Enclosed Gaussian rule](../scripts/r940_enclose_the_gauss_nodes_weights_and_bernstein_factors_for_a_rational_surface_area_norm.py) · [All-time polynomial area bounds and physical rescaling](../scripts/r940_enclose_the_complete_true_area_function_of_the_thick_cropped_torus_and_test_its_exact_phasewise_area_normalization.py)


## Returned continuous result

The 144,384 space-time patches give $233.29704236<A(t)<233.33434557$. The endpoint area intervals are $[233.33429254,233.33434557]$ and $[233.32795999,233.32802087]$. Comparing certified knot areas forces a common relative tensor error of at least $180383647199/9235755257453786>19.5310$ ppm under every material registration on the original images. In two dimensions relative eigenvalue bounds $1\pm\epsilon$ give the same area-factor bounds. Integration removes the material coordinates.

The rescaled physical family has exactly constant total area, continuous spatial $C^2$ embeddings and the following bounds for the complete time interval. The proof uses the all-time estimate $\max_t A(t)/A(0)<1.000000227247$ and the fixed marked pair from the original certificate.

| Quantity | Directed result |
| --- | --- |
| Normal reach at every phase | at least $592624932663577/625000000000000>0.94819989226$ |
| Initial diameter | at most $9.4815804$ |
| Terminal marked displacement modulo all rigid motions | at least $179970636889173129/62500000000000000>2.87953019022$ |
| Terminal image displacement modulo all rigid motions | at least $40370758590339399/31250000000000000>1.29186427489$ |

Both terminal estimates concern the same phase. The strict thickness margin above $D_0/10$ is greater than $0.00004185$. The rank and reach estimates for the original images transfer under the stated positive spatial similarities. The true metric tensor is still free to change in its two determinant-independent components.

Native run 48073082152, job 147500807267, artifact 16173071891, 8,584 bytes, SHA-256 9d01b41027a703951d1656ffb9ab1e58004dc4c066d08a2c73354bf1076ac5c7. The artifact contains every exact slab polynomial enclosing the area above and below.
