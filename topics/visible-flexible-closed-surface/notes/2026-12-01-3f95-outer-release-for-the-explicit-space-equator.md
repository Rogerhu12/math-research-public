# A necessary release of the lower exterior for the explicit space equator

Keep the R459 explicit space equator with final height amplitude $1/50$ on its original material labels. Take $u=h=\pi/3$. Its height there is $\sigma_{\rm end}/50$, since the rotating material argument is zero and the arclength inverse is anchored at zero. The two points under consideration consist of this labelled equatorial point and the lower 13b exterior point on the same meridian at a specified latitude $v_0$. Only these two positions are prescribed. The conclusion applies when their relative placement is retained under a common rigid motion.

The registered metric on this part of the wall is the complete b11c metric with $E=r_v^2+(5f_v/4)^2+(10B_v^2+C_v^2)/2$. Set $P=\epsilon R^4 p$, $Q=\epsilon R^4\bar p$ for the original R395 ODE. On $[.4,1]$ use $R=28/25$, $\delta=9/200$, $f(v)=v^2-\delta v+2\delta^2/7$, and the outer radial profile from R459. Then
$$
 P'=aQ,\qquad Q'=b(P-Q),\qquad
 a=\frac8r\left(\frac{2 f r'}{(f')^2}-\frac{f r''}{f'}\right),\qquad b=\frac{f'}f .
$$
The exact root imposes $P(1)=0$. The equatorial amplitude $b_{\rm rim}<0$ in R459 supplies $Q(1)=-b_{\rm rim}/[(5/4)f(1)]$. The unknowns in the fixed metric satisfy $B'=-(5/4)f'P$ and $C'=3r'P$. At $v_0$ the lower-world height is $-[5(f(1)-f(v_0))/4+C(v_0)]$, with $C=(rP+8r'(f/f')Q)/3$. The registered 13b radial cap has zero vertical component and the original coorientation interpolation is identically one throughout this calculation. All profiles and evaluated heights refer to the same marked meridian.

The integer script uses steps $d=1/4000$ and rounds all endpoints outwards to a $10^{-32}$ lattice. On each cell take $M=\max(\|a\|_\infty,2\|b\|_\infty)$ and bound the initial supremum of $|P|,|Q|$ at the right endpoint by $W$. The integral equation gives a common cell upper bound $W/(1-dM)$. This bounds the distances of $P,Q$ to their right-end intervals by $d\|a\|_\infty W/(1-dM)$ and $2d\|b\|_\infty W/(1-dM)$ respectively. Substituting the resulting signed boxes into the two equations encloses the next endpoint. The same boxes bound all of $\sqrt E$ on the cell before integration. The script checks positive divisors throughout.

Write $\ell=\int_{v_0}^1\sqrt E\,dv$ and $\Delta z$ for the true vertical separation. If $I\preceq(1+\eta)g$ along the complete meridian, the spatial distance between the two labelled points is at most $\sqrt{1+\eta}\,\ell$. Consequently $\eta\ge(\Delta z/\ell)^2-1$. The following numbers weaken the directed output outwards.

| Lower exterior latitude | Upper target meridian length | Lower vertical separation | Lower relative Gram error |
| ---: | ---: | ---: | ---: |
| .50 | .932714473 | .942217637 | .02048124 |
| .65 | .720368088 | .738608934 | .05128431 |
| .80 | .449612540 | .468268332 | .08470776 |
| .85 | .344697085 | .363904393 | .11454954 |
| .94 | .142746487 | .162602235 | .29754422 |
| .98 | .048406522 | .068366982 | .99473440 |

The $.50$ row already rules out precision refinement with the lower exterior kept through that label and the prescribed equator in that relative pose. A return that allows the lower point to move can change this constraint. Applying the same test at $.40$ gives a negative numerical lower endpoint. The computation there supplies no exclusion. The independent exact R459 annulus theorem concerns only a common sufficiently narrow open neighborhood of the equator. 

Reproduce the integer calculation with `node scripts/3f95_strong_waist_space_rim_chord.cjs`. Its source commit is `0c34cc8ae0eec12ca5f1e6b5af34147349e2329f`.
