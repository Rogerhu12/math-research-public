# The sharp price of using only two-time tangent tests for a whole registered motion

**Proved.** Let $H_i$ be a compact family of real positive definite $2\times2$ forms on one tangent plane. Write $p$ for the best lower bound using just one material line at two times,
$$
              p=\max_{i,j,v\ne0}
                   \frac{H_i[v]-H_j[v]}{H_i[v]+H_j[v]} .
$$
Write $e$ for the least relative spectral error with respect to an arbitrary single positive definite comparison tensor. Then the sharp, dimension-specific bound is
$$
       p\le e\le
       \tanh\left(2b-\operatorname{arsinh}\frac{\sinh b}{\sqrt2}\right),
              \qquad b=\operatorname{artanh}p .                    \tag{1}
$$
Both ends are attained at each $0\le p<1$, even allowing the family to be connected. Thus for registered surface motions a maximum two-time error of **0.773459 ppm** over all points, directions and time pairs suffices for a smooth common metric with error strictly below **one ppm**. This is a sufficient check with a sharp conversion function. In the remaining range up to one ppm use the [six determinants](./R940-eliminating-every-tangent-direction-from-the-common-metric-test-and-recovering-the-center.md) for exact separation. The new bound avoids quadruples in the sufficient test.

## Scale and shape

For the general matrix center problem see Cyrus Mostajeran, Christian Grussler and Rodolphe Sepulchre, [Geometric Matrix Midranges](https://doi.org/10.1137/19M1273475) (2020). We use the scale and hyperbolic shape decomposition of the [positive mixture proof](./R940-positive-mixtures-of-real-time-sections-can-realize-the-optimal-common-relative-gram-tolerance-on-a-compact-material-surface.md). In detail, write $H=e^a X$ with $\det X=1$. Thompson distance is the maximum absolute log generalized eigenvalue, so is $|a-a'|+d(X,X')$ where
$$
                   \cosh d(X,X')=\tfrac12\operatorname{tr}(X^{-1}X').
$$
Thus $d$ is the hyperbolic distance. Indeed, writing
$$
           J(u)=\begin{pmatrix}u_1&u_2\\u_2&-u_1\end{pmatrix},
 \qquad X=\cosh r\,I+\sinh r\,J(u),\qquad |u|=1,
$$
one has $d(I,X)=r$ and the hyperbolic cosine law with angle between the two unit vectors $u$. This also realizes the positive forms of determinant one as the upper sheet of the unit hyperboloid.

The diameter is $D=2b$ by the definition of $p$, while the optimal radius is $R=\operatorname{artanh}e$. In fact $(1-e)g\le H_i\le(1+e)g$ is precisely containment in the radius $R$ ball about $\sqrt{1-e^2}g$. Use congruence to put an optimal center at $I$. We assume $D>0$.

If $R=D/2$ the assertion follows at once. Otherwise the [exact four-direction dual](./R938-four-tangent-directions-determine-the-obstruction-to-any-common-material-metric.md) gives two upper and two lower rays with alternating order on the projector circle. For clarity, attainment also follows by taking limits in the unit-ray four-entry tests, retaining their balanced moments and common total mass. A degeneration to a shared ray or coinciding chords would give only $R=D/2$. In the centered coordinates normalize the weighted columns again to unit lengths by incorporating squared norms into the weights and normalizing the two equal masses together.

Each upper ray is an eigenvector of its form with eigenvalue $e^R$ and each lower ray one with eigenvalue $e^{-R}$, since every summand of the balanced optimal test must attain the corresponding order bound. If $w$ is a unit material ray let its circle vector be $(w_1^2-w_2^2,2w_1w_2)$. Thus the four forms in scale and shape coordinates have the form
$$
       (R-r_i,\ \exp(r_i J(u_i))) \quad (i=1,2),
 \qquad (-R+s_j,\ \exp(-s_j J(v_j))) \quad (j=1,2),                 \tag{2}
$$
where $u_1,v_1,u_2,v_2$ alternate on the unit circle and $r_i,s_j\in[0,R]$. This includes zero radial lengths, and the minus sign on the second shape corresponds to its lower eigenvector.

## Bounding the radius

Let $\alpha$ be the smallest cyclic gap among the four unit vectors, so $0<\alpha\le\pi/2$. The angle in $[0,\pi]$ between the $u$ vectors, and likewise between the $v$ vectors, is at least $2\alpha$. In each same-sign pair extend the shorter hyperbolic radius to the longer. The distance added is the difference of radial lengths, exactly paid by the scale term of the original distance. If the longer length is $r$, the distance of the equal-length shapes is at least $2\operatorname{arsinh}(\sinh r\sin\alpha)$ by the cosine law. Hence all four radial lengths are at most
$$
                 h=\operatorname{arsinh}\frac{\sinh(D/2)}{\sin\alpha}.
$$

Take the adjacent opposite signs at gap $\alpha$ and call their radial lengths $r,s$. The angle between their **shape** directions is $\pi-\alpha$. Put $c=\cos(\alpha/2)$. The shape distance has hyperbolic cosine
$$
        c^2\cosh(r+s)+(1-c^2)\cosh(r-s)
                     \ \ge\ 1+2c^2\sinh^2((r+s)/2).
$$
Including the nonnegative scale difference $2R-r-s$ gives
$$
 R\le D/2+ (r+s)/2-\operatorname{arsinh}(c\sinh((r+s)/2))
       \le D/2+h-\operatorname{arsinh}(c\sinh h).
$$
The last inequality uses that $x-\operatorname{arsinh}(c\sinh x)$ is increasing for $x\ge0$, by differentiation.

Substitute $y=\sinh(D/2)/\sin\alpha$. The excess term is $\operatorname{arsinh}y-\operatorname{arsinh}(cy)$. Its derivative in $\alpha$ equals
$$
 \frac{y}{\sqrt{1+c^2y^2}}\left[
   \tfrac12\sin(\alpha/2)-
      \cot\alpha\left(\frac{\sqrt{1+c^2 y^2}}{\sqrt{1+y^2}}-c\right)
                              \right]\ \ge\ 0 .
$$
Indeed the parenthesis is at most $1-c$, and
$\cot\alpha(1-c)\le\tfrac12\sin(\alpha/2)$, since $\tan(\alpha/4)\cot\alpha\le1/2$ on this interval. Take $\alpha=\pi/2$. This proves
$$
                 R\le D-\operatorname{arsinh}\frac{\sinh(D/2)}{\sqrt2},
$$
as claimed.

## Attainment and application

For any $D>0$, take the four points (2) with $u_i=\pm(1,0)$, $v_j=\pm(0,1)$, every radial length $D/2$, and $R$ equal to the last upper bound. Both same-sign distances are $D$. All four cross distances are
$$
             2R-D+2\operatorname{arsinh}\frac{\sinh(D/2)}{\sqrt2}=D .
$$
All four points have distance $R$ to the identity. The two upper projector vectors with equal masses balance the two lower ones with equal masses. On their actual eigenvectors the upper value is $e^R$ and the lower $e^{-R}$. The dual ratio is $\tanh R$, proving sharpness. Two scalar forms of log separation $D$ give the other endpoint. Connecting the examples by straight segments of positive matrices preserves the radius and diameter. Indeed each matrix order bound is convex and the pair bounds $H_i\le e^D H_j$ extend to arbitrary convex mixtures on both sides. This is sharpness for tangent data, with no claim of a global closed isometric realization of the four-point example.

For the numerical threshold, $\operatorname{arsinh}(\sinh b/\sqrt2)\ge b/\sqrt2$ by comparing derivatives, $\tanh x\le x$ for $x\ge0$, and $\operatorname{artanh}p\le p/(1-p^2)$. Thus $p\le 0.773459\cdot10^{-6}$ implies
$$
               e\le(2-1/\sqrt2)p/(1-p^2)<10^{-6}.
$$
On a compact material surface with continuous Gram family the strict margin gives a smooth global metric via the partition argument of the four-direction proof. For the active five-pose design this gives a specific optimization target just in terms of pair eigenvalues, below the [measured single-line obstruction of the eighth physical layer](./R940-five-complete-poses-at-2-898-ppm-and-a-strict-decrease-below-both-preceding-levels.md). When the two-time check is too large for this conversion, retaining (1) of the determinant proof avoids the worst-case loss.
