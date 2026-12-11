# R1968. Free physical waist angles with the true marked chord held fixed

**Status.** Proved for the aligned analytic R1808 endpoint pair and the positive-turn R1820 waist.

For each phase write the horizontal waist velocity as $v(q)(\cos\vartheta(q),\sin\vartheta(q))$ with $v(q)>0$ and $v(q+\pi)=v(q)$. The height and the fixed vertical meridian derivative have their original values. An arbitrary smooth $\pi$-periodic change in heading, vanishing at zero, preserves the circle's arclength metric and half-turn closure. Center the horizontal primitive by central symmetry. Its marked $x$ coordinate is $C=-\tfrac12\int_0^\pi v\cos\vartheta\,dq$.

There is an exact one-scalar normalization for this physical mark. Flow the heading by $\partial_\lambda\vartheta_\lambda=v\sin\vartheta_\lambda\sin q$. With $c=\cos\vartheta$, $a=\lambda v\sin q$ one has

$$
\cos\vartheta_\lambda={c-\tanh a\over1-c\tanh a},\qquad
\sin\vartheta_\lambda={\sin\vartheta\,\operatorname{sech}a\over1-c\tanh a}.
$$

These formulas preserve the marked heading at $0$, the half-turn lift and periodicity. $dC/d\lambda=\tfrac12\int_0^\pi v^2\sin^2\vartheta_\lambda\sin q\,dq>0$. For a strictly turning starting circle, the directions with $\cos\vartheta=\pm1$ have measure zero. Dominated convergence gives limiting coordinates $\pm\tfrac12\int_0^\pi v\,dq$. Hence every interior target has one parameter. The implicit function theorem and compactness give one uniform neighborhood of the full time arc on which this normalization depends smoothly on the angle. Endpoint perturbations can vanish identically. Strict turning and the strict waist curvature and normal-ball margins persist on a sufficiently small neighborhood. 

Write $U=F_x$, $V=F_q$ at the waist, $g_q=V\cdot V$, $f=U\cdot V$, $e=U\cdot U-f^2/g_q$. The unnormalized $q$ normal curvature $B=N\cdot F_{qq}$ is proportional to the horizontal heading rate. The mixed coefficient $N\cdot F_{xq}$ vanishes because $U$ is a fixed vertical vector. If the rate changes by the factor $r>0$, the $qq,xx$ coefficients change by factors $r,1/r$, respectively, by Gauss. With initial orthonormal Fermi entries $k,m,b$, put $B_*=(f/g_q)^2 B/e$. The new ones are
$$
k_r=(k-B_*)/r+B_*r,\qquad m_r=mr,\qquad b_r=br .
$$
The whole incoming frame is rotated about the vertical by the local heading change. Together with the centered waist primitive this prescribes all four initial data for physical ray development. For any compact family of bounded analytic controls in the strict noncharacteristic range the analytic Cauchy theorem gives a common positive waist width. The complete shoulders still require Gauss and the cap conormal condition.

### Complete physical trials

Recover each executable from `.github/workflows/larger-6b811939-osc-frozen-metric.yml` at its listed revision. The two numerical balanced roots were $2.94301451134\,10^{-6}$ and $2.94301451107\,10^{-6}$, each held fixed.

* Run 48834989268 at `9c8f005407fb0d9dd371d00d6471ac3eac77072d` coupled both Codazzi equations and the full free elliptic height to the actual shoulder. The two words completed 11 and 14 steps per interior phase on 7 and 9 time knots. Independent 13- and 17-phase reconstructions gave peak mixed Gram errors .02602/.04563, transverse errors 1.545/2.660, curvature 3.880/7.256. ZIP SHA256s in word order are ebae8a747a148fed4c4ca4e527d8a942e84af65e6f81a0a88c96962ec20afe21 7f8e1d2bebecca89d0063c9da94b5c9327449c84e3dab1b9d7809a0454b89ca3.
* Run 48837408806 at `75c2d4a357e82f015e2c186c59f93bc12cb9f47a` continued the two coefficient banks with the marked-angle correction above, on 9/13 knots and 13/16 new steps per interior phase. Independent 17/25-phase evaluations kept the marked projection within $7.4\,10^{-16}$ of its discrete target. Peak mixed/transverse Gram errors were .02179/1.694 and .03211/2.481. The actual peak curvatures were 4.529 and 7.460. The ZIP SHA256 values in word order are 52a51e86cf6d62d729648c47dea49ed9924c60f55e9dea87c9e969df34f920ba e008519e5471b979f006be8bdca4183d47f7a8586f96945c7d5738fca36de064.
* The separate frozen R1924 material chart used 119 position modes. Run 48831369948 at `8db36099486fe5c06106efaa041fe70932cce760` completed six phase pairs. Phase 2 completed its original iterations before a later failed derivative check prevented saving its bank. Run 48835028693 at `9a60e4059986b69b25c64d0b3bb4474b10cdd03f` spent the three unstarted budgets (4,10,12) on the differentiable cubic-Hermite Jacobi interpolant. The 16 surviving material knots including zero were interpolated and checked on 49 phases, 151 rays and 240 radial steps. Peak hit, longitudinal, mixed, transverse errors were .004777/.010676/.012054/.107406 and peak curvature 3.643. Original ZIP SHA256s for pairs 0,2,4,5,6,7 are fd197c304be9265926842c78d3e333aace0209977c64587263b444505e1dbc09 5c7a3d57ca181583886ff9060bef8931e089847457a31e65205fa9ceb5196cb5 1eec495bb524011c8f2399a2eb2ef2f468139f87ac25c669c92be1d21c79a58b 45fe9889646fe0f0cc10f34d2d70568e62ebf90dcb9c3a6b9739d7934f77e31c 32ff38945e7a4dcede02a91630b9450200d7dbf5f4e622e8742ab5667bb90804 527629de73feb4ea253d09123e0a2a1c0eff528a0480b8ec25e1d2ddefea279e. Final ZIP SHA256s for 4,10,12,joined are f1dd6e25c41d434c346865a228abc33667c0ac504b2feb2a45e241c9f676ed78 35f0395c91770edcb598f4be45d8cb32acdb6eb08c034657ff37098c6a0773f0 8c1f12df9ff9255cf7fe51672f2f4f99bb3b2239fef346d2a770a040ee832e59 7a44af6fa8e9fd2bff0f40629a0049f4d8dd5dd89d922bfee963b905df91de00.
