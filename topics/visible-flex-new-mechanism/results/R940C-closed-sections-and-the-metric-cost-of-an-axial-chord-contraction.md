# Closed horizontal sections bound the Gram error of an axial spatial displacement

Let $X$ be a $C^2$ immersion of a compact connected surface without boundary and let $h=X^*\delta$. Fix a unit vector $e$ and $s=e\cdot X$. At one phase consider the physical map
$$
Y=X+U(s),\qquad U'(s)=(k(s)-1)e+a(s),\qquad a(s)\perp e,\quad k(s)>0,
$$
with $U$ continuously differentiable on the height interval. The ambient map has positive axial derivative $k$. In the unit-speed construction $k^2+|a|^2=1$ on that interval. These hypotheses describe the pure axial part of the [labelled chord construction](R940B11-an-ambient-motion-carrying-labelled-positions-and-preserving-their-spatial-two-jets.md).

## A point on every regular section

For a regular height $s_0$, let $\gamma(s_0)=\min_{s=s_0}|\nabla_h s|$. This number is positive. Write $h'=Y^*\delta$ and let $E=\sup\|h^{-1/2}(h'-h)h^{-1/2}\|_{\rm op}$. There is a material point on the section where the matrix of $h'-h$ in an $h$-orthonormal basis is
$$
\begin{pmatrix}
0& |a|c\\
|a|c & (k^2+|a|^2-1)c^2
\end{pmatrix},
\qquad c=|\nabla_h s|\ge\gamma(s_0).
$$
Indeed, the regular section is a union of closed immersed plane curves. When $a\ne0$, take an extremum, on any one of them, of the plane coordinate perpendicular to $a$. Its unit tangent $T$ can be oriented so $dX(T)=a/|a|$. The other unit tangent is $\nabla_hs/c$, orthogonal to $T$. Thus $ds(T)=0$, $ds(\nabla_hs/c)=c$ and $a\cdot dX(\nabla_hs/c)=0$. Substitution in $dY=dX+U'ds$ gives the displayed matrix. If $a=0$, use any point and its unit level tangent.

Putting $A=k^2+|a|^2-1$, the following bound results by taking the two eigenvalues and using monotonicity in $c$:
$$
 E\ \ge\ \tfrac12\left(|A|\gamma^2+\sqrt{A^2\gamma^4+4|a|^2\gamma^2}\right).
$$
In particular $|a|\gamma\le E$ and $|A|\gamma^2\le E$. If the input $h$ already differs from a prescribed $g$ by relative error $\epsilon<1$ and the output has error $\eta$ against that same $g$, then $E\le(\epsilon+\eta)/(1-\epsilon)$. This follows by evaluating both tensor differences on an arbitrary tangent and using $h\ge(1-\epsilon)g$.

## An integrated bound through critical heights

On an interval $I=[s_1,s_2]$ of attained heights, set $\gamma=0$ at critical values and interpret the minima in the formulas below as $1$ there. The function $s\mapsto\min_{s(p)=s}|\nabla_hs(p)|$ is lower semicontinuous by compactness. The critical values have measure zero by the $C^2$ case of Sard's theorem, applied in surface charts. [Sard, Theorem 7.2](https://doi.org/10.1090/S0002-9904-1942-07811-6)

For each regular value, positivity of $k$ and the pointwise result give
$$
 (1-k)_+\le\min\{1,(E+E^2)/\gamma^2\}.
$$
Indeed $1-k\le 1-k^2$ when $k\le1$, and $1-k^2\le |A|+|a|^2$. If two source labels lie on one line parallel to $e$ at the endpoint heights, their initial distance is $|I|$. The distance between their images is at least their projected separation $\int_I k\,ds$. Hence their fractional loss of chord length is at most
$$
 \frac{1}{|I|}\int_I\min\{1,(E+E^2)/\gamma(s)^2\}\,ds .
$$
This tends to zero for a fixed donor and fixed axis as $E\to0$, by dominated convergence. No uniform bound for the second derivatives of the axial motion is needed. In the exact case the pointwise matrix also gives $a=0$ and $k=1$ at every regular height. Continuity gives a translation on the entire attained interval.

There is a stronger conclusion for unit-speed fibres. Here $|a|\le1$ and $|U'|=\sqrt{2(1-k)}\le\sqrt{2}|a|$. Let $J$ be the entire donor height interval. Choose a height halfway through the accumulated upper bound on $|U'|$ and subtract the translation at that height. The pointwise identity alignment then gives
$$
 \inf_{Q\in O(3),\,b\in\mathbb R^3}\sup_p |Y(p)-QX(p)-b|
 \le\frac{1}{\sqrt2}\int_J\min\{1,E/\gamma(s)\}\,ds .
$$
The right side again tends to zero. For a round donor of radius $R$, the height gradient is $\sqrt{1-((s-s_{\rm center})/R)^2}$ and the right side is at most $\pi R E/\sqrt2$. For a fixed positive chord shortening or a fixed positive aligned displacement, these inequalities give a positive Gram-error threshold within the stated axial families.

## Spatial directions used in the shell computation

The two material coordinates supply additional derivatives absent from the preceding calculation. On the actual material sphere one may take
$$
 Y=X+U(s,\beta)+\sum_{j,k,\ell} b_j(s)t_k(\beta)Y_\ell(n)\,c_{jk\ell},
 \qquad c_{jk\ell}\in\mathbb R^3.
$$
Here $n$ is the true sphere coordinate and $Y_\ell$ can be coordinate and quadratic polynomials of $n$. Terms involving $dY_\ell$ change the horizontal tangent itself. Choosing $b_j$ to vanish at the two terminal heights preserves the prescribed terminal positions while leaving derivatives free. The time functions may include $\sin\beta$ to vary the first physical velocity. This larger family requires its own actual three Gram entries, curvature and ordered ball comparisons. The positive axial derivative continues to describe its axial submap. Each phase and material correspondence of a moving donor must be identified separately when applying these bounds.
