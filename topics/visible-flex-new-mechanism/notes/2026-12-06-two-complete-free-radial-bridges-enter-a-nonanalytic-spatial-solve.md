# Two true spatial bridges on the positive three-piece input

Status: new executable two-dimensional experiment, with no claim that a common metric, immersion, complete tube or closed solution has been obtained.

The physical pieces are the actual b=3.90, depth=.30, R0=3.34 and q=.01..16 construction of run 47604353583. The pose is the Cayley rotation of the three exact dyadic coefficients prescribed by the directed three-piece verifier, with the same translation. Its configuration blob is 7bd62bd15aba24610768d5617382cb73c9bfcf99. The preceding positive finite checks are preserved as evidence about those pieces only.

The inner rim is the actual horizontal-axis cap's plane X=.32, with radius a=(1.025+1.025)B_end+.045 and center (.32,0,3.04). Its material phase is free and constant. The outer rim is the circle of radius 3.90 in z=0, also with free constant registration. Both planar continuations have their exact spatial two-jets. The intervening negative piece is the real m=6 minimal annulus, with c=2R0*11^(-1/12)/(1+1/11), sigma=log rho and
Y=−c/2(exp(−sigma+iu)+exp(11sigma+11iu)/11), Z=c exp(5sigma)cos(5u)/5.
On the outward reversed branch, X_s=−X_sigma/R and X_ss=(X_sigma,sigma+q X_sigma)/R².

For each bridge the reference blends the two exact continuation surfaces with a smooth step flat at both ends. Its argument uses bounded analytic radial clocks so that a far extrapolation of exp(11sigma) does not create an unrelated large seed. Every correction is a quintic radial B-spline times an angular Fourier mode and a positive interior bubble flat to every order at both endpoints. Thus the seam positions, first derivatives and second derivatives are actual data of the same fixed pieces. The nonanalytic endpoint factors are explicit; the construction does not assert that a polynomial seam evades the previously proved analytic continuation theorem.

The objective uses the actual E=|X_x|², F=X_x·X_u and G=|X_u|². It seeks angle-independent E,F,G. All three angular means are free functions of x, so this first experiment does not hold an old unrelated metric fixed. A nonzero radial mean shear is retained; diagonalizing it would only change the relative constant material phases at the two rims and would add unnecessary work to a finite basis. The residual and its complete analytic derivative use the actual positive mean Gram matrix as reference, including derivatives of its off-diagonal entry. At a radial station all position components have angular degree at most 11; the 45-node angular rule resolves every coefficient of the three Gram entries exactly in exact arithmetic. Independent shifted 73-angle and refined radial fields are retained. For the already established phase assembly F_tau(x,u)=R_z(-tau)X(x,u+tau), an angle-independent full Gram matrix is fixed for every tau. Thus a spatial relative-error bound with this reference automatically has the same value for the entire time interval. This does not supply the missing continuous spatial bound or global rolling pairs. A Fourier coefficient l1 diagnostic estimates the whole angular Gram envelope but has not paid rounding or radial interval errors.

The same objective includes the actual two principal curvatures and a penalty against loss of parameter area. Its analytic shape derivative uses generalized eigenvectors v with v^T g v=1:
d kappa=v^T(dII−kappa dg)v.
Writing U=X_x, V=X_u, W=v_x²X_xx+2v_xv_uX_xu+v_u²X_uu and Z=(I−NN^T)W/|U×V| gives, for a scalar displacement f in fixed world direction e,
d kappa=(e·N)(v_x²f_xx+2v_xv_uf_xu+v_u²f_uu)
+[(V×Z)·e−2kappa v_x(v_xU+v_uV)·e]f_x
+[(Z×U)·e−2kappa v_u(v_xU+v_uV)·e]f_u.
The code checks this combined derivative on one actual direction before launching either solve.

Only these new spatial fields are evaluated. No original hard-profile, support scan, pose fit, minimal-patch rolling proof, natural-tail equation or old material solver is repeated. Every accepted complete field and the final independent field are retained in the workflow artifact, with source/parameter and output hashes. If the radial metric becomes accurate enough, the next experiment must freeze those same continuum functions and refine the spatial representation against them. Successive different angular means would not satisfy the fixed-metric refinement criterion.

Source and exact configuration hashes, original-run provenance and the unique trigger are in the adjacent committed script/configuration. The new workflow is under .github/workflows because the task explicitly authorizes this repository's scientific Actions. Neither the source nor the workflow contains an authentication token.


## Closed-body update, 2026-12-06 04:35 UTC

[The interior-ball convex-hull theorem](../results/R940-interior-rolling-balls-exclude-the-distant-lower-support-point-from-every-thick-closed-completion.md) now excludes the old distant P-extension from any complete body with the required reach/diameter ratio. The numerical bridge input never uses that extension: it specifies only the two true hard circles, minimal rims, and their pose. Run 47608037655 therefore continues for the changed static shell with that distant extension removed. It does not certify the already excluded closed candidate. Global interior/exterior balls and the complete initial diameter remain actual constraints on the new input.

## 05:28实际状态更正

原47608037655已于04:33执行并在差分门失败，0优化步；后来的退休触发不是取消成功。保留六jet的47610116398分块证明：原差分跨了曲率hinge，缩至活动集不变的2e−8后Gram/κ均与Jac一致。全部实际值、源/配置/工件见[完整诊断](2026-12-06-the-retained-bridge-jacobian-passes-after-resolving-the-curvature-hinge-crossing.md)。去P后的原m6两种法向也已被闭内外球门排除，不继续这个物理输入。下一桥改为已通过新硬门的整Enneper上盘到真实竖直球腰。
