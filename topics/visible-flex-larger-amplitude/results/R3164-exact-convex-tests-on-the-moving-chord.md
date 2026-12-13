# R3164. Exact convex tests on the moving chord itself

Use the full original 393 motion $P$ of R3116 with $g_*=F_0^*e$. For two labels on one closed clock interval take the simultaneous position difference $v(t)$ in normalized physical time $0\le t\le1$. It is a vector polynomial of degree at most six. At each separate R3104 height control the R3112 bounded-gradient condition can be imposed **exactly on the curve**, with two scalar second-order cone inequalities and positive semidefinite blocks of sizes seven and six per ordered pair. This includes equality cases. A constant vector working on the whole convex hull as in R3136 is no longer required. No step below chooses heights independently at different material directions.

## An inverse of the chord cost

Use $A,b,C,d$ of R3088 and write $c=b^2/A$. For any real $W$ and any $r\ge0$,
$$
 W\le C(r)
 \quad\Longleftrightarrow\quad
 W+\frac{(W-c)_+^2}{4c}\le\frac A4 r^2 . \tag{1}
$$
For $W\le c$ the original comparison is automatic beyond radius $2b/A$, and below it both sides ask $W\le Ar^2/4$. For $W>c$ the left side of the new inequality is $(W+c)^2/(4c)$. The new lower radius is then $(W+c)/b>2b/A$, as required by the linear branch.

Fix an ordered pair with lower endpoint $l$ and gradient $p$ on the first label and upper endpoint $u$ and gradient $q$ on the second. These variables are constant **for this control**. Impose the single-point constraints of R3112. The ordered comparison at every time is
$$
 W=l-u+\frac{|p|^2+|q|^2}{2A}
 \ \le\ C\big(|v(t)+(p+q)/A|\big).
$$
Using (1) and cancelling squares gives the following exact replacement. Use scalar variables $s,\alpha$, with
$$
 s\ge0,\qquad s\ge W-c,\qquad
 \alpha\ge l-u+\frac{|p-q|^2}{4A}+\frac{s^2}{4c}. \tag{2}
$$
Require
$$
 f(t)=\frac A4 |v(t)|^2+\frac12 v(t)\cdot(p+q)-\alpha \ \ge0
 \qquad (0\le t\le1). \tag{3}
$$
Both nonlinear scalar epigraph inequalities in (2) are rotated cones. Conversely one can take $s=(W-c)_+$ and equality at the lower bound for $\alpha$. Thus the use of quadratic expressions introduces no relaxation. In (3) the entire degree-twelve coefficient list is affine in the unknowns.

Equivalently use the closed convex hull of $(v(t),|v(t)|^2)$ in **four** dimensions. Linear testing on this lifted hull preserves (3). Projecting to the first three coordinates and then squaring can lose the result. For an explicit example let $r=b/A$, $a=2t-1$ and $v(t)=r(ae+(1-a^2)h)$ with orthogonal unit vectors $e,h$. Take zero gradients and singleton heights $\pm3br/32$ with the positive sign first. Then $|v|^2\ge 3r^2/4$ with equality at $a^2=1/2$. The ordered test passes with equality there. The ordinary chord hull contains zero and fails. This example uses the curve of R3136 at a limiting gap.

## The two semidefinite blocks

Write $z_j(t)=(1,t,\ldots,t^j)^T$. Equation (3) is equivalent to coefficient equalities
$$
 f(t)=z_6(t)^T U z_6(t)+t(1-t)z_5(t)^T V z_5(t),\qquad U,V\succeq0. \tag{4}
$$
For completeness, $(1+x^2)^{12}f(x^2/(1+x^2))$ is an even polynomial nonnegative on the real line. It is a sum of two real squares of degree at most twelve before squaring, by taking half of each real root multiplicity and one root of each conjugate pair in a complex factor, with multiplicities. The zero case is immediate. Average the sum at $x,-x$ to split each square into squares of the even and odd parts. The result is a sum of squares of polynomials in $x^2$ of degree at most six and $x^2$ times a sum of squares of polynomials in $x^2$ of degree at most five. Substitute $x^2=t/(1-t)$ and multiply by $(1-t)^{12}$. Clearing each squared denominator gives (4), also at the closed endpoint by polynomial identity. Sufficiency follows directly from (4).

For a fixed candidate use the least choices in (2). Check (3) at both endpoints and the real zeros of its derivative in $(0,1)$, of degree at most eleven. The constant polynomial needs just one check. Each failing real time gives a specific convex inequality in the unknowns. More generally if (3) is tight and $f$ is not identically zero, there can be at most seven distinct contact times. Interior zeros have multiplicity at least two. A second evaluation method takes the Bernstein coefficients of $|v|^2$ before adding the affine part. The least coefficient is a lower bound and actual endpoint values give an upper bound on the minimum. Subdividing only inconclusive subintervals terminates under strict separation. It need not terminate at equality, which (4) includes.

## Material uncertainty and use in the whole movie

Suppose all true chords for a pair of material boxes differ from a known polynomial chord by length at most $\rho$. In (2) replace $l-u$ by $l-u+b\rho$ in both occurrences, including $W$. This suffices by the Lipschitz constant of $C$. A smaller allowance can be used if the shifted radii on every intervening segment have upper bound $R$, by replacing $b$ with $\min(b,AR/2)$ in this charge. The radius bound must hold for all admitted gradients. These charges tend to zero with box diameter. Multiple covering chords may be used, applying (2)–(4) to each with separate auxiliaries. Exactness here is for the original known curves, while the spatial allowance is sufficient.

Use the test separately for every one of the thirteen R3104 controls with the same directional price $9.899\cdot10^{-12}$ as there. Take any real time and evaluate its actual chords. At those fixed chords the original point and ordered-pair inequalities are convex in the heights and vectors, also directly from (2)–(3) at that time. Hence the R3104 Bernstein averages of the endpoint heights and gradients satisfy the simultaneous R3112 inequalities. This argument allows independent auxiliary variables at each control. The remaining directional, normal, inverse-label, time selection and tube steps are exactly as in R3112 and R3136. Full success would give a motion on the same initial marked sphere below $.01$ ppb throughout. No such numerical success is assumed.
