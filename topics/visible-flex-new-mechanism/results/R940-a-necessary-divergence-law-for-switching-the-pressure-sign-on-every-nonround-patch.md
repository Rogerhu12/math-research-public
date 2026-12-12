# A necessary divergence law for switching the pressure sign on every nonround patch

**Proved.** Use the [quadratic graph estimate](./R940-a-necessary-quadratic-scale-budget-for-focal-defects-using-a-moving-graph-average.md) with $K_{l+1}=2^{K_l^{20}}$. Let $m$ be the density of the absolutely continuous part of the **sum** of the two base pressures with respect to induced area. Let $K$ be the actual Gaussian curvature. On a material disk $U$ away from the mirrors and finite net, put
$$
           f=m(k^2+K),\qquad k=1/R .
$$
If $U$ is not a patch of a single radius $R$ sphere, then on a relatively compact subset of $U$,
$$
                 \int \frac{1}{f\sqrt{\log(e+1/f)}}\,dA=\infty .    \tag{1}
$$
At zero use $+\infty$. Thus even local integrability of the reciprocal product would force roundness. This does not assume the absence of singular pressure or any regularity of the sign sets. For example where $K$ stays uniformly above $-k^2$, a positive lower bound for total pressure density rules out every nonround disk.

## Cost of crossing

If $f=0$ on positive area the assertion follows immediately. Otherwise $m>0$ and $K>-k^2$ a.e. By [saturation](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md) there is a unique sign $s(p)\in\{-1,1\}$ for which $S(p)$ has eigenvalue $-s(p)k$, allowing the value twice. By directional calibration the entire area density at $p$ has that contact sign. If $s(y)\ne s(p)$, the least eigenvalue of $k I+s(p) S(y)$ is exactly $(k^2+K(y))/k$. Use the extension of the unit vector by constant chart coordinates. Its length in the metric at $y$ remains bounded below on a compact subchart. On any fixed relatively compact coordinate subdisk $V$ write $d\lambda_h=1_{\{|p-y|<h\}}dp\,dy/(\pi h^2)$ on $V^2$. The graph inequality yields
$$
 \int_{s(p)\ne s(y)} m(p)(k^2+K(y))\,d\lambda_h\le C L h^2 ,
 \qquad L=K_l^{3/4},\quad K_{l+1}^{-1/4}\le h\le K_l^{-1}.
$$
We discarded only nonnegative contributions. Interchange the two variables and use the arithmetic-geometric mean to obtain
$$
                 \int_{s(p)\ne s(y)}\sqrt{f(p)f(y)}\,d\lambda_h
                                  \le C L h^2 .                    \tag{2}
$$

By the [fixed sign theorem](./R940-one-fixed-signed-principal-curvature-forces-an-open-patch-of-the-charged-peak-to-be-round.md) the sign changes essentially somewhere in $U$. We may choose $V$ with nonconstant sign up to null sets, since local constancy everywhere would give one sign by connectedness. For some $c>0$ and **all** sufficiently small $h$,
$$
                    \lambda_h\{s(p)\ne s(y)\}\ge c h .             \tag{3}
$$
Indeed the distributional gradient of $s$ is nonzero on $V$. Test one component on a fixed compactly supported smooth function with nonzero pairing. The pairing with the derivative of the scale $h$ mollification tends to this same number. Subtract the central value in the differentiated convolution using the zero mean kernel and bound its absolute value in $L^1$ on the support by $C/h$ times the left side of (3).

## The endpoint summation

Let $M(t)=|\{p\in V:f(p)\le t\}|$ in chart area. Equations (2) and (3) show that for a sufficiently large constant $C_0$ independent of $l$,
$$
                         M(C_0 Lh)\ge c h/4 .                     \tag{4}
$$
In fact crossing pairs with both values larger than $C_0Lh$ have measure at most $ch/2$, and the two marginals of $\lambda_h$ are dominated by chart area. Set $t=C_0Lh$ and integrate (4) with weight $t^{-2}/\sqrt{\log(1/t)}$ on this entire block. Its contribution is bounded below by
$$
 \frac{c'}{L}
  \left(\sqrt{\log(K_{l+1}^{1/4}/(C_0 L))}
        -\sqrt{\log(K_l/(C_0 L))}\right)
          \longrightarrow\infty .
$$
The upper endpoint $C_0L/K_l$ tends to zero. By Tonelli the integral over $0<t<e^{-2}$ would be finite if the integral in (1) on $V$ were finite. Indeed for $0<f<e^{-2}$ the inner integral from $f$ to $e^{-2}$ is at most $C/(f\sqrt{\log(1/f)})$ by differentiating the latter expression. This proves (1), with chart and induced area comparable.

The obstruction uses the product of the actual pressure density and the distance of the determinant from the opposite double saturation. It gives no lower bound on that product for general peak spheres.