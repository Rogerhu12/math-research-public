# Area normalization of a complete cubic world displacement

Let the two columns of an immersion differential form an orthonormal tangent frame for its induced metric. For an arbitrary spatial $C^1$ displacement, write the tangential part of its new differential as $M$ and its normal part as a row $h^T$. Assume $D=\det M>0$. With $s_1\ge s_2>0$ the singular values of $M$, put $k=s_1/s_2$. At every material point the area multiplier $j$ satisfies

$$
D+\frac{|h|^2}{k(1+\sqrt{1+|h|^2/s_2^2})}
\ \le j\le\ D+\tfrac12 k |h|^2.
$$

Indeed $j^2=\det(M^TM+hh^T)=D^2(1+|M^{-T}h|^2)$. Rationalizing $j-D$ gives the lower bound using $D|M^{-T}h|^2\ge |h|^2/k$ and $|M^{-T}h|^2\le |h|^2/s_2^2$. The upper bound uses $D|M^{-T}h|^2\le k|h|^2$. The two bounds integrate against the original area form. Both equal the exact multiplier whenever the normal row vanishes, even when the tangent determinant changes substantially.

For a fixed displacement times an amplitude $a$, $D=\det(I+aL)=1+a\operatorname{tr}L+a^2\det L$ is a quadratic polynomial with shared spatial moment coefficients for all line-search values. The normal row is $a$ times the original normal velocity derivative. If the integrated bounds are $A_-\le A(a)\le A_+$, the actual equiareal world scaling is enclosed in $[\sqrt{A_*/A_+},\sqrt{A_*/A_-}]$. Exact denominators in the material metric and a positive determinant are required; a sampled quadrature encloses only that quadrature, unless the spatial integrals are separately enclosed.

For an interval of amplitudes with $|a|\le a_0$, put $H=\|D V\|_{\infty,2}$, assuming $q=a_0H<1$. At all material points $s_1\le1+q$, $s_2\ge1-q$, and $|h|/s_2\le q/(1-q)$. Write $P(a)=A+a\int\operatorname{tr}L\,dA+a^2\int\det L\,dA$ and $W=\int|h_1|^2dA$, where $h_1$ is the unit-amplitude normal row. The whole interval consequently satisfies
$$
P(a)+a^2\frac{1-q}{(1+q)(1+\sqrt{1+q^2/(1-q)^2})}W
\le A(a)\le
P(a)+\frac{a^2(1+q)}{2(1-q)}W .
$$
Three spatial integral enclosures, together with the old area and the world derivative bound, serve every dyadic line-search step. Using $q=|a|H$ at evaluation time tightens both ends; their gap is then $O(|a|^3)$ with uniform constants on the trust interval. The explicitly computable second-order coefficient of the true area is $\int\det L\,dA+W/2$. This also handles a field whose linear area derivative vanishes.

For multiple controls the signed tangent determinant integrates to a quadratic $P(c)$ and the integrated normal slope is a positive semidefinite quadratic $W(c)$. In material coordinates $(u,v)$ the linear moment is $\int N\cdot(V_u\times X_v+X_u\times V_v)\,du\,dv$, the tangent quadratic is $\int N\cdot(V_u\times V_v)\,du\,dv$, and the normal quadratic is $\int G^{ij}(N\cdot V_i)(N\cdot V_j)\,dA$. Polarization gives mixed moments. Each integrand needs only the original and displaced first jets.

Write the integrated bounds as $A_-(c),A_+(c)$ with a single fixed trust bound $q$. On every nonzero material direction $v$, true equiareal two-sided spectral constraints follow from the two scalar quadratics
$$
A_*|d(X+V)(v)|^2-(1-\varepsilon)g(v,v)A_+(c)\ge0,\qquad
(1+\varepsilon)g(v,v)A_-(c)-A_*|d(X+V)(v)|^2\ge0.
$$
A polynomial $b+d\cdot c+c^THc$ has a concave lower bound $b+d\cdot c-\||H_-|^{1/2}c\|^2$. Its superlevel set is a rotated second-order cone retaining the value and gradient at zero. Coefficients enclosed by intervals require an additional outward error allowance in each scalar cone. Finite directional exchange imposes sampled directional conditions.

One can retain every tangent direction at a site in a single linear matrix inequality. Stack the two-by-three loading matrices $U_j$ vertically into $\mathcal U$ and let $Z(c)=c\otimes I_2$. Each of the last two matrix residuals has the form $B+D(c)+Z(c)^T K Z(c)$, where the Gram quadratic contributes $\pm A_*\mathcal U\mathcal U^T$ and the area quadratic contributes the appropriate signed Kronecker product of its moment matrix with $g$. If $K_-=-R^TR$ is the negative spectral part, impose
$$
\begin{pmatrix}B+D(c)&Z(c)^T R^T\\ R Z(c)&I\end{pmatrix}\succeq0 .
$$
The Schur complement is a sufficient two-by-two residual for every $v$ at once. This inequality can be evaluated at one candidate by two eigenvalues without storing a discretization of tangent directions. It may be enforced over a selected set of active sites in a proposal. Continuous time and space require separate enclosure.
