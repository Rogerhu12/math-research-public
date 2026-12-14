# A short projected tangent path excludes every isometric complement of the majority disk

**Proved.** The [majority-area disk](R940-one-exact-moving-disk-covers-more-than-half-the-initial-thick-sphere-and-ends-inside-a-negative-curvature-annulus.md) is an actual moving part of a thick closed sphere. Its two equatorial marks alone, with their terminal tangent planes, rule out every isometric completion at the required reach. The obstruction even survives a common relative tensor tolerance of $.01$. The initial and terminal complements, the material metric and the initial diameter are all free. The estimate needs neither rotational nor reflection symmetry of the completion. It uses a path through the two-sided tube that the direct short-chord test misses.

## A projection estimate from tangent planes

Let $\Sigma$ be a closed embedded $C^2$ surface of reach at least $R$. If $x\in\Sigma$ and $e$ is a unit tangent vector at $x$, then
$$
             \operatorname{dist}(x+te,\Sigma)
                     \le \sqrt{R^2+t^2}-R,\qquad t\ge0.                     \tag{1}
$$
Indeed the two open balls of radius $R$ centered at $x\pm R\nu_x$ lie on opposite sides of the surface. The point $x+te$ is at distance $\sqrt{R^2+t^2}-R$ from each ball. Depending on its side, a segment to points of the opposite ball must cross $\Sigma$. Taking an infimum proves (1). Equivalently, apply both bounds for the one-Lipschitz signed distance at the two centers, where its values are $\pm R$.

On the open tube the nearest projection has differential norm at most $R/(R-\operatorname{dist}(\cdot,\Sigma))$. To see this, the two tangent balls bound both principal curvatures in absolute value by $1/R$, and the tangential eigenvalues of the derivative of the normal offset by signed distance $h$ are $1+h\kappa_i$. Inverting that derivative in the two tangential directions and killing the normal direction proves the bound.

Thus if $p,q\in\Sigma$ and a point $z$ belongs to both affine tangent planes, with $|p-z|,|q-z|<\sqrt3 R$, then
$$
 \begin{aligned}
  d_\Sigma(p,q)&\le F_R(|p-z|)+F_R(|q-z|),\\
        F_R(l)&=\int_0^l\frac{R}{2R-\sqrt{R^2+t^2}}\,dt.                   \tag{2}
 \end{aligned}
$$
Project the two segments to their common projected endpoint. They lie strictly inside the tube by (1). This applies also when $|p-q|>2R$. The integrand is increasing in $t$ and decreasing in $R$. For calculation, $t=R\sinh u$ gives
$$
         F_R(l)=R\left(
          \frac4{\sqrt3}\operatorname{artanh}
            \frac{\sqrt3\,l}{R+\sqrt{R^2+l^2}}
                     -\operatorname{arsinh}(l/R)\right).
$$

## The two marks give a contradiction even with variable initial diameter

Use only the initial chord $c_0$ and the terminal equatorial points and planes of
$$
      (a\cos(s/a),a\sin(s/a),0),\qquad s=\pm2.045,\qquad a=.74 .
$$
Their horizontal circular tangents lie in the two tangent planes. They meet on the horizontal axis. Both segment lengths are $l$. Elementary bounds give
$$
             c_0=2\sin(2.045)>1.779,\qquad
          l=.74\tan(\pi-2.045/.74)<.294 .                                  \tag{3}
$$
For instance substitute $3.14159265<\pi<3.14159266$, use the alternating sine sums through degree 7 below and 9 above on $[0,1.1]$, and the cosine sum through degree 6 below. These statements only concern the fixed two marks up to independent rigid registrations.

The true initial diameter satisfies $D_0\ge c_0$. Already $R=.177$ is therefore below the required terminal reach $D_0/10$, and $.294<\sqrt3 R$. Directly from (2),
$$
               d_{\mathrm{term}}(p,q)\le 2F_{.177}(.294)<1.750 .             \tag{4}
$$
Here is a rational check of the last strict bound. Divide $[0,.294]$ into sixteen equal pieces. Upper bounds for the increasing integrand at the right endpoints, in thousandths, are
$$
 \begin{gathered}
 1006,\ 1022,\ 1050,\ 1091,\ 1146,\ 1217,\ 1310,\ 1429,\\
 1584,\ 1791,\ 2075,\ 2485,\ 3122,\ 4241,\ 6696,\ 16343.
 \end{gathered}
$$
For each entry $b_j$ these follow simply by squaring
$\sqrt{177^2+(294j/16)^2}<354-177000/b_j$. Twice the upper sum is $1.749594$.

Suppose a common static positive definite material metric $g$ had relative errors at most $\epsilon$ at both times, as quadratic forms in all directions. The initial length of the material pullback of any terminal path is at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$ times its terminal length. Its endpoints impose the initial lower bound $c_0$, so (3) and (4) require
$$
           1.779 < 1.750\sqrt{(1+\epsilon)/(1-\epsilon)} .
$$
This fails for $\epsilon\le .01$, in particular at one ppm. The obstruction uses only the initial chord and terminal marked tangent data. It survives sufficiently small perturbations of those data because the two terminal planes are transverse, their nearby intersection lines admit points near $z$, and all the bounds have strict slack.

The initial part of the majority-disk construction has an even larger diameter lower bound than (3). Redesigning the complementary material metric or the length of the negative annulus cannot repair the given data. A new construction with changed endpoint data must check the path through the tube in addition to direct short chords.
