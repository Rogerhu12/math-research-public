# R821. An arclength-preserving nonplanar bend of a whole physical ring

Use each real circumference of the R743 material as parametrized by its original clockwise perimeter label $s\in\mathbb R/P_0\mathbb Z$. Let $X(\ell,s)$ be one literal $C^2$ right-hand position, regular in $s$, with its two angular halves registered in the same world frame. Set $h=|X_s|$, $T=X_s/h$, $L=\int h\,ds$ and write $\langle V\rangle=L^{-1}\int hV\,ds$. Thus $\langle T\rangle=0$ by the closure of the supplied position. The speed $h$ in this construction is the actual parent speed. A defect of that speed relative to the fixed R743 metric remains in the child.

## A three-dimensional closure root

Let $R(\ell,s)\in SO(3)$ be a $C^2$ periodic rotation and $Y=RT$. At each genuine radius seek $A\in\mathbb R^3$ from
$$
 \left\langle n\right\rangle=0,\qquad n=\frac{Y-A}{|Y-A|}.
 \tag{1}
$$
This is the stationarity condition for the convex function $A\mapsto\langle |Y-A|\rangle$. The physical normalization uses the parent arclength distribution, including its nonuniform dependence on both original material labels. At zero controls $A=0$. Put $M=\langle I-TT^T\rangle$ and $\mu=\lambda_{\min}(M)$. For a unit $e$, $e^TMe=\langle|e\times T|^2\rangle$. A zero value would force the continuous unit tangent to lie in $\{e,-e\}$ on the entire connected circle. Its sign would be constant, which is incompatible with $\langle T\rangle=0$. Consequently $\mu>0$ at each radius. It has a positive minimum over a compact regular family. Since $\operatorname{tr} M=2$, $\mu\le2/3$.

For $\epsilon=\sup_s |Y-T|\le\mu^2/128$, consider the closed ball $|A|\le\mu/24$. There $|(Y-A)-T|\le\eta=\epsilon+\mu/24<\mu/20$ and $|Y-A|\ge1-\eta$. Also $|n-T|\le2\eta$. The Hessian
$$
 B=\left\langle\frac{I-nn^T}{|Y-A|}\right\rangle
$$
differs from $M$ in operator norm by at most $\eta/(1-\eta)+4\eta\le6\eta<\mu/2$. The gradient at zero is $-\langle Y\rangle$ of norm at most $\epsilon$. On the boundary $\nabla E(A)\cdot A\ge(\mu/2)|A|^2-\epsilon|A|>0$. A minimum on the closed ball is therefore interior, and strict convexity there gives a unique root. Convexity on all of space makes it the unique absolute minimizer too: a second minimizer would give a flat segment issuing from the strictly convex ball. The root satisfies $|A|\le2\epsilon/\mu$. On the actual sphere-valued rotation input this proof admits arbitrary independent angular signs. Finite inputs outside this sufficient neighbourhood must demonstrate their own root, positive distance from every $Y$, and positive $B$.

Define the position by
$$
 F(\ell,s)=X(\ell,0)+\int_0^s h(\ell,u)n(\ell,u)\,du .                 \tag{2}
$$
Equation (1) makes the period exact, and (2) gives $|F_s|=h$ pointwise. Choose the controls supported in the common free radial interval $(.095,.598)$ on the true long S, with value and first two radial derivatives zero at its ends. On the complement $R=I$, $A=0$ and $F=X$ at every label. Thus both prescribed open components, the early negative collar and all forced angular bands retain the same position through the two material derivatives. At any angular seam the primitives match all their derivatives through order two by periodicity and the differentiated closure identity. The left surface is obtained by the original reflection of the completed right-hand world surface.

## The five derivatives from the same integral at $C^2$ regularity

For $p\ne0$, use the smooth function
$$
 D(p,R,A)=|p|\frac{Rp/|p|-A}{|Rp/|p|-A|}.
$$
The compact neighbourhood just proved stays away from both denominators. Write $I(\ell,z,A)=\int_0^z D(X_s,R,A)\,ds$. When computing partial derivatives in $\ell$, hold $A$ fixed. For a fixed upper endpoint the only formal third derivative in $I_{\ell\ell}$ is eliminated by integration by parts. With $p=X_s$, the exact formula is
$$
\begin{aligned}
 I_{\ell\ell}
 &=\int_0^z\{D_{pp}[p_\ell,p_\ell]+2D_{pR}[p_\ell,R_\ell]
       +D_{RR}[R_\ell,R_\ell]+D_RR_{\ell\ell}\}\,ds\\
 &\quad+[D_p X_{\ell\ell}]_0^z
 -\int_0^z\{D_{pp}[p_s,X_{\ell\ell}]+D_{pR}[X_{\ell\ell},R_s]\}\,ds .
\end{aligned}                                                       \tag{3}
$$
Here $D_RR_{\ell\ell}$ means $D_R[R_{\ell\ell}]$. The function $D$ admits an open ambient matrix extension around each rotation used here. Smooth approximation of the $C^2$ fields in that neighbourhood proves (3) by uniform convergence; the formula depends only on the indicated two jets. First derivatives, $I_{\ell A}$ and $I_{AA}$ are direct under the integral. For example $I_{\ell A}u=\int(D_{pA}[p_\ell,u]+D_{RA}[R_\ell,u])$. The same formula applies at the full period. Let $G(\ell,A)=I(\ell,P_0,A)$. Then $G_A=-LB$ is invertible, and the exact first two radial derivatives of the same root are
$$
 A'=-G_A^{-1}G_\ell,\qquad
 A''=-G_A^{-1}\big\{G_{\ell\ell}+2G_{\ell A}A'+G_{AA}[A',A']\big\}.
$$
Inserting these into (2) gives the complete material jets,
$$
\begin{aligned}
 F_\ell&=X_\ell(\ell,0)+I_\ell+I_AA',&
 F_s&=D,\\
 F_{\ell\ell}&=X_{\ell\ell}(\ell,0)+I_{\ell\ell}
                +2I_{\ell A}A'+I_{AA}[A',A']+I_AA'',\\
 F_{\ell s}&=D_p p_\ell+D_RR_\ell+D_AA',&
 F_{ss}&=D_p p_s+D_R R_s .
\end{aligned}                                                     \tag{4}
$$
Each quantity uses the same original material coordinate. Joint continuity in an external phase follows from continuous $C^2$ data and the positive root margin. For any smooth control $x$, $G_A A_x=-G_x$ also gives the true parameter derivative. At zero controls the map is exactly the identity in every underlying parent parameter, preserving the old position and all its old coefficient columns wherever those parent derivatives exist.

## A nonplanar example on the actual long S

At the original zero phase on $.095<\ell<.598$, the complete source rings have first world coordinate $x(\ell)$ and transverse profile $\gamma_0(s)-u(\ell)N_0(s)$. Their angular velocity is $(0,(1+k_0u)T_0)$ with positive parallel factor. The upper and lower main sheets, together with the equal two U curves of the genuine source, give $T(s+P_0/2)=-T(s)$ and $h(s+P_0/2)=h(s)$. In the upper primary interval $|v|<.10$ both original turn pulses vanish. The upper transverse tangent there is $e_Y$ and the opposite tangent is $-e_Y$.

Take a nonzero smooth angular bump supported strictly in $|v|<.10$ on the upper sheet, and copy it once to the opposite half by $s\mapsto s+P_0/2$. Let $R$ rotate around the fixed world axis $e_Z$ by $t f(\ell)g(s)$, where $f=64z^3(1-z)^3$ on the same free radial interval in the rescaled coordinate $z$, zero outside. The two halves of $hY$ now cancel exactly point by point. In particular $A=0$ solves (1) for any $t$ on this particular family. Its convex Hessian is positive definite since the unchanged portions retain two nonparallel tangents. For any sufficiently small $t\ne0$ and active interior radius, some modified tangent has nonzero world $x$ component. Elsewhere on that ring two nonparallel untouched tangent directions span its former $YZ$ plane. If the new ring lay in any plane, that plane's direction space must contain these two directions and hence coincide with the old direction space; the active tangent contradicts this. The actual ring is therefore nonplanar. No rigid motion and no relabelling of its original planar image can produce it. This is an explicit test shape on the physical source; a prescribed family may choose $t(0)=0$ to retain the exact required initial shell.

More generally, at zero controls the variation is $\delta n=\delta Y-(I-TT^T)\delta A$, with $M\delta A=\langle\delta Y\rangle$ for a variation of $R$ at fixed parent. Four local angular perturbations with disjoint supports supply a nonzero combination in the kernel of the three mean components; whenever each tangent response is nonzero somewhere on its own support the combination is nontrivial. Two nonparallel untouched directions outside the supports distinguish its tangent variation from every infinitesimal rigid rotation. Directions outside that kernel are allowed and use the same measured three-component correction in (1).

## A closed numerical position and its honest angular error

For a finite implementation set $E=h n-X_s$. At each real ring knot use the same positive quadrature $\mathcal Q$ on both terms and solve the compensated vector equation $\mathcal Q(E)=0$. In the continuum this is exactly (1), since $\int X_s=0$. On a finite grid $\mathcal Q(X_s)$ itself need not vanish. Weighting by $\mathcal Q(h)$, the finite convex objective is $\langle |Y-A|\rangle_{\rm q}+A\cdot\langle T\rangle_{\rm q}$. Its Hessian is the same positive matrix as above. Its gradient at zero is $\langle T-Y\rangle_{\rm q}$, bounded by $\epsilon$ even if the baseline discrete tangents do not close to machine precision. Thus the same local proof applies with the measured finite $\mu$, and the undeformed field has the exact root $A=0$ on every input grid. Retain the original angles, root, full vector residual, uncorrected tangent mean, positive distance, Hessian spectrum and control derivative. In the explicit example the paired cancellation holds also on equally weighted opposite entries.

Use one periodic $C^2$ tensor field $B(\ell,s)$ interpolating the actual nodal **displacement velocities** $E$. Define a single finite position
$$
 F_{\rm fin}=X+\int_0^s B(\ell,u)\,du-\frac{s}{P_0}\int_0^{P_0} B(\ell,u)\,du .   \tag{5}
$$
Take both integrals as literal polynomial primitives on the same original angular cells. The literal position is exactly periodic and leaves $X(\ell,0)$ fixed. Its velocity is $X_s+B-\bar B$, with $\bar B=P_0^{-1}\int B$. Its first and second radial derivatives use the same primitive applied to $B_\ell,B_{\ell\ell}$, its mixed derivative adds $B_\ell-\bar B_\ell$, and its angular second derivative adds $B_s$. A homogeneous coefficient for each hard radial band keeps the original through both derivatives there. For any comparison root at the same radius separated from the poles,
$$
 \big||F_{{\rm fin},s}|-|X_s|\big|
       \le |B-E|+|\bar B| .
$$
Both the finite mean and the difference of the interpolation from the true normalized tangents must be paid if a continuous bound is claimed. Independent grids record all real angular, mixed and radial Gram entries of the finite position. Curvature, ordered two-sided normal-ball pairs, the common diameter and the complete phase conditions remain to be measured on the actual changed shell. The explicit nonplanar example and small-amplitude closure theorem alone give no full isometry of the prescribed shell.
