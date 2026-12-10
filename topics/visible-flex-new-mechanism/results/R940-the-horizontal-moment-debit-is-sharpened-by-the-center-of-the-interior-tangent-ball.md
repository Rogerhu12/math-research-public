# A stronger boundary test from the center of the rolling ball

Use the notation and hypotheses of the [rolling height bound](R940-the-interior-rolling-ball-spends-a-positive-amount-of-the-terminal-polar-height-gap-at-every-horizontal-moment.md). Write $D=H-h$, $Q=H/r\ge1$, and set
$$
 c=\min\left(r,\frac{D}{2+\sqrt Q},\frac{2\rho}{1+\sqrt{2Q-1}},\frac{D}{1+d/b}\right).
$$
Then the **same positive measure** gives
$$
 (H-h)S_h-A_h\ \ge\ c(R_1+R_2).
$$
To see this let $Y=X-rN$, so $|Y|\le H-r$, $a=r(1-n)\ge0$, $v=u-a\ge0$ and $Y_3=H-r-v$. Thus $|Y_{\rm hor}|\le\sqrt{2(H-r)v}$. Since $1-n^2\le2a/r$,
$$
 P\le2a+2\sqrt{(Q-1)av}\le(1+\sqrt Q)u
$$
by the larger eigenvalue of the quadratic in $\sqrt a,\sqrt v$.

For $n\le0$, $u\ge r+v$, and
$$
 |X_{\rm hor}|\le r+\sqrt{2(H-r)v}\le\tfrac12(1+\sqrt{2Q-1})(r+v).
$$
This time use the larger eigenvalue of the quadratic in $\sqrt r,\sqrt v$. Since $s\ge\rho|N_{\rm hor}|$, this gives $cP\le us$.

For $n>0$, $Z<h$, the earlier comparison $P\le(1+d/b)s$ suffices. For $Z\ge h$ and $u\ge c$, use $P\le s$. For $u<c$,
$$
 n\ge 1-u/r\ge 1-u/c,\qquad D-u\ge D-c\ge c(1+\sqrt Q).
$$
Hence $(c-u)P\le u(D-u)n$ which is precisely $cP\le us$. Integration proves the assertion.

With the same numerical mouth, $Q=5$, $\rho>.55$, $D>1.215$, $d<.02$, $b=1$, so $c=.275$ is allowed. This requires over 1.0113 against the available .06886. The inequality itself is exact under its hypotheses; the application to the sampled mouth has the same numerical status as before.
