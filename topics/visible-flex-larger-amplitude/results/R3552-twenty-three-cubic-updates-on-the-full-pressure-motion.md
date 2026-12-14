# R3552. Twenty-three exterior pressure arcs admit cubic motion updates

Keep R3532 and its fixed initial position. On
$$
 20,23,30,31,32,33,34,35,38,39,42,44,45,47,48,49,50,52,53,54,56,57,59
$$
one may add the following physical field independently on every arc, retaining embedding, reach above $.3307$ and the R3532 diameter and displacement bounds. Use the arc coordinate before compression, so all frozen joins are unchanged.

For $0\le t\le4$ in quarter-arc units take five values $y_j$. Put $y_0=y_4=0$. At $j=1,2,3$ use the corresponding rows at clock index $i+j/4$ of [49210688376](https://github.com/Rogerhu12/math-research-public/actions/runs/49210688376), in the physical convention of R3516. Each row is a displacement on top of the affine motion increment of R3532. Interpolate the **physical** fields either linearly on the four intervals or by the cubic spline with no third derivative jump at 1 and 3. Convex combinations of these two laws and zero with continuous scalar weights are also allowed.

Indeed with $\Delta$ the forward difference, put $a=\Delta^4y_0/4$. The spline is
$$
 y_0+t\Delta y_0+\binom{t}{2}\Delta^2y_0+
 \binom{t}{3}(\Delta^3y_0-a)+a(t-2)_+^3 .
$$
The last summand has fourth difference $4a$, and at 3 it cancels the subtraction of $a$. These facts prove the five values. On a unit interval the two inner Bernstein controls are the endpoint values plus one third of the left derivative or minus one third of the right derivative respectively. Include the R3532 affine field in each control by taking it at the corresponding third point.

[49215108489](https://github.com/Rogerhu12/math-research-public/actions/runs/49215108489) applies R3516 with R3532's improved base margins, taking the maximum over all these controls before charging. The derivative weights from the displayed formula are rationals with denominator dividing six. Use twice the largest original endpoint position allowance plus twice the sum of the three new allowances weighted by absolute coefficients. The factor two covers the additional products, rational weight conversion and four additions by the absolute mass estimate of R3516. All affected strips retain more than $.00000733$ signed margin. The resulting total position and first derivative increments on the listed arcs are below $6.986\cdot10^{-9},9.729\cdot10^{-7},2.970\cdot10^{-7}$. Thus the same support comparison works. Arc 61 is omitted. Its corresponding absolute test did not pass. The all-time metric prices of these updates still require separate tests.

SHA-256 of the four sets of interior rows and the sign transfer

    90498f10e946c506be2d19f7e8a017dabd158ef36b295e864802b6aff2a6fdbc
    fd18ba623f2ab3efc76c05d016cf5b05d02bd13bbaa6924042e1425e01977c03
    e1d6cb682df1fe1e384343f33910c1ab71b08d55645e14b1bf57147a54fd6b9f
    81e1128212785ba469c32eccb04f1cdf32890b147c00ce78f7d0d07fef852e10
    d703c77b4bd2d29a2c691cec0ed6a82b2707aafc0b83cb51e2ec1ae02efdca76
