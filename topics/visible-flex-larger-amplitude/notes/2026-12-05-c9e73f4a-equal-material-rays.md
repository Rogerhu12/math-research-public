# Equal-length meridians on the complete 2228 world

Taipei, 2026-12-05. The two exact archived inputs, SHA-256 2286d5e9… and 2228f6f4…, are restored in the workflow from artifacts 15776480436 and 15788110867. The original M42/5 conformal residual was .005441973 with curvature–diameter 9.999392.

Eight-point Gauss on each native knot interval and 81 material angles gave shoulder lengths 1.827184583–1.848440945. A curvature-field donor drove the two end jets exactly but raised curvature–diameter to 16.3141 at (t,u)=(.52,0), where its normal radial second derivative was −8.94590. True cap geodesics reduced the arrival spread to .00080993 at 49 angles, but their Jacobi angular Gram deviation reached .30010.

The new fit follows the fixed polar potential’s orthogonal rays U(t,q), tapering to the literal cap longitude. It multiplies the physical X(t,U) by 1+b(t)[sum z_jk(2t−1)^j cos(2kU)+lambda(q)], b=[4t(1−t)]³. Both complete end two-jets and four mirror marks persist. Each ray’s length is the integral of |S0+lambda V|. Its scalar Newton solve uses target 1.82693. World coefficients, angular lambda and one radial reference metric are then frozen.

The local M16/2 pilot used 33 design angles. Its length response was 1.433–1.692 and design spread 2.44e−15. At 65 independent angles the spread rose to 2.96e−6, fixed-reference Gram to .00953020 and curvature–diameter to 10.005723. The four-mark ratio was .20195987 and 70,477,998 true near ordered chords gave finite radius upper estimate .10006675D. This fails the curvature and Gram targets. A separate zero-shear transport on the initial pure arc gauge raised sampled Gram from .01477 to .30513 through its angular scale.

The formal run promotes an independent 98-angle physical curvature grid to the constraints and checks 129 angles and 401 radial levels. Its result is pending. The exact command after the two archived inputs are restored is

```sh
python "$TOPIC_CODE/c9e73f4a_constructive_rayfit.py" warm/source.json warm/shape4.json output/maps --M 32 --factor 4 --nt 109 --nq 65 --nd 3 --nm 11 --steps 10 --trust .00045 --equal --guard --holdout --normal
```


The same fixed world is also audited in its true latitude arclength clock. Writing w=|X_q|, ell=mean(w), f=<X_s,X_q>/w and theta=integral(w)/ell, put y=f-ell*theta_s. Relative to diag(1,ell^2), the full Gram error is [[E-1+y^2-f^2,y],[y,0]]. The code retains the actual E-1, including the held-out residual of the frozen lambda. It calculates y both from analytic G_s and from the true latitude curvature identity y_q=w(alpha-mean_w(alpha)); no spatial differencing of the clock is substituted. Both saved target metrics are independently frozen for the final audit. These are diagnostics, not an assertion that either clock has passed.

Solver19810B SHA256 245a56fb01c7b12da998afc024b2dce2aad0896accf5d05a36865c537646e757; workflow6587B SHA256 6f770bc3eb6341d2a1a47c54792cc2f0d7b564780d7a702f056ebe85ed220918. The saved rays file explicitly labels the initialization-only length as initial_length; the actual final lengths and errors are in the final numerical reports.
