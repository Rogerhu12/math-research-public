# A fixed chord inside the Hu screw patch exceeds a path through its missing side

Consider the changed initial Hu shoulder with parameters \((.4,.065,.65)\), longitudinal material coordinate \(-2/5\le s\le2/5\), straight transverse intervals of length \(l=.064\), and shoulder length \(B=2\pi/5\). Its material metric on a shoulder is \(H(u)^2du^2+J_m(u)^2ds^2\). Retain the balanced screw surface at signed pitch \(p=4/5\) on the far side between \(v=l+eB\) and \(v=P-eB\), where \(P=2B+2l\). Permit an arbitrary placement of that entire patch and arbitrary replacement of everything outside it.

For \(e=.46\) the distance between the two material points \((2/5,l+eB)\) and \((-2/5,P-eB)\) on the retained patch exceeds \(1.82130557\). Their distance in the changed initial metric is below \(1.58349887\). Consequently a completion compared to the induced initial metric has relative spectral error greater than \(.32290\). If both endpoint metrics are compared to any common positive tensor, their maximum relative spectral error is greater than \(.13900\). The same test with \(e=.58\) gives the latter error greater than \(.00641\). Every retained far strip whose cut fraction is at most \(.58\) still contains that latter pair.

## The two lengths

Let \(k\) be the initial circular elbow curvature, \(a=.28\), \(d=ka\), \(J=1-kx_0\) the original unmodified meridian radius factor, and \(C=J(B/2)\). In the original shoulder \(J'=k\sin\theta\), where \(\theta\) rises from zero to \(\pi\). The canonical far screw is
\[
 (r\sin(\omega s+V),\,k^{-1}-r\cos(\omega s+V),\,Z+ps),\quad
 r=\sqrt{J^2-p^2}/\omega .
\]
Choose \(Z=V=0\) at the midpoint of the far straight interval. Reflection in that point makes \(Z,V\) odd in the centered transverse coordinate and leaves \(r\) even. The chord is therefore precisely \(2\sqrt{r^2\sin^2(2\omega/5+V)+(Z+2p/5)^2}\), with \(Z,V,r\) evaluated at the first endpoint. This computation uses no pose of the near strip.

The competing material path joins each mark to \(s=0\) at its near seam by letting \(s\) vary linearly with \(u\in[0,eB]\), then crosses the near straight at \(s=0\). Its length is
\[
 l+2\int_0^{eB}\sqrt{H^2+(2J_m/(5eB))^2}\,du .
\]
On the changed interval the two shifted arguments are \(u\pm h\), with \(h=.065(.4B)\sin^2(\pi u/(.4B))\). Their derivatives are positive and sum to two. The triangle inequality in the convex combination of the three meridian tangents gives \(H\le1\). Since \(J\) is nondecreasing, \(J_m(u)\le J(u+.065(.4B))\) for \(u<.4B\), and \(J_m=J\) thereafter.

## Directed integration

The checker evaluates the monotone turning angle and encloses \(J\) by interval integration over 2,000 equal cells. On the middle circular part \(J=C-dc\) with \(c=\cos\theta\). The root \(c_0\) is defined by \(c_0J(J^2-p^2)=dp^2(1-c_0^2)\). The derivative of the left side minus the right side with respect to \(c\) is \((J^2-p^2)(C-4dc)\), positive on the bracket. Its derivative in \(C\) is \(c(3J^2-p^2)\ge0\). This permits directed bisection at the two endpoints of \(C\). With \(D=1+Cc_0/d-2c_0^2=\omega^2/k^2\), the equality \(Z'^2=1-p^2/J^2-J'^2/\omega^2\) has a double zero on the middle part. The checker divides its numerator by \((c-c_0)^2\) analytically and restores the signed factor \(c-c_0\). Past the middle part it uses the negative root. It integrates \(V'=-p\omega Z'/(J^2-p^2)\) on the same cells. All endpoint sine and cosine values use Taylor remainder bounds. The source accepts the cut percentage as its fourth numeric argument.

| Cut \(e\) | Lower bound on chord | Upper bound on material path | Lower bound on error for any common tensor |
|---|---:|---:|---:|
| .46 | 1.82130557 | 1.58349887 | .13900 |
| .52 | 1.88080560 | 1.74240802 | .07628 |
| .55 | 1.90322318 | 1.82460347 | .04216 |
| .58 | 1.92039216 | 1.90811603 | .00641 |

For chord \(b\) and path length \(a_0\), the fixed-initial-metric lower bound is \(b^2/a_0^2-1\). If both ends are within relative error \(\epsilon\) of an arbitrary common \(g\), every path length ratio is at most \(\sqrt{(1+\epsilon)/(1-\epsilon)}\), giving \(\epsilon\ge(b^2-a_0^2)/(b^2+a_0^2)\). Both estimates use only two material positions on the terminal patch and the initial metric along the indicated path. They continue to hold under either sign of rigid placement. A later construction may change the world image of the far mouth or retain a narrower part of it.

[Directed chord and path calculation](../scripts/r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js)
