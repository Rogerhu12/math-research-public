# Two moving sides give a whole twist with both integrals fixed

**Proved, including interval continuation.** Keep $H=2.54,b=1.01$ in the [rounded twisted shell](./R940-the-exact-parallel-volume-and-area-cost-of-twisting-the-two-rigid-ends.md) and allow the half-width $a$ and core depth $k$ to vary. There are even real analytic $a(r),k(r)$ throughout $[-.19,.19]$, with
$$
   (a(.19),k(.19))=(2.22,1.10),\quad 2.21<a<2.77,\quad .54<k<1.11,
$$
such that **both the total area and the integrated sum of principal curvatures are constant**. The normal tube throughout has radius at least $1.01$. The top axial line and both upper end origins remain exactly as in the earlier reference. The actual $C^{1,1}$ shells have these invariants before any smoothing. This construction changes the macroscopic shape, including the size of the end rectangles. No fixed metric on the whole wall is asserted.

### Two regular equations

In the notation of the parallel volume formula solve
$$
              (A,J)(r,a,k)=(A,J)(.19,2.22,1.10).
$$
Here $A$ is the core area, $J$ the linear coefficient of its outward parallel area and $B=b+k$. Since the distance $b$ is fixed, these two equalities are equivalent to the stated invariants. Put
$$
       \alpha(p)=\arccos\!\left(\frac{-r^2ap}{f(a)f(p)}\right).
$$
Use the derivatives
$$
\begin{aligned}
 A_a&=4k+8H f(a),& A_k&=4a+4H f(B),\\
 J_a&=4\pi+4H\sum_{p=-b,B}\left(\frac{r^2a}{L(p)}\alpha(p)-h(p)\right),&
 J_k&=2\pi+4H\left(\frac{r^2B}{L(B)}\alpha(B)-h(a)\right).
\end{aligned}
$$
Indeed $\sin\alpha(p)=L(p)/(f(a)f(p))$ and $L(p)\partial_a\alpha(p)=p h'(a)$. This cancels the derivative of the face term $-p h(a)$, and the $p$ derivative is symmetric. The core projection estimate uses $\lambda+\lambda^2\sqrt{a^2+B^2}<.319$ in this box. Therefore $1/\kappa-b>b$, proving the asserted uniform tube.

### Reproduction and verification of the whole branch

Run [the self-contained interval script](../scripts/r940_twisted_box_with_two_integrals.js) with Node or another binary64 JavaScript engine. It requires no external data. For $j=0,\ldots,4095$ use the closed intervals $.19[j,j+1]/4096$. In each interval choose a point $z$ of the $(a,k)$ plane by six Newton predictions at the approximate midpoint. This predictor and the proposed preconditioning matrix $C$ are just binary numbers. Their accuracy is not assumed.

Write $F$ for the two differences above and $\Delta=1/128$. On the square of radius $\Delta$ in maximum norm the script encloses $F(r,z)$ and the full derivative $F_{a,k}$, verifies $\det C<0$ and $\det F_{a,k}<-95$, and bounds for each row $i$
$$
         \|I-CF_{a,k}\|_\infty<.25,\qquad
         |(CF(r,z))_i|+\Delta\sum_j |(I-CF_{a,k})_{ij}|<.48\Delta .
$$
For the second expression it checks each row separately using that row's residual and absolute derivative sum. Thus $x\mapsto x-CF(r,x)$ is a contraction mapping the closed square into its interior, and the unique zero of $F$ in it lies within $.48\Delta$ of $z$. The largest computed row sum was below .01630, largest absolute center correction below .000759 and the smallest lower bound on the negative determinant above 110.11. Consecutive predictors differ by less than $\Delta/3$. At a shared endpoint the first root is inside the second square, proving equality by uniqueness. The prescribed starting data lie inside the last square. The analytic implicit function theorem gives a single analytic branch, even across zero by uniqueness and the even equations. The code also checks $|r|a<.426$.

All interval endpoints for sums, products and quotients use outward padding of $(1+\max(|l|,|u|))2^{-48}$ around the rounded extreme values. This covers binary64 rounding of the operations and padding, including underflow. The positive square root endpoints are tested by interval squaring. Use $3.14159265358979<\pi<3.14159265358980$. The integral $I(x)$ is $x$ times the integrated binomial series in $(rx)^2$, $h(x)$ is $r^2x$ times the series of $\arctan t/t$ in $t^2=(rx)^2$, and $\alpha$ uses the arcsine series with the sign shown in the formula. Each series has coefficients bounded in magnitude by one and is evaluated through index 29 with interval coefficients. The script checks argument magnitude below .24 in each polynomial, so the tail is bounded by $.24^{30}/.76<10^{-17}$. No numerical quadrature is used.

At two interior parameters smaller squares of radius $10^{-7}$ certified by the same inequalities lie inside the corresponding branch squares. They give
$$
\begin{array}{c|cc}
 r&a&k\\ \hline
 0&(2.75796264,2.75796285)&(.55753154,.55753175)\\
 .185&(2.24415862,2.24415883)&(1.07252919,1.07252940).
\end{array}
$$
The two increments in width and depth have opposite signs. The changes preserve the central axis height and the fixed distance scale used in the thin-strip construction.
