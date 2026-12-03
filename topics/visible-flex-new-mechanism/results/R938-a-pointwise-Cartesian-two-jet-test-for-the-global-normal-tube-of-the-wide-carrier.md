# A pointwise Cartesian two-jet test for the normal tube of the wide carrier

**状态：已证明；这是全局正常管的充分条件，当前完整候选尚未通过全部符号。**

Use the two vertical mirror planes of the wide carrier and their common vertical axis as a fixed line in ambient space. Write $X_h=(X_1,X_2)$ for horizontal projection, $[a,b]=a_1b_2-a_2b_1$ for planar determinant, and orient $t$ from the lower toward the upper pole. On the regular open material cylinder with increasing periodic longitude $u$, put $N=(X_u\times X_t)/|X_u\times X_t|$. The test also applies to a finite annular strip with two boundary latitudes. The angular variable need not be the physical azimuth and no orthogonality or prescribed first form is needed.

Fix $r>0$. At a material point write $Y=X+dN$ and $Y_i=X_i+dN_i$ for $-r<d<r$. Suppose the following four scalar polynomials in $d$ are strictly positive at every permitted point:
$$
 A=[Y_h,Y_{u,h}],\qquad B=N_h\cdot Y_h,\qquad
 C=[N_h,Y_{u,h}],\qquad D=(Y_u\times Y_t)\cdot N.                 \tag{1}
$$
Assume the horizontal projection of one material latitude at $d=0$ winds once about the axis. These conditions imply that the full normal map $(t,u,d)\mapsto X+dN$ is injective on the annulus for all these signed distances simultaneously. The strip may have nonplanar boundary rims at both ends. No unknown extension past either rim is used.

For a full $C^2$ closed sphere assume that its only missing points in this open material cylinder are the two regular Cartesian poles on the vertical axis. Assume vertical outward normals there and separation of the pole heights at least $2r$. Then the sphere is embedded and its reach is at least $r$. These are sufficient conditions. They do not assert that every thick sphere admits the given fixed-axis test.

## Proof

Fix a circle at $(t,d)$. Since $A>0$, the horizontal projection never meets the axis, and its azimuth $\Theta$ satisfies $\Theta_u=A/|Y_h|^2>0$. By homotopy its degree is one everywhere in the connected rectangle of $(t,d)$. Consequently each fixed physical azimuth has a unique material label at every $(t,d)$; this defines a $C^1$ function $u(t,d;\Theta)$ in each local lift. No restriction on the attainable *heights* of different offset rims was used to obtain this full rectangular parameter domain.

Let $e_R,e_\Theta,e_z$ denote the positive cylindrical orthonormal basis at $Y$, and let $q=e_\Theta\cdot Y_u=A/|Y_h|>0$. On the fixed-azimuth rectangle consider $F_\Theta(t,d)=(Y_z,|Y_h|)$ with $u$ evaluated as above. If $W$ is either $Y_t$ or $N$, its variation at fixed azimuth is $W^*=W-Y_u(e_\Theta\cdot W)/q$. Thus the two diagonal derivatives of $F_\Theta$ and its determinant are
$$
 (Y_z)_t\big|_{\Theta,d}=\frac{(Y_u\times Y_t)\cdot e_R}{q}
      =\frac{D\,B}{q|Y_h|},\qquad
 (|Y_h|)_d\big|_{\Theta,t}=\frac{C}{q},\qquad
 \det DF_\Theta=\frac Dq .                                           \tag{2}
$$
For the last equality subtract multiples of $Y_u$ from $Y_t$ and $N$ in their scalar triple product. In the positive ambient basis $(e_\Theta,e_z,e_R)$ the resulting determinant is $q$ times the two-by-two Jacobian with output in the order shown. For the middle equality use $C=N_R(Y_u)_\Theta-N_\Theta(Y_u)_R$. For the first equality both offset derivatives are perpendicular to $N$ and $N$ has unit length. In particular, (1) gives strictly positive principal minors throughout the fixed rectangular domain.

For any two parameter pairs in that rectangle choose a closed subrectangle containing both; when one coordinate is equal a positive diagonal derivative suffices on the segment. The rectangular univalence theorem for positive principal minors makes $F_\Theta$ one-to-one there. The theorem applies to differentiable maps with a $P$-matrix Jacobian at every point of the rectangle; it does not require the symmetric part of the Jacobian to be positive. One-sided derivatives at included material ends are taken by restriction, or with the same $C^1$ extension provided by a one-sided $C^2$ parametrization. See Gale and Nikaidô, *The Jacobian matrix and global univalence of mappings*, Math. Ann. 159 (1965), 81–93, §4.2, Theorem 4 ([original paper, p.86](https://fig.if.usp.br/~marchett/fluidos/jacobian-matrix-global-univalence-mapping_gale-nikaido.pdf#page=6)).

An intersection of two normal segments off the axis has one azimuth, height and radius. Injectivity of $F_\Theta$ forces equal $(t,d)$; strict angular degree one then forces equal $u$. This proves the annular statement, including intersections between *different* signed offsets. For a sphere, no offset based at a nonpolar point hits the axis since $A>0$. The two polar normal segments lie on the axis and are disjoint for $|d|<r$ under the stated height bound. Hence the entire open normal map is injective, in particular at $d=0$. The compact immersion is an embedding. A point at distance strictly less than $r$ has a closest point on this compact sphere. At any closest point its displacement is normal and of length less than $r$. Two distinct nearest points would contradict the established injectivity. This proves the asserted reach lower bound. For a surface with boundary the same proof gives the normal-strip assertion, not automatically the reach of the closed set with its additional boundary normal cone.

## Evaluation from a single physical position

In (1), $A,D$ are at most quadratic in $d$ and $B,C$ at most affine. Their coefficients use only the Cartesian six-jet. For example if $w=X_u\times X_t$, then
$$
 N_u=(I-NN^\top)(X_{uu}\times X_t+X_u\times X_{tu})/|w|,\quad
 N_t=(I-NN^\top)(X_{tu}\times X_t+X_u\times X_{tt})/|w|.
$$
Checking a single quadratic on a closed interval requires its two endpoints and the vertex if it is strictly convex and the vertex lies inside. This analytically removes the normal offset as a sampling coordinate. A directed proof must still enclose functions over the complete angular and radial material domains, including polar limits or a suitable independent polar argument. Signs from samples can localize a failed sufficient test.

For the actual wide waist, the cylinder $X=(\gamma(u),t)$ has unit planar tangent, planar outward normal $n$, curvature $\kappa\le 1/.31$ and support $h=\gamma\cdot n\ge .31$ with respect to its center. To see the latter bound, the support-radius inequality $\rho\ge .31$ makes $h-.31$ the support of a centrally symmetric convex body, so it is nonnegative. The cylinder two-jet gives
$$
 A=(1+d\kappa)(h+d),\quad B=h+d,\quad C=D=1+d\kappa.
$$
For $|d|\le.30$ the lower bounds are respectively $1/3100,\ .01,\ 1/31,\ 1/31$. The whole true waist has angular degree one. The fixed single-moment definition used by [the continuous wide shoulder](R938-the-fixed-fine-wide-annulus-has-continuous-Gram-error-below-one-millionth.md) starts from this exact cylinder two-jet and is $C^2$ in the material coordinates. By uniform continuity on the compact cylinder seam there is a positive collar depth on each side for which all four inequalities still hold throughout $|d|\le.30$. Thus the entire cylinder and those complete upper and lower collars possess a globally injective signed normal strip of radius $.30$ for this **actual fixed map**. This local-in-depth conclusion does not specify that depth, a full shoulder tube, or the normal tube of a completed candidate.

The [clamped Cartesian completion](R938-a-single-Cartesian-cap-clamped-to-the-complete-certified-wide-shoulder.md) supplies precisely the six fields required by (1). One must evaluate the same chosen position throughout; a separately transported normal and a positional derivative at different finite resolutions do not constitute these data.
