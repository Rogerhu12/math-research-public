# Finite temporal Fourier coframes on a closed material sphere

Let $X:S^2\to\mathbb R^3$ be a $C^2$ immersion with $g=X^*e$. Time is $z=e^{i\theta}$. At each marked point a real Cartesian differential of temporal degree at most $N$ has the form

$$
 A(z)=\sum_{j=-N}^N z^j A_j,\qquad A_{-j}=\overline{A_j},\qquad A(1)=dX.
$$

Each coefficient is a complex Cartesian-valued material one-form. Suppose $A(z)^T A(z)=g$ on a nonempty open time interval. Transpose uses the complex **bilinear** extension of the Euclidean dot product. Equality then holds on the entire unit circle by uniqueness of Laurent polynomials. We first classify these coframes at a fixed material point. Closure on the whole sphere is a separate equation.

## 1. Removing one conjugate pair of temporal degrees

Write $m$ for the actual positive degree at the point, so $A_m\ne0$. The coefficient of $z^{2m}$ gives $A_m^T A_m=0$. All its columns belong to a totally isotropic subspace of $\mathbb C^3$. The dimension is at most one, since a totally isotropic subspace is contained in its bilinear annihilator and the bilinear form is nondegenerate. Write $A_m=\xi a$ for a nonzero isotropic vector $\xi$ and a nonzero complex covector $a$. At degree $2m-1$ the Gram coefficient gives $a^T b+b^T a=0$ with $b=\xi^T A_{m-1}$. Choose an index for which $a_i\ne0$. The diagonal equation gives $b_i=0$ and the remaining equations in that row give $b=0$.

Let $\ell=\mathbb C\xi$ and let $P_\ell,P_{\bar\ell}$ be the **Hermitian** projections on those two complex lines. They are orthogonal in the Hermitian inner product. Define the real unit vector and its projection by

$$
 n=\frac{-i\,\xi\times\bar\xi}{\xi\cdot\bar\xi},\qquad P_n=nn^T .
$$

Writing $\xi=x+iy$ gives $x\perp y$ and $|x|=|y|>0$. In particular $n\times\xi=i\xi$, and scaling $\xi$ by a nonzero complex scalar leaves $n$ unchanged. Thus
$$
 Q_n(z)=zP_\ell+P_n+z^{-1}P_{\bar\ell}
$$
is the ordinary real proper rotation by $\theta$ about $n$ on the unit circle, with $Q_n(z)\xi=z\xi$. Its inverse is obtained by exchanging $z$ and $z^{-1}$.

In $Q_n(z)^{-1}A(z)$ the coefficient at $m+1$ is $P_{\bar\ell}A_m=0$. The coefficient at $m$ is $P_n A_m+P_{\bar\ell} A_{m-1}=0$. The second term vanishes because the Hermitian inner product against $\bar\xi$ is the bilinear dot product against $\xi$. Reality cancels the two corresponding negative degrees. The product is again a real isometric coframe and agrees with $dX$ at $z=1$. Iteration terminates after at most $N$ steps. At the material point one obtains
$$
 A(z)=Q_{n_1}(z)\cdots Q_{n_k}(z)\,dX,\qquad 0\le k\le N .
$$

On an open patch where the successive remaining degrees are constant and their leading coefficients are nonzero, these axes have the spatial regularity of the coefficients. A locally nonzero column of $A_m$ determines $n$ independently of that column and of the material basis. At a zero of the leading coefficient the *lower-degree coframe* still exists pointwise. The formula gives no continuous extension of the selected axis across that zero. Reconstructing the representation globally from local data requires compatible choices across these sets. The forward construction in the next section chooses smooth axes everywhere from the outset.

Degree removal via elementary projection factors also occurs in lossless polynomial-matrix factorization. The argument above specifies the conjugate pair, the real rotation, and the ordinary temporal degree for a surface differential. For related polynomial-matrix constructions see [Z. Doğanata, *General Structural Representations for Multi-Input Multi-Output Discrete-Time FIR and IIR Lossless Systems*, 1990, Chapter 5](https://thesis.caltech.edu/711/).

## 2. Finite closure equations and one physical position for all times

Choose $k$ global $C^2$ unit axis fields on the marked sphere and put $R_\theta=Q_{n_1}\cdots Q_{n_k}$ and $A_\theta=R_\theta dX$. Every coframe has exactly the prescribed three Gram entries. Its material exterior derivative has temporal degree at most $k$. It vanishes identically if and only if it vanishes at $2k+1$ distinct phases, **everywhere on the material sphere**. Indeed each Cartesian coefficient on each material tangent pair is a Laurent polynomial. The time-zero closure already follows from $A_0=dX$, where here the subscript denotes the phase. On the simply connected sphere each closed coefficient form has a global primitive. Fixing a material basepoint and a constant spatial value there yields an actual $C^2$ family of isometric immersions with the same finite temporal degree. At phase zero the translation can be chosen to recover $X$. Embeddedness, reach, displacement after both rigid components and unlabelled noncongruence require further estimates on this family.

The material derivative admits a real formula without differentiating any spatial second derivative of an axis. For material direction $v$ let
$$
 b_j(v)=\sin\theta\,d n_j(v)-(1-\cos\theta)n_j\times d n_j(v),\qquad
 b(v)=\sum_j(Q_{n_{j+1}}\cdots Q_{n_k})^T b_j(v).
$$
Here an empty product is the identity. The vector $b_j$ is the axial vector of $Q_{n_j}^T dQ_{n_j}$, as follows by differentiating Rodrigues' formula at fixed $\theta$. Differentiating the product and using $d^2X=0$ gives
$$
 dA_\theta(v,w)=R_\theta\{b(v)\times dX(w)-b(w)\times dX(v)\}.
$$
If all axes are independent of material position this gives a family of global proper rigid motions, including the case of two noncommuting rotations. If just the *outer* axis in a globally valid factorization is constant, removing that rigid motion preserves closure. In particular a two-factor globally closed family with a constant outer axis reduces to the previously proved one-harmonic rigid family. This statement requires one and the same spatially constant outer axis on the whole sphere. [One temporal harmonic on a closed isometric surface](R940B-one-temporal-Fourier-harmonic-on-a-closed-isometric-surface.md)

For approximate closure, fix the unit round material metric $\gamma$ and put $f_\theta=*_\gamma dA_\theta$. At each of the $2k+1$ equally spaced phases compute a genuine upper bound for $\sup_{S^2}|f_\theta|$, common upper bound $b$. Trigonometric interpolation by the Dirichlet kernel $D_k$ gives
$$
 \sup_\theta\|f_\theta\|_\infty\le L_k b,\qquad
 L_k=\max_\theta\frac1{2k+1}\sum_{j=0}^{2k}|D_k(\theta-2\pi j/(2k+1))|\le\sqrt{2k+1}.
$$
The last inequality follows from discrete orthogonality, which gives $\sum_j|D_k(\theta-2\pi j/(2k+1))|^2=(2k+1)^2$. Solve the round vector Poisson equation $\Delta Y_\theta=\operatorname{div}_\gamma A_\theta$ with the translation convention above. Its linearity preserves the temporal degree. The previously proved whole-sphere directional Green bound yields $\|dY_\theta-A_\theta\|_\infty\le L_k b$. If $m_0=\inf\sigma_{\min,\gamma}(dX)>0$ and $\epsilon=L_k b/m_0<1$, the **actual** positions satisfy $(1-\epsilon)^2g\preceq Y_\theta^*e\preceq(1+\epsilon)^2g$ uniformly. Finite spatial quadrature of curls and a finite Galerkin recovery give numerical trials. Using this continuum bound for a computed position also requires the true divergence residual of that position, as in the original estimate. [The exact part of a rotated material differential and its whole-sphere error](R940B-the-exact-part-of-a-rotated-material-differential-and-its-whole-sphere-error.md)

## 3. Two prescribed material axes and the double-pole time arc

For two global axes $a,b$, put $L_n v=n\times v$, $S_n=2nn^T-I$. In the half-angle chart $s=\tan(\theta/2)$ the exact coframe is
$$
 Q_a Q_b dX=\frac{\sum_{j=0}^4 s^j M_j\,dX}{(1+s^2)^2},
$$
where
$$
 M_0=I,\quad M_1=2(L_a+L_b),\quad M_2=S_a+S_b+4L_aL_b,\quad
 M_3=2(L_aS_b+S_aL_b),\quad M_4=S_aS_b .
$$
This follows by multiplying $I+2sL_n+s^2 S_n$ for the two axes. Thus the **four** real vector two-form equations $d(M_j dX)=0$, $1\le j\le4$, are necessary and sufficient for exact recovery in this prescribed two-axis family. They allow distinct axes at every material point. When solved, the componentwise primitives of the four numerator forms and of $dX$ give one rational position with that denominator, closing at the full temporal circle. An arc with arbitrary additional polynomial controls has the larger actual numerator degree of those controls. Its whole-time Gram and closure equations must be formed from that actual position.

The highest null coefficient and its vanishing set alone supply no general rigidity conclusion at degree two or higher. An explicit illustration uses $w=x+iy$ on the round sphere and
$$
 Z=(w-w^3/3,\ i(w+w^3/3),\ w^2).
$$
Then $dZ=(1-w^2,i(1+w^2),2w)\,dw$ has bilinearly null differential and a varying isotropic line. This is an example for the *leading coefficient equation alone*. A complete isometric family would also need all the lower Gram and spatial closure equations. No nonrigid isometric closed sphere, quantitative error floor for multiple harmonics, or positive reach and amplitude claim follows here.

## 4. A global quaternion polynomial across the degree-drop sets

Assume the material surface is connected. The pair of oriented tangent frames $dX,A_\theta$ determines a unique orientation-preserving ambient isometry $R_\theta(p)$ taking one to the other. In any positively oriented material basis it sends both tangents and their **unit** cross product to the corresponding three vectors. This definition is independent of the basis, remains regular across drops of temporal degree, and gives $R_0=I$.

At each $p$ the number of factors furnished by Section 1 equals the actual temporal degree $m(p)$. Indeed $k$ rotations of this type give a coframe of degree at most $k$, so $m(p)\le k$ as well as $k\le m(p)$. Lift $R_\theta(p)$ to a unit quaternion starting at $1$ at time zero. The lift is continuous in the material point by the covering homotopy property, and has the material regularity of the frame. A factor rotates through the full angle $\theta$ with lift $(c,sn)$, where $c=\cos(\theta/2)$ and $s=\sin(\theta/2)$. Consequently the terminal sign of the unique lift at $2\pi$ is $(-1)^{m(p)}$. It is constant on the connected surface. Temporal degree can drop across material points **only by an even number**.

Let $N$ now be the actual maximum degree. At each point the lift is a homogeneous quaternion polynomial in $(c,s)$ of degree $m(p)$. Multiply it by $(c^2+s^2)^{(N-m(p))/2}$, which equals one on the time circle. This gives a unique homogeneous polynomial $q_p(c,s)$ of degree $N$. Uniqueness follows by homogeneity from its values on a half circle, or by ordinary polynomial uniqueness in $s/c$ on $c\ne0$. Its coefficients vary with the regularity of the original material coframe, since they can be recovered by a single fixed linear interpolation from $N+1$ distinct half-angle slopes. In particular local rotation axes may fail to extend across a degree drop while this polynomial remains globally regular. It satisfies
$$
 q_p(1,0)=1,\qquad |q_p(c,s)|^2=(c^2+s^2)^N
$$
for all real $(c,s)$. Conversely any such global polynomial defines a rotation of temporal degree at most $N$ by quaternion conjugation on the physical time circle, and hence a pointwise isometric coframe. Section 2 gives its additional material closure equations. This formulation uses one common fixed maximum degree and the particular lift selected by the initial value. Arbitrary signs chosen independently at different material points would break interpolation.

When the maximum degree is exactly two, every point has degree two or zero. There are global spatial vector fields $w,v$ with
$$
 q(c,s)=\big(1-\tfrac12 s^2|w|^2,\ cs\,w+s^2v\big),\qquad
 w\cdot v=0,\qquad |v|^2=|w|^2(1-|w|^2/4)
$$
on $c^2+s^2=1$. On the degree-two set multiply $(c,sa)(c,sb)$ to obtain $w=a+b$, $v=a\times b$. At a degree-zero point both are zero. Equivalently $[w]_\times=\dot R_0$ and $[v]_\times=\ddot R_0-[w]_\times^2$, by differentiating the displayed quaternion action. This identifies the fields globally without extending either axis. Conversely the two scalar constraints make the displayed quaternion unit for all phases. At every point with $w=0$ the coframe then stays fixed throughout the cycle. At $|w|=2$ necessarily $v=0$, corresponding to two identical axes. A family of maximum degree one belongs to the odd parity class and is covered by the previous single-harmonic result.

## 5. Starting from a genuine infinitesimal bending and its acceleration

Suppose a true infinitesimal isometry $V$ is given along $X$ and $dV=w\times dX$. A compatible second derivative $W$ obeys
$$
 dW=\big([w]_\times^2+[v]_\times\big)dX
$$
for some angular acceleration $v$. Equivalently the second temporal Gram coefficient is zero, given the first-order equation. To see sufficiency of that coefficient for this pointwise representation, subtract $[w]_\times^2 dX$ from $dW$. The result has zero symmetric tangential part. For two independent real tangents the kernel of the symmetric Gram linearization is exactly the three-dimensional image of $\omega\mapsto \omega\times dX$. This equivalence concerns the actual position derivatives $V,W$. It assigns no second derivative to a field supplied only to first order.

Time scaling and an ambient rigid time path allow the following precise change of gauge at time zero:
$$
 w'=c_0+\alpha w,\qquad
 v'=d_0+\alpha c_0\times w+\alpha^2v+\beta w.
$$
Here $\alpha,\beta$ are the first and second derivatives of the time reparametrization and $c_0,d_0$ the initial spatial angular velocity and acceleration of the extra left rigid rotation starting at the identity. The equations follow from the product of the two rotations. If desired $\alpha>0$ and the required local jet can be extended to a positive time clock on a short interval. This calculation specifies an initial jet and makes no assertion that a separately proposed clock preserves a prescribed finite temporal degree.

For a first-order seed choose $|c_0|=1$ and $\alpha>0$ small enough that $0<|w'|<2$ and its directions lie in a common open hemisphere avoiding a fixed pair of antipodes. A global smooth unit perpendicular $e$ is obtained by projecting a fixed unit vector transverse to that cap and normalizing. If $w$ is nonconstant, $c_0$ may also be chosen so $|w'|$ is nonconstant: choose two labels, take $c_0$ nonorthogonal to the difference of their original velocities, and then take sufficiently small $\alpha$. With any global smooth real angle $\psi$, put
$$
 h=w'/|w'|,\quad q_\perp=\sqrt{1-|w'|^2/4}\big(\cos\psi\,e+\sin\psi\,h\times e\big),\qquad
 a=w'/2+q_\perp,\quad b=w'/2-q_\perp .
$$
Both axes are unit and $a+b=w'$, so the first curl vanishes for the actual first-order seed, including the applied spatial rigid motion. The second angular acceleration offered by these two axes is $v_{\rm axes}=a\times b=-w'\times q_\perp$. To match a prescribed $v'$ without changing the time gauge requires the pointwise orthogonality and length conditions of Section 4. On $0<|w'|<2$ they are also sufficient: take $q_\perp=w'\times v'/|w'|^2$. A general incompatible acceleration is a measured residual. One can still vary a single smooth material angle $\psi$ and project the resulting forms onto actual positions.

For clarity write $W_1=[w']_\times$, $W_2=[v_{\rm axes}]_\times$ and $k_0=1-|w'|^2/2$. In the half-angle **slope** $t=\tan(\theta/2)$ the numerator coefficients above take the global form
$$
 M_1=2W_1,\quad M_2=2I+2W_2+2W_1^2,\quad
 M_3=2k_0W_1+2(W_1W_2+W_2W_1),\quad
 M_4=I+2k_0W_2+2W_2^2 .
$$
These follow by using the numerator quaternion $(1+t^2 k_0,t w'+t^2v_{\rm axes})$ in the rotation formula. A true compatible first velocity closes $M_1dX$. If the prescribed actual second-position derivative is also matched then $M_2 dX=2dX+2dW'$ is closed as well. Only the two full material equations $d(M_3dX)=d(M_4dX)=0$ remain in that two-jet-matched family. If either true initial matching condition is approximate, its curl and positional residual remain among the quantities to estimate. A low-mode numerical Jacobi field, a small collection of curl values and a finite spatial projection by themselves settle none of the global reach, displacement or exact-closure conditions.
