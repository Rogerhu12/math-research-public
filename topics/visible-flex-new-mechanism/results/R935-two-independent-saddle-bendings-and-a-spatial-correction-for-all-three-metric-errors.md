# Two independent bendings of a saddle face and a spatial correction for all three metric errors

The [sheared stadium](R935-a-negative-curvature-band-through-both-stadium-shoulders-and-finite-ruled-bendings.md) has open material patches on both faces parametrized by $X(x,y)=(x,y,h+\kappa xy)$, where $\kappa=1/25$ and $h$ is the constant height of the face. On such a patch, any smooth symmetric error field has an explicit spatial correction at first order. The homogeneous corrections comprise two arbitrary functions of one variable. These functions can act together in one finite trial with a correction at second order as well.

Write the additive displacement as
$$ W=(U-\kappa y w,\ V-\kappa x w,\ w). $$
In the material coordinates $(x,y)$ the three entries of $\mathcal L W=dX^T dW+dW^T dX$ are
$$ (2U_x,\ U_y+V_x-2\kappa w,\ 2V_y). $$
For prescribed error entries $(e,f,g)$ on a Cartesian rectangle select anchor coordinates $x_0,y_0$ and put
$$
 U=a(y)-\tfrac12\int_{x_0}^x e(\xi,y)\,d\xi,\qquad
 V=b(x)-\tfrac12\int_{y_0}^y g(x,\eta)\,d\eta,\qquad
 w=(f+U_y+V_x)/(2\kappa).
$$
Then $\mathcal L W=-(e,f,g)$. For zero error, integrating $U_x=V_y=0$ also proves that this gives every solution on the rectangle. A fitted polynomial on a whole rectangle supplies the primitives even when the sample domain has holes from the terrain. The equations hold on the true unmarked saddle patches. Each terrain, the complete intervening side and the two collapsed polar charts have their own true pullback forms. The loss of a transverse derivative in the displayed inverse matters for $C^2$ shapes. The computational correction fits the measured error values by real polynomials first, differentiates those polynomials exactly as specified and then measures the actual corrected immersion.

Let $I$ be any homogeneous correction. Apply the inverse to $(I_x\cdot I_x,I_x\cdot I_y,I_y\cdot I_y)$ with zero new integration functions, obtaining $J$. The actual first form of $X+\lambda I+\lambda^2J$ differs from $dX^TdX$ exactly by
$$ \lambda^3(dI^T dJ+dJ^TdI)+\lambda^4dJ^T dJ. $$
For $I=\sum_i c_i I_i$ the corresponding $J$ is $\sum_i c_i^2J_{ii}+2\sum_{i<j}c_i c_j J_{ij}$. Here the source for $J_{ij}$ is the symmetric product of the two derivatives, including the factor $1/2$ in its mixed entry. Thus both rulings may contribute to a single spatial field, and the error throughout the load interval can be read from that field. This also gives an explicit failure mode at large amplitude or small $\kappa$. Neither large $\|dJ\|$ nor a large $\|d^2J\|$ is controlled by a small fitted strain alone.

For a shape $Y$ at a later time, the computed change is always
$$ d(Y+W)^Td(Y+W)-dY^TdY=dY^TdW+dW^TdY+dW^TdW. $$
The experiment estimates the old relative strain in the initial horizontal coordinates separately on the two faces, then fits the three Cartesian error entries and uses both integration functions. An arbitrary rigid rotation of the graph rotates its correction by the same matrix. The fit rotates the two face fields by their own trial poses. Across the intervening side they enter one $C^2$ field by a smooth function of the unperturbed side height, with constant unit or zero weights on the entire faces. The existing Cartesian coefficients and local physical fields on measured side errors are independently free. All changes use the same initial metric, and all polar derivatives, principal curvatures, ordered normal balls, cross-time chords and both rigid registration branches are measured on the resulting shapes. A fitted polynomial, a choice of the two free functions or a small cubic term on a face grants no conclusion about the intervening closed shell.

## A sharper initial diameter and the actual radius of the selected branch

For the shear $T(x,y,z)=(x,y,z+\kappa xy)$ the diameter of the image of the entire radius-$S$ Euclidean ball is exactly
$$ \operatorname{diam}T(B_S)=2S\sqrt{1+\kappa^2 S^2/4}. $$
Indeed write the two endpoints before shear as $m+d,m-d$. Their mean squared lengths give $|d|^2+|m|^2\le S^2$. Their half-chord after shear is
$$ (d_x,d_y,d_z+\kappa(m_xd_y+m_yd_x)). $$
A simple vertical shear with horizontal row of norm $a$ has operator norm $s(a)=\sqrt{1+a^2/4}+a/2$, by its two-dimensional singular values. Put $c=|\kappa|S$ and $u=|m|/S$. The normalized half-chord is at most $\sqrt{1-u^2}s(cu)$. For $c>0$ the log derivative is $-u/(1-u^2)+c/\sqrt{4+c^2u^2}$. Its unique interior zero has $u^2=c^2/(4+2c^2)$, gives the stated maximum, and the endpoints give no greater value. Equality is attained by choosing $m=(0,Su,0)$ and $d$ in the $xz$-plane in the maximizing shear direction with $|d|=S\sqrt{1-u^2}$. The two points then lie on the original sphere. For $c=0$ the original diameter is retained.

The pre-shear stadium from the initial material lies in $B_{281/100}$. Its true initial diameter $D_0$ therefore satisfies
$$ D_0^2\le 4(281/100)^2+(281/100)^4/625 < (563/100)^2. $$
For instance $281^2<79000$, and $79000^2<1125\cdot625\cdot10000$ verifies the last strict inequality after cancelling the two difference-of-squares factors. This bound refers to the common initial configuration and thus supplies the sufficient testing radius $.563$ for every time. The material descriptor, initial positions and all first-form values stay the same.

On the completed [fifteen-change spin branch](R935-fifteen-spatial-changes-on-the-thick-saddle-spin-and-twenty-four-on-its-ruled-seed.md) the reported maximum independent curvature times $.575$ was $1.01468265471952<575/563$. Thus the same curvature observations pass at $.563$. Every sampled ordered ball that passed at $.575$ still passes: for a fixed signed chord projection of nonnegative sign the residual increases as the radius decreases; for a negative projection it is at least the squared chord length. The registered amplitude lower bound retains the same numerator and can use the same sharper initial diameter. The relative Gram error and the positive cross-time chord debt require further spatial changes. These conclusions about observed curvature and reach concern the sampled labels. The analytic diameter bound is on the whole initial shell.
