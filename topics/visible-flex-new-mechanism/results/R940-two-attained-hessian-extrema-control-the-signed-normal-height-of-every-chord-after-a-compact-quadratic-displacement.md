# Two attained Hessian extrema for a compact quadratic displacement

Let $R>0$, let $v$ be a unit vector and set
$
 f(x)=\tfrac12(v\cdot x)^2(1-|x|^2/R^2)_+^5 .
$
Translations of the center preserve the following bounds. In any Euclidean dimension,
$
 A(u_*)I\preceq D^2f(x)\preceq I,\qquad
 A(u)=(1-u)^3(1-27u+66u^2),\qquad u_*=(4-\sqrt5)/11 .
$
Both constants are attained. The lower constant is approximately $-0.966350651424$. It is attained in the radial direction at $x=R\sqrt{u_*}\,v$, and the upper constant in direction $v$ at $x=0$. The result applies to the stated centered fifth-power bump. The displaced-source quadratic with a flat core used to repair the actual middle contact chords has its own transition law.

## Reduction to rational polynomials

Rescale $x$ by $R$. Both the quadratic factor and the two differentiations scale out. Put $u=|x|^2/R^2$ and $s=(v\cdot x/|x|)^2$. Inside the ball use the orthonormal plane spanned by the radial direction and $v$, with the second direction perpendicular to the first. Write
$
 B=(1-u)^5,\quad C=-5u(1-u)^4,\quad D=(1-u)^4(1-11u).
$
The radial entry of the Hessian block is $sA$. The other diagonal entry is $(1-s)B+sC$, and the square of the off-diagonal entry is $s(1-s)D^2$. The eigenvalue on the orthogonal complement of this plane is $sC$. When the two directions coincide these formulas hold by a continuous choice of a transverse axis. In dimension one only the radial entry is used. At the boundary all entries vanish on both sides.

For the upper bound, the two diagonal entries of $I-D^2f$ in the plane are nonnegative, as is its perpendicular entry. The determinant has an exact factor $u$. After division its tensor Bernstein coefficients on $[0,1]^2$ are all at least $1/126$. The exact coefficient checks are specified below.

For the lower bound, first suppose $1/8\le u\le1/5$. On this strip, $-A>0$ and
$
 (-A)(C-A)-D^2>0 .
$
The radial diagonal of $D^2f-AI$ is $-(1-s)A$ and the plane determinant is
$
 (1-s)\left[-A\big((1-s)B+sC-A\big)-sD^2\right].
$
The bracket is affine in $s$. At $s=0$ it is $(-A)(B-A)>0$ and at $s=1$ it is the strictly positive quantity above. This also implies $C>A$, so the other diagonal and the perpendicular entry minus $A$ are nonnegative for the whole range of $s$. Therefore $D^2f\succeq A(u)I$ on the strip. The identity
$
 A'(u)=-30(1-u)^2(1-8u+11u^2)
$
gives the strip minimum $A(u_*)$. On each exterior strip $[0,1/8]$ and $[1/5,1]$ the two diagonal entries and determinant of $D^2f+(47/50)I$, together with the perpendicular entry plus $47/50$, are strictly positive. The comparison $A(u_*)\le A(4/25)<-47/50$ finishes the proof.

The companion script uses exact rational coefficients. For a scalar polynomial $\sum a_{ij}u^i s^j$ of bidegree $(n,m)$ it computes the Bernstein controls
$
 b_{kl}=\sum_{i\le k,\,j\le l}a_{ij}
 \frac{\binom{k}{i}\binom{l}{j}}{\binom ni\binom mj}.
$
On a strip it first makes the affine substitution in $u$. The upper radial diagonal uses two half-width intervals in $u$. The upper transverse entry, upper perpendicular entry, quotient determinant, two middle-strip polynomials and all eight exterior-strip tests each use one unsplit rectangle. The returned certificate lists the smallest rational control for each test.

## Ordered normal balls after a spatial change

Let $\Phi(x)=x+c e f(x)$ for a fixed spatial vector $e$. Assume its line speed $1+c\,e\cdot \nabla f$ is positive. For two surface points $p,q$ with the old unit normal $N$ at $p$, put $d=q-p$, $\delta=f(q)-f(p)$, $g=\nabla f(p)$ and $\alpha=c(e\cdot N)/(1+c e\cdot g)$. The transported unit normal and signed height of the new chord satisfy
$
 N'=\frac{N-\alpha g}{|N-\alpha g|},\qquad
 N'\cdot(\Phi(q)-\Phi(p))
 =\frac{N\cdot d+\alpha(\delta-g\cdot d)}{|N-\alpha g|}.
$
Taylor's integral formula and the two attained constants give a one-sided interval for the same scalar remainder at every ordered pair, including chords meeting the boundary of the support:
$
 \tfrac12 A(u_*)|d|^2\ \le\ \delta-g\cdot d\ \le\ \tfrac12 |d|^2.
$
The squared new chord length is exactly $|d|^2+2c\delta(e\cdot d)+c^2|e|^2\delta^2$. These expressions can be used with either prescribed sign in the radius-$r$ ball criterion. Proving that criterion for a particular film still requires a bound on the actual old chords and normals over the relevant parameter domain. For a non-unit $v$ the Hessian bounds and the Taylor remainder bounds acquire the common factor $|v|^2$.
