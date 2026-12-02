# A global rotation action for the fixed-metric closing equation and an eighth-degree reading of seventh work

Let $X:M\to\mathbb R^3$ be an oriented $C^2$ embedded sphere and fix its material metric $g=X^*e$. The zero set of an explicit first-order Euler–Lagrange equation parametrizes its orientation-compatible isometric immersions up to translation. The equation is quadratic in a Cayley coordinate and its linearization in a moving frame has constant first-order part. A six-jet on this same metric gives an exact formula for the next radial obstruction from only the first four spatial fields. The statements below do not require a convergent flex series. For the high-frequency estimate and formal Taylor expansions take the smooth reference and smooth spatial data, as in the [sixth-order sphere](R935-a-strictly-thick-analytic-mixed-sphere-with-a-complete-isometric-jet-through-degree-six.md).

## The rotation equation and its action

Identify a vector $a$ with the skew operator $[a]v=a\times v$. For vector one-forms $u,v$, write $u\cdot\wedge v$ and $u\times\wedge v$ for the two-forms with values $u_1\cdot v_2-u_2\cdot v_1$ and $u_1\times v_2-u_2\times v_1$ on a positive coordinate pair. For $R:M\to SO(3)$ put $[\alpha]=R^{-1}dR$ and set
$$
 \mathcal S_X(R)=\int_M\alpha\cdot\wedge dX,\qquad
 \mathcal E_X(R)=R^{-1}d(RdX)=\alpha\times\wedge dX .
$$
These expressions use the actual fixed $X$. In a variation $\dot R=R[b]$, differentiating gives $\dot\alpha=db+\alpha\times b$. Stokes' theorem removes the integral of $db\cdot\wedge dX$. The scalar triple product gives the sign
$$
 d\mathcal S_X(R)[R[b]]=-\int_M b\cdot\mathcal E_X(R).
$$
Consequently $R$ is critical precisely when $RdX$ is closed. The sphere is simply connected, so integration then gives a global $C^2$ immersion $F$ with $dF=RdX$, unique up to a constant vector, for every $C^1$ solution $R$. All three Gram components equal $g$ exactly. Conversely a $C^2$ immersion inducing $g$ gives a unique $C^1$ pointwise rotation by sending the two oriented reference tangent vectors and their oriented normal to the corresponding target frame. This construction is independent of the tangent basis. Constant left multiplication of $R$ and translation of $F$ are the ambient orientation-preserving Euclidean gauge. A fixed ambient reflection can be handled separately in testing congruence. Embeddings and the strict reach margin persist for sufficiently small $C^2$ perturbations of the strictly thick reference. The assertion concerns a neighborhood and supplies no macroscopic load.

In a neighborhood of the identity use $R=(I+[w])(I-[w])^{-1}$. The vector of the body differential is $2(dw-w\times dw)/(1+|w|^2)$, as follows by differentiation of the Cayley formula or of the unit quaternion $(1,w)/\sqrt{1+|w|^2}$. The exact action and exact equation are therefore
$$
 \mathcal S_X=2\int_M\frac{(dw-w\times dw)\cdot\wedge dX}{1+|w|^2},
 \qquad (dw-w\times dw)\times\wedge dX=0 .
$$
For $w=\sum_{j\ge1}t^jw_j$ the equation at degree $n$ reads
$$
 K_Xw_n=\sum_{i+j=n}(w_i\times dw_j)\times\wedge dX,\qquad
 K_Xb=db\times\wedge dX=d(b\times dX).
$$
Its kernel consists of rotation fields of global infinitesimal isometries, including constant rotations. Indeed $K_Xb=0$ gives $dY=b\times dX$ by integration. Conversely the linearized Gram identities imply pointwise that $dY=b\times dX$ for a unique $b$: in orthonormal tangents the two tangent columns have three independent skew-compatible entries, exactly the three coefficients of $b$. The Hessian at $I$ in body coordinates is $-\int c\cdot K_Xb$ and is symmetric, also directly by integration by parts. Fix the left gauge locally by $\int_M w\,dA_g=0$. The derivative of this condition in constant left rotations is an invertible scalar multiple of the identity at $R=I$. Criticality on this slice implies full criticality by invariance.

The body-coordinate differential everywhere is
$$
 D\mathcal E_X(R)[R[b]]=K_Xb+(\alpha\times b)\times\wedge dX .
$$
The perturbation is an order-zero multiplication. The equation is equivalent, for reflection-invariant gluing in the [hemisphere construction](R935-exact-northern-hemisphere-and-the-nonlinear-equatorial-closing-trace.md), to existence of the corresponding critical rotation. It also describes closed immersions outside that gluing ansatz.

## The size of the reference inverse on a thick analytic meridian

Here is a Sobolev consequence of the [reference spectral gap lemma](R935-high-angular-spectral-gaps-preserving-finitely-many-meridian-conditions.md). Assume its conclusion at the **selected fixed** meridian, in the equatorial parity sectors being used: for all sufficiently large angular $m$,
$$
 {\rm dist}(0,\sigma(H_m))\ \ge c/\log^2(2+m),\qquad
 H_m=-\partial_\xi^2+m^2-(m^2-1)p(\xi).
$$
Suppose the remaining complement has its stated finite gaps; remove all genuine kernel directions and work on the solvable range. For every integer $s\ge0$ and $\delta>0$, a right inverse on this range satisfies
$$
 \|b\|_{H^s(M)}\le C_{s,\delta}\|f\|_{H^{s+2+\delta}(M)},
 \qquad K_Xb=f .
$$
Here and below a vector two-form is measured using a fixed smooth area form. The estimate is an upper bound, with $m^2\log^2(2+m)$ the high-angular loss in the construction. It asserts no optimal lower bound. For $X=L X_c$ with a constant nonsingular affine linear part, $K_{LX_c}(Lb)=\det(L)L^{-T}K_{X_c}b$ identically. It suffices to prove the estimate for the circular meridian; equivalent smooth metrics define equivalent Sobolev norms.

First remove the poles from the forced region. In a positive orthonormal tangent frame, put $b=v+hn$ with $v$ tangent and adopt $D_i n=-S e_i$. The two tangential components of $K_Xb/dA$ are $-(\nabla h+Sv)$ and its normal component is $\operatorname{div}v-\operatorname{tr}(S)h$. On sufficiently small fixed polar disks $S$ is definite with bounded smooth inverse. Given $f/dA=f_T+f_n n$, solve
$$
 -\operatorname{div}(S^{-1}\nabla h)-\operatorname{tr}(S)h
    =f_n+\operatorname{div}(S^{-1}f_T),\qquad h|_{\partial}=0,
 \quad v=-S^{-1}(\nabla h+f_T).
$$
After multiplication by the sign of $S$, the Dirichlet form is coercive on a sufficiently small disk by Poincaré. Interior and boundary elliptic estimates give $\|h\|_{H^{s+1}}+\|v\|_{H^s}\le C_s\|f\|_{H^s}$, including $s=0$ by the energy estimate. Cut this solution off inside each disk, identically one on a smaller disk, and subtract its image under $K_X$ from $f$. The commutator differentiates only the cutoff. The remainder is supported on a fixed compact latitude band, is solvable whenever $f$ is, and obeys the same bounds.

For this remainder $\int_M f=0$, as $K_Xb=d(b\times dX)$. Take a componentwise Hodge primitive $\gamma=d^*\Delta^{-1}f$ for a rotationally invariant smooth metric on the sphere, with $\|\gamma\|_{H^{s+1}}\le C_s\|f\|_{H^s}$. It is closed on the smaller polar disks. Subtract $d(\chi h)$ there using a scalar primitive of each component normalized by zero mean, and a smooth radial cutoff equal to one near the tip. Poincaré and $dh=\gamma$ give the same $H^{s+1}$ bound, with the resulting $\gamma$ compactly supported on a possibly larger fixed band. Solve the linear strain equation
$$
 2\operatorname{sym}\langle dX,dY\rangle=-T,\qquad
 T=2\operatorname{sym}\langle dX,\gamma\rangle .
$$
Then $dY+\gamma=b\times dX$ pointwise, so $K_Xb=d\gamma=f$. Solvability of $f$ implies solvability of this strain equation: $b_{\rm sol}\times dX-\gamma$ is closed and has a global primitive. One may choose all radial cutoffs and primitives equivariantly, including reflection if a parity is specified.

For completeness write $u=\operatorname{sech}\xi$, $z=\tanh\xi$, $\rho=uV$, and $p=V''/V$. In the real Fourier convention $T_{\xi\xi}=E\cos m\theta,\ T_{\xi\theta}=J\sin m\theta,\ T_{\theta\theta}=G\cos m\theta$, the circular strain solve for displacement amplitudes $a,b_\theta,c$ in the radial, azimuthal and vertical directions is
$$
 H_m\beta=R_m=\frac{m(E+(p-1)G)/2+J'+2zJ}{Vu^2},\quad
 b_\theta=u\beta,\quad a=-G/(2\rho)-m b_\theta,\quad
 c=\frac{\rho b_\theta'-\rho'(ma+b_\theta)+J}{m u^2}.
$$
The complementary sine convention is equivalent by rotation. These equations result by solving the angular strain for $a$, the mixed strain for $c$, and substituting in the meridian strain. Only high $m$ use the displayed division. On the support of $\gamma$ all coefficients and their derivatives are bounded, and $\|R\|_{H^k({\rm cyl})}\le C_k\|f\|_{H^k(M)}$ from the one-derivative gain of the primitive. The norms may equivalently retain any tangential Fourier weights, since every cutoff is radial and the cylindrical vector frame only shifts Cartesian angular indices by one.

On the full cylinder (or the parity half-cylinder) the spectral theorem bounds $\|\beta_m\|_2\le C\log^2(2+m)\|R_m\|_2$ at high $m$. To see the radial count as well, integration by parts in the scalar equation gives
$$
 \|\beta_m'\|_2\le C\big((1+m)\|\beta_m\|_2+
                    (1+m)^{-1}\|R_m\|_2\big).
$$
Use $\beta_m''=(m^2-(m^2-1)p)\beta_m-R_m$ and its derivatives inductively. All derivatives of the fixed $p$ are bounded. In the norm $H^k_m$ with squared Fourier weight $(1+m^2+\eta^2)^k$ in radial frequency $\eta$, this yields, for $k\ge2$,
$$
 \|\beta_m\|_{H^k_m}\le C_k\big((1+m)^k\|\beta_m\|_2+
                                     \|R_m\|_{H^{k-2}_m}\big).
$$
For the half-line the parity extension gives the same estimate. In reconstructing $dY$ on compact bands the largest multipliers are $m^2\beta$, $m\beta'$ and $\beta''/m$, with at most one derivative or one angular factor on $T$. Thus summing with $k=s+2$ bounds $b$ on any fixed band by the claimed norm. For a remaining source-free pole the normal component of this $b$ satisfies the homogeneous scalar elliptic equation displayed above. The square-integrable scalar meridian branch is precisely the pole-regular branch: at zero spectral parameter the homogeneous exponents are $\pm m$ in polar radius, and smooth rotational Taylor coefficients give the regular Frobenius solution. Alternatively the strain solution on the solvable range agrees in each high mode with the existing smooth solution there by uniqueness up to a global kernel. Estimate its interior extension by the homogeneous Dirichlet problem on a smaller coercive disk, taking the trace on an overlap band. One extra derivative of the normal component is available there for this purpose directly from $\nabla h=-Sv$ on the source-free band: the $H^s$ bound on $b$ bounds $h$ in $H^{s+1}$ on the overlap and its trace in $H^{s+1/2}$. This controls the whole polar solution in $H^s$. The finitely many low modes on their compatible range are bounded fixed ordinary differential solves with the same elliptic caps (translations and constant rotations are fixed). The proof for smooth range data extends to its Sobolev completion.

The order-zero perturbation of $K_X$ in the body differential is small as a multiplication on any fixed $H^s$ when $\alpha$ is small in sufficiently many derivatives. Composing it with the displayed right inverse still loses derivatives; this estimate does not furnish a Neumann inverse at nearby rotations or a nonlinear implicit function theorem.

## Physical cofactor work from an action coefficient

Write $B(A,B)=2\operatorname{sym}\langle dA,dB\rangle$ and $Q(A)=\langle dA,dA\rangle$ as symmetric two-tensors. For an infinitesimal isometry $Y$, let $a$ be its rotation, $dY=a\times dX$, and let $\dot C_Y$ be the variation of the cofactor of the second fundamental form, including the inverse area density used in physical work. Intrinsically the contraction under the integral is $\operatorname{cof}_g(\dot{\mathrm{II}}_Y):T\,dA_g$: the metric and its area have zero first variation. Choose the orientation in which $n\,dA=dX_1\times dX_2$ in positive coordinates and $\mathrm{II}_{ij}=n\cdot D_i dX_j$. This agrees with the numerator-normal and minus-two-off-diagonal convention of [the physical cofactor calculation](../scripts/r935_two_secondary_pole_balanced_fifth_work.py).

For any vector one-form $\Gamma$ one has the exact adjoint identity
$$
 \int_M a\cdot d\Gamma
  =\tfrac12\int_M\dot C_Y:2\operatorname{sym}\langle dX,\Gamma\rangle.
$$
Here and below the work integral includes its natural density. In an oriented orthonormal tangent basis, $K_Xa=0$ says $d_1a=Ae_1+Be_2$, $d_2a=Ce_1-Ae_2$. Differentiating the normal and the tangent vectors of an infinitesimal isometry gives $\dot{\mathrm{II}}_{ij}=n\cdot(d_i a\times e_j)$, hence its cofactor matrix is $\left(\begin{smallmatrix} C&-A\\-A&-B\end{smallmatrix}\right)$. Integration by parts $\int a\cdot d\Gamma=-\int da\cdot\wedge\Gamma$ now gives each entry of the formula, including the mixed sign.

Suppose $F_{<n}=X+\sum_{i=1}^{n-1}t^i W_i$ has Gram error $t^n E_n+O(t^{n+1})$ for some $n\ge2$. Build its oriented approximate rotation independently of coordinates. Let $n_t$ be its unit normal and let $M_t$ send each tangent column of $X$ to the corresponding tangent column of $F_{<n}$ and $n$ to $n_t$. It is defined globally as a linear map of the ambient three-space at every material point. For small $t$, put $R_t=M_t(M_t^TM_t)^{-1/2}$. The Gram error gives $M_t^TM_t=I+O(t^n)$, so $[t^i]R_t dX=dW_i$ for $1\le i<n$. Set $\Gamma=[t^n]R_t dX$. Exact pointwise orthogonality of $R_t$ implies
$$
 2\operatorname{sym}\langle dX,\Gamma\rangle=-E_n,\qquad
 \mathcal E_X(R_t)=t^n d\Gamma+O(t^{n+1}).
$$
The zero-order body time derivative is precisely the rotation $a$ of $W_1$. Applying the first variation and the adjoint identity gives
$$
 [t^{n+1}]\mathcal S_X(R_t)
     ={1\over2(n+1)}\int_M \dot C_{W_1}:E_n .
$$
The sign and the constant here use ordinary Taylor coefficients, without factorial normalization of $W_i$. The same identity paired with another testing primary follows directly by testing $\mathcal E_X$ against its rotation field.

Write $R_t=\operatorname{Cayley}(w(t))$. If its Cayley polynomial is cut after degree $d$, the change of coordinate is $O(t^{d+1})$ in $C^1(M)$. The first variation at $R_t$ is $O(t^n)$, and the second derivative of the action stays bounded on a small $C^1$ ball, by its displayed explicit integrand. Taylor's formula bounds the action change by $O(t^{n+d+1})+O(t^{2d+2})$. In particular a six-jet gives the implementable identity
$$
 \boxed{\ \int_M\dot C_{W_1}:E_7
      =16[t^8]\,\mathcal S_X\!\left(\operatorname{Cayley}
                           \big(\textstyle\sum_{i=1}^4 t^iw_i\big)\right)\ },
 \quad E_7=B(W_1,W_6)+B(W_2,W_5)+B(W_3,W_4).
$$
An analogous four-jet gives $\int\dot C_{W_1}:E_5=12[t^6]\mathcal S_X(\operatorname{Cayley}(\sum_{i=1}^3t^iw_i))$. These evaluations use the full fixed material sphere. At a metric at which the requisite lower equations hold, changing an unavailable higher coefficient in constructing $R_t$ has no effect on the specified reading.

For the eighth-degree calculation use the actual fifth-order transverse correction in $W_3$ and then solve the **full** order-four source $B(W_1,W_3)+Q(W_2)$. For the $3,13$ ray, $W_2$ has even frequencies at most 28, $W_3$ has odd frequencies at most 43, and the physical angular tensor has spins $0,\pm2$. Thus all even channels from 0 through 58 are a safe order-four set. Restricting $W_4$ to the thirteen even modes sufficient for projection onto the two primaries at fifth order has no such justification at eighth action degree. Any additional genuine kernel at this order requires its own range condition. Normalize $W_3$ by the chosen load gauge; its free $13$-mode coefficient is the one that kills the transverse fifth pairing along the simple ray. The two actual secondary poles, if used for selecting the metric, must be restored in $W_3$ wherever their eigenvalues are nonzero. For a numerical near-root the action coefficient is a diagnostic with a lower-order defect, whereas the boxed coefficient is an obstruction on an exact six-jet.

At orders through four an orthonormal tangent frame $(e_1,e_2)$ of the reference gives three columns for $M_t$ by adjoining $n_t$. No matrix square root is needed in these four coefficients when the Gram is correct through four, since $M_t^TM_t=I+O(t^5)$. One can nevertheless take its polar part when checking discrete data. Extract $[w]=(R-I)(R+I)^{-1}$ at the identity by series. Put $D_0=1$ and recursively compute the scalar fields
$$
 D_k=-\sum_{\substack{i,j\in\{1,\ldots,4\}\\i+j\le k}}
          (w_i\cdot w_j)D_{k-i-j}.
$$
Writing absent terms as zero, the eighth integrand is twice
$$
 \sum_{k+i=8}D_k\,dw_i\cdot\wedge dX-
 \sum_{k+i+j=8}D_k\,(w_i\times dw_j)\cdot\wedge dX ,
 \qquad 1\le i,j\le4,\quad k\ge0 .
$$
The direct action evaluation uses one derivative of each rotation coefficient. There is a second form that avoids differentiating the highest rotation. More generally, for $d\ge2$ and a jet satisfying the rotation equation through degree $d$, define $w^-=\sum_{i=1}^{d-1}t^i w_i$ and $G_d=\sum_{i+j=d}(w_i\times dw_j)\times\wedge dX$. Then
$$
 [t^{2d}]\mathcal S_X(\operatorname{Cayley}(w^-+t^d w_d))
 =[t^{2d}]\mathcal S_X(\operatorname{Cayley}(w^-))
       +2\int_M w_d\cdot G_d .
$$
In fact $\mathcal E_X(\operatorname{Cayley}(w^-))=-2t^dG_d+O(t^{d+1})$, since the lower equations vanish. The first variation in coordinate direction $t^dw_d$ therefore contributes $4\int w_d\cdot G_d$ to degree $2d$. Half the reference Hessian in Cayley coordinates contributes $-2\int w_d\cdot K_Xw_d$; the factors of two arise from the Cayley differential at the identity. Higher Taylor terms start above $2d$. The equation $K_Xw_d=G_d$ proves the formula. For $d=4$, only one derivative of $W_4$ enters through $w_4$; derivatives through order two suffice for $W_1,W_2,W_3$. For $d=3$ the degree-six check can likewise omit the radial second derivatives of $W_3$. Keeping the exact numerator, orientation, and area in both readings provides an independent comparison with physical cofactor work.

## What fixed-metric reduction would still require

Suppose a local analytic complementary solve has been proved in an invariant slice with exactly the two real reflection-selected primary directions after rigid gauge. This is an additional assumption for this paragraph; the global action, its quadratic equation, the reference estimate and the finite-jet reading above were obtained without it. One can solve the complementary gradient equation using the action in fixed Cayley coordinates, with a self-adjoint reference complement. Its pullback $G(a,b)$ is an actual scalar reduced action. Indeed the derivatives of the chosen complementary field are complementary, so the chain rule kills them on the complementary critical set. Vanishing of both remaining derivatives is necessary and sufficient there. The material half-turn paired with the physical half-turn preserves the action and acts as minus the identity on both primary modes, so an equivariant reduction gives $G(-a,-b)=G(a,b)$. In variables $(a,b)=(r,rk)$ it has the form
$$
 G=r^4P_4(k)+r^6P_6(k)+r^8P_8(k)+\cdots ,
$$
up to its constant. The quadratic term vanishes on the kernel. The adjoint identity identifies the cubic gradient with the physical third-degree cofactor pairings up to the common factor $1/2$ in coordinates normalized by their physical first fields, since order two is solvable for every primary combination. Coordinates using the Cayley first fields must account for $R'_0=2[w_1]$.

At a mixed ray $k_0$ let $P_4(k_0)=P_4'(k_0)=0$, $P_4''(k_0)\ne0$. The transverse equation $\partial_kG/r^4=0$ uniquely determines
$$
 k(r)=k_0-r^2P_6'(k_0)/P_4''(k_0)+O(r^4).
$$
The remaining radial equation is exactly constancy of $G(r,rk(r))$ along the load (equivalently, of the displayed expression for $G$ in $(r,k)$ coordinates evaluated at $k(r)$). Its sixth and eighth coefficients are, respectively,
$$
 P_6(k_0),\qquad P_8(k_0)-{P_6'(k_0)^2\over2P_4''(k_0)} .
$$
The next angular-ratio coefficient drops out because $P_4'(k_0)=0$. In particular a transverse zero of fifth work in an external meridian parameter can select a candidate *one fixed metric*. If the eighth coefficient there is nonzero, the local radial equation has no nonzero solutions arbitrarily near zero on that metric. Keeping it zero by changing the meridian with $r$ would change the prescribed material metric. Even if both displayed coefficients vanish, all higher radial coefficients have to vanish as well for a closed local curve. No such full vanishing, macroscopic motion, or global fixed-load convergence certificate is obtained here.
