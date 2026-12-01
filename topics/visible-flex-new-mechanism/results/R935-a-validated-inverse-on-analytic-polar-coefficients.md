# A validated inverse on analytic polar coefficients

Use the [regular meridian equation](R935-from-the-signed-meridian-gap-to-polar-derivatives-and-the-fifth-work.md) on an even radial coefficient $W$. Here $T_n(\cos\theta)=\cos(n\theta)$, and the series convention is $f=\sum_{n\ge0}f_nT_n$ with the entire constant coefficient $f_0$. Give this real series the norm $\|f\|_r=\sum |f_n|r^n$, $r>1$. The cosine product identity makes this a Banach algebra. Its functions are analytic inside the Bernstein ellipse associated to $r$. All statements use an ellipse inside the singularities of the coefficients.

## 1. Regular division and differentiation

For $z=(u+u^{-1})/2$ one has $S=1-z^2=-(u-u^{-1})^2/4$. For $|u|>1$,
$$
 1/S=-4\sum_{j\ge1} j u^{-2j}.
$$
The bilateral Laurent coefficients of $f$ are $f_0$ at zero and $f_{|n|}/2$ at nonzero indices. If the analytic $f$ vanishes at both $+1$ and $-1$, its quotient $b=f/S$ extends analytically through both endpoints. Extracting the nonnegative Laurent coefficients on the exterior circle now gives
$$
 b_0=-2\sum_{j\ge1}j f_{2j},\qquad
 b_n=-4\sum_{j\ge1} j f_{n+2j}\quad(n>0),\qquad
 \|b\|_r\le\frac{4r^2}{(r^2-1)^2}\|f\|_r .
$$
The quotient has symmetric Laurent coefficients because it is an analytic function of $z$. This is essential. The same one-sided coefficient formula applied to a nondivisible input defines a bounded linear operator, but then does not represent its quotient. A twice divisible numerator is handled by two applications. For $1<r'<r$, $T_n'=n U_{n-1}$ and the elementary cosine sum for $U_{n-1}$ give
$$
 \|f'\|_{r'}\le\frac{2\sup_{n\ge1}n(r'/r)^n}{r'(1-r'^{-2})}\|f\|_r.
$$
The supremum is attained at an integer adjacent to $(r'/r)/(1-r'/r)$. Polynomial derivatives can be taken exactly, using this bound only for the unevaluated error.

To check the divisions in this application, use a scalar Cartesian Fourier term $s^{|j|}c_j(z)e^{ijp}$ and $D_m=S\partial_z-mz$. Its $z$-derivative becomes $s^{|j|-2}D_{|j|}c_j$. Each product at output frequency $k$ leaves the nonnegative integer power $S^{(|j|+|l|-|k|)/2}$ for $j+l=k$. With $A=s^{k-1}A_0$, $D=s^{k-2}D_0$, $B=s^{k-4}B_0$ in the meridian equations and $H=S^2\rho''/\rho$, the regular scalar residual numerator is
$$
 N=\frac{k}{k-1}D_{k-3}D_{k-1}A_0+kH A_0-
       (kD_{k-2}D_0+k^2 B_0)/R .
$$
Here $r_{\rm rhs}=N/S^2$. At either elliptic pole the given regular analytic symmetric tensor has an analytic local solution of the linear strain equations. In a graph chart $X=(x,y,F)$ these equations reduce by the two-dimensional strain compatibility identity to a scalar linear equation with principal coefficients $\operatorname{cof}\nabla^2 F$ for the vertical displacement. At an elliptic pole these coefficients are definite. Solve locally by analytic Cauchy data along a noncharacteristic line, and recover the two in-plane displacements by the compatible symmetrized gradient. Rotating the local solution on a small invariant disk and projecting onto harmonic $k$ yields $w=s^{k+1}W$ with $W$ analytic at that pole. Substitution in the identity for $J_k+V_k$ proves $N(\pm1)=N'(\pm1)=0$ exactly. This argument applies also to a tensor produced by a finite analytic Cartesian trial: the harmonic powers and the tensor must come from that same field. Independently perturbed component intervals are bounded by the linear coefficient operator only after this divisibility is established for the actual underlying function. The reconstructed vertical coefficient has one apparent factor $1/S$ multiplying $R D_{k-1}A_0/(k-1)+(-zR+SR')A_0-D_0$. The local solution makes its vertical degree $s^k$, hence this numerator vanishes at both poles. The regular horizontal coefficients are $(k-1)W/(2k)$ and $(k+1)SW/(2k)-A_0/(k-1)$.

## 2. A compact scalar inverse with checkable norm

Set $\mathcal T_k=(-J_k)^{-1}$ for $k\ge2$. For a polynomial input $y=\sum y_n T_n$ and output $x=\mathcal T_k y$ let $d_n=(n+k)(n+k+1)$, and take each parity separately from the highest degree down. With $b_n=(2-\mathbf1_{n=0})(2k+1)$ the equations are
$$
  x_n=(y_n-b_n A_n)/d_n,\qquad A_n=\sum_{m>n,\ m=n\bmod 2}m x_m .
$$
Indeed $S T_n''-zT_n'=-n^2T_n$ and multiplication of $U_{n-1}$ by $z$ gives exactly the stated lower coefficients. The next accumulator is
$$
 A_{n-2}=(1-nb_n/d_n)A_n+n y_n/d_n .
$$
The first factor is $(n-k)(n-k-1)/d_n$ when $n>0$, in $[0,1]$ for integer $n,k$. It is one when $n=0$. Consequently on the input column $T_n$ the diagonal is $1/d_n$ and the absolute value of each earlier same-parity coefficient is at most $2(2k+1)n/(d_m d_n)$. Splitting the earlier indices at $n/2$ bounds the weighted operator norm on inputs of index at least $n\ge2$ by
$$
 \beta_n=\frac1{d_n}+\frac{2(2k+1)}{1-r^{-2}}
 \left(\frac4{n^3}+\frac{r^{-\lfloor n/2\rfloor}}{n k(k+1)}\right).
$$
This tends to zero and proves compactness of $\mathcal T_k$. A global norm bound follows from the finitely many earlier column sums and $\beta_n$.

The quartic circular profile has $V_k=N_V/U^2$ with $U=b+(1-b)z^2$ and
$$
 N_V=(k^2-1)[b(1-b)(1-3z^2)-2(1-b)^2z^4].
$$
Write $A=(1+b)/2$, $B=(1-b)/2$, $d=\sqrt b$ and $\gamma=-B/(A+d)$. The Chebyshev coefficients of $U^{-2}$ are $A/d^3$ and $2\gamma^j(A/d^3+j/d^2)$ at degree $2j>0$. This follows by differentiating the cosine series of $(A+B\cos2\theta)^{-1}$ in $A$ at fixed $B$. Its tail in the weighted norm has an explicit geometric sum when $|\gamma|r^2<1$.

To solve $(J_k+V_k)W=h$, form $K=I-\mathcal T_k V_k$ and the right side $-\mathcal T_k h$. In the resonant third harmonic add the rank-one map $W\mapsto W(0)\,T_0$ to $K$. On compatible forcing choose the center-zero solution or add the prescribed center to the right side. For the homogeneous ground normalized by $W(0)=1$, use right side $T_0$. At the exact root a regular solution with that prescribed center already exists. The augmentation does not silently assert compatibility of general forcing.

Choose any finite left inverse proposal $R_0$, acting as the identity outside its even Chebyshev block. Certify $\eta=\|I-R_0 K\|_r<1$ by enclosing each finite weighted column sum and the analytic tail. In detail, truncate $V_k$ at index $M$, with remainder norm $\epsilon$. For input index $j$ above the proposal block and $j>M$, multiplication by that polynomial gives only degrees at least $j-M$. Thus the remaining column defect is at most
$$
 \|R_0\|_r\big(\beta_{j-M}\|V_{k,\mathrm{pol}}\|_r
 +\|\mathcal T_k\|_r\epsilon+\mathbf1_{k=3}r^{-j}\big).
$$
The last term is the center evaluation. For smaller columns use the actual completed polynomial matrix and add $\|R_0\|_r\|\mathcal T_k\|_r\epsilon$. The augmented operator is the identity plus a compact operator. A strict left defect gives injectivity and then surjectivity by the Fredholm alternative, with inverse norm at most $\|R_0\|_r/(1-\eta)$. A proposal need not be an exact inverse. The referenced code rounds its entries to intervals and checks the actual residual of the represented matrix, uniformly over the interval for $b$. For a rounded proposal interval this works for every enclosed representative, in particular for its chosen fixed real entries.

These are estimates in the analytic coefficient norm. The previously measured signed $H^1$ gaps retain their original meaning. This calculation neither remeasures their Sturm counts nor treats them as bounds in a different norm.

## 3. The compatible fifth work from the coefficient enclosures

For the two axes take the same auxiliary threefold first velocity and $P=\operatorname{diag}(\sigma+q,\sigma-q,1)$. Auxiliary second-order fields $W$ depend linearly on $P$, and auxiliary third-order fields $U$ depend quadratically on $P$ when the same linear inverses are used. Use the augmented inverse with $W_k(0)=0$ for the normalized resonant radial coefficient in the third field. At the compatible root this is a valid representative. Changing that third field by a first bending $V(J(w))$ amounts through fourth degree to the load substitution $u=tw+t^3J(w)$ in the all-phase family, including the induced fourth coefficient $D_{J(w)}U_2(w)$. Through fifth degree this substitution leaves the leading degree-five compatibility class unchanged, since all lower metric coefficients vanish identically in the load. A change by an infinitesimal rigid field is removed by a formal rigid motion. This identifies the normalization of the work here without transferring a fitted derivative gauge estimate.

For a purely algebraic extension to other $q$ use the fixed circular surface, never the inverse of $P$. Let $v_0=dV$, $v_1=dW$, $v_2=dU$, and let $\mathcal R_X(D)$ be the pointwise rotation least-squares inverse on $X$, using its induced metric. If $\ell^i=g_X^{ij}X_j$ and $n$ is either normal, then
$$
 \mathcal R_X(D)=(I-nn^\top/2)\sum_i\ell^i\times D_i .
$$
This follows from the positive normal equation with matrix $I+nn^\top$. Compute the first three auxiliary rotation coefficients by
$$
 Y_j=\mathcal R_X\left((j+1)v_j-
       \sum_{m=0}^{j-1}Y_m\times(Pv_{j-m-1})\right),\qquad j=0,1,2 .
$$
At the compatible parameters $LY/\det L$ is the physical rotation. For each of the two symmetric tensors $M$ in the [Darboux reduction](R935-the-fifth-compatibility-work-from-spatial-fields-through-order-three.md), take its auxiliary component products with $P$ inserted between the derivatives. Define $C_{i,0}=\ell^j M_{ij}$ and
$$
 C_{i,j}=-\sum_{a=1}^2\ell^a\sum_{m=0}^{j-1}C_{i,m}\cdot(Pv_{j-m-1,a}),\qquad j=1,2 .
$$
Here the spatial coordinate index is $a$ and the time-coefficient index is $j$. This one-form belongs at every order to the unperturbed tangent plane and is dual to $dX+t P dV+t^2P dW$ through the required order when tested against that perturbed tangent frame. The physical stress contraction is independent of the chosen dual extension off the actual tangent plane because the derivative of the rotation is tangential modulo the required power. Thus the same Stokes formula gives the reduced work. For angular averages and radial integrals divided by two the common $k=3$ multiplier is $-9/4$. This also follows by multiplying $-9/16$ by two for each normalization.

Every expression above is polynomial in $q$. The part with $M=dW^\top P\,dW$ has coefficient degree three in $P$ before taking one further rotation or one-form order. The part with $M=dV^\top P\,dW+dW^\top P\,dV$ has degree two before two further orders. The extended scalar therefore has degree at most four. Forcing the augmented resonant inverse away from compatibility defines this particular polynomial extension. Its values at off-curve parameters do not assert solvability of the third metric equation there. Exact Lagrange interpolation at five rational nodes gives the value at the compatible positive interval and at its negative. The negative changes the two elliptical axes by a right angle, corresponding to a threefold first phase $3\pi/2$, the opposite representative of $\pi/2$ with the same self-pairing. Same strictly signed true intervals at the two axes control every first phase by the [three-weight identity](R935-all-first-phases-of-the-threefold-fifth-order-compatibility-work.md).

In the coefficient calculation, the fields and the entire one-forms are obtained from smooth ambient Cartesian data and the globally defined smooth least-squares map $\mathcal R_X$, also off the compatible curve. Taking their exterior derivative and angular average yields the scalar density relative to $dz\,dp$, which equals the round material area density up to orientation. This density is smooth through each pole. An apparent negative even power $S^{-m}$ in its zero harmonic can therefore be removed exactly $m$ times by Section 1. Its integral against $dz/2$ uses $\int_{-1}^1 T_{2j}\,dz/2=1/(1-4j^2)$, with odd coefficients integrating to zero.

