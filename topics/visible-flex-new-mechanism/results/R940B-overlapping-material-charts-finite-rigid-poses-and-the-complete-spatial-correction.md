# Overlapping material charts, finite rigid poses and the complete spatial correction on a sphere

Let $X:S^2\to\mathbb R^3$ be a $C^2$ immersion and $h=X^*e$. All weights below are fixed in material coordinates. Let $w_j\in C^2(S^2)$, $w_j>0$, $\sum_jw_j=1$; put $Z_j=R_jX+a_j$, with each $R_j\in SO(3)$ and $a_j\in\mathbb R^3$ constant on the material sphere, and set $Y=\sum_jw_jZ_j$. For a time-dependent family all statements in the first two sections hold at each time. Both the poses and the physical input can depend on time.

## 1. The metric actually produced by overlapping poses

For a tangent $v$, let $x=dX(v)$, $q=\sum_jw_jR_jx$, $b=\sum_j dw_j(v)(Z_j-Y)$ and $V=\tfrac12\sum_{ij}w_iw_j|(R_i-R_j)x|^2$. Differentiation of a single position and expansion of a weighted square give

$$
 dY(v)=q+b,\qquad |q|^2=|x|^2-V,\qquad
 (Y^*e-h)(v,v)=2q\cdot b+|b|^2-V.
$$

In particular, if $|x|=1$ and $|dY(v)|^2\ge1-\eta$ for $0\le\eta<1$, then

$$
 [\sqrt{1-\eta}-\sqrt{1-V}]_+
 \le |b|\le
 \left(\sum_j w_j|Z_j-Y|^2\right)^{1/2}
 \left(\sum_j |dw_j(v)|^2/w_j\right)^{1/2}.
$$

The first bound is the triangle inequality and the second is weighted Cauchy–Schwarz. A disagreement between the local rotations therefore gives a precise local amount to be supplied by genuine spatial variation of their weighted positions.

For two poses let $w_1=1-w$ and $w_2=w$. Assume $R_1^TR_2$ has rotation angle $\theta$ and unit axis $e$. At any regular value $c$ strictly between the minimum and maximum of $w$, each component of $w=c$ is a compact regular circle. At a maximum of $X\cdot e$ on that component, normalize a tangent $v$ to $|dX(v)|=1$. Then $dw(v)=0$ and $dX(v)\perp e$. Consequently

$$
 |dY(v)|^2=1-4c(1-c)\sin^2(\theta/2).
$$

The formula uses arbitrary translations of either pose. If $w$ is nonconstant and $1/2$ is in its range, regular values strictly between its extrema approach $1/2$ by Sard's theorem for a $C^2$ scalar on a surface. If $w$ is identically $1/2$, take a maximum of $X\cdot e$ on the sphere; every tangent there maps perpendicular to $e$, and $dw=0$. In either case the supremum of the relative error against $h$ is at least $\sin^2(\theta/2)$. With $(1-\eta_1)g\le Y^*e$ and $h\le(1+\eta_0)g$ for a different fixed target $g$, the corresponding necessary inequality is $4c(1-c)\sin^2(\theta/2)\le(\eta_0+\eta_1)/(1+\eta_0)$. These are bounds for the two-pose interpolation at a fixed physical time.

## 2. Four positive weights retain both material coordinates and all spatial derivatives

Write $p\in S^2\subset\mathbb R^3$ for the smooth parameter sphere, choose four or more unit vectors $c_j$ with affine span $\mathbb R^3$, and take $k>0$. Define

$$
 W_j(p)=\frac{\exp(kc_j\cdot p)}{\sum_l\exp(kc_l\cdot p)}.
$$

Let $C$ have rows $(c_i-c_0)^T$ for $i>0$. Then $C$ has rank three, and on the weight image

$$
 p=k^{-1}(C^TC)^{-1}C^T\big(\log(W_i/W_0)\big)_{i>0}.
$$

Every weight has a positive minimum. The right hand side and its two derivatives are bounded on a neighborhood of the compact image. It supplies an explicit left inverse, so $W$ embeds the sphere and $dW$ has rank two at every point, including the parameter poles.

Starting from the full fitted position $Y$, allow additional vector translations with scalar coefficients $1,W_i,W_iW_j$. At any specified material point $p_*$ they realize an arbitrary value, two first derivatives and three symmetric second derivatives. Indeed $W-W(p_*)$ vanishes there and its differential is injective. Linear functions of this difference therefore prescribe both first derivatives. Their actual Hessian is known. The Hessians of the quadratic functions of the same difference at $p_*$ are $2(dW)^T A(dW)$, where $A$ ranges over all symmetric matrices. These exhaust the symmetric two-tensors, and a constant supplies the value. The Hessian argument works equally well with any given material connection. This proves pointwise surjectivity; a common choice of coefficients throughout a region is still required.

For finitely many distinct labels $p_i$ their weight vectors are distinct. The polynomial $L_i(W)=\prod_{j\ne i}\|W-W(p_j)\|^6/\|W(p_i)-W(p_j)\|^6$ equals one at $p_i$ and has zero two-jet at all other listed points. Divide the desired jet at $p_i$ by the nonvanishing local scalar $L_i$, apply the preceding degree-two construction there, multiply by $L_i$ and sum over $i$. This gives one globally smooth position with all specified jets. The sparse position proposal can thus be checked on the rest of the sphere, with any displacement, metric and rolling-ball changes there counted.

## 3. Approximation, an exact terminal chord and the original fixed metric

Let $U(p,t)$ be any vector correction on the compact material sphere and a closed time interval, with continuous spatial derivatives through order two; impose the corresponding continuous mixed derivatives if temporal two-jets into $C^2$ are desired. Assume $U(p,0)=0$. Vector polynomials in $W$ and $t$, zero at $t=0$, approximate $U$ in these norms. To see this directly, extend the logarithmic inverse from section 2 to a neighborhood of the image, project its result radially onto the sphere there, compose with $U$, and multiply by a smooth cutoff which is one near the compact weight image and zero outside that neighborhood. This gives an extension to the full ambient weight cube. Tensor product Bernstein polynomials on the cube and time interval approximate all stipulated derivatives. In one variable the derivative of order $j$ is the Bernstein average of forward differences multiplied by $n(n-1)\cdots(n-j+1)$; $n^j$ times a forward difference is an average of the corresponding derivative over a cube of side $1/n$. Uniform continuity and the vanishing binomial variance give uniform convergence, including at both endpoints. Taking successive differences in the product variables gives the mixed assertion. Subtracting the approximant at time zero preserves closure there and convergence in the stated norms.

A prescribed terminal chord vector can be kept exactly throughout refinement. For distinct labels $A,B$ put

$$
 L(W)=\frac{(W-W(A))\cdot(W(B)-W(A))}{\|W(B)-W(A)\|^2}.
$$

It has $L(A)=0$ and $L(B)=1$. Add $t L(W)$ times the remaining terminal chord-vector discrepancy (rescale time to $[0,1]$). The discrepancy tends to zero and the bounded derivatives of the fixed lifting preserve convergence. A prescribed flat endpoint clock can be kept by taking the polynomial in its geometric parameter before composing with the same clock. If only the chord length, or a one-sided bound for it, is required, its direction remains free. For the simpler degree-one terminal translations $Da_j$, put $v_j=W_j(B)-W_j(A)$. The minimum sum of squared coefficient changes producing a chord-vector correction $b$ is attained at $\Delta a_j=v_jb/(D\sum v_l^2)$, obtained by the adjoint of the rank-three endpoint map. In the linearized spatial fit with positive normal matrix $H$ and terminal Jacobian $J$, the corresponding compliance matrix is $JH^{-1}J^T$. If the unconstrained terminal chord is $d$ and the prescribed upper length is $l>0$, the active solution has chord $(I+\lambda JH^{-1}J^T)^{-1}d$ with norm $l$; this follows from stationarity with a multiplier for the squared norm. On the positive-definite range this norm decreases strictly in $\lambda$ until it reaches $l$. The exact translation lift above works on the actual nonlinear rotation step as well.

The result concerns spatial representation. With a given candidate and strict margins, uniform two-jet approximation keeps the finite measured errors continuous at regular points. Existence of a macroscopically moving isometry with the required reach, and full-surface verification of any finite candidate, remain separate questions. The B0 implementation measures both signs and orders of its actual contact pairs, both rigid-registration components and all three entries of the metric of that same field.

The weighted rigid-motion model has a precedent in the deformation graph of Sumner, Schmid and Pauly, *Embedded deformation for shape manipulation*, 2007, [DOI 10.1145/1276377.1276478](https://doi.org/10.1145/1276377.1276478). Here the weights live on the fixed parameter sphere, the jets are derivatives of one position, and the terminal chord and metric are compared at the same material labels.
