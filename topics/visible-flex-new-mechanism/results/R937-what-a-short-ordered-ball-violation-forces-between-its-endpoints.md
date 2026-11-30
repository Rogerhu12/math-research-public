# What a short ordered ball violation forces between its endpoints

Let $X$ be a $C^2$ regular immersion of a compact closed material surface. Choose distinct material points $a,b$, a unit normal $n_a$, and $r>0$. Write $d=X(b)-X(a)$. If
$$
                    |d|^2<2r\,|n_a\cdot d|
$$
and some material path from $a$ to $b$ has physical length $U\le\pi r/2$, then a principal curvature of magnitude strictly greater than $1/r$ occurs within physical distance $U$ of $X(a)$.

Indeed a shortest curve in the induced metric exists on the compact material surface. In local coordinates the metric is $C^1$; the weak Euler–Lagrange equation makes the momentum of an arclength-parametrized minimizer continuously differentiable and hence the curve $C^2$. Its physical unit tangent $T(t)$ along the minimizing segment of length $L\le U$ has derivative equal to the normal curvature vector. If every principal curvature along this segment had magnitude at most $1/r$, the spherical distance between $T(u)$ and $T(v)$ would be at most $|v-u|/r$. Since $T(0)\perp n_a$, the restriction $L\le\pi r/2$ gives
$$
 |n_a\cdot d|\le\int_0^L\sin(t/r)\,dt=r[1-\cos(L/r)].
$$
On the other hand
$$
 |d|^2=\int_0^L\!\!\int_0^L T(u)\cdot T(v)\,du\,dv
 \ge \int_0^L\!\!\int_0^L\cos((v-u)/r)\,du\,dv
 =2r^2[1-\cos(L/r)].
$$
This contradicts the assumed strict violation. The segment is contained in the stated physical ball because its physical arclength from $X(a)$ never exceeds $U$. An upper bound on one explicit path suffices. Identifying the material location of the large curvature further requires an injective local chart or another localization argument.

**A spatial row using the entire interval.** In a single material chart choose an affine parameter path $a+uh$, $0\le u\le1$, ending at $b$. Use a continuous lift for a periodic angle. With $W(u)=X(a+uh)$, put $D(u)=W(u)-W(0)$ and fix the offending orientation $s\in\{-1,1\}$. Taylor's integral identity and $n_a\cdot W'(0)=0$ give
$$
 |D(1)|^2-2sr\,n_a\cdot D(1)
 =2\int_0^1(1-u)\{ |W'|^2+(D-sr n_a)\cdot W''\}\,du .
$$
In particular a violating endpoint pair forces a negative integrand somewhere, and a nonnegative integrand throughout the interval protects the endpoint pair. For a Cartesian shape variation $Z$ at fixed material labels and fixed $r$, the variation of the integrand is
$$
 2W'\cdot Z'+(Z-Z(0)-sr\,\delta n_a)\cdot W''
       +(D-sr n_a)\cdot Z'',
$$
where $\delta n_a$ follows by differentiating $n_a\cdot X_i=0$ and $|n_a|=1$. If a variable required radius is differentiated there is an additional term $-s\,\delta r\, n_a\cdot W''$. These formulas apply to a piecewise analytic $C^2$ chart by integrating across its knots. They use only material derivatives through order two. The strict curvature conclusion above also requires an upper bound on the actual path length for the particular physical shape.
