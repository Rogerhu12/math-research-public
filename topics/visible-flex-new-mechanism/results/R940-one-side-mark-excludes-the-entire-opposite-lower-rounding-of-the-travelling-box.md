# One side label excludes a whole opposite lower rounding on the travelling box

**Proved by interval bounds on an explicit route.** In the [travelling box](./R940-a-travelling-twist-on-a-fixed-box-preserves-every-parallel-volume-and-keeps-the-twelve-end-marks.md) use just the positive side label on the positive end, the first of the [seven marks](./R940-seven-labels-suffice-after-releasing-all-eight-upper-and-lower-corner-labels.md). On the negative end consider the **entire** rounding of the lower edge at the initial pose, with coordinates
$$
 x\in[-a,a],\qquad z=-B-b\cos\beta,\qquad
                  y=-H-b\sin\beta,\qquad 0\le\beta\le\pi/2 .
$$
The transverse coordinates use the end frame. Consider taking even one of these feet to the same coordinates in the final end frame. The estimates also apply to formal final points outside a cone, as they use only final Euclidean distances.

Allow $.002$ error at both times on the two labels. For the initial shell allow $.002$ Hausdorff error and require actual reach at least $.97$. Then the common relative Gram price $e$ satisfies
$$
\begin{array}{c|c}
\text{foot} & \text{necessary bound}\\ \hline
\text{any of the above} &e>.0036\\
\beta\le .52 &e>.149\\
x=0,\ \tan\beta=.01 &e>.221 .
\end{array}
$$
In particular the seven-mark choice itself is obstructed, even though it freed the two lower corners of the [short diagonal](./R940-the-lower-diagonal-is-too-short-on-the-initial-box-even-for-a-travelling-twist.md). Any design retaining the initial path geometry and this side label has to move the whole opposite lower rounding relative to that end. The symmetric result follows under simultaneous reversal of the end and side signs.

## A path turning around a longitudinal edge

Take $a=1.74$, $H=2.9$, $b=1.01$, $B=2.26$, $c=\pi/(2H)$ and $\theta(y)=-(.318/c)\sin(cy)$ on the initial core. First undo the arc $\beta$ at cost $b\beta$, then follow the outward offset along the three pieces in this table. Each arrow is affine in core $y$. A row gives transverse core point $(X,Z)$ and the angle $u$ of the transverse component of the chosen normal, in the rotating frame.

| core $y$ | $X$ | $Z$ | $u$ |
| --- | --- | --- | --- |
| $-H$ to $m$ | $x$ to $a$ | $-B$ | $0$ |
| $m$ to $n$ | $a$ | $-B$ | $0$ to $\pi/2$ |
| $n$ to $H$ | $a$ | $-B$ to $-b$ | $\pi/2$ |

At the other end take the arc of angle $\arctan(.325)$ to the required side label. Both end rates are zero at the initial time. For $\lambda=\theta'$, put
$$
 U=\sin u,\quad V=\cos u,\quad v=\lambda(ZU+XV),\quad W=\sqrt{1+v^2}.
$$
The unit normal has transverse components $(U,-V)/W$ and axial component $v/W$. It belongs to the actual outward cone, in particular throughout the middle piece by positive combination of the two conormals. All three pieces therefore give genuine points of the initial boundary by its tube bound. The normal agrees from both sides of each join.

Set $s=b/W$, $\xi=X+sU$, $\zeta=Z-sV$. The squared speed on these pieces is
$$
       (\xi'-\lambda\zeta)^2+(\zeta'+\lambda\xi)^2+(1+bv'/W^3)^2 .
$$
Here $s'=-bvv'/W^3$ and
$$
 v'=\lambda'(ZU+XV)+\lambda\big(Z'U+X'V+u'(ZV-XU)\big).
$$
Write $L(x,\beta)$ for length including both arcs. For the final chord $C(x,\beta)$ use the two coordinates in the statement, rotating $(x,z)$ by $-(.318/c-.01)$ on the negative end. The other final point is the first final triple of the seven-mark proof, enclosed in the slightly wider intervals of the verifier.

## Whole intervals and the prices

Run [the edge verifier](../scripts/r940_lower_edge_to_one_side.js) with Node. Each row uses 128 equal closed intervals in $x$. Each of the three route pieces uses 2048 equal closed subintervals of its own affine parameter, with interval evaluation of the full speed and multiplication of the sum by the piece length in $y$ divided by 2048. Thus there is no quadrature remainder. The table lists strict lower bounds for $C-L$ and $C/L$ at $\pi/2$, and $C/L$ at $.52$.

| $x$ | $m$ | $n$ | gap | ratio | ratio at $.52$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $[-1.74,-.75]$ | .25 | 1.2 | .4174 | 1.0499 | 1.2131 |
| $[-.75,.25]$ | −.45 | .8 | .2856 | 1.0347 | 1.1989 |
| $[.25,1.25]$ | −1.2 | .5 | .1403 | 1.0170 | 1.1782 |
| $[1.25,1.74]$ | −1.95 | .15 | .0668 | 1.0080 | 1.1678 |

The binary interval padding and positive square-root tests are those of the [two-integral verifier](./R940-two-moving-sides-give-a-whole-twist-with-both-integrals-fixed.md). The sine and cosine series through powers 29 and 28 at absolute arguments below 1.58 have remainders below $10^{-17}$, as does arctangent through power 45 below .33. The code adds this much in both directions. All other noninteger constants are padded or given by explicit enclosures. In the separate central test use $m=-.5,n=.8$ and $\tan\beta=.01$. It gives $L<6.655$ and $C>8.364$.

Decreasing $\beta$ by $h$ shortens the initial route by $bh$ and reduces the final chord by at most $bh$. Thus positive lower bounds on the gap and ratios above one remain valid for every smaller angle. In particular the first two numeric columns of bounds cover the whole indicated rounding.

As in the short diagonal proof project onto the actual initial surface after adding the two straight endpoint segments. With $d=.002$, $R=.97$, use
$$
             U=(L+2d)R/(R-d),\qquad Q=C-2d,
              \qquad e\ge (Q^2-U^2)/(Q^2+U^2).
$$
The first two claims follow by $C<10$ and $C>6$ from the axial separation and the chord formula, $L<C-.066$ everywhere and $L<C/1.167$ on the smaller arc. For the gap bound $Q/U$ is smallest at the largest $C$ after substitution, and for the ratio bound it is smallest at the smallest $C$. The last claim uses the two direct central bounds. This establishes the stated obstruction.