# Moving a U bend along a tube of fixed section costs more than 2000 ppm

**Proved.** A straight leg cannot turn into the following U bend with a fixed material metric, even allowing arbitrary new labels around the section. The obstruction also works for sections with long flat sides. It uses the whole annular metric and does not require curvature control of the correspondence or a tube estimate.

Suppose two material annuli are matched by a diffeomorphism taking their initial boundary circles to one another as **sets**. Use axial and perimeter arclength coordinates $(s,y)$ on the first and $(S,Y)$ on the second, both angular periods $P\le12.8$. Length units are fixed. Require the following.

* The first annulus starts with a flat part $0\le s\le 5$ carrying $ds^2+dy^2$.
* The second carries $f(S,Y)^2 dS^2+dY^2$ with $f\ge1/2$ and $\int_0^P f(S,Y)\,dY=P$ at every station. It extends beyond $4.2$.
* For some perimeter coordinate $Y_*$ and **every** $|Y-Y_*|\le.37$ on the perimeter circle, $f\ge1$ on $[0,.2]$ and $f\ge1.30$ on $[.2,4.2]$.

Then no common comparison metric has relative squared-speed error at most $.002$ for both. Both angular orientations and arbitrary shifts at the initial boundary are allowed.

## Whole-ring and axial estimates

Otherwise the correspondence and inverse have speeds at most
$$
       k=\sqrt{1.002/.998}<1.00201,\qquad
       e=\sqrt{k^2-1}<.06332.
$$
Reverse the source angular coordinate if necessary. Write $Y$ as a degree-one lift. Its perimeter derivative has mean one. Since
$$
                   f^2 S_y^2+Y_y^2\le k^2 ,
$$
we get $\|fS_y\|_2\le e$, where the measure in the norm is perimeter probability at fixed $s$. Therefore $\operatorname{osc}_y S(s,y)\le Pe$, using $f\ge1/2$ and half of total variation on a circle. The area of the image of $[0,s]$ times the circle is at least $Ps/k^2$ and at most $P\max_y S(s,y)$ since the image lies between the initial boundary and that maximum. The last fact also follows because $S$ has no interior critical points. In particular
$$
                  \min_y S(5,y)\ge 5/k^2-Pe>4.16 .                    \tag{1}
$$

Secondly, $Y-y$ has oscillation at most $P(k-1)$ by integration of $Y_y-1\le k-1$ in the positive direction. Let $\alpha(s)$ denote its mean. In the orthonormal coordinates the positive determinant matrix
$$
                   \begin{pmatrix} f S_s & f S_y\\Y_s&Y_y\end{pmatrix}
$$
has both singular values in $[k^{-1},k]$. The sum of squares of the difference of its diagonal entries and the sum of its off-diagonal entries is the squared singular value difference, by expanding the determinant. Thus
$$
 |\alpha'|\le e+k-1/k,\qquad
 |Y(s,y)-y-\alpha(0)|\le P(k-1)+5(e+k-1/k)<.37.
$$
Take the generator with $y=Y_*-\alpha(0)$ modulo $P$. Its target length is at most $5k<5.011$. By (1) it passes through every station up to $4.16$ while staying inside the stated perimeter window. Integrating $f|S_s|$ along it gives a lower bound $.2+1.30(4.16-.2)>5.34$. This proves the assertion without requiring monotonicity of the generator.

## Application to round tubes and those with planar sides

Take a planar unit-speed spine with nonnegative curvature $\kappa$ at most $1/2.05$. In its normal plane transport a fixed cross section by the planar frame, with arclength perimeter coordinates $(c(Y),d(Y))$ measured along the outer normal of the turn and the fixed binormal. Then
$$
                          f=1+\kappa(S)c(Y).
$$
Take mean $c=0$, $|c|\le1.011$, $c(Y_*)\ge1.009$. These data cover a circle of radius $1.01$ and the boundary of the $1.01$ neighborhood of a binormal segment of half length at most $1.6$, with small symmetric smoothing permitted. Indeed $P\le2\pi(1.01)+6.4<12.8$ before smoothing. For $|Y-Y_*|\le.37$, arclength gives $c(Y)\ge.639$. If the initial straight leg has length $5.3$ and the new straight leg length $.1$, followed by a semicircle of radius $2.05$, the hypotheses hold. They persist for smooth transitions which leave the initial five units straight and keep $\kappa\ge .47$ on $[.2,4.2]$ in the new leg. The rest of either spine is unrestricted subject to the stated metric hypotheses. In particular sliding the bend from the middle of two equal legs toward one end fails even if the two caps are rigid with no labels prescribed on either seam except setwise matching. A new design may vary the perimeter, change the longitudinal metric of the first leg, or let the annular cut move on the material.
