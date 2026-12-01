# R1278. A nonlinear positive-curvature cylinder reaching both true helix folds

**Status: proved in the finite regularity class stated below.** For the fixed helix metric of R1273, the entire positive-curvature annulus, including both actual parabolic circles, has an infinite-dimensional local manifold of exact Gauss–Codazzi second forms. The proof uses an exact moving-coordinate transformation, a scalar Tricomi equation coupled to a Volterra equation, and a split surjective linearization with genuinely free boundary parameters. It does not take a limit of the buffered inverse in R1274.

The initial longitudinal second form and the terminal material circle map are used as boundary parameters. They are not asserted to be arbitrarily and independently prescribable. A finite-dimensional correction to these parameters is part of the solution theorem. The actual world curve and frame are then developed; their periods are separate equations. In particular, no nonzero solution of the complete positive/negative return, and no macroscopic isometric movie, is claimed here.

## 1. The one fixed metric and the whole positive region

Use exactly the R1273 reference
$$
\gamma(q)=\left(1+\frac14\cos2q\right)e_r
                  +\frac14\sin2q\,e_z,\qquad \rho=\frac{69}{200},
\qquad W=|\gamma'|,\quad \omega=W\tau .
$$
Its periodic Frenet frame is defined everywhere. In the original material coordinates $(q,v)$,
$$
g=W^2h^2dq^2+\rho^2(dv+\omega\,dq)^2,\qquad
h=1-\rho\kappa\cos v .
\tag{1}
$$
The reference outward second form is
$$
\mathrm{II}_0=W^2\kappa h\cos v\,dq^2-\rho(dv+\omega\,dq)^2.
$$
R1273 proves $\kappa>0$, $\kappa<7/5$ and $\tau<-.071$. All these reference functions are real analytic and periodic.

Set
$$
x=v-\pi/2,\qquad 0\le x\le\pi,\qquad \theta(x)=\sin x .
$$
This is the entire positive-curvature annulus, with its two true folds at $x=0,\pi$. Define
$$
d(q,x)^2=W(q)^2\rho\kappa(q)\,[1+\rho\kappa(q)\sin x]>0.
$$
Then
$$
\Delta=K\det g=\theta(x)d(q,x)^2.
\tag{2}
$$
We use the negative of the outward second form:
$$
-\mathrm{II}=A\,dq^2+2B\,dq\,dx+C\,dx^2.
$$
Its reference longitudinal entry is
$$
A_* =W^2[\kappa h\sin x+\rho\tau^2]>0.
\tag{3}
$$
It has a strict positive minimum on the whole closed annulus, including both folds. We consider a neighborhood in which $A>0$. Gauss is imposed exactly by
$$
C=\frac{B^2+\theta d^2}{A}.
\tag{4}
$$
Changing the normal sign does not change Codazzi.

For indices $1=q,2=x$ define the fixed metric coefficients
$$
\begin{gathered}
\alpha_0=\Gamma^1_{12},\quad
\alpha_1=\Gamma^2_{12}-\Gamma^1_{11},\quad
\alpha_2=-\Gamma^2_{11},\\
\beta_0=\Gamma^1_{22},\quad
\beta_1=\Gamma^2_{22}-\Gamma^1_{12},\quad
\beta_2=-\Gamma^2_{12}.
\end{gathered}
$$
The complete, nonlinear equations are
$$
A_x=B_q+\alpha_0A+\alpha_1B+\alpha_2C,\qquad
B_x=C_q+\beta_0A+\beta_1B+\beta_2C.
\tag{5}
$$
Every coefficient in (2) and (5) is fixed by (1). No coefficient of the material metric is redesigned in this paper.

## 2. An exact nonlinear change with a fixed degeneracy direction

Put
$$
z=B/A,\qquad r=\theta d^2/A^2,\qquad D=\partial_x-z\partial_q
$$
and introduce the polynomials
$$
F(q,x,z,r)=\alpha_0+\alpha_1z+\alpha_2(z^2+r),
$$
$$
P(q,x,z)=\beta_0+(\beta_1-\alpha_0)z
                +(\beta_2-\alpha_1)z^2-\alpha_2z^3 .
$$
Direct substitution in (5) gives
$$
D\log A=z_q+F,\qquad
Dz=-r(\log A)_q+G,
\tag{6}
$$
where
$$
G(q,x,z,r)=P(q,x,z)+r(2d_q/d+\beta_2-z\alpha_2).
\tag{7}
$$
For the second equality, use $r_q=r(2d_q/d-2A_q/A)$. Thus (6) retains the full nonradial metric dependence.

Straighten this actual direction by solving
$$
q=\phi(t,x),\qquad
\phi_x=-z(\phi(t,x),x),\qquad \phi(t,0)=t,
\qquad \lambda=\phi_t>0.
\tag{8}
$$
Here $\phi(t+2\pi,x)=\phi(t,x)+2\pi$. For the reference, this flow exists on the whole compact interval and has $\min\lambda_*>0$. The same remains true in a sufficiently small neighborhood. Define
$$
J(t,x)=A(\phi(t,x),x)\lambda(t,x)>0.
$$
The first equation of (6) becomes the exact ordinary equation
$$
J_x=J\left[\alpha_0-\alpha_1\phi_x+
       \alpha_2\left(\phi_x^2+\frac{\theta d^2\phi_t^2}{J^2}\right)\right].
\tag{9}
$$
All metric functions on the right are evaluated at $(\phi(t,x),x)$.

The second equation becomes
$$
\mathscr E(\phi,J):=
\phi_{xx}+\frac{\theta d^2}{J^2}\phi_{tt}
-\frac{\theta d^2\phi_tJ_t}{J^3}
+G\left(\phi,x,-\phi_x,\frac{\theta d^2\phi_t^2}{J^2}\right)=0.
\tag{10}
$$
This scalar equation has the fixed normal direction $\partial_x$. Its tangential second derivative vanishes to first order at both actual folds. Equations (9)–(10) are nonlinear identities, not a principal-symbol approximation.

Conversely, a solution with $J,\phi_t>0$ defines, in the original fixed material coordinates,
$$
A(\phi(t,x),x)=J/\phi_t,\qquad
B(\phi(t,x),x)=-A(\phi(t,x),x)\phi_x .
\tag{11}
$$
Equation (4) defines $C$. Reversing the calculation proves (5). Thus the change is reversible; fixing $\phi(t,0)=t$ removes its coordinate gauge. In the auxiliary coordinates the same second form is diagonal:
$$
-\mathrm{II}=J\phi_t\,dt^2+
                    \frac{\theta d^2\phi_t}{J}\,dx^2.
\tag{12}
$$
The unknown $\phi$ is a computational coordinate, not a phase-dependent change to the target metric. Formula (11) always returns to the same original $(q,x)$ and the same $g$ in (1).

## 3. Actual boundary parameters

Let $(\phi_*,J_*)$ denote the reference in (8). Its two boundary parameters are
$$
J_{*,0}(t)=A_*(t,0),\qquad \psi_*(t)=\phi_*(t,\pi).
$$
A prospective nearby solution uses
$$
J(t,0)=J_{*,0}(t)+j(t),\qquad
\phi(t,\pi)=\psi_*(t)+b(t),
\tag{13}
$$
while $\phi(t,0)=t$ stays fixed. The periodic function $b$ perturbs a degree-one circle lift; for small $b$ its derivative stays positive.

Choose one fixed smooth extension $\chi$ with $\chi(0)=0,\chi(\pi)=1$, and write
$$
\phi=\phi_*+u+\chi(x)b(t),\qquad u(t,0)=u(t,\pi)=0.
\tag{14}
$$
Given $(u,j,b)$ sufficiently close to zero, solve (9) with (13), and substitute that actual solution $J$ into (10). This defines the boundary problem used below. It is meaningful even before (10) is solved. In particular, (9) imposes the first Codazzi equation throughout, rather than retaining it as an unexamined residual.

## 4. Fixed weighted spaces and nonlinear mapping properties

For definiteness take $p=4$ and $k=20$. Any $p>2$ and sufficiently large fixed integer $k$ work with the same argument. All functions in $t$ are $2\pi$-periodic, except for the specified degree-one lifts. Put
$$
\mathcal Y_k=L^p((0,\pi);W^{k,p}(S^1)).
$$
Let $\mathcal D_p$ be the scalar, zero-Dirichlet Tricomi domain
$$
\begin{split}
\mathcal D_p=\{u\in W^{1,p}_0\text{ at }x=0,\pi:\ 
&u\in W^{2,p}_{\mathrm{loc}},\\
&u_{xx},\ \theta u_{tt},\ \sqrt\theta\,u_{tx}\in L^p\}.
\end{split}
\tag{15}
$$
The zero condition in (15) is only at the two banks; $t$ is periodic. Give it the norm consisting of the displayed $L^p$ norms and the $W^{1,p}$ norm. Define
$$
\mathcal X_k=\{u:\partial_t^i u\in\mathcal D_p,\ 0\le i\le k\}
\tag{16}
$$
with the sum norm, and the boundary parameter space
$$
\mathcal H_k=W^{k+2,p}(S^1)\oplus W^{k+2,p}(S^1)
$$
for $(j,b)$. These are Banach spaces with their actual trace conditions.

We record the estimates that make (9)–(10) a smooth map, including those at $x=0,\pi$.

First,
$$
u_x\in W^{1,p}((0,\pi);W^{k,p}(S^1))
           \subset C([0,\pi];W^{k,p}(S^1)).
\tag{17}
$$
Also $\theta^{-1/2}\in L^{p'}(0,\pi)$ since $p>2$. Starting with the zero tangential trace at $x=0$ and integrating the mixed derivative gives
$$
u_t\in C([0,\pi];W^{k,p}(S^1)),\qquad
\|u_t\|_{C_xW^{k,p}_t}
 \le C\|\sqrt\theta\,u_{tx}\|_{\mathcal Y_k}.
\tag{18}
$$
The identity is valid first for smooth functions and then by completion; the boundary constant is zero also in the distributional tangential derivative. Consequently $u\in C_xW^{k+1,p}_t$, and (17)–(18) imply a bounded embedding $\mathcal X_k\hookrightarrow C^1$.

The top derivatives also give
$$
u_x\in L^1_xW^{k+1,p}_t,\qquad
\theta u_t\in L^1_xW^{k+1,p}_t.
\tag{19}
$$
For the first assertion use $\theta^{-1/2}$ and the highest mixed derivative; for the second use the highest $\theta u_{tt}$ derivative. The fixed reference and the extension $\chi b$ have the same required bounds, with their prescribed nonzero traces.

The one-dimensional Sobolev multiplication estimate is tame in its highest derivative: a product's $W^{k+1,p}$ norm is bounded by a sum with one highest norm and the remaining factors in lower bounded norms. Thus (17)–(19) imply that
$$
\phi_x,\quad \phi_x^2,\quad \theta\phi_t^2
$$
have the required $L^1_xW^{k+1,p}_t$ norms, while their lower $W^{k,p}_t$ norms are uniformly bounded in $x$. Composition of a fixed smooth metric coefficient with $\phi$ preserves these bounds.

Equation (9) is therefore an ordinary integral equation in the Banach algebra $W^{k+1,p}(S^1)$, with integrable coefficients in $x$ and a smooth right side on $J>0$. Its reference is positive on the full interval. Ordinary integral-equation existence, the Gronwall estimate for differences, and a finite covering of this fixed interval give
$$
J=J[u,j,b]\in C([0,\pi];W^{k+1,p}(S^1))
\tag{20}
$$
for a neighborhood of zero. Its derivative in $x$ is in $L^1_xW^{k+1,p}_t$. The solution map is smooth in all three variables; differentiating the integral equation produces linear Volterra equations with the same integrable bounds at every parameter order. Positivity is preserved by this neighborhood choice.

In (10), the first term is in $\mathcal Y_k$. Its second term is a bounded $C_xW^{k,p}_t$ multiplier times the controlled derivative $\theta\phi_{tt}$. The third term is in $\mathcal Y_k$ by (18),(20) and $J_t\in C_xW^{k,p}_t$. Every term in $G$ is controlled by the same algebra bounds. We have proved a smooth map
$$
\mathcal E:\mathcal X_k\oplus\mathcal H_k\longrightarrow\mathcal Y_k,
\qquad
\mathcal E(u,j,b)=\mathscr E(\phi,J[u,j,b]),
\quad \mathcal E(0)=0.
\tag{21}
$$
No differentiation loss is hidden in (21): the highest mixed derivative is integrated using (19), and the highest pure tangential second derivative always occurs with $\theta$.

For a solution of (21), (10) improves $\phi_{xx}$ from $L^p_xW^{k,p}_t$ to $C_xW^{k-1,p}_t$, since $\phi_{tt}\in C_xW^{k-1,p}_t$. Equations (9),(10) can then be differentiated in $x$ successively. At each finite step the two normal derivatives in (10) cost at most two tangential derivatives already present. More precisely, starting with (17)–(20), differentiating (9)–(10) gives
$$
\partial_x^i(\phi,J)\in C([0,\pi];W^{k+1-i,p}(S^1)),
\qquad 0\le i\le4 .
$$
For the degree-one lift subtract $t$ in this formula. The step from $i$ to $i+2$ uses $\partial_x^i\phi_{tt}$ in the right side of (10); the other factors have the preceding first-derivative regularity and are multiplied in the one-dimensional Sobolev algebra. Thus $\phi,J$ are at least $C^4$ for the chosen $k$, and the reconstructed second form is at least $C^3$ on the entire closed annulus. Their two physical fold traces belong to $W^{k,p}(S^1)$, as also seen directly in Section 9. We use this finite regularity conclusion. No separate unlimited smooth bootstrap is needed for the $C^2$ world statement.

## 5. The full Dirichlet linearization is Fredholm

This section concerns the derivative of (21) with $j=b=0$. All coefficients in it are the actual smooth reference coefficients, so each operator below is completely fixed.

Write $v=\delta\phi$ and $\eta=\delta J$. Differentiating (9) gives
$$
\eta_x=a\eta+c_0v+c_1v_x+\theta c_2v_t,\qquad \eta(t,0)=0.
\tag{22}
$$
The functions $a,c_i$ are smooth and periodic. The last coefficient has its displayed factor $\theta$ because $\phi_t$ occurs in (9) only through $\theta\phi_t^2$. Differentiating (10) gives
$$
\mathcal L v=
v_{xx}+\theta a_0v_{tt}
+e_1v_x+\theta e_2v_t+e_0v
+\theta e_3\eta+\theta e_4\eta_t,
\qquad a_0=d(\phi_*,x)^2/J_*^2>0.
\tag{23}
$$
Equations (22)–(23), or ordinary partial differentiation of (9)–(10), define every coefficient, including all their lower terms.

Solve (22) by its scalar integrating factor and integrate the $c_1v_x$ term by parts. Because $v(t,0)=0$, the result has the precise form
$$
\eta=c_1v+\int_0^x k_0(t,x,s)v(t,s)\,ds
              +\int_0^x\theta(s)k_1(t,x,s)v_t(t,s)\,ds ,
\tag{24}
$$
with smooth kernels. Only the last term in $\eta_t$ has a second tangential derivative. Substituting it into (23) shows
$$
\mathcal L v=v_{xx}+(I+\mathcal V)(\theta a_0v_{tt})
                              +\mathcal R_1v,
\tag{25}
$$
where
$$
(\mathcal V f)(t,x)=\theta(x)\int_0^x k(t,x,s)f(t,s)\,ds .
\tag{26}
$$
The remainder $\mathcal R_1$ is a finite sum of smooth multipliers and Volterra integral operators applied to $v,v_x,v_t$. There is no second derivative in that remainder.

The inverse $I+\mathcal V$ exists on $\mathcal Y_k$. Iterated kernels on a finite interval have the factorial bound from their ordered integration simplexes. This proves convergence of the Volterra resolvent. Tangential derivatives are handled by differentiating the integral equation; lower derivative orders have already been bounded. Thus
$$
(I+\mathcal V)^{-1}=I+\mathcal W,\qquad
(\mathcal W f)(t,x)=\theta(x)\int_0^x w(t,x,s)f(t,s)\,ds
\tag{27}
$$
is bounded on $\mathcal Y_k$, with smooth kernel $w$. The exterior factor $\theta(x)$ persists in the resolvent. No small-norm or small-width assumption on $\mathcal V$ is used.

Apply (27) to (25). For the normal second derivative, integration by parts gives
$$
\begin{split}
\mathcal W(v_{xx})=\theta(x)\bigg[
&w(t,x,x)v_x(t,x)-w(t,x,0)v_x(t,0)\\
&-\int_0^x w_s(t,x,s)v_x(t,s)\,ds\bigg].
\end{split}
\tag{28}
$$
It follows that
$$
(I+\mathcal V)^{-1}\mathcal L=\mathcal P_0+\mathcal K,\qquad
\mathcal P_0v=v_{xx}+\theta a_0v_{tt}.
\tag{29}
$$

Here $\mathcal P_0:\mathcal X_k\to\mathcal Y_k$ with zero Dirichlet values is an isomorphism. To specify the classical input precisely, the Tricomi domain theorem of Fornaro, Metafune, Pallara and Schnaubelt gives the $k=0$ Dirichlet inverse on (15) for this smooth positive $a_0$, together with
$$
\|\nabla v\|_{L^p}\le\epsilon\|v\|_{\mathcal D_p}
                              +C_\epsilon\|v\|_{L^p}.
\tag{30}
$$
Their hypotheses hold: $\theta$ vanishes simply at both boundary components; the normal diffusion is nondegenerate; the tangential coefficient $a_0$ has a positive minimum; the domain is the smooth periodic annulus. There is no zeroth-order term, so the Dirichlet operator has no kernel. To obtain the asserted $k$ version, commute tangential difference quotients. The commutator at one derivative is $\theta(a_0)_t v_{tt}$, already controlled in (15). Repeating proves that data in $\mathcal Y_k$ give all $\partial_t^i v\in\mathcal D_p$ with the stated bounds. This proves the isomorphism at precisely the spaces used here.

The remainder $\mathcal K$ in (29) is compact from $\mathcal X_k$ to $\mathcal Y_k$. Here are details, particularly for the normal trace in (28). Bounded sets in $\mathcal D_p$ are relatively compact in $L^p$ by their $W^{1,p}$ bound. Equation (30) then makes both first derivatives relatively compact in $L^p$. For $f=v_x$, the one-dimensional trace estimate in $x$ gives
$$
\|f(\cdot,0)\|_{L^p_t}^p
 \le C\|f\|_{L^p}^{p-1}\|f_x\|_{L^p}+C\|f\|_{L^p}^p.
\tag{31}
$$
Apply it to differences of a bounded sequence: $v_x$ is precompact in $L^p$ and $v_{xx}$ remains bounded, so $v_x|_{x=0}$ is precompact in $L^p_t$. The same proof works after each of the finitely many tangential derivatives through $k$. Smooth multipliers and the displayed Volterra operators are bounded in the relevant norms. Thus every term remaining after (28) is compact as claimed.

This compact trace assertion concerns the **volume-domain operator on the zero-Dirichlet unknown**. It is not a claim that the order-$2/3$ Dirichlet-to-Neumann map, acting on freely prescribed bank data, is compact in its own natural boundary norms.

Equations (27),(29) therefore prove that the actual full Dirichlet linearization
$$
\mathcal L:\mathcal X_k\longrightarrow\mathcal Y_k
$$
is Fredholm of index zero. Its kernel need not be declared zero. We remove its possible cokernel by the real boundary parameters, rather than assuming a favorable spectrum.

## 6. Why the free boundary parameters remove every cokernel

Let
$$
\mathcal T=D\mathcal E(0):
\mathcal X_k\oplus\mathcal H_k\longrightarrow\mathcal Y_k .
$$
Its range is closed: it contains the closed, finite-codimensional range of $\mathcal L$, and adding any subspace to such a range keeps it closed. It remains to show that its annihilator is zero.

We give the complete distributional boundary argument. It uses only the analytic reference, not analyticity of new solutions.

In the original $(q,x)$ coordinates let $\mathcal A_1,\mathcal A_2$ be the two rows of the linearization of (5) after Gauss. Put, at the reference,
$$
a_G=-C_*/A_*,\qquad b_G=2B_*/A_*,
$$
$$
p_1=\alpha_0+\alpha_2a_G,\quad p_2=\alpha_1+\alpha_2b_G,\quad
d_1=\beta_0+\beta_2a_G,\quad d_2=\beta_1+\beta_2b_G .
$$
For variations $(l,m)=(\delta A,\delta B)$,
$$
\begin{aligned}
\mathcal A_1(l,m)&=l_x-p_1l-(\partial_q+p_2)m,\\
\mathcal A_2(l,m)&=m_x-\partial_q(a_Gl+b_Gm)-d_1l-d_2m.
\end{aligned}
\tag{32}
$$

Every smooth pair with $\mathcal A_1(l,m)=0$ is represented by a smooth linearized parameter triple in (14),(22), allowing both $j$ and $b$. Indeed solve the linearization of the flow (8) with zero initial change, reconstruct $\delta J$, and take its initial value and the terminal flow change as $(j,b)$. Equation $\mathcal A_1=0$ is precisely (22). Conversely every such parameter triple represents a variation in this kernel. There is no extra restriction on its two physical bank values.

Suppose a functional in $\mathcal Y_k^*$ annihilates $\operatorname{Ran}\mathcal T$. Pull it to $(q,x)$ with the fixed reference coordinate map and the nonzero factor relating (10) to the second residual in (5). Call it $w$. It annihilates $\mathcal A_2$ on every smooth pair in $\ker\mathcal A_1$. The factor is exact: when the first residual is zero,
$$
\mathcal F_2(\phi(t,x),x)=-A(\phi(t,x),x)\mathscr E(\phi,J).
$$
At the reference its linearization gives the asserted invertible change of functional.

There is a concrete right inverse of the first row on smooth sources:
$$
R_1f=(l_f,0),\qquad
l_f(q,x)=\int_0^x
\exp\left(\int_s^x p_1(q,u)\,du\right)f(q,s)\,ds.
\tag{33}
$$
Thus $U-R_1\mathcal A_1U$ belongs to $\ker\mathcal A_1$ for every smooth pair $U$, including pairs with arbitrary boundary values. Define
$$
z=-(\mathcal A_2R_1)^*w.
$$
The annihilation property gives
$$
\langle z,\mathcal A_1U\rangle+
\langle w,\mathcal A_2U\rangle=0
\quad\hbox{for every smooth }U\hbox{ on the closed annulus}.
\tag{34}
$$

There are legitimate weak traces in this identity. A functional in $\mathcal Y_k^*$ is a finite sum of tangential derivatives of $L^{p'}$ functions. The operation $\mathcal A_2R_1$ differentiates (33) only tangentially and integrates it in $x$; it does not evaluate its source at a bank. Hence $z$ is likewise a finite tangential distribution with $L^{p'}$ dependence on $x$, of at most one higher tangential order. The interior equations following from (34) are
$$
\begin{aligned}
-z_x-p_1z+a_Gw_q-d_1w&=0,\\
z_q-p_2z-w_x+b_Gw_q-d_2w&=0.
\end{aligned}
\tag{35}
$$
They place both $x$ derivatives in $L^{p'}$ with a sufficiently negative fixed tangential Sobolev order. In particular $z,w$ have continuous $x$ traces in that negative Sobolev space.

Integration by parts, or its weak version using (35), has the exact boundary pairing
$$
\int_{S^1}[\,z\,l+w\,m\,]_{x=0}^{x=\pi}\,dq .
\tag{36}
$$
Since (34) holds for arbitrary smooth values of $l,m$ at both banks, all four weak traces in (36) are zero. Extending $z,w$ by zero beyond both ends therefore introduces no normal boundary delta. The extended pair solves the adjoint of (32) distributionally on a slightly larger cylinder.

The coefficients in (32) extend analytically there: the reference $A_*$ stays positive in some neighborhoods beyond the folds by (3) and $\tau\ne0$. The normal principal matrix of (32), and of its adjoint up to sign, is the identity. Thus each true fold is noncharacteristic even though the tangential type changes. Holmgren's uniqueness theorem for analytic determined systems applies to this distributional zero extension and makes it vanish in an interior collar of either bank. In the open positive region (32) is elliptic, so analytic elliptic regularity and continuation make it vanish throughout. Consequently $w=0$.

For the system form of this use of Holmgren, invertibility of the principal matrix at the normal conormal is the relevant hypothesis; no diagonalization at the repeated tangential characteristic is required. Equivalently, the analytic noncharacteristic regularity statement excludes that conormal from the union of analytic wave-front sets of the components, whereas the support theorem forces it there for a nonzero one-sided supported distribution. This is the usual matrix form of the Holmgren argument. Both the weak boundary traces and the noncharacteristic matrix have been established above.

We have proved that $\mathcal T$ is onto. The proof did not assume that arbitrary two boundary functions solve the Dirichlet problem without adjustment.

## 7. A bounded right inverse and the genuine nonlinear solution manifold

The surjection just obtained is split. Indeed, choose a closed complement to the finite-dimensional kernel of $\mathcal L$ in $\mathcal X_k$. On that complement $\mathcal L$ has a bounded inverse to its range. Its cokernel is finite dimensional. Surjectivity of $\mathcal T$ implies that finitely many smooth boundary parameter pairs $(j_i,b_i)$ have images spanning that cokernel. They may be selected by a nonsingular finite pairing matrix with a cokernel basis. These fixed directions and the interior complement give a bounded right inverse
$$
\mathscr R:\mathcal Y_k\longrightarrow
                         \mathcal X_k\oplus\mathcal H_k,\qquad
\mathcal T\mathscr R=I.
\tag{37}
$$
The only boundary corrections in this chosen right inverse are in that finite span. This is a construction of an actual inverse for the stated linear problem, not an unverified rank count.

Let
$$
\mathcal Z_k=\ker\mathcal T,\qquad
\Pi_{\rm int}=I-\mathscr R\mathcal T.
$$
Write $\mathcal E(\eta)=\mathcal T\eta+\mathcal Q(\eta)$, where $\eta=(u,j,b)$. Smoothness in Section 4 gives $\mathcal Q(0)=D\mathcal Q(0)=0$ and the usual quadratic and difference bounds on a small ball of the displayed Banach spaces. For $\zeta\in\mathcal Z_k$ sufficiently small, solve
$$
v=-\mathscr R\,\mathcal Q(\zeta+v),\qquad
v\in\operatorname{Ran}\mathscr R .
\tag{38}
$$
The contraction argument yields a unique $v(\zeta)=O(\|\zeta\|^2)$ and smooth parameter dependence. Applying $\mathcal T$ proves
$$
\mathcal E(\zeta+v(\zeta))=0.
\tag{39}
$$
Conversely, any sufficiently small zero of $\mathcal E$ has $\zeta=\Pi_{\rm int}\eta$ and satisfies (38), hence is this unique solution. Thus (39) exhausts the nearby solutions in the chosen class.

The parameter space $\mathcal Z_k$ is infinite dimensional. The map from the two boundary function spaces to the finite cokernel of $\mathcal L$ has an infinite-dimensional kernel. For each such boundary pair, solve its range part with the fixed interior inverse. This embeds that infinite-dimensional kernel into $\mathcal Z_k$. The reversibility of (8),(11), with $\phi(t,0)=t$, ensures that distinct nearby parameter triples cannot describe the same physical second form merely by a coordinate relabeling.

We have therefore obtained actual, generally distinct nonlinear Gauss–Codazzi solutions for the original metric on the **whole closed positive annulus**. Their spatial regularity is at least that established in Section 4; a smooth finite-dimensional path in $\mathcal Z_k$ gives a continuous path of such fields in all the required finite norms.

This formulation is more precise than prescribing $J_0$ and $\psi$ arbitrarily. The independent parameters are the actual linear kernel $\mathcal Z_k$, and (38) makes finite boundary corrections as well as an interior correction. We neither assume a zero Dirichlet kernel nor suppress its possible finite-dimensional modes. A claim that every pair $(J_0,\psi)$ works unchanged would be stronger and is not made.

## 8. What has changed from the buffered result

The domain here has the two actual folds as its boundary. Its normal direction was fixed by the nonlinear flow (8), so no moving unweighted second derivative was placed in a fixed Tricomi domain by assumption. The potentially highest nonlocal term was explicitly factored by (26)–(28). The possible finite obstruction was removed by actual boundary controls using the Green pairing (36), including all periodic tangential modes.

None of these steps follows by sending the trim parameter in R1274 to zero. In particular, the unweighted two-component $AA^*$ argument there is not used as a uniformly elliptic estimate here. Nor is a formal Airy principal symbol being treated as an inverse for the full nonlinear equations.

## 9. Actual fold data, finite regularity and spatial development

The outputs at the first fold are
$$
A_0(t)=J_0(t),\qquad
B_0(t)=-J_0(t)\phi_x(t,0),\qquad C_0=B_0^2/A_0 .
\tag{40}
$$
At the second fold, with its actual material parameter $q=\psi(t)$,
$$
A_\pi(\psi(t))=\frac{J(t,\pi)}{\psi'(t)},\qquad
B_\pi(\psi(t))=-A_\pi(\psi(t))\phi_x(t,\pi),\qquad
C_\pi=B_\pi^2/A_\pi .
\tag{41}
$$
Equations (17),(20) show that these traces belong to $W^{20,4}$ for the chosen spaces. The changes by the nearby circle diffeomorphism preserve the stated finite regularity; its derivative and inverse derivative are bounded away from zero. They are therefore more than sufficient for the finite-order negative-side continuation of R1275: smooth approximation with uniformly bounded $H^{15}$ data, its gap bound and its $H^{15}\to C_xH^{12}$ difference estimate gives the true limit, with normal derivatives recovered from the original regular Codazzi system. This does not add a smoothness test or a scientific computation to that construction.

The complete Gauss–Weingarten connection of $g$ and the outward second form $-(A,B,C)$ is flat, including at the folds. Given a Cartesian anchor, it develops a world immersion on the universal cover. The regularity just proved gives a $C^2$ immersion up to both folds. The coordinate transformation is undone in (11), so its three Gram coefficients are exactly the one fixed $g$ in the original material variables.

Algebraic periodicity of $A,B$ does not by itself make this immersion single valued around the $q$ circle. Let $H_q$ denote its actual Euclidean frame-and-position holonomy. A genuine positive annulus requires
$$
H_q=I .
\tag{42}
$$
If the entrance trace has an actual closed compatible space curve and frame, (42) holds and flatness carries it through the entire positive annulus. Otherwise (42) remains a real six-dimensional condition on the manifold (39). The terminal circle diffeomorphism $\psi$ is not its terminal world pose, and cannot be chosen to reset a world frame.

At $x=0$ the original fold is $v=\pi/2$. R1275's coordinate into the negative side there is $\pi/2-v=-x$, so its mixed coefficient is $-B_0$. At $x=\pi$, the original fold is $v=3\pi/2$, identified with $-\pi/2$; the negative-side coordinate increases with $v$, so its mixed coefficient is $B_\pi$. The longitudinal coefficients stay $A_0,A_\pi$ and the normal quadratic coefficients stay the same. These tensor signs specify the actual interface. Once the mixed entry has been returned to the original $v$ coordinate, convert to the fixed arclength variable of R1273 by
$$
(\mathrm{II}_{ss},\mathrm{II}_{sv},\mathrm{II}_{vv})
             =(-A/W^2,-B/W,-C).
$$
The function $s(q)$ is the fixed reference change, not an unknown registration.

For a genuine world annulus satisfying (42), pass its whole curve and frame at each fold to R1275. The metric and the limiting second form agree, so
$$
F_{ij}=\Gamma^k_{ij}F_k+\mathrm{II}_{ij}\nu
$$
has the same Cartesian limit from the two sides. This matches the full world second jet. The finite-order negative extensions reach the fixed cuts at distance $10^{-4}$, with no new Cauchy restarts or independently assigned frames.

## 10. The remaining full return is a real equation

This result supplies the positive side that was left as a hypothesis in R1275. It does not solve the entire torus.

For a parameter $\zeta$ in (39), develop the positive piece and, when its first world period is zero, its two actual negative half-strips from (40)–(41). Let $z_-(\zeta)$ be the physical second-form pair on the negative entrance cut $v=-\pi/2+10^{-4}$ supplied by the second fold, and let $z_+(\zeta)$ be the pair on the negative exit cut $v=\pi/2-10^{-4}$ supplied by the first fold. Both are whole functions of the same original $q$ coordinate, with all coordinate conversions included. R1273 supplies the true negative-cylinder scattering $\mathcal S_-$.

The functional matching requirement is
$$
\mathcal S_-^{\rm II}\bigl(z_-(\zeta)\bigr)=z_+(\zeta).
\tag{43}
$$
All segments must retain one actual Cartesian frame and position as they are developed around the circuit. If (43) holds, the remaining transverse Euclidean transport must still satisfy
$$
H_{\rm tr}(\zeta)=I.
\tag{44}
$$
Near the reference, (42),(44) are actual rotation-and-translation residuals. Once (42) has been solved, it is transported automatically across every segment; (44) is the second generator. The two-screw reduction of R1275 applies only within its genuine equivariant world class.

Equations (42)–(44) are necessary for a full closed immersion and, with the pieces just constructed, sufficient for the corresponding nearby development to be single valued and $C^2$ on the material torus. A nearby fully assembled embedding would inherit the strict reference normal-product margin by compact $C^2$ stability. A nonzero solution of (43) together with these world periods has not been exhibited in this paper. In particular, none of R1273's macroscopic comparison displacement is assigned to (39).

The new completed statement is the nonlinear, whole-positive-annulus existence manifold reaching **both true folds**, with the exact boundary data and finite regularity required by the real negative-side continuation. The remaining task is the actual nonzero full return and its amplitude.

## 11. Analytic sources and the precise imported theorems

R1273 supplies (1)–(3) and the negative scattering. Its complete text has Git blob b97115aad28c204ac49e7653dba28f74e16dcb0e, 23243 bytes, SHA-256 0c25d3aef25ab486238d9368b0dd58c1538ba535ec1f920d33294da940293ac7. R1274 supplies the separate buffered graph; it is not used as a fold inverse. R1275 supplies the negative continuation and actual frame/period interface; the complete text used here has Git blob f0ac4cd0ffbacdc1492609a0b60e3beb2f36f44b, 23218 bytes.

The scalar weighted-domain input is:

- S. Fornaro, G. Metafune, D. Pallara and R. Schnaubelt, “Degenerate operators of Tricomi type in $L^p$-spaces and in spaces of continuous functions,” *Journal of Differential Equations* 252 (2012), 1182–1212, [DOI 10.1016/j.jde.2011.09.017](https://doi.org/10.1016/j.jde.2011.09.017). The [authors' September 2011 manuscript](https://cvgmt.sns.it/media/doc/paper/2310/ForMetPalSch1.pdf), Theorem 15, equation (22), and Corollaries 18 and 23 give the Dirichlet domain, interpolation, compact resolvent and inverse used for $\mathcal P_0$. The explicit hypotheses were checked in Section 5. The Volterra factorization, its compact trace remainder, and the nonlinear application are proved here.

The analytic uniqueness inputs are:

- Lars Hörmander, “Remarks on Holmgren's uniqueness theorem,” *Annales de l'Institut Fourier* 43 (1993), 1223–1251, [DOI 10.5802/aif.1371](https://doi.org/10.5802/aif.1371), Section 1, especially the support and analytic noncharacteristic regularity statements (1.2)–(1.4). We use the usual determined-system form at an invertible normal principal matrix, with the distributional weak traces justified in Section 6.
- C. B. Morrey Jr. and L. Nirenberg, “On the analyticity of the solutions of linear elliptic systems of partial differential equations,” *Communications on Pure and Applied Mathematics* 10 (1957), 271–290, [DOI 10.1002/cpa.3160100204](https://doi.org/10.1002/cpa.3160100204). Interior analytic regularity propagates the zero adjoint solution across the connected positive region.

All transformations and estimates concern the stated exact metric and full periodic functions. No numerical spectral test, replay, local scientific execution or simulation is part of this proof.
