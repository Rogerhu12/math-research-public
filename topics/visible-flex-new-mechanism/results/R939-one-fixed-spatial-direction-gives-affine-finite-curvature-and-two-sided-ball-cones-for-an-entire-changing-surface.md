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
