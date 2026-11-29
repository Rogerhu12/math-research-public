# R934 supplement. A two-circle Dirichlet energy bound for the same frozen bridge

**Proved.** The two hard boundaries in R934 supply a second necessary test of the *same* target, using their entire marked spatial curves. It applies to a single realization, including the initial phase of the proposed closed family. Neither global convexity nor an extension theorem for a minimal surface is used.

## Coordinates and measured traces

Use R934's registered positive $E,B,C$, $D=\sqrt C$ and $m=\sqrt{E-B^2/C}$. On one annulus put $z=\int m/D\,dt$, $\alpha=\theta+\int B/C\,dt$ with both constants zero at the waist. Write $Z$ for the terminal $z$ and $b_0$ for the terminal accumulated angle. Then $g=D^2(dz^2+d\alpha^2)$. Denote the actual Cartesian waist and folded-port embeddings as functions of their original angles by $U(\theta)$ and $V(\theta)$. At $z=Z$ the trace is $V(\alpha-b_0)$. These data include all three spatial coordinates and their actual relative placement.

Let $a>0$ and $b$ be bounded piecewise smooth functions of $z$ with $a$ bounded away from zero, and set $c=(1+b^2)/a$. For any physical $X$ whose metric satisfies $h\le (1+\eta)g$, positivity of the matrix with rows $(a,b),(b,c)$ gives
$$
\frac1{2\pi}\int \{a|X_z|^2+2b X_z\cdot X_\alpha+c|X_\alpha|^2\}\,d\alpha\,dz
\le (1+\eta)\int_0^Z (a+c)D^2\,dz=:K.
$$
This uses the upper quadratic-form inequality alone. It holds for every admissible $a,b$.

## Exact minimum from both spatial circles

Set $u=\int_0^z a^{-1}\,dz$, $v=\alpha-\int_0^z b/a\,dz$. Write $H$ and $s$ for the terminal values of those two integrals, respectively. With $X(z,\alpha)=Y(u,v)$, completing the square gives $a|X_z+(b/a)X_\alpha|^2+a^{-1}|X_\alpha|^2$. Changing variables gives exactly $(2\pi)^{-1}\int(|Y_u|^2+|Y_v|^2)\,dv\,du$. At the boundaries the traces of $Y$ are $U(v)$ and $V(v+s-b_0)$. In particular no independent rotation or translation of either supplied boundary is permitted.

Expand both traces in the real orthonormal basis $1,\sqrt2\cos(nv),\sqrt2\sin(nv)$ for $dv/(2\pi)$. Let $U_0,V_0$ be their three-dimensional means. Let $U_n,V_n$ each concatenate the two three-dimensional coefficients at frequency $n$ of these precisely paired traces. For an integer $N\ge0$ define
$$
H_N=\frac{|V_0-U_0|^2}{H}
+\sum_{n=1}^N\frac n2
\bigg(\tanh\frac{nH}2\,|U_n+V_n|^2
+\coth\frac{nH}2\,|V_n-U_n|^2\bigg).
$$
Then $H_N\le K$ is necessary for each $N$ and for each $a,b$. For the zero mode the linear interpolant minimizes the one-dimensional Dirichlet integral. For $n>0$ the scalar Euler equation is $w''=n^2w$. The minimum with the two prescribed values equals $[ww']_0^H$. Decomposing the boundary values into their mean and half-difference gives the displayed tanh and coth terms. The orthogonal remainder has nonnegative energy. Summing separately over the Cartesian components proves the inequality. A strictly positive lower bound for $H_N-K$ is sufficient for rejection even when $\eta=10^{-6}$ and the higher modes are unavailable. With the complete smooth traces the limit gives the exact unconstrained Dirichlet minimum. No surface attaining that minimum is asserted to meet a Gram or reach constraint.

## How the estimate guides actual shape corrections

The unrestricted minimizing vector map is the linear interpolation of the means plus the harmonic interpolant for each nonzero mode. At level $u$, the latter uses coefficients $\sinh(n(H-u))/\sinh(nH)$ and $\sinh(nu)/\sinh(nH)$ on the two respective traces. Its difference from the current physical map supplies a three-dimensional fitting direction. A finite fit in R934's Cartesian correction basis shares all prescribed material end jets by construction. Each final trial must be read back in the original registered space against the same target, all three Gram components, the complete shell and the two signs of the physical ball bounds. The harmonic map is a guide; an immersion, the specified second traces and the complete closed-surface geometry are additional requirements.

For any admissible realization the squared Dirichlet norm of its difference from the *full* harmonic vector map is at most $K-H_\infty$. This follows by integration by parts against their zero-trace difference. It quantifies how tightly the measured full-circle boundary data constrain even an unconstrained interpolation when the target has little excess energy.
