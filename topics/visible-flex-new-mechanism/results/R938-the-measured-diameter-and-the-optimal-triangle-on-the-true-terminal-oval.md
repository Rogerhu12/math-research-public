# A diameter witness and an optimized angular test on the terminal R938 oval

Let the reference be one of the rotational inverse surfaces with the straight inlet, continued from a unit waist to the reflected cap. Write \(D\) for the full initial diameter. A witnessed chord of length \(d_0\ge2\) gives \(B=10/d_0\). In a terminal realization of reach at least \(D/10\), both principal curvatures have absolute value at most \(10/D\le B\). For the centrally symmetric references, opposite points to each sampled meridian position \((p,z)\) give the chord \(2\sqrt{p^2+z^2}\). This is a lower bound on \(D\). An upper bound on \(D\) can help prove an initial curvature budget or a normalized displacement guarantee. Substituting that upper bound for \(d_0\) could incorrectly exclude a candidate.

Measure meridian arclength \(t\) from the curved end of the flat inlet with true waist data. Use the sign convention of the [mixed-sign weak Codazzi window](R938-the-three-strict-inverse-inputs-exclude-the-original-planar-terminal-oval.md). At the test station require \(K(t)>0\) and the positive second-form branch there. This holds on a continuous path of oriented second forms from the positive branch of the reference at that station. The preceding shoulder can have either sign of \(K\). Put
\[
 T=\int_0^t |p'(v)|\,dv,\qquad
 X=\int_0^t p(v)\int_v^t p(z)^{-2}\,dz\,dv,\qquad
 a=11/10,\quad b=7/200,\quad C=2b/a,\quad P=4BX/a^2 .
\]
The following is necessary at every such station:
\[
 \boxed{\displaystyle {pK\over B}-BT-\tfrac12\bigl(P+C+\sqrt{P(P+2C)}\bigr)\ \le\ 0.}                 \tag{1}
\]
No polar matching assumption enters this inequality.

## The marked oval and its full family of triangle widths

Choose the least-curved short-axis point of the specified final oval. For \(x\) the material arclength from this point in either direction and \(\theta\) the change of its normal angle, the [actual support radius](R938-released-three-dimensional-caps-with-the-original-pole-to-seam-distance-and-area-form.md) gives
\[
 {dx\over d\theta}=.24+
 {c_e b^2\over(\sin^2\theta+b^2\cos^2\theta)^{3/2}}
 \ge {a b^2\over(\theta^2+b^2)^{3/2}} .
\]
Here the true semiaxis factor \(c_e>a\) is the same one used in the [original triangle proof](R938-a-weak-positive-curvature-window-at-the-true-straight-oval.md). The quadrant spans arclength \(\pi/2>a\). Integration and inversion yield \(x\ge a\theta/\sqrt{\theta^2+b^2}\) and \(\theta(x)\le b x/\sqrt{a^2-x^2}\) for \(0\le x<a\).

For \(\varphi=(1-|x|/\omega)_+\), \(0<\omega<a\), its mass is \(\omega\), its second derivative has total variation \(4/\omega\), and symmetry with one integration by parts gives
\[
 {1\over\omega}\int\varphi\kappa_w
 ={2\over\omega^2}\int_0^\omega\theta(x)\,dx
 \le {2b\over a+\sqrt{a^2-\omega^2}} .
\]
The integrated Codazzi equations of the mixed-sign window now give
\[
 {pK\over B}\le BT+{2b\over a+\sqrt{a^2-\omega^2}}+{4BX\over\omega^2}.                            \tag{2}
\]
Indeed \(l\ge K/B\) on the positive branch at the station. Before that station \(|n|\le B\) bounds the first meridional term by \(BT\) and its twice-integrated angular term by \(4BX/\omega^2\). The weak equations allow the triangle by smooth periodic approximation, or directly by integration against its finite second-derivative measure.

Set \(h=1-\sqrt{1-\omega^2/a^2}\in(0,1)\). The last two terms of (2) become \((C+P/h)/(2-h)\). For \(P>0\), its derivative has the sign of \(Ch^2+2Ph-2P\), so there is one minimum at \(h=2P/(P+\sqrt{P(P+2C)})\). The value there is \(P/h^2\), giving (1). For \(P=0\) take \(h\downarrow0\). The minimization is exact for the displayed explicit upper envelope of the true triangle integral. The actual support radius, or angular tests of a different shape, could improve it.

## What the stored fourth accepted state already implies

At the previously used width \(.60\) and curvature bound 5, put
\[
 L=pK/5,\quad c=.040625,\quad G=5T+20X/.60^2,\quad W_5=L-c-G .
\]
Writing \(\tau=d_0/2\), retaining the old angular constant and using the witnessed diameter gives
\[
 W_D=\tau L-c-G/\tau
     =\tau W_5+(\tau-1)c+(\tau-1/\tau)G .
\]
At \(\omega=.60\), the new angular bound is \( .07/(1.10+\sqrt{.85})<.0347\). Thus the left side of (1) is at least \(W_D+c-.0347\), which is at least \(\tau W_5+(\tau-1)c+.005925\). This comparison uses only \(G\ge0,\tau\ge1\); for \(K\le0\) the new excess is already nonpositive.

In the [archived four-step experiment](https://github.com/Rogerhu12/math-research-public/actions/runs/47032923346/job/144001929601), the fourth accepted state, file `accepted-zero-3.npz`, SHA-256 `21f755ab0b6653ed22d521e5f805391327bd731123ff2e7789b74cd77e001713`, reported \(d_0>2.378\) and \(\max W_5>.00022\). The rejected full third predictor reported \(d_0>2.378\) and \(\max W_5>-.00114\). At their old maximizing stations the same **stored floating readings** therefore imply, respectively, new excess greater than \(.0138\) and \(.0121\). For example evaluate the last bound with \(\tau=1.189\); it increases with \(\tau\) for both quoted \(W_5\). The [archived summary](https://github.com/Rogerhu12/math-research-public/actions/runs/47032923346) has SHA-256 `305ef8aa55dff9e9b0651ab90b88e4f32041e38e068a34e2612a992e2857fb7f`. This comparison requires no new integration. Turning those individual values into certified exclusions requires error enclosures for the chord and the physical fields. Formula (1) itself is an exact necessary condition for the specified terminal belt, branch and target reach.
