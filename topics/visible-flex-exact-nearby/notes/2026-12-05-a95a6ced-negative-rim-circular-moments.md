# Complete negative circular moments of the genuine R407 donor

Use the positive-orientation convention $C_*=-1/v$ and averages over the material period $\pi$. The final R407 true weight is $-v>1.24047084$ and $\|v-\bar v\|_\infty<8.807\,10^{-7}$. Thus the finite quotient $c=-1/\bar v$ has denominator modulus at least $m=1.24047084-8.807\,10^{-7}$, and its physical output differs from the true curvature by at most $8.807\,10^{-7}/(1.24047084m)$.

The [C++ kernel](2026-12-05-a95a6ced-negative-rim-circular-moments.cpp) implements the following normalized quadrature on $N=524288$ nodes:
$$
 S_n=N^{-1}\sum_{i=0}^{N-1}c(r_i)\cos(n\theta_m(r_i))F_M(r_i),
 \qquad r_i=i\pi/N,\quad\theta_m(r)=\int_0^r F_M.
$$
For the physical average $\langle C_*\cos(n\theta)\rangle$, the true versus finite curvature cost is the uniform quotient error above. The cost of replacing $F,\theta$ by $F_M,\theta_m$ in the finite-field integral is at most $c_0\delta F_0+\pi\delta F_0\,n c_0 f_0$, where $c_0=1/m$ and $f_j$ bounds both clocks' raw derivatives.

For the full quadrature put $c_1=W_1(\bar v)/m^2$ and $c_2=W_2(\bar v)/m^2+2W_1(\bar v)^2/m^3$. The complete second derivative of $c\cos(n\theta_m)F_M$ is bounded by
$$
 (c_2+2n c_1 f_0+c_0(n^2f_0^2+nf_1))f_0+
 2(c_1+n c_0 f_0)f_1+c_0f_2.
$$
The normalized composite trapezoid error is $(\pi/N)^2/12$ times this bound. Reusing the initial integrand at the final periodic endpoint costs at most $(\pi/N)c_0n|F_{M,0}-1|f_0$. The verified FFT root table, antiderivative transform, argument bound $.75$, degree-28 trigonometric Taylor evaluation and harmonic recurrence are those of the previous [material-angle endpoint proof](2026-12-05-a95a6ced-negative-rim-48-comparison.md). Here each transform is single-field, and with $e=81\epsilon_L(1+\log_2N)^2(1+W_0(\bar v)+f_0)$ the [outward program](2026-12-05-a95a6ced-negative-rim-circular-moments.py) charges the argument, reciprocal, successive powers and sum errors directly. The final $2\cdot10^{-10}$ reserve also covers the conversions to binary64.

A native run compiled the C++ with C++17, optimization level 3, fast math disabled, and floating contraction off, then invoked the Python driver with the R407 rim, the shared library and maximum harmonic index $16$. It checked the exact original rim archive SHA-256 $3369677831517a6198f641d8a94821e3070d085e9cd56d88dda7f0604f16687d$. Its outward numerical return was

| Physical frequency $n$ | Lower normalized moment | Upper normalized moment |
|---:|---:|---:|
| 0 | 0.7156625039303428 | 0.7156636528889737 |
| 2 | -0.04726647973123653 | -0.04726533032148238 |
| 4 | 0.0030799358833203273 | 0.0030810858835361703 |
| 6 | -0.0013795994482283464 | -0.0013784487182123685 |
| 8 | -0.006975855052762761 | -0.006974703453608197 |
| 10 | 0.0018667787742315187 | 0.0018679313818631181 |
| 12 | -0.0012463493751359354 | -0.0012451956196888497 |
| 14 | -0.002881786888334245 | -0.0028806318457332224 |
| 16 | 0.0012564198534029502 | 0.0012575763224963602 |
| 18 | -0.0011736445275066943 | -0.0011724864925824461 |
| 20 | -0.0014972468729492472 | -0.0014960871328557107 |
| 22 | 0.0008689667989465042 | 0.0008701283835477798 |
| 24 | -0.0010649963990798852 | -0.00106383283063242 |
| 26 | -0.0008034806695368366 | -0.0008023149779047317 |
| 28 | 0.0005956872970825025 | 0.0005968552512376979 |
| 30 | -0.0009424664374840942 | -0.0009412960814673579 |
| 32 | -0.00040552279449648137 | -0.00040434989727975356 |
