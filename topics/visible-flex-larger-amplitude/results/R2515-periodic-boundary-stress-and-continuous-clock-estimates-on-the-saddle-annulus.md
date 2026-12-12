# R2515. Periodic boundary stress and uniform continuous-clock estimates on the actual saddle annulus

Use the R2151 material cylinder $a\le x\le b,\ q\in\mathbb R/2\pi\mathbb Z$. On $[.273232,1.056029]$, the directed certificate gives $K<0$ and $dx(v)\,dz(v)>.0625$ for either normalized asymptote at every original time. In particular $B_{22}=B_{qq}\ne0$. Compactness gives a common positive lower bound on $|B_{22}|$, on $-\det B$, and on the separation of the two characteristic speeds. The following first-variation result describes the boundary condition left by an exact evolution across the whole circumference. R2510 treats nonlinear development.

Write $u_i=V\cdot P_i,\ h=V\cdot n$ for the actual world displacement. For prescribed squared-metric variation $S$, the three equations are $S_{ij}=\nabla_i u_j+\nabla_j u_i-2hB_{ij}$. Put $d=B_{11}/B_{22},\ e=B_{12}/B_{22}$. Eliminating $h=(\nabla_2u_2-S_{22}/2)/B_{22}$ gives
$$
 Lu=\partial_xu+M\partial_q u+Cu=f,\qquad
 M=\begin{pmatrix}0&-d\\1&-2e\end{pmatrix},\qquad
 f=((S_{11}-dS_{22})/2,\ S_{12}-eS_{22}).
$$
The rows of $C$ are $-\Gamma_{11}+d\Gamma_{22}$ and $-2\Gamma_{12}+2e\Gamma_{22}$. Its characteristic speeds are $-e\pm\sqrt{e^2-d}$. The smooth positive symmetrizer given by the sum of squares of the two real spectral projectors has uniform bounds and uniformly bounded first derivatives on the finitely many native radial pieces. Periodicity cancels the angular boundary term in the energy estimate. The symmetrizer is continuous across the radial joins.

Let $U_t(x,s)$ be the homogeneous evolution. For initial trace $g_t$, the unique other trace is
$$
 b_t=U_t(b,a)g_t+\int_a^bU_t(b,s)f_t(s)\,ds .
$$
All possible pairs of tangential boundary values are characterized by this identity for each original $t$, including $t=0$. Equivalently for every smooth periodic terminal covector $z_t$ solve $L_t^* w_t=-\partial_x w_t-\partial_q(M_t^T w_t)+C_t^T w_t=0,\ w_t(b)=z_t$. Then
$$
 \langle b_t,z_t\rangle-\langle g_t,w_t(a)\rangle
   =\int_a^b\langle f_t,w_t\rangle\,dx.
$$
Homogeneous stress in coordinate density form is $T^{11}=w_1/2,\ T^{12}=w_2/2,\ T^{22}=-dw_1/2-ew_2$. It satisfies $B:T=0$ and $S:T=f\cdot w$. Thus all interface obstructions are detected by the **two periodic terminal traction functions**. Testing after integration against arbitrary functions of time gives the same a.e. statement, or the pointwise one for continuous traces. Recover the terminal normal value from $b_t,\partial_q b_t,S_{22}$ before identifying prescribed three-dimensional boundary positions.

Energy and angular differentiation yield, uniformly in real $t$,
$$
 \sup_x\|u_t(x)\|_{H_q^s}\le C_s(\|g_t\|_{H_q^s}
 +\|S_t\|_{L_x^1 H_q^s}),\qquad
 \|h_t\|_{L_x^2 H_q^{s-1}}\le C_s(\|u_t\|_{L_x^2H_q^s}+\|S_t\|_{L_x^2H_q^{s-1}}).
$$
They hold in $L^2_t$ with the same constants. Differentiating $k$ times in $t$ adds forcings $(\partial_t^jM)\partial_q\partial_t^{k-j}u$. One extra angular derivative per time derivative suffices on each smooth time piece, with one-sided compatibility at its joins. Zero $g_0,S_0$ gives $V_0=0$ for the actual original surface. For a compactly supported inhomogeneous density stress, put $G=B:T$ and eliminate $T^{22}$ by adding $G/B_{22}$ to the homogeneous formula. In the adjoint evolution the new terms cost at most a constant times $|G|+|\partial_q G|$ and the two components of ${\rm div}_g T$ (with the bounded density conversion). Terminal zero and backwards energy give
$$
 \|T\|_{L^2_{t,x,q}}\le C(\|{\rm div}_g T\|_{L^2_{t,x,q}}+
                  \|G\|_{L^2_{t,x}H_q^1}).
$$
This removes the homogeneous compactly supported kernel on the **fixed annulus**, independently of the number, separation, or multiplicity of clock samples.

**Radial knots.** For the native piecewise smooth sphere its $C^2$ matching jets, with arbitrary $q$ derivatives, suffice. Take data with continuous $S,\partial_x S,\partial_x^2 S_{22}$, including native differences of first forms in the indicated slots. Recover $V$ by pairing with the frame $P_x,P_q,P_{qq}$. The third component is $V\cdot P_{qq}=\partial_q u_2-S_{22}/2$. Its determinant is nonzero since $B_{22}\ne0$. The evolution gives common traces of $u,\partial_xu$ and their angular derivatives, hence $V,V_x$ match. Differentiating $V_x\cdot P_x=S_{11}/2$ and $V_x\cdot P_q=S_{12}-V_q\cdot P_x$ across the knot shows that the jump of $V_{xx}$ pairs to zero with $P_x,P_q$. It follows that $(V\cdot P_q)_{xx}$ matches, as $P_{xxq}$ matches. Taking its angular derivative and differentiating the third frame equation twice radially shows $V_{xx}$ also has zero jump against $P_{qq}$, since $P_{xxqq}$ matches. Thus the actual displacement is $C^2$ even when $P_{xxx}$ jumps.

[All-time oriented saddle-ring certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/48919152917) · [R2510 nonlinear annular development](https://github.com/Rogerhu12/math-research-public/commit/cc34be2a41cce84c5b0931dc5f1c804d017d155d).
