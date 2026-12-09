# Simultaneous exact transfers for finitely many angular height equations on a short annulus

Let $y=\log r$. On an annulus where the meridian graph has positive slope $w$, the height amplitude $f_j$ of an angular mode $j$ solves
$$
 f_{yy}+(\kappa-1)f_y-j^2\kappa f=0,\qquad
 \kappa=(\log w)_y .
$$
Fix any finite list of distinct integers $j\ge2$, any inner logarithmic radius $y_0$, and smooth positive slope germs for the two ends. Given any matrices in $\prod_j SL(2,\mathbb R)$ in the canonical bases below, all can be realized by a single positive smooth slope on $[y_0,y_0+\varepsilon]$ for every sufficiently small $\varepsilon>0$. The specified germs may be restrictions of positive smooth functions varying smoothly with $\varepsilon$ and bounded away from zero at the shrinking interval. The weak statement with upper bound on the connecting width follows as well. The transfer conclusion does not impose a bound on the physical graph curvature or the meridional length.

## Canonical variables

Put $m=j^2,\ \Lambda_j=m(m-1),\ V_j=e^{-my}f_j$ and
$$
 p_j=w\,e^{(2m-1)(y-y_0)},\qquad Z_j=p_j (V_j)_y .
$$
Substitution gives $(V_j)_y=Z_j/p_j$ and $(Z_j)_y=-\Lambda_j p_j V_j$. The two-variable transfer has determinant one. Conversion from $(V,Z)$ to $(f,f_y)$ is invertible at each endpoint, even at a zero of $f$. In particular any nonzero initial vector can be carried to any prescribed nonzero final vector by a suitable canonical determinant-one matrix. A prescribed scalar transfer in the original variables must of course respect its own Wronskian factor.

## Positive controls and the full product group

Write $E$ and $F$ for the real elementary matrices $e_{12}$ and $e_{21}$, and $H=[E,F]$. In the product group $G=\prod_j SL(2,\mathbb R)$, set $X=(E)_j$, $Y=(-\Lambda_j F)_j$. Consider words using $\exp(tX),\exp(tY)$ with strictly positive parameters, and include the empty word. Their semigroup $S$ is dense in $G$. Indeed Lie's product formula puts $\exp(t(X+Y))$ in its closure for $t\ge0$. In every component $(E-\Lambda_j F)^2=-\Lambda_j I$, so this flow lies in a compact product of conjugate rotation circles. Simultaneous recurrence puts the negative-time flow in the same closure. Applying the product formula to $-(X+Y)+Y$ and $-(X+Y)+X$ yields both inverse generating flows. Their Lie algebra is the full product. In fact $\operatorname{ad}([X,Y])^kX$ has upper coefficient $(-2\Lambda_j)^k$ in component $j$, giving the separate upper generators by Vandermonde interpolation. Bracketing each with $Y$ and then with $Y$ again gives the separate diagonal and lower generators. The connectedness of $G$ proves density.

There exists a positive word with surjective endpoint derivative. In right-translated coordinates the derivative for a new factor is $\operatorname{Ad}_{g}X$ or $\operatorname{Ad}_{g}Y$, where $g$ is the prefix. Appending more factors leaves these previous columns unchanged. The span of the conjugates under $G$ contains $X,Y$ and is invariant under all adjoint actions, hence equals the Lie algebra just computed. After any existing prefix, density permits the addition of fixed positive factors and a new variable factor with derivative outside any existing proper span. Repeat until the endpoint map is a submersion at a word with all lengths positive. Let $O\subset S$ be an open set of regular values obtained by varying the selected lengths near this word. For any $g\in G$, choose $s\in S\cap gO^{-1}$. Thus $g=so$ for some $o\in O$. Prepending the fixed positive word $s$ preserves surjectivity. Every desired target has a finite positive word with a regular preimage.

## Smooth realization in arbitrary short logarithmic width

Use one subinterval of equal length $h$ per factor, in physical time order, reversing the displayed product order when required. On an upper-factor interval put $w=h/t$, and on a lower-factor interval put $w=t/h$. On the rescaled unit interval the generator for the canonical system converges uniformly to $tX$ or $tY$ respectively, since $e^{(2j^2-1)(y-y_0)}=1+O(h)$ for fixed list and fixed word. The same is true after one derivative in each word parameter on a compact set of positive lengths. The genuine transfers therefore converge in $C^1$ with respect to these parameters to the corresponding exponentials.

Insert fixed-length transition intervals of width $h^3$ between slabs, and similarly attach collars of the prescribed endpoint germs. Join $\log w$ with flat smooth cutoffs, retaining the germs on open end intervals. On transitions $w$ and $w^{-1}$ are $O(1/h)$ and their parameter derivatives satisfy the same bound because the logarithmic derivatives are bounded. Thus each transition transfer is $I+O(h^2)$ with parameter derivative $O(h^2)$, irrespective of the possibly large value of $(\log w)_y$. Solve for $h$ so all slabs and the fixed number of thin collars/transitions fill exactly the prescribed width. The full smooth transfer maps converge in $C^1$ to the regular word map. Restrict to a nonsingular set of coordinates at its regular preimage. The inverse function theorem, or degree on a fixed small coordinate ball, shows that for every sufficiently small positive width the target is hit exactly. This argument also allows targets in canonical coordinates converging to the given target as the width goes to zero.

## Consequences for the two actual flat ends

Take the natural nonzero line for each selected mode on a genuine inner flat-end template, evaluated at an ordinary positive-slope cut, and the corresponding lines for the outer template. Apply the construction independently on the two sides of a fixed compact central profile. For modes 2 and 3 one can match the natural lines to two chosen central solutions, including their signs and normalizations if specified. For any prespecified finite list of other modes, one can at the same time send their lines transverse to the natural continuation at the other end. This produces actual smooth compactly joined radial data. It does not transfer the central infinite-line value of the quadratic inner-port pose. The integrals over these new connectors form part of that pose.

A matching that keeps the connector monotone may face an obstruction invisible in endpoint values of $w$. On a zero-free interval the logarithmic mode slope $k=f_y/f$ satisfies
$$
 k'=(j^2-k)\kappa+k(1-k).
$$
At $k=j^2$ its derivative is $-j^2(j^2-1)<0$. Along increasing $y$ a finite slope cannot pass through this value from below. A genuine pole of the logarithmic slope corresponds to a node of the physical height and is admissible in the canonical transfer construction. No quotient by the height is used at a node.

In a family of increasingly narrow connectors the gradient of $w$ may grow without bound. Thickness at a specified radius, the graph diameter, the other infinitely many mode separations and the nonlinear tame inverse all require additional estimates. The long-cut construction with a proved nonzero port and the short-cut finite-mode transfer result apply to different radial profiles. The short-cut theorem supplies no common metric motion at the requested amplitude on its own.

[Two-mode radial input and true ends](R940-two-resonant-angular-heights-and-the-quadratic-rigid-pose-of-an-inner-flat-port.md) · [Closed nonlinear problem on the long-cut data](R940-a-two-frequency-annular-height-branch-has-a-truly-tilted-and-displaced-inner-rigid-plate.md)
