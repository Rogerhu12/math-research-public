# Finite physical changes along one fixed spatial direction

Let \(X\) be an oriented \(C^2\) immersion in \(\mathbb R^3\), let \(e\) be one constant unit spatial vector, and let \(Y=X+fe\). The material scalar \(f\) may vary in both coordinates and in physical time. For an affine family of scalar fields all the matrix entries below are affine in the freely chosen coefficients. The direction must be the same at the two points in a moving-pair test. Different finite stages may choose different constant directions after updating the physical surface. The general frozen-connection Cartesian bound is in [the four-dimensional Hermitian Gram formulation](R938-one-four-by-four-hermitian-gram-matrix-controls-the-actual-principal-curvatures-of-a-finite-cartesian-shape-change.md).

In one positively oriented chart put \(P_0=dX\), \(P=dY\) (three rows, two columns), \(n_0=X_1\times X_2\), \(n=Y_1\times Y_2\), \(a_0=|n_0|\), and \(a_{\ell}=n_0\cdot n/a_0\). Choose the consistent chart orientation when the outward sign is required. A strict lower bound \(a_\ell>0\) ensures immersion and fixes orientation. The identity
\[
 n=n_0+f_1(e\times X_2)+f_2(X_1\times e),\qquad n\cdot e=n_0\cdot e
\]
gives exact affine expressions for the unnormalized signed form \(D_{ij}=-n\cdot X_{ij}-(n_0\cdot e)f_{ij}\) and area support \(a_\ell\) (a lower bound for the area density \(|n|\)). In particular, the second form of the actual new map is \(D/|n|\).

## Every principal direction and every ordered chord

Let \(B>0,\ C=a_0 P_0,\ K^TK=C^TC\), with \(K\) a two-by-two square root. At every point impose the two real four-by-four conditions
\[
 \begin{pmatrix}B(C^TP+P^TC)\ \pm D&\sqrt B\,K^T\\
                 \sqrt B\,K&a_\ell\,\mathrm{Id}_2\end{pmatrix}\succeq0 .
 \tag{1}
\]
Then every actual signed principal curvature belongs to \([-B,B]\). Indeed for \(a=|n|\) the square of \(\sqrt a\,P-C/\sqrt a\) gives
\[
 aP^TP\ \succeq C^TP+P^TC-C^TC/a\ \succeq C^TP+P^TC-C^TC/a_\ell .
\]
The last term is exactly the Schur expression used in (1). Both inequalities have equality of the matrix values and their first variations at \(f=0\). This follows from \(C=a_0P_0\) and \(d a_\ell=d a\) there. Thus (1) reproduces the entire physical curvature condition at the parent, including its matrix differential before taking eigenvalues.

For ordered material points \(i,j\) let \(d_0=X_j-X_i,\ d=Y_j-Y_i,\ c=a_{0,i}d_0\). With \(r>0\) impose for each sign
\[
 \begin{pmatrix}2c\cdot d\ \pm 2r\, n_i\cdot d&|c|\\
                 |c|&a_{\ell,i}\end{pmatrix}\succeq0 .
 \tag{2}
\]
Here \(n_i\cdot d=n_i\cdot d_0+(n_{0,i}\cdot e)(f_j-f_i)\) is affine even when both ends move. The same square inequality with the three-vector \(d\) bounds \(|n_i|\,|d|^2\) below by \(2c\cdot d-|c|^2/a_{\ell,i}\), with equality of values and first variations at zero change. Consequently both open tangent balls of radius \(r\) at \(Y_i\) exclude \(Y_j\). For an embedded compact closed surface, imposing (2) at every ordered pair gives a two-sided normal tube for \(|t|<r\). In fact each center \(Y_i+tN_i\) has \(Y_i\) as its unique nearest point for \(|t|<r\), by expanding the squared distance and using (2). Compactness and embeddedness are part of this last statement; a coincident parametrized pair cannot be distinguished by (2). Finite lists of points, Rayleigh rays or chords provide finite optimization conditions.

The ambient extension \(x\mapsto x+eF(x)\) is globally one-to-one and onto if the derivative along every \(e\)-line is strictly positive after adding the identity, and displacement is bounded. Projection perpendicular to \(e\) fixes each such line, where the map is proper and strictly increasing. If the derivative is bounded below by a positive constant and the data are \(C^2\), this is a \(C^2\) diffeomorphism. This allows an already embedded compact closed parent to retain embedding separately from the ball inequalities. Two-sided curvature and ball conditions for the entire physical time interval require the corresponding pointwise conditions for every time.

## Metric, diameter and area

Put \(H=P_0^T(\mathrm{Id}_3-ee^T)P_0,\ \ell=P^T e\). The true metric is \(H+\ell\ell^T\). The upper bound by a prescribed \(U\) is exactly the affine Schur condition with upper-left block \(U-H\), off-diagonal \(\ell\), and lower-right 1. For a prescribed lower bound \(L\), diagonalize \(L-H\). If its eigenvalues are \(k>0,-b<0\), its complete feasible set is the union of the two second-order cones
\[
 \pm\ell_1\ \ge\sqrt{k+(k/b)\ell_2^2}.
\]
This follows by expanding the principal determinant in that eigenbasis. A continuous family satisfying the bound stays on one sheet on any interval where \(k,b>0\) and the leading eigenvector is continuously oriented. If both eigenvalues are nonpositive the lower bound is automatic. Two positive eigenvalues are impossible. For \(k>0\) and second eigenvalue zero one needs \(\ell_2=0,\ |\ell_1|\ge\sqrt k\). These cases apply to a fixed actual initial metric or to another separately specified tensor. Common material coordinates must be used in both operands.

Each diameter inequality \(|d|\le D_*\) fixes an interval for \(e\cdot d\) because the perpendicular component of \(d\) is fixed. The actual area is \(\int|n|\,du\), a convex functional of the scalar field when the chart measure is fixed. Its tangent lower bound is \(\int a_\ell\,du\). Both the area and its exact first variation include the full angular dependence of \(f\).

For vertical \(e\), one class of such material fields is furnished by an ambient height conversion. Let \(W_j(x,y)\ge0\) sum to one, and let \(B_i(z)\ge0\) form a subpartition with compact support between the two hard collars. Write \(J_i(z)=\int_{-\infty}^z B_i,\ m_i=J_i(+\infty)\). The map
\[
 z_{\rm new}=z+\sum_{ij}W_j(x,y)c_{ij}J_i(z)
\]
has vertical derivative at least \(\min(1,1+\min c_{ij})\). If \(\sum_i m_i c_{ij}=d\) for every \(j\), it is the identity below the free region and the same rigid translation by \(d e\) above it. Two different horizontal weights can change the physical height of different points of one old horizontal section. All ambient jets of this field, and hence (1) and (2), remain affine in its coefficients. This construction supplies genuine spatial variables whenever the shape and auxiliary tests for the resulting common-reference movie require them.

## A height speed common to all angles

For a purely vertical map \(z_{\rm new}=F(z)\), write \(y=1/F'(z)^2>0\), \(t=P_0^Te,\ b=(N_0\cdot e)^2,\ a=1-b,\ s(y)=\sqrt{a+b y}\), with \(N_0=n_0/a_0\), and let \(I=P_0^TP_0,\ II=-N_0\cdot d^2X\). The exact curvature conditions become
\[
 \pm\left[y\,II+\tfrac12(N_0\cdot e)y' tt^T\right]
 \preceq B\left[y s(y)(I-tt^T)+s(y)tt^T\right].
 \tag{3}
\]
Indeed the new unit normal is the normalized inverse-transpose image of \(N_0\), with normalization \(s(y)\). The pulled-back second form is \((II-(N_0\cdot e)\,(\log F')'tt^T)/s(y)\). Multiplying the resulting form inequalities by \(y s(y)>0\) proves (3). For any fixed height speed, (3) is a pair of two-dimensional rank-one pencils in \(y'\); it includes points with vanishing vertical normal or vanishing tangential height gradient.

For \(y\ge y_{\min}>0\), \(y s(y)\) is convex, its second derivative being \(b(4a+3by)/(4s(y)^3)\). Use its affine tangent \(\ell_1\) at the parent value \(y_0\). The tangent \(\ell_2\) of \(s(y)\), reduced by \(w(y-y_0)^2\) with \(w=b^2/[8(a+b y_{\min})^{3/2}]\), is a valid lower bound by Taylor's formula. Since \(I-tt^T\) and \(tt^T\) are positive semidefinite, two affine three-by-three matrices impose sufficient entire finite curvature conditions. Their upper-left blocks are \(B[\ell_1(I-tt^T)+\ell_2tt^T]\) plus and minus the left matrix from (3), their off-diagonal vectors are \(\sqrt{Bw}(y-y_0)t\), and their lower-right entry is 1. At \(y_0\) the lower bound and its derivative coincide with the true right-hand side. A \(C^1\) positive function \(y(z)\) determines the actual height through the integral of \(y^{-1/2}\).

In the same variables the two metric bounds are the affine matrices \(yL\preceq y(I-tt^T)+tt^T\preceq yU\). The actual area scale is \(k=\sqrt{b+(1-b)/y}\), a convex nonincreasing function of \(y\), while its reciprocal is concave nondecreasing. For instance \(k\) is the Euclidean norm of \((\sqrt b,\sqrt{1-b}/\sqrt y)\), and \(1/k\) is the square root of the nonnegative concave function \(y/(by+1-b)\). In the orthonormal material frame along a constant height and its steepest-ascent orthogonal, the Dirichlet energy scales by \(k\) and \(1/k\). Horizontal tangencies have the same unit scale in both directions. These facts apply to fixed test functions; optimizing the true boundary energy still requires its Dirichlet or complementary variational problem.

## Pointwise optimum and a simultaneous fixed-plane lower bound

Fix the material labels and a positive reference tensor \(G\). Set \(P_*=P_0G^{-1/2}\). For any chosen unit \(e\), let \(h_1\ge h_2\) be the eigenvalues of \(P_*^T(\mathrm{Id}-ee^T)P_*\). If the entire scalar derivative \(df\) at this point is free, the minimum possible operator norm of the relative Gram error is exactly \(|h_1-1|\). Indeed the two eigenvalues after adding \(\ell\ell^T\) interlace \(h_1\), and one can increase \(h_2\) to \(h_1\) with a rank-one addition in its eigendirection. If two spatial components in a fixed plane are free, with unit normal \(\nu\), the optimum becomes \(\max(0,\nu^TP_*P_*^T\nu-1)\). The remaining component fixes this one nonzero eigenvalue and both missing row covectors may realize any positive semidefinite two-by-two addition. These optimizers at different points may fail to be material derivatives of a single function.

For finitely many labeled points choose nonnegative weights summing to one. For the two-component case form \(M=\sum_i w_i P_{*,i}P_{*,i}^T\). Every choice of one common plane incurs maximum relative Gram error at least \(\lambda_{\min}(M)-1\). For the one-component case choose any unit material test ray at each retained point (points may be repeated with different rays) and its spatial image \(p_i\) under \(P_{*,i}\). Form \(M=\sum_i w_i(|p_i|^2\mathrm{Id}-p_ip_i^T)\). Since \(|(\mathrm{Id}-ee^T)p_i|^2=e^T(|p_i|^2\mathrm{Id}-p_ip_i^T)e\), the same lower bound holds for every fixed single spatial direction. Both witnesses can be evaluated over rational data without a matrix square root. In the latter case use \(p_ip_i^T=(P_{0,i}v_i)(P_{0,i}v_i)^T/(v_i^TG_i v_i)\) with any nonzero rational material ray \(v_i\); in the former use \(P_{0,i}G_i^{-1}P_{0,i}^T\). A rational positive-definiteness check for \(M-L\mathrm{Id}\) certifies the lower eigenvalue bound \(L\).

Suppose the reference upper perturbation obeys \(G_i^{\rm true}\preceq(1+\eta)^2G_i\), and every retained spatial two-column differential is within \(\delta\) in operator norm after right multiplication by \(G_i^{-1/2}\). With a witness bound \(L>0\), the new guaranteed lower bound for the maximum relative Gram error is \((\max(0,\sqrt L-\delta)/(1+\eta))^2-1\). This follows from the triangle inequality in the weighted sum of squared lengths, first at a fixed normal or fixed displacement direction, and then by minimizing over it. The bounds refer to a single step with those fixed labels and the same spatial subspace at all tested points. A material change, successive different displacement directions, or testing each time with separately chosen subspaces has different quantifiers.

## Simultaneous different directions on disjoint spatial regions

Take finitely many disjoint open spatial balls. Inside ball \(j\) choose one constant unit vector \(e_j\) and any finite span of scalar fields compactly supported in that ball. Each point belongs to at most one active spatial region. The curvature matrices (1) apply with its own direction there. An ambient displacement \(x\mapsto x+e_jF_j(x)\) satisfying \(1+e_j\cdot\nabla F_j>0\) in its ball, extended by the identity, maps this ball onto itself by the line argument above. Thus all such changes can be made simultaneously and preserve embedding. The same argument applies at every time when the regions are disjoint at every time.

A chord between two active regions with respective displacement directions \(e_i,e_j\) generally has a quadratic signed numerator. At a frozen parent write \(\delta n_i=n_i-n_{0,i}\) and \(\delta d=e_j f_j-e_i f_i\). The first-order part \(P=n_{0,i}\cdot d_0+n_{0,i}\cdot\delta d+\delta n_i\cdot d_0\) satisfies exactly
\[
 n_i\cdot d=P+AB,\qquad A=\delta n_i\cdot e_j,\quad B=f_j.
\]
All quantities on the right are affine or products of the two indicated scalars. The source displacement drops out of this product because \(\delta n_i\cdot e_i=0\). With \(\sigma=\pm1,\ \tau>0,\ c=a_{0,i}d_0\), a sufficient finite ordered-ball condition is
\[
 \begin{pmatrix}
 2c\cdot d+\sigma\,2r P& |c|&\sqrt{r/2}(\sqrt{\tau}A-\sigma B/\sqrt{\tau})\\
 |c|&a_{\ell,i}&0\\
 \sqrt{r/2}(\sqrt{\tau}A-\sigma B/\sqrt{\tau})&0&1
 \end{pmatrix}\succeq0.
\]
Its Schur expression is no larger than \(|n_i||d|^2+\sigma\,2r\,n_i\cdot d\) because \(\sigma AB\ge-(\sqrt{\tau}A-\sigma B/\sqrt{\tau})^2/4\). The extra square has zero value and derivative at the parent. For same-direction regions or fixed ends the product vanishes identically and (2) applies directly. This gives finite-magnitude tests at every pair while allowing differently oriented regions to change in the same physical step.

## A compact physical map attaining the optimum at a prescribed point

Let the two singular values of \(P_0G^{-1/2}\) be \(s_1\ge s_2>0\). Over every choice of a single displacement direction and every scalar derivative at the point, the minimum relative metric error is the distance from 1 to \([s_2^2,s_1^2]\). Moreover a compactly supported ambient diffeomorphism attaining it can prescribe an arbitrary symmetric second fundamental form at the same point, with its center fixed.

Indeed, projecting the two columns perpendicular to a direction subtracts a rank-one nonnegative matrix from the parent Gram. Its largest eigenvalue \(h_1\) belongs to \([s_2^2,s_1^2]\) by interlacing. The pointwise bound \(|h_1-1|\) proved above gives necessity. For attainment use \(G\)-orthonormal principal coordinates and write \(P_0=(s_1t_1,s_2t_2)\) with \(t_1,t_2\) orthonormal physical tangents. Let \(N\) be the chosen unit normal and \(c=\min(s_1^2,\max(1,s_2^2))\). Define
\[
 e=\frac{\sqrt{s_1^2-c}\,t_1+\sqrt c\,N}{s_1},\qquad
 \xi=(-\sqrt{s_1^2-c},\;\pm\sqrt{c-s_2^2}).
\]
There is a unique physical \(w\) with \(P_0^Tw=\xi\) and \(w\cdot e=0\), since \(N\cdot e=\sqrt{c}/s_1>0\). Put \(L=\mathrm{Id}_3+ew^T\). Its determinant is one. The perpendicular projections of the columns of \(LP_0\) have Gram \(\operatorname{diag}(c,s_2^2)\), and their \(e\)-components are \((0,\pm\sqrt{c-s_2^2})\). Thus the full new Gram equals \(c\,\mathrm{Id}_2\). One can take \(w\cdot N=(s_1^2-c)/(s_1\sqrt c)\); in particular \(|w|^2=s_1^2/c+c/s_2^2-2\). The two signs give actual alternative spatial maps.

Use the convention \(II=-N\cdot D^2X\). At the center the new unnormalized unit-area normal is \(n=N-(N\cdot e)w\), its length is \(a=c/(s_1s_2)\), and a scalar ambient Hessian \(H\) gives new second form \([II-(N\cdot e)P_0^THP_0]/a\). For any specified form \(B_*\), choose \(H e=0\) and \(P_0^THP_0=(II-aB_*)/(N\cdot e)\). This determines a unique symmetric form on \(e^\perp\) since orthogonal projection along \(e\) is invertible from the tangent plane onto \(e^\perp\). Choosing \(B_*=0\) makes the new two principal curvatures zero at that point. Choosing the actual reference \(II_0\) when \(c=1\) matches its full second form there.

For an explicit compact extension write \(x-X_0=y+ze\), \(y\perp e\). Multiply \(w\cdot y+y^THy/2\) by smooth cutoffs \(\beta(|y|^2/b^2)\gamma(z/d)\), each equal to one near zero, with \(0\le\beta,\gamma\le1\) and supports \(|y|<b,\ |z|<d\). The absolute longitudinal derivative is at most \((b|w|+b^2\|H\|/2)\|\gamma'\|_\infty/d\). Each prescribed ball admits positive \(d\) followed by small enough \(b\) to keep the support strictly inside it and this bound below \(1/2\). The map \(x\mapsto x+e f(x)\) is then a global diffeomorphism fixing the center and the entire exterior. Any finite set of distinct spatial centers away from the marked hard region permits the same simultaneous construction in disjoint balls. On compact parameter intervals with continuously chosen frames and bounded data, uniform dimensions and cutoffs give a continuous \(C^2\) family. Matching finitely many centers leaves the metric, curvature and nonlocal chords between them to be tested on the actual surface.

## Finite full-vector steps with overlapping supports

At one source point choose oriented orthonormal material coordinates for the current first form. Let \(T_1,T_2\) be the parent tangent columns and \(N=T_1\times T_2\). Write \(U_i=\partial_i(Y-X)\), \(n_1=U_1\times T_2+T_1\times U_2\), \(n_2=U_1\times U_2\), \(n=N+n_1+n_2\), and \(\ell=N\cdot n\). The two vectors \(U_i\) are independent three-dimensional increments. No disjointness of the fields contributing to them is required.

For a unit material ray \(v\), set \(V=(\nabla^0)^2(Y-X)[v,v]\), using the parent metric's connection, and \(b=II_0[v,v]\). With the outward convention \(II_0=-N\cdot\nabla^2X\), the new signed numerator is exactly
\[
 D=-n\cdot(\nabla^0)^2Y[v,v]=b\ell-(N+n_1)\cdot V-n_2\cdot V .
 \tag{7}
\]
For a source and target chord with parent displacement \(d_0\) and increment \(V=\delta d\), the corresponding identity is
\[
 n\cdot(d_0+V)=n\cdot d_0+(N+n_1)\cdot V+n_2\cdot V .
 \tag{8}
\]
The terms preceding \(n_2\cdot V\) are polynomials of degree at most two in the actual coefficient increments if the spatial map and both its material derivatives depend affinely on the coefficients. If all displacements take values in one fixed spatial plane, \(U_i\) and \(V\) are in that plane, so the last term vanishes identically. For (8) this requires the chord displacement increment to lie in the source plane as well.

Here is a constructive concave lower bound for each signed numerator. For any quadratic \(Q(z)=q_0+q_1(z)+z^TWz\) in the linear increment data, use the symmetric part of \(W\) and put \(Q_{\rm lo}=q_0+q_1(z)-z^TW_-z\), where \(W_-\succeq0\) is the negative part (\(W=W_+-W_-\)). Apply this prescription to \(\ell\), giving \(\ell_{\rm lo}\), and require \(\ell_{\rm lo}>0\). Apply it separately to the quadratic part of each of the two signed numerators, including its sign before forming \(W_-\). On a fixed plane each curvature ray or ordered chord needs only four scalar slope changes and two scalar components of \(V\). For arbitrary spatial changes there are at most nine scalar inputs. All of these pointwise quadratic forms can equivalently be pulled back through the known affine physical basis.

For general three-dimensional increments subtract the following convex allowance for the omitted signed cubic, multiplied by the absolute coefficient of \(n_2\cdot V\):
\[
 R_\eta(U,V)=\frac{\|V\|^2}{2\eta}
          +\frac{\eta}{8}\big(\|U_1\|^2+\|U_2\|^2\big)^2,\qquad \eta>0.
 \tag{9}
\]
The bound follows from \(\|n_2\|\le(\|U_1\|^2+\|U_2\|^2)/2\) and Young's inequality. A supplied constraint \(\|V\|\le b_*\) permits the alternative allowance \(b_*(\|U_1\|^2+\|U_2\|^2)/2\). The quartic epigraph in (9) uses two nested rotated second-order cones for the squared norm and its square. The signed quadratics need only squared norms of the negative spectral factors. In the plane case take \(R=0\). Denote the resulting concave lower estimates by \(d^\sigma_{\rm lo}\) for \(\sigma D\) and \(p^\sigma_{\rm lo}\) for \(\sigma\,2r\, n\cdot(d_0+\delta d)\), where \(\sigma=\pm1\). The cubic allowances for these two quantities carry factors 1 and \(2r\), respectively.

With \(P_v=T_1v_1+T_2v_2\) and \(\delta P_v=U_1v_1+U_2v_2\), sufficient finite tests are
\[
 2B P_v\cdot(P_v+\delta P_v)+d^\sigma_{\rm lo}
                       - B\|P_v\|^2/\ell_{\rm lo}\ \ge0 ,
 \qquad
 2d_0\cdot(d_0+\delta d)+p^\sigma_{\rm lo}
                       -\|d_0\|^2/\ell_{\rm lo}\ \ge0 .
 \tag{10}
\]
Each is a superlevel set of a concave, conically representable function. In the first inequality \(\|n\|\|P_v+\delta P_v\|^2\) dominates \(2 P_v\cdot(P_v+\delta P_v)-\|P_v\|^2/\ell_{\rm lo}\) by a completed square and \(\|n\|\ge\ell_{\rm lo}\). The same square with \(d_0+\delta d\) proves the chord comparison. Testing both signs at every ray gives the actual principal curvature bound. Testing both signs at every ordered pair gives the rolling-ball exclusions of (2). The convex replacements, the area reciprocal and the two square comparisons have the exact values and first variations of the original inequalities at zero. These tests allow fully overlapping Cartesian spatial fields and also apply to the real increment of a nonlinear candidate measured at a specified amplitude. Convexity in the proposed coefficients requires that their induced increments be affine. Global embedding, and the continuous coverage of points, rays, pairs and time, are separate hypotheses in using these pointwise tests for a full tube.

Two successively chosen one-direction maps suffice for exact local metric and second-form interpolation at any of the finite centers of the preceding section. In the original \(G\)-orthonormal principal frame use \(\operatorname{diag}(1,s_2^2)\) as the intermediate metric. Each of the two successive comparisons has one relative eigenvalue equal to one. The compact shear construction therefore attains both metrics exactly, and the last shear can prescribe the desired second form in the final material frame. Compositions of the two ball-preserving maps still fix their centers and ball exteriors.
