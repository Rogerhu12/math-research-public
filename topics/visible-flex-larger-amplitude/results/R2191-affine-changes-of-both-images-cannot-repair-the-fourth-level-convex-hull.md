# R2191. All affine changes of both physical images leave a positive metric error on the fourth-level convex hull

**Computer-assisted theorem.** At $t=5/256$, let $F$ be the R2151 fine position and $F+\sum_{i=1}^3w_iV_i$ any convex choice among the original R2167 fourth-level positions and the fine position itself. Let $F_0$ be their actual shared initial immersion. Apply any invertible affine transformation to $F_0$ and, independently, any invertible affine transformation to the chosen positive-time position. On the fixed material registration the resulting positive-time induced metric has relative operator error **greater than $0.446658\cdot10^{-9}$** against the transformed initial induced metric. Even if both transformed forms are compared to an arbitrarily chosen common metric, their larger error exceeds $0.223328\cdot10^{-9}$. In particular no time interpolation, convex selector or time-dependent global affine change within this family reaches $10^{-11}$.

[R2179](R2179-three-certified-material-contacts-bound-every-convex-fourth-level-correction-from-below.md) gave $1.4720634\cdot10^{-9}$ when the initial surface and both Euclidean images were fixed up to the listed convex position corrections. The new bound covers changing the initial shape and all subsequent images by anisotropic linear maps and shears, with no small-change restriction. R2265 adds independent material spline fields beyond this convex hull. Changes to the material registration are a different problem.

## Why the diagonal case tests every affine transformation

Write $B_0=L_0^TL_0$ and $B=L^TL$ for the two positive definite ambient forms. Translations disappear upon differentiation. Both physical images have the same two material reflections inducing $\operatorname{diag}(-1,1,1)$ and $\operatorname{diag}(1,-1,1)$ in space. Indeed, the Fourier components are odd cosine modes in the first coordinate, odd sine modes in the second, and even cosine modes in the third. The change $q\mapsto-q$ reverses only the second coordinate and $q\mapsto\pi-q$ reverses only the first. All the seam repairs and convex weights preserve these symmetries. [Fine-position definition](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) · [Fourth-level fields](R2167-continuous-selection-restores-the-fourth-fixed-metric-refinement-on-a-separate-grid.md)

For a proposed relative error $\varepsilon$, the two inequalities $(1-\varepsilon)g_0\preceq g_w\preceq(1+\varepsilon)g_0$ are linear in $(B_0,B)$ once the weights are fixed. If a pair works on the whole surface, conjugating both forms by any of the four reflection-group elements gives another feasible pair. Their average is positive definite and diagonal. A common positive scalar does not change the error, so normalize the diagonal entries $\alpha_j$ of $B_0$ to sum to three. Write $\beta_j$ for the entries of $B$. It suffices to rule out the averaged diagonal pair at the claimed accuracy.

## A relaxation valid for the complete convex hull

At a material tangent put $x=dF_0(v)$, $a=dF(v)$, $b_i=dV_i(v)$, $b_0=0$, and $h=|x|^2>0$. Use all four barycentric weights $w_i$, including the undeformed vertex, with sum one. The positive-time squared length is
$$
 \sum_j\beta_j\left(\sum_{i=0}^3 w_i(a_j+b_{ij})\right)^2.
$$
For each ambient axis and pair $0\le i\le k\le3$ let $\lambda_{jik}=(2-\mathbf1_{i=k})\beta_jw_iw_k$. These numbers are nonnegative with $\sum_{i\le k}\lambda_{jik}=\beta_j$. Write
$$
 D_{jik}=a_j(b_{ij}+b_{kj})+b_{ij}b_{kj}.
$$
Expansion gives the positive-time length exactly as $\sum_j\beta_j a_j^2+\sum_{j,(i,k)\ne(0,0)}\lambda_{jik}D_{jik}$. The last sum has nine coefficients per axis.

Assume the true relative error is at most one ppm; larger errors already suffice. For each Cartesian axis the code selects one more shoulder tangent and encloses $a_j+b_{ij}$ strictly positive at all four vertices. Calling their common lower bound $m_j$, the true upper Gram inequality implies
$$
 \beta_j m_j^2\le (1+10^{-6})\sum_l\alpha_l x_l^2\le 3(1+10^{-6})h.
$$
All three directed tests give $\beta_j<6$. Consequently the search may even allow the nine $\lambda$ values for each axis to vary independently of the other axes and of the actual convex weights, subject only to their nonnegativity and sum at most six.

## Exact evaluation of the fourteen signed contacts

Use ppb units. At a signed material tangent $(v,s)$, $s=\pm1$, form $10^9s$ times the difference of the transformed squared lengths divided by $h$. Its constant part is $10^9s(|a|^2-h)/h$. Its five affine coefficients for the variables $10^9(\alpha_1-1),10^9(\alpha_2-1),10^9(\beta_1-1),10^9(\beta_2-1),10^9(\beta_3-1)$ are
$$
 \frac{s}{h}(x_3^2-x_1^2,\ x_3^2-x_2^2,\ a_1^2,\ a_2^2,\ a_3^2).
$$
The coefficients of the $\lambda$ variables are $10^9s D_{jik}/h$. A floating-point cutting-plane search on the real shoulder supplies 14 tangents, signs and nonnegative weights. The 332 cuts and 21 exchanges gave the relaxed search value $1.37356089$ ppb. The proof uses each proposed material coordinate, directional component and weight as the exact number represented by its binary64 word, then normalizes the weights exactly to sum to one.

Reconstruct all physical tangent values at 320-bit precision by the R2179 Arb formulas: the original time Bernstein and shoulder Hermite pieces, exact stored dyadic bases and coefficients of R2151 and R2167, rational barycentric time at the actual nodes, the six endpoint jet repairs, the shoulder Chebyshev derivative and the full longitude modes. The three axis tests use the same evaluation. Let $C,\gamma_1,\dots,\gamma_5,\Gamma_{jik}$ denote the weighted sums of the constant and coefficient rows above. The signed average of squared-length differences divided by $h$ is bounded below, in ppb, by
$$
 C-2\cdot10^9\left(|\gamma_1|+|\gamma_2|\right)
 -6\cdot10^9\sum_{\ell=3}^5|\gamma_\ell|
 +6\sum_{j=1}^3\min\left(0,\min_{(i,k)\ne(0,0)}\Gamma_{jik}\right).
$$
This uses only the proved bounds on the ambient diagonal and the nonnegative sums of the lifted variables. Approximate stationarity of the linear program is unnecessary. Since $\sum_l\alpha_l x_l^2\le3h$, dividing this lower bound by three yields a lower bound on the maximum true relative metric error. Directed evaluation gives a quotient in ppb between $.44665978$ and $.44665979$; the published strict bound is rounded downward.

Finally, if both transformed endpoint metrics had error at most $e<1$ relative to some positive common metric, their mutual error relative to the transformed initial form would be at most $2e/(1-e)$ by chaining their two form inequalities. Thus a mutual lower bound $b$ gives $e>b/(2+b)$, yielding the common-metric assertion.

## Reproduction

Run the [pinned workflow](https://github.com/Rogerhu12/math-research-public/blob/d99049af3b35b2ff564552f2e7a5362b493258ae/.github/workflows/larger-6b811939-certify-affine-convex-contacts.yml). The nonarchived report is supplied by [run 48890689036](https://github.com/Rogerhu12/math-research-public/actions/runs/48890689036), [artifact 16576082438](https://github.com/Rogerhu12/math-research-public/actions/runs/48890689036/artifacts/16576082438). The SHA-256 of its uncompressed affine-simplex.json is 4c4f2477305676461b42ca10aeb29268dbe22c40f73fb9a8afc5b5e891965c64 and that of its ZIP is d82b7d51b8de7865bc3dc4e1bfe5f5413223e8fea4bf5c39d09eb1646a17bacf. The report contains the exact-input contacts, normalized-weight inputs, the three enclosing axis tests and the directed aggregate terms.
