# R150. A nonlinear root data graph with exact rotational and translational periods

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** At the material turning circle of each actual waist-to-root immersion of [OT](R150-nonlinear-full-ordinary-turning-trace-return-and-negative-annulus.md), prescribe an arbitrary small reflected odd $B$ increment and mean-free even $C$ increment as below. There is a unique nearby physical $C$ mean for which the angular frame has the original quarter rotation angle. The resulting *position as well as frame* closes after four quarters in the same fixed world, including the possible translational period. This constructs complete periodic curvature, frame and position data on the root itself from these two function inputs. On the stated ball the mean map has first derivative $<3.226$ and mixed Hessian $<206$ in the normalized angular $L^1$ pair norm. For the physical pointwise ball the normalized moving curvature trace exists on its original negative-$v$ branch. There is no radial BVP assumption in this construction.

Let $L=\pi/2$, $a=a(r_*)$, and let $(B_0,C_0)$ be the complete true material trace used in [the root holonomy theorem](R150-nonlinear-turning-root-curvature-mean-from-quarter-holonomy.md) (HM). Work in the angular origin of OT, with actual initial position and frame $F_0,(X_0,Y_0,N_0)$ at material $\theta=0$. Write
$$
 x=(b,c),\qquad
 \|x\|_1=L^{-1}\int_0^L\sqrt{b^2+c^2}\,d\theta,\qquad
 \|x\|_1<.003 .
$$
The real functions are $L$-periodic, with $b$ odd, $c$ even and $\langle c\rangle_\theta=0$. For constructing classical geometric data use continuous inputs, and smooth ones for their smooth versions. The scalar mean map and estimates themselves extend to the real reflected $L^1$ ball. In all cases no frequency is discarded.

## Actual existence, uniqueness and complete derivatives of the mean choice

Solve (4) of HM at $(B_0+b,C_0+c+\lambda)$, and denote the endpoint rotation angle by $\vartheta(x,\lambda)$. On $|\lambda|\le.02$ the total integrated difference between its skew generator and the unperturbed one is at most $\delta=aL(.023)<.041$. The comparison of intermediate frames and endpoint axes in HM applies with this same $\delta$. Hence the unit axis $n$ and the local tangent field $X$ of the resulting frame, in the fixed initial world, satisfy
$$
          n\cdot X(\theta)\ge\cos(1.162)-2(.041)-(1-\cos(.041))>.31 .
$$
It follows just as in HM that $\partial_\lambda\vartheta$ has a fixed sign, independent also of $x$, and has magnitude $>.31aL$. For $x=0$ HM already gives the wider $.32aL$ lower bound. At $\lambda=\pm.02$ the rotation angle for $x=0$ differs from $\pi/2$ in opposite directions by $>.32(.02)aL$. Perturbing by $x$ costs at most $.003aL$ at either endpoint. The signs persist, so there is exactly one $\lambda=\Lambda(x)$ with angle $\pi/2$. Comparing at this same $\lambda$ to the pure constant shift of the original frame gives
$$
                  |\Lambda(x)|\le \|x\|_1/.32<.009375 .                     \tag{1}
$$

The connection ODE depends affinely on the full $L^1$ perturbation. Its iterated Volterra series, dominated in each order by $(\int\|A\|)^n/n!$, is analytic as a map to continuous frame paths on every bounded coefficient ball. The rotation-angle expression is smooth throughout this range since $|\vartheta-\pi/2|<.041$. The real implicit function theorem gives a smooth $\Lambda$; local definitions agree by the global uniqueness just proved.

For a full physical pair direction $h=(h_B,h_C)$, write $K_h$ for the skew vector of the spatial logarithmic derivative of the endpoint. HM's variation formula gives $|K_h|\le aL\|h\|_1$, also valid at each intermediate radius of angular integration. The derivative of $K_h$ in another direction $k$ costs at most $(aL)^2\|h\|_1\|k\|_1$: differentiating the rotated body generator under the integral gives its spatial cross product with the intermediate variation vector of norm at most $aL\|k\|_1$. From $(\sin\vartheta)n=\operatorname{vee}((M-M^T)/2)$ and $|D\vartheta[k]|\le aL\|k\|_1$ we get
$$
               |Dn[k]|\le
       \frac{1+\sin(.041)}{\cos(.041)}\,aL\|k\|_1<1.045aL\|k\|_1 .
$$
Thus $|D^2\vartheta[h,k]|<2.05(aL)^2\|h\|_1\|k\|_1$. Implicit differentiation first gives $|D\Lambda[h]|\le\|h\|_1/.31$. Differentiate again using the *complete* lifted inputs $h+(0,D\Lambda[h])$ and $k+(0,D\Lambda[k])$, whose physical pair norms are bounded by $(1+1/.31)\|h\|_1$ and $(1+1/.31)\|k\|_1$. This yields
$$
       |D^2\Lambda[h,k]|
       \le \frac{2.05aL}{.31}(1+1/.31)^2\|h\|_1\|k\|_1
       <206\|h\|_1\|k\|_1 .                                                \tag{2}
$$
The estimates refer to the mean added to the physical material curvature. The derivative of the frame and of its varying rotation axis both enter.

## The two spatial reflection symmetries kill the full screw displacement

Set $B=B_0+b,\ C=C_0+c+\Lambda(x)$ for the remainder. Solve (4) of HM and $F_\theta=aY$ in the chosen world. The coefficients are fourfold and satisfy $B(-\theta)=-B(\theta)$, $C(-\theta)=C(\theta)$. At $\theta_i=0,L/2$ let $\Pi_i$ be the affine plane through $F(\theta_i)$ perpendicular to $Y(\theta_i)$. Write $S_i$ for its affine reflection and $D_i$ for its linear part. Substitution in the angular equations and uniqueness give on both sides of $\theta_i$
$$
 \begin{split}
 F(\theta_i+s)&=S_i F(\theta_i-s),\\
 X(\theta_i+s)&=D_iX(\theta_i-s),\qquad
 N(\theta_i+s)=D_iN(\theta_i-s),\\
 Y(\theta_i+s)&=-D_iY(\theta_i-s).
 \end{split}                                                               \tag{3}
$$
Indeed $X,N$ are tangent to the mirror and $Y$ normal at the initial point, and $B,C$ have the same odd/even parities about each of the two points by $L$-periodicity. The integral form gives the same identities for $L^1$ curvature data. Composition of (3) shows that translation of the material angle by $L$ acts on the *entire curve and frame* by the one orientation-preserving Euclidean isometry $S_1S_0$. Its linear part is the computed quarter rotation, of angle $\pi/2$. In particular the two planes are not parallel. Their intersection is a line fixed pointwise by $S_1S_0$. This isometry is therefore a pure rotation around that affine line; it has zero translation along its axis. Taking its fourth power gives identity on all of space. Both angular periods of the frame and the position are exact, with the same prescribed $F_0,(X_0,Y_0,N_0)$ used throughout. No independent translation, center fit or alignment at each angle is available or needed in this proof.

The axis is the particular affine line $\Pi_0\cap\Pi_1$ belonging to the current input. This construction does not silently identify that line with the axis of a different cap, or place its height relative to a held external set.

## Return to the original moving trace

On the additional physical ball $\|x\|_\infty<.003$ in pointwise pair norm, OT gives $C_0\le-1/7.01$. Thus $C<-.13$ by (1), and $c_{\rm av}=\langle C\rangle_\theta<-.13$. Define the full original normalized coordinates
$$
   \Phi(\theta)=\theta+I_\theta(C/c_{\rm av}-1),\quad
   \Theta=\Phi^{-1},\quad
   v=(1/C)\circ\Theta,\qquad u=(B/C)\circ\Theta .
$$
The derivative $\Phi_\theta=C/c_{\rm av}>0$ and the odd lift has its original origin. These formulas recover $\langle v\rangle_\phi=1/c_{\rm av}$, with the correct physical $B,C$, all nonmean modes and the angle change. At $K=0$ the remaining physical coefficient is $A=B^2/C$, so the full second form on the root has the prescribed determinant. For smooth inputs both components are smooth and supply genuine inputs to the original stable/outgoing Riccati coordinates; the scalar and raw-to-material operations here assign no unproved strong trace bound to an $L^1$ perturbation.

Conversely every exact periodic regular fourfold side with these $B,P_\perp C$ data in the stated mean range must take this unique full trace, by (1) and HM. This constructs the nonlinear period-preserving root data on which the inward waist and outward regular boundary selections can be posed. It has not selected the shape functions that satisfy those radial boundary equations, fixed the outer world, or proved the final closed family.
