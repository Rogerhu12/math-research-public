# From the signed meridian gap to polar derivatives and the fifth compatibility work

The [signed meridian inverse](R935-a-computable-signed-meridian-inverse-and-the-centered-cubic-on-the-selected-ellipse.md) controls a derivative in $L^2$. Higher strain coefficients contain products of spatial derivatives. We transfer the energy estimate to smooth polar derivative bounds on the same true circular ground and describe the normalization needed in the reduced third harmonic. A different static profile requires its own potential and spectral bounds.

## 1. The regular error equation

Write $S=1-z^2$, $s=\sqrt S$, $\rho=sR$ and $h=\rho''/\rho$. For $k\ge2$ take radial, azimuthal and vertical coefficients $f,q,h_k$ of one real harmonic. With $A=f+kq$, $B=\rho'f'+h_k'$ and $D=\rho q'-\rho'(kf+q)-kh_k$, elimination gives
$$
q=(A-f)/k,\qquad k^2h_k=\rho(A'-f')-\rho'[(k^2-1)f+A]-kD.
$$
Differentiate the second equation and add $k^2\rho'f'$ to cancel the first derivatives of $f$. For $w=f+A/(k-1)$ this gives
$$
w''+(k^2-1)h w=\frac{k}{k-1}A''+khA-\frac{kD'+k^2B}{\rho}.
$$
The other real harmonic uses the corresponding sine/cosine convention. A regular Cartesian field has $f=s^{k+1}F+s^{k-1}T$, $q=s^{k+1}F-s^{k-1}T$ in the present convention. Hence $w=2k s^{k+1}F/(k-1)$. Analytic data give smooth functions of $z$ after the polar powers have been removed. For analytic tensor forcing, the elliptic polar graph admits a regular local particular by the disk argument in the [fourth-order existence proof](R935-eight-regular-meridian-inverses-and-a-fourth-order-bending-of-one-exact-elliptic-sphere.md). Project that particular onto the harmonic to obtain endpoint divisibility independently of global solvability.

Let $e=w-\widehat w=s^{k+1}W$ be an error with regular pole behavior and strong residual $s^{k-1}r$. Since $h=-S^{-2}-2zR'/(S R)+R''/R$, differentiation gives
$$
J_kW+V_kW=r,\quad J_k=S\partial_z^2-2(k+1)z\partial_z-k(k+1),\quad
V_k=(k^2-1)(-2zR'/R+S R''/R).
$$
For $R^2=b+(1-b)z^2$ and $c=(1-b)/b>0$ this gives
$$
V_k=(k^2-1)c(1-3z^2-2cz^4)/(1+cz^2)^2\le0,\qquad |z|\ge z_0=3/5 .
$$
If the regular residual is computed as $r=N/S^2$, and its actual symbolic numerator has $N(1)=N'(1)=0$, then
$$
r(z)=(1+z)^{-2}\int_0^1(1-t)N''(1+t(z-1))\,dt .
$$
The $j$th derivative under the integral has an extra $t^j$ whose integral against $1-t$ is $1/[(j+1)(j+2)]$. This computes bounds up to the endpoint using the cancellations for the actual formula.

## 2. A finite recursion from energy to the polar caps

On the parity half-meridian $0\le z\le1$, suppose $\|e'\|_2\le B$. The endpoint condition gives $|e(z)|\le\sqrt{1-z}\,B$. On $I=[0,z_0]$ put $s_0=\sqrt{1-z_0^2}$. Then
$$
\|e''\|_I\le\|s^{k-1}r\|_I+(k^2-1)\|h\|_I B,\qquad
\|e'\|_I\le B/\sqrt d+d\|e''\|_I
$$
for every $0<d\le z_0$. An interval of length $d$ contained in $I$ and containing the point under test has at least one point where $|e'|\le B/\sqrt d$. Integrating $e''$ bounds the difference. Thus set $M_0=B/s_0^{k+1}$ and $M_1=\|e'\|_I/s_0^{k+1}+(k+1)z_0B/s_0^{k+3}$ to bound $W,W'$ on $I$.

From $\partial_zJ_k=J_{k+1}\partial_z$ one obtains
$$
J_{k+j}W^{(j)}+V_kW^{(j)}
=r^{(j)}-\sum_{i=1}^j{j\choose i}V_k^{(i)}W^{(j-i)}.
$$
Interior bounds for successive derivatives follow by defining
$$
s_0^2 M_{j+2}=\|r^{(j)}\|_I+
\sum_{i=0}^j{j\choose i}\|V_k^{(i)}\|_I M_{j-i}
+2(k+j+1)z_0 M_{j+1}+(k+j)(k+j+1)M_j.
$$
On $C=[z_0,1]$ define successively
$$
N_j=\max\left(M_j,\
\frac{\|r^{(j)}\|_C+\sum_{i=1}^j{j\choose i}\|V_k^{(i)}\|_C N_{j-i}}
{(k+j)(k+j+1)-\max(0,\sup_C V_k)}\right)
$$
whenever the denominator is positive. At a positive interior maximum of $W^{(j)}$ the second derivative is nonpositive and the drift vanishes. At a positive maximum at $z=1$ the one-sided derivative is nonnegative and the drift is nonpositive, while $S=0$. Use regularity at this endpoint and apply the same argument to the negative of the function. The remaining boundary at $z_0$ is covered by $M_j$. Reflection gives the other cap. The weak estimate supplies the initial energy input. The bounds for $r^{(j)}$ require the corresponding differentiated strong residual.

## 3. The third harmonic and the normalization actually used

Let $a$ be the normalized true third radial ground. Decompose the error as $e=e_\perp+ca$, $\int e_\perp'a'=0$. The reduced energy inverse bounds $B_\perp=\|e_\perp'\|_2$ from the dual residual when the forcing has zero cokernel work. Removing $ca$ leaves the strong residual unchanged. Apply Sections 1–2 directly to $e_\perp$, with $B_\perp$ in place of $B$.

Suppose the intended comparison imposes $G(e)=d$ for a specified linear functional, after including the known terms from any source errors. For $G(a)\ne0$,
$$
c=\frac{d-G(e_\perp)}{G(a)}.
$$
For an energy-continuous functional bound $|G(e_\perp)|\le\|G\|B_\perp$. For example $G(e)=\int ea$ has norm at most $2\|a\|_2/\pi$ on this half with a Dirichlet pole. For a spatial pairing first reconstruct the source-free triple
$$
{\cal T}_k(e)=\left(e,-e/k,-[\rho e'+(k^2-1)\rho'e]/k^2\right).
$$
Pair it with the chosen first field in the stipulated measure and component weights to obtain the actual $G$. A positive spatial inner product paired against $\mathcal T_3(a)$ gives $G(a)>0$. A discrete functional sampling $e'$ at interior nodes need not be bounded on the energy space. For that case evaluate the already bounded $e_\perp/s^{k+1}$ and its derivatives at those nodes, then use the quotient for $c$. Include any trial gauge mismatch in $d$. Add $|c|\|(a/s^{k+1})^{(j)}\|$ to the normalized derivative bounds to recover the requested gauge. For two angular copies apply the equations separately in a phase-diagonal convention or invert their measured $2$ by $2$ pairing. A numerical cutoff that drops a small singular value must still account for the removed physical ground component.

For $k=1$ the unshifted equation is $f''=A''-h A-(D'+B)/\rho$. The two constants of its primitive require the specified rigid gauge. For $k=0$, $f=A$, $h_0'=B-\rho'A'$ and $(q_0/\rho)'=D/\rho^2$, with vertical translation and axial rotation fixed explicitly. The polar local subtraction in the existence proof handles the apparent singular quotient. Lower-order forcing and reconstruction errors enter these equations as well.

## 4. Testing a fifth work

At a compatible exact ground and exact ellipse take the regular gauge-fixed circular fields $U_1,\ldots,U_4$, and let $P=L^{-1}L^{-T}$. The fifth metric source has, up to its prescribed overall sign, the four terms
$$
(dU_1)^\top P dU_4+(dU_4)^\top P dU_1+
(dU_2)^\top P dU_3+(dU_3)^\top P dU_2.
$$
Apply the residual estimates to the actual second- and third-order forced equations first. The fourth-order residual uses their enclosures. For differential matrices $A,B$ with operator-norm errors bounded by $a,b$, the error in their contraction is at most
$$
\|P\|(\|\widehat A\|b+\|\widehat B\|a+ab).
$$
Include the uncertainty in $P$ separately if the point matrix used for the trial differs from the true one. The stress pairing uses its angular Fourier projection, endpoint weights and true ground. On each radial cell the angular products are finite convolutions. Apparent poles can be canceled in the normalized Cartesian coefficients before interval multiplication.

The fourth field enters the stress linearly. Equivalently one may pair its residual with the adjoint of the gauge-fixed inverse. For a bounded functional $\Lambda$ of its scalar unknown the dual bound is $\|A_{k,\perp}^{-1}\Lambda\|\le\|\Lambda\|/\delta_k$ in the signed energy space after applying the Riesz identification and projecting off the known ground. A computation using this route must bound the norm of the actual functional with its boundary terms and add the gauge correction from Section 3.

A signed fifth obstruction requires an interval excluding zero after all these terms have been included. The estimates alone give neither its sign nor an achieved finite material amplitude.
