# R2249. A uniform spatial $C^2$ neighborhood retaining the full fine-sphere tube

Let $F$ be the locked fine movie of R2245. For each time use its *current* metric $a=F_t^*e$. Every continuous perturbation $F+V$ in spatial $C^2$ satisfying
$$
 \sup|V|\le10^{-5},\qquad
 \sup_{|u|_a=1}|dV(u)|\le7\cdot10^{-6},\qquad
 \sup_{|u|_a=1}|\nabla_a^2 V(u,u)|\le5\cdot10^{-5}
$$
consists of embedded spheres with reach at least $.3308>.1D_0(F+V)$. Both absolute principal curvatures are below 3.0229. No restriction on the time derivatives enters. The conclusion also holds under the alternative chart bounds stated below. A perturbation fixing the initial surface retains the same initial metric.

**Curvature.** Put $d=\|dV\|_a$ and $H=\sup_{|u|_a=1}|\nabla_a^2 V(u,u)|$. The original covariant Euclidean Hessian $\nabla_a^2 F$ is purely normal; its directional norm on $a$-unit vectors is bounded by the numerical comparison coefficient 3.0228 in R2245. The tangent of the new map has length at least $1-d$ on the same vectors. Contract the sum of the covariant Hessians with the actual new normal to obtain
$$
 |\kappa_{\rm new}|\le(3.0228+H)/(1-d)^2 <3.022893 .
$$
For rank and support, normalize $dF$ to an isometry at the point. Every old tangent unit vector is within $d$ of the new plane. The oriented normal is continued along $F+sV$, $0\le s\le1$, which keeps rank two. The normal separation is therefore at most $\sqrt{2-2\sqrt{1-d^2}}<.0000141$ under the displayed intrinsic budget. R2151 gives $\sup|WF|<1.989$ for $W=\operatorname{diag}(1,1,.12)$, by its original weighted radius and uniform position error. The R2155 support surplus at radius $\rho=.3308$ remains greater than
$$
 .11476-10^{-5}-(1.989+2\rho)\,.0000141=.11471262654 .
$$
Since $\rho\,3.0229<1$, its offset-flow argument applies to the perturbed movie and gives the stated tube. Its initial diameter is below $3.30795+2\cdot10^{-5}<3.308$. At the two ends each position changes by at most $10^{-5}$; the material and Euclidean quotient displacement witnesses therefore remain greater than $.6636345$ and $.0653345$, respectively.

**An alternative budget in the material charts.** Use the ordinary shoulder frame and flat orthonormal polar disk frame of R2159 and R2237. It suffices to have $|V|\le10^{-5}$, $\|dV\|_{\rm flat,op}\le2\cdot10^{-9}$ and $\sup_{|u|_{\rm flat}=1}|D_{\rm flat}^2V(u,u)|\le10^{-6}$. The old R2118 chart Hessian bound in R2185 is 350. Each of the nine Cartesian second-derivative differences of R2237 is below 1.338, so the added directional vector norm is at most $2\sqrt{3}\cdot1.338$, giving $\sup|D_{\rm flat}^2F(u,u)|<355$. The singular value of $dF$ exceeds $s=.2277$ by R2159. The norm of the difference between its induced connection and the reference flat connection, on flat unit directions, is below $355/s$ because $dF$ sends that connection difference to the tangential projection of the flat Hessian. For $A=2\cdot10^{-9}$ and $B=10^{-6}$, the intrinsic quantities are bounded by $A/s$ and $(B+355A/s)/s^2$. Substituting directly in the curvature inequality gives a value below 3.022880. The same position, normal and diameter argument applies.

**Independent ledger.** The verification read 24 original and 24 refined result archives, required all expected chart, radius, time and angular keys, and checked that the refined keys equal exactly the 935 originally open roots. The resulting whole-domain certificate has 150,128 accepted leaves, zero open leaves, maximum depth 16 and 420,303 total tests across the two passes. The smallest retained positive matrix margin is $1.80117988\cdot10^{-8}$. A separate C++ compilation of the directional loop with the same flags compared all 48 sine and cosine pairs against 192-bit Arb. The largest coordinate error was below $8.10\cdot10^{-16}$, inside the R2245 directional reserve. The scalar geometry budgets above were verified in exact rational arithmetic. Restore [the ledger program](../notes/r2249-194.json); the pinned workflow downloads both sets of public archives. Run 48880319929, artifact 16571309946, report SHA-256 d4b4b2477be45b38f950e6d0d3691a90c09f2e29a76b22936dd05cb95744c14f.
