# A registered low-curvature shoulder excludes the intermediate waist, and a new waist passes the same meridian's constant-sector curvature budget

Use the [fixed compact meridian](R938-a-small-round-polar-metric-with-a-physical-two-axis-bridge-of-common-length.md). Up to $t=.1$ let $p=1+.07t^4$; on the next segment set $L=.38,\ x=(t-.1)/L,\ S(x)=35x^4-84x^5+70x^6-20x^7$,
$
 v=p'=a+(.15-a)S(x),\qquad a=.28t^3 .
$
Here $p\ge1,\ v$ is increasing, and $p''>0$ on the interior because $a<.15$ and $S'(x)=140x^3(1-x)^3$. The first subsequent flat interval has $v=.15$. Retain all the original material data after this interval, including the complete small polar disk and its actual rigid placement.

## The $R=.32,\ b=.16$ physical entrance fails the curvature bound

Write $b$ for the lower constant circumferential waist curvature. In a region where the true negative-curvature Cauchy solution still has the constant low data, put
$
 pl=\sqrt{b^2-v^2},\qquad m=0,\qquad n=-p''/\sqrt{b^2-v^2}.
$
These formulas satisfy Gauss and both Codazzi equations and agree with the low-curvature waist at $t=0$. The two characteristics of this solution have angular speeds $\pm\sqrt{p''/p}/\sqrt{b^2-v^2}$. The smooth Fuchs entrance with constant data on an angular interval agrees with it in the domain swept by the inward-running characteristics from the endpoints. This is the constant-sector finite-propagation result for the true waist; after any positive time with $p''>0$, ordinary local uniqueness in its strictly hyperbolic characteristic domain propagates the equality. No claim of uniqueness among arbitrary weak continuations of continuous second forms across $p''=0$ is needed here.

The one-sided loss of angular half-width up to $t$ is at most
$
 \int_0^t\frac{\sqrt{p''/p}}{\sqrt{b^2-(p')^2}}\,dt
 \le\frac{\sqrt{t\,p'(t)}}{\sqrt{b^2-p'(t)^2}},
$
by Cauchy–Schwarz, $p\ge1$, monotonicity of $p'$, and $p'(0)=0$. At $x=3/8$, $t=97/400$. Direct substitution gives $0<v<.05$, $p''>.69$: the second term $(.15-a)140(15/64)^3/.38$ alone exceeds .69. With $b=.16$ the lost half-width is therefore less than .73. The true low plateau has half-width $\theta_L/b-.04>1.08$, with $\theta_L=34\pi/593$. The center of that plateau genuinely attains $|n|>.69/.16>4.31$.

There is a separate diameter bound at the waist. The true horizontal semiaxis $a_{\rm w}$ is bounded below by $R+(b^{-1}-R)\sin\theta_L-(R^{-1}-b)\epsilon^2/2>1.35$, with $R=.32,\epsilon=.04$, by [the exact smoothing estimate](R938-a-marked-quarter-turn-on-the-same-compact-metric-forces-macroscopic-motion-whenever-the-body-is-thick.md). Thus $D>2.70$. The target requires every actual principal magnitude to be at most $10/D<3.71$. This strictly excludes every extension containing this registered smooth shoulder as its physical initial piece. The conditional marked-chord estimate for the intermediate waist remains true.

## The replacement physical waist

Take
$
 R=299/1000,\qquad b=11/40,\qquad k_H=1/R,\qquad \epsilon=1/25 .
$
As in the previous waist, the quarter arclengths are $R(\pi/2-\theta)$ and $\theta/b$, now with $\theta=b(1-R)\pi/[2(1-bR)]=7711\pi/73422$. Smooth by the same even normalized bump, and keep the complete material $p$ above. The change is exclusively in the physical boundary curve. Its low constant arcs have full lengths $2\theta/b-2\epsilon>2.31>\pi/2$. For the nonnegative decreasing half-kernel, $\mathbb E V^2\le\epsilon^2/3$. Indeed the covariance of $v^2$ and its decreasing density on the uniform half interval is nonpositive, as follows by integrating $(v^2-w^2)(h(v)-h(w))\le0$. By the exact one-kink integral and the four marked diameter labels,
$
 \delta_{\rm mat}\ge a_{\rm w}-b_{\rm w}\ge
 (b^{-1}-R)(\sin\theta+\cos\theta-1)-(R^{-1}-b)\epsilon^2/3
 > .899>3R=.897 .
$
For the rational comparison, $x=.3299<\theta<.3301<\pi/4$ and $\sin\theta+\cos\theta-1\ge x-x^2/2-x^3/6+x^4/24-x^6/720$ by the alternating trigonometric series. Dropping the last two terms still gives a bound above .8977, which suffices for the executable check. The bounds on $\theta$ follow from $333/106<\pi<355/113$. The open high-curvature cylinder gives $\operatorname{reach}\le R$; any full body satisfying the required thickness therefore has $D\le2.99$ and the quarter material shift is macroscopic on its own diameter.

The same meridian now admits the following necessary physical curvature budget on **every surviving constant sector**. The larger possible magnitude of $n$ at a fixed time occurs in the low sector. To prove it is below $1/R$, check
$
 (p')^2+R^2(p'')^2<b^2 .
$
The entrance $0\le t\le.1$ has $p'\le.00028,\ p''\le.0084$. On each subinterval $[\alpha,\beta]$ in the next table put $x_c=\operatorname{clip}(.5,\alpha,\beta)$. With $a(z)=.28(.1+.38z)^3$, true upper bounds for the velocity and acceleration are
$
 V=a(\beta)+(.15-a(\beta))S(\beta),\qquad
 Q=.84(.1+.38\beta)^2(1-S(\alpha))+(.15-a(\alpha))S'(x_c)/.38 .
$
The first expression uses the increasing velocity; the second separately bounds two nonnegative terms by monotonicity and the one maximum of $S'$. The decimal entries below are outward rational bounds; at the last endpoint $V=.150$ exactly.

| $x$ | $V$ upper | $Q$ upper |
|---|---:|---:|
| $0,.40$ | .049 | .818 |
| $.40,.47$ | .071 | .881 |
| $.47,.50$ | .079 | .872 |
| $.50,.53$ | .0895 | .864 |
| $.53,.56$ | .099 | .850 |
| $.56,.60$ | .111 | .818 |
| $.60,.70$ | .135 | .751 |
| $.70,1$ | .150 | .495 |

Each row gives $V^2+(.299Q)^2<(.275)^2$. All comparisons are rational; the corresponding direct position runner also computes the exact, unrounded row slack. The first subsequent flat interval has $p''=0,\ v=.15<b$. For any constant initial curvature $k_*\in[b,1/R]$, the circumferential principal magnitude is $\sqrt{k_*^2-v^2}/p\le1/R$. Consequently these constant sectors avoid the earlier strict curvature contradiction. The mixed angular transition sectors and their mutual and global normal separations must still be checked on a true full-surface candidate.

This input reuses the exact same metric and far-end data, including its independently recovered polar and flat portions. The old $b=.30,R=.32$ lower shoulder is only a numerical starting shape. Replacing the true waist curve $\gamma_0$ by $\gamma_1$ in the [closed Hermite representation](R938-a-fixed-width-physical-two-jet-polar-join-and-an-integrated-Gauss-bound-for-the-whole-material-Gram.md) adds $\gamma_1-\gamma_0$ to its raw bridge and $(1-h_0)(\gamma_1-\gamma_0)$ in the fixed join, because all higher radial waist derivatives are unchanged. The single placed disk is retained. Direct Cartesian corrections may vary throughout $0<t<B$ with zero two-jets at $0,B$; they need not retain any incorrect old shoulder trace. No closed embedded isometric realization, distinct-image deformation or all-time reach bound follows from the constant-sector test.

## Subsequent obstruction for the unchanged full input

The constant-sector tests above pass, but [the complete signed mirror-meridian bound](R938-the-true-compact-mirror-waist-cannot-reach-its-small-spindle-with-the-original-long-negative-turn.md) excludes a thick closed two-mirror realization on this same full meridian with the original spindle placement box. This later proof uses the entire $K<0$ prefix and the remaining geodesic length; it applies even if the first $0.10$ is free and does not assume uniqueness of a Cauchy problem. Thus this physical waist is useful for macro-motion and local curvature design, but the unchanged full input is excluded. Altering the negative prefix or the actual polar placement requires a new complete signed-direction check.
