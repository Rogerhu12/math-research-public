# Directed focal and normal-flow tests on the corrected initial spindle

The surface here is the changed initial immersion with the four compact releases of run 47568014074. Its diameter is in the interval $3.55801837<D_0\leq3.56055$. The fixed radius in the tests is exactly $r=356055/10^6$. On each reported closed height strip the two signed focal pencils are positive definite and the outward normal at the inward parallel satisfies the common strict flow test at every angle. A global initial reach certificate still requires these tests over all the remaining source cells and the global gluing hypotheses.

## Enclosing the moving native support

Run 47595053013, job 145909976490, used only the 406,799 unresolved cells of the earlier actual shoulder. The other cells retain their existing certificates. Subdivision into two heights and four angles produced 3,254,392 cells. Of these, **2,873,474** passed all five tests and **380,918** remain unresolved. The horizontal support radius of curvature has a lower bound of 0.3557195110369147 on the tested cells. The code tracked each of the 186 actual compact ambient fields and made 1,038,016 local field applications across the interval cells.

The five true native or stopped sections are enclosed at the slice and its center. Taylor bounds for each signed difference use its radial derivative and the angular identity $h_{\phi\phi}=\rho-h$. Exact common-station identities are used wherever the material clocks agree. A derivative of a mixing weight multiplies the enclosed difference of its two sections. After all three radial ambient maps the successive compact maps update the actual tangent Gram and second form. In a compact step $Y=X+c e f(X)$, let $g=\nabla f$, $m=N-\alpha g$, and $\alpha=c(e\cdot N)/(1+c e\cdot g)$. With $P_i$ the old tangent and $b_i=g\cdot P_i$, the updates are

$$
G'_{ij}=G_{ij}+c\bigl(b_i e\cdot P_j+b_j e\cdot P_i\bigr)+c^2 |e|^2 b_i b_j,
\qquad
II'_{ij}=\frac{II_{ij}-\alpha D^2f[P_i,P_j]}{|m|}.
$$

The convention is $II_{ij}=-N\cdot X_{ij}$. The independent lower bound on $|m|$ comes from the upper bound for the operator norm of $I+c e g^T$, since $m=(I+c e g^T)^{-T}N$. All five tests are now certified on these complete circular strips (decimal endpoints round the exact rational interval endpoints in the archive):

| Height |
|---|
| 0.053199999136 … 0.057866665803 |
| 0.229736102621 … 0.373199999136 |

Runtime was 626.839660987 seconds. Archive 15964328736 contains 125441 bytes, SHA-256 `ad5390f036cb1c12b86c04e4f694386d8b0d1f6f2d763dc63e02ba1ecc2a6e8b`. The exact cells, all unresolved sector IDs and the lowest upper-bound witnesses are retained. Source blob `2526be1b7619ec76d384529726cbcd7c868e3a6e` runs on the original frozen and native support data.

## Fifteen actual sections above the stopped shoulder

Run 47594224056, job 145907352974, processed only the remaining cells of the next height domain, from the shared shoulder endpoint to $3/5$. The normalized section, the four released sections and the other components and additive angular field all participate. A complete-circle support polygon bounds the radius before the horizontal size map. All retained boxes here avoid the compact fields. Out of 5,060,064 tested cells, **4,289,618** passed every test. The **770,446** remaining cells all have the same unresolved component, the determinant of $G-rII$. The first diagonal entry of that pencil, both tests of $G+rII$, and the inward-parallel normal-flow inequality are already strict throughout this height domain. Their respective smallest lower bounds are $0.13251589,1.09555188,0.53853000,0.48348769$. No cell has a rigorously negative test.

| Complete circular height strips |
|---|
| 0.373199999136 … 0.403906890260 |
| 0.406561315287 … 0.406763199447 |
| 0.479353817005 … 0.479558003545 |
| 0.499466191252 … 0.499568284522 |
| 0.519374378959 … 0.519782752040 |
| 0.559190754372 … 0.560211687075 |
| 0.567154029455 … 0.592371067216 |
| 0.599007129785 … 0.600000000000 |

The lower shoulder and the first strip in this table meet at the exact same height. Their union thus contains the entire circular band from $z=0.229736102621\ldots$ to $z=0.4039068903\ldots$. The last strip meets the whole upper bridge at $z=3/5$. Runtime was 595.615854922 seconds. Archive 15964870580 contains 110281 bytes, SHA-256 `d62da06930e11f6b6ccd7b57f10dac65fa345f85c984eb1372d2cae455a494f1`. Every rational band and every unresolved angular sector is stored with its per-test margins.
