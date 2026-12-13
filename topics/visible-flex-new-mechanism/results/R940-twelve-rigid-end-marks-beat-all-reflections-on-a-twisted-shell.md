# Twelve rigid end marks beat all reflections on a twisted shell

**Proved.** Take the [rounded box and its constants](./R940-a-rounded-twisted-box-with-true-initial-diameter-and-two-sided-tube.md). Start at $r=-.19$, finish at $r=.185$. There are twelve labels in two rigid end caps giving a marked lower bound above $2.9982$ against the whole Euclidean group. The result tolerates errors. Suppose each endpoint image of another proposed motion is within .002 Hausdorff distance of the corresponding shell, and all twelve labeled points are each within .002 of the prescribed points at each endpoint. Then
$$
       D_0<9.80310,\qquad \delta_{\rm mat}>2.994>.3054D_0,\qquad
       \delta_{\rm E}>.004 .
$$
The endpoint estimates are simultaneous. The result does not require any labeling of the intervening side wall. An isometric $C^2$ realization of the connections is still required.

## Rigid caps

Write $s,t=\pm1$ independently. Based at $x=sa$, $y=tH$, depth $z$, take horizontal normal direction $(su,v)$ in the end frame and axial sign $t$. Choose $\tau=\tan\phi$ and let $l=b/\sqrt{1+\tau^2}$. The actual labels at parameter $r$ are
$$
       \big(Q_{rtH}(sX,Z),\,tY\big),\qquad
       X=a+lu,\quad Z=z+lv,\quad Y=H+l\tau .
$$
Use the following three rows, each contributing four signs.

| row | $z$ | $u$ | $v$ | $\tau$ |
| --- | --- | --- | --- | --- |
| I | $-b$ | 1 | 0 | $wb+.01$ |
| II | $-b$ | 0 | 1 | $wa+.01$ |
| III | $-B$ | 0 | $-1$ | $wa+.01$ |

The chosen horizontal directions are outward box normals. The axial normal inequality is strict for both twists and all intermediate twists, since $\tau>w|av-zu|$. Indeed the axial derivative of the core parametrization has horizontal component $rQ_{rtH}(-z,sa)$, and the inward axial direction must have nonpositive scalar product against the offset direction. The normal cone and tube calculation in the linked proof puts the points on the true shell. For each fixed end all these marks are carried together by the same rotation, with no sliding.

## Two centered comparisons

First use the auxiliary end $r=+.19$. Write $c=\cos(wH)$ and $h=\sin(wH)$. For equal weights on a collection of whole rows let brackets denote their mean and use standard axis order $x,y,z$. The mean of either configuration is $(0,0,c\langle Z\rangle)$. Put
$$
\begin{aligned}
 C&=c^2\langle X^2\rangle-h^2\langle Z^2\rangle,\qquad
 A=\langle Y^2\rangle,\qquad F=h\langle ZY\rangle,\\
 E&=c^2(\langle Z^2\rangle-\langle Z\rangle^2)-h^2\langle X^2\rangle,\qquad
 J=\langle X^2+Z^2+Y^2\rangle-c^2\langle Z\rangle^2.
\end{aligned}
$$
The mean squared radius after centering is $J$. Averaging the products over both signs gives the centered final-times-initial cross moment
$$
               \begin{pmatrix} C&-F&0\\ F&A&0\\0&0&E\end{pmatrix}.
$$
The two singular values of the upper left block in this display are $(T\pm|A-C|)/2$ where $T=\sqrt{(A+C)^2+4F^2}$, since $AC+F^2>0$. They both exceed $|E|$ in the two comparisons below.

For an orthogonal alignment of prescribed determinant $\delta$, the best translation matches the two means. The greatest allowable trace pairing with the cross moment equals $T+\delta E$. To see this use orthogonal bases reducing its upper block to positive diagonal with product of basis determinants positive. In the resulting diagonal problem, the unconstrained maximum uses all three absolute values. If the required determinant differs, the cost is at least twice the smallest singular value. Indeed a determinant-minus-one orthogonal matrix has an eigenvalue $-1$, so the sum of one minus its diagonal entries is at least two, each summand nonnegative. Changing only the last sign attains the bound. Thus the largest individual error is at least
$$
                  \sqrt{2(J-T-\delta E)} .
$$

The entries in this table are within .000002 of their exact values. They follow by direct substitution using the sine and cosine bounds in the linked proof and squaring to bound each positive square root between consecutive multiples of $10^{-9}$.

| rows | $C$ | $A$ | $F$ | $E$ | $J$ | $T$ |
| --- | --- | --- | --- | --- | --- | --- |
| I | 7.865281 | 7.506973 | −1.284252 | −2.219265 | 18.030924 | 15.585359 |
| II and III | 2.872816 | 8.645871 | −2.128754 | .650814 | 16.280669 | 12.280330 |

Use row I for $\delta=1$ and the last two rows for $\delta=-1$. The respective bounds exceed $3.05444$ and $3.04996$. In particular no reflection ambiguity in the first comparison can erase the displacement of the second set of labels.

## Allowable changes

Changing the comparison end from $.19$ to $.185$ moves every mark by at most $.005 H(\sqrt{a^2+B^2}+b)<.05173$. The marked lower bound therefore exceeds $2.9982$, and each .002 perturbation at both ends costs at most another .004 in total. The two true shell diameters differ by more than .01648. The perturbations together cost at most .008 in that difference, and rigid Hausdorff distance bounds half the remaining difference from below. The initial diameter increases by at most .004. This proves the stated margins.