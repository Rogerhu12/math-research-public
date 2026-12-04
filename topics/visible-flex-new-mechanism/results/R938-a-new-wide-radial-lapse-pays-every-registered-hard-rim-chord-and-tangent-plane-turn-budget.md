# A new wide radial metric pays the registered chord and endpoint-turn test at every phase

**Proved for this distance test and the two specified finite/analytic hard rims.** Keep the ring-50 finite Fourier shoulder and the nonround positive cap $S=1.14,H=1.39,h=.945$, cut $.605$, in their original registrations. Change the radial part of the excluded reference to
$$
g_1=\frac{(1+3b(t)/16)^2}{\alpha(t)}\,dt^2+P(t)^2\,du^2.
$$
The function $b$ is zero on the two end collars of width $1/128$ of the bridge interval. It rises from zero to one over $1/5$ of the interval using $10x^3-15x^4+6x^5$, stays at one, and descends by the reflected profile. The two open hard metrics and their second derivatives agree. The complete annular radial length belongs to $1.38\pm.00522$. The source verifies $|K|<10.42$ over the complete radial metric, including the two original extensions.

For every angular pair of points on the two rims, the **global closed-reference distance** exceeds by more than $.00539134$ the upper bound for the chord-and-two-tangent-plane turn test with curvature cap $25/8$. The comparison includes every unit supporting direction. The result controls this family of necessary endpoint tests. An immersion with the new metric and the required reach remains to be constructed.

## Upper bound for the endpoint test

Let $D$ be the center chord of a pair of closed angular cells and let $v$ be any unit vector. The projected center chord is $|D|\cos\psi$ with $\psi=\angle(v,D)$. The endpoint loss in the preceding exclusion is at most $(\theta-\sin\theta)/B$, where $\theta$ is the angle of $v$ to the endpoint tangent plane and $B=25/8$. At either end we use the center chord's angle to the center tangent plane, plus $\psi$ and the certified maximum normal tilt on that cell, capped at $\pi/2$. The two positional cell radii are added to the projection. This upper bound covers all tests with curvature cap at least $25/8$.

On each of the 240 shoulder cells the true finite Fourier sums give the center position and tangent vectors. Full derivative bounds bound the positional error and the variation of their cross product; the latter fits inside a ball disjoint from zero. The cap gives its corresponding bounds directly from the analytic parametrization. The largest shoulder and upper displacements were below $.013953$ and $.008520$, with normal-angle errors below $.136070$ and $.012774$ radians. All 57,600 ordered angular cells and all 128 supporting-angle intervals were checked. The obtuse hemisphere uses a nonpositive center projection.

## Lower bound on the whole reference sphere

Let $\delta$ be the lower circular angle separation of the two cells. On the annulus use a clipped circular distance from the actual first angle, with clip level $\delta$. For a nonnegative $c$ add $c$ times this angular function to the radial primitive of $\sqrt{1-c^2/P^2}$ in the **new** physical radial arclength. The resulting function is 1-Lipschitz in the annulus and gains its full $c\delta$ at every second angle in the other cell.

Both complementary caps permit 1-Lipschitz extensions. With $z$ the radial depth from a rim, project to the plane using radius $(b_*-z)_+$ and its original material angle. This radius is at most the actual $P$ and its slope has magnitude at most one. On the receiving cap this follows from $|P_s|\le1$. On the opposite complement the true shoulder and waist have $P\ge1$, the reflected free annulus satisfies $P\ge b_*$, and its polar cap first occurs at depth greater than $b_*$. We used $b_*>.65087372$ from the smaller of 1, the receiving rim radius and the entire annulus radius. For $c\le b_*\operatorname{sinc}(\delta/2)$ the clipped angular trace varies across each rim by at most its projected plane chord. Extend that trace on each complement by the McShane formula and glue. Every curve in the **complete** reference has length at least the difference of the resulting potential at its ends.

The calculation maximizes this lower bound over 49 explicit $c$ values for each offset. Its least excess occurs at offset-cell index 99. On 768 radial intervals the continuous curvature check for $\rho=1+3b/16$ bounds
$$
\left|\rho\left(\alpha P_{tt}+\tfrac12\alpha_tP_t\right)-\alpha P_t\rho_t\right|<10.42P\rho^3
$$
with minimum unnormalized margin greater than $2.7050$.

## Actual field and alternative references

The existing complete spatial and material fields were held fixed to compare the proposed metrics. The selected one's relative metric peaks were $.67992609$ and $.67983837$ on the two layouts; their RMS relative peaks were $.38100411$ and $.38169650$. Two alternatives also passed this hard-rim test, with $(\mathrm{rise},\gamma)=(1/3,19/80)$ and $(2/5,11/40)$ and clearances exceeding $.00574154$ and $.00855605$. Their worst measured relative peaks were $.695230$ and $.706580$. No earlier pair search, shape amplitude or Schur update was repeated.

Official run [47419769690](https://github.com/Rogerhu12/math-research-public/actions/runs/47419769690), job 145344914132, trigger `20dff596cc2393c9ad2f4160d77f105213b2eee3`. Scientific time was 28.125691392 seconds, driver time 28.995985406 seconds. The 6,288-byte summary has SHA-256 `0845df633d9c75067bf8299c1b894e3fac406fa3c54baad0a13822f97604bfa7`; artifact 15884724085 is 7,190 bytes with SHA-256 `98e3c591ee726e86abaeaafa6e4fd48c86eea3ae213a4e1e2703f98853b8ef29`. The new 2,909-byte reference file has SHA-256 `f698c7aada3a680407a8c0fc5613c8c5e988ffe9a523c72b3617546fe35b782e`. Its definition stores the original two polynomial fields and the new rational window parameters. Source blobs `65afcbbf78136f375f3b3045a231ccc7e7cf2e0f` and `a38e189d05a39fbe447204ec8aba7df7f429eeb9`; configuration `8f8f6f3107f73a0590c17f9dbf22787bbd300b9a`; workflow `90091c340c04819da4f4c89f471f433b63415eec`.
