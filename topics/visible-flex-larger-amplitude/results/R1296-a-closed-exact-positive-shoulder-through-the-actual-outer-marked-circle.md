# R1296. An exact closed longitudinal family on the full positive shoulder through the outer marked circle

**Proved on one bordered portion of the fixed R1291 torus.** Put $a=\pi-.02$, $b=5\pi/4-d$, $d=1/2048$. On the entire material cylinder
$$
                     S^1_q\times[a,b+2d]                               \tag{1}
$$
there is a smooth-in-parameter, spatially $C^2$ family through the actual initial embedding, inducing the same R1291 metric everywhere. It includes the complete positive-curvature shoulder from $a$ to the infinitely flat interface $b$, the entire flat window beyond that interface, and both original outer marked labels $(0,\pi),(\pi,\pi)$ in its interior. The full world longitude closes. For every sufficiently small $\tau>0$ the squared distance of those two labels is at most $2.8^2-8\tau$. One may retain a regular injective signed normal product through $[-.316,.316]$ on (1), after restricting the time interval once.

This is an actual nonlinear solution on a prescribed full width, rather than Cauchy continuation over an unspecified positive width. The admissible $\tau$ is local. The estimate does not realize the terminal distance $1.46$, does not use the large-motion comparison on the remainder of the torus, and gives no transverse period through the rest of that surface.

## 1. The physical strip and its scalar unknown

Use the actual R1291 section $y(v)$, constant physical speed $\sigma$, tangent angle $\theta(v)$ and $p(v)=\theta'(v)$. Use its ten-wave center, speed $W(q)$, periodic Bishop frame $O(q)$ and two normal curvatures $\gamma(q)$. In this proof $q$ is the original $2\pi$-periodic coordinate. The initial map and its metric are
$$
 F_*=C+Oy,\qquad g=h^2dq^2+\sigma^2dv^2,\quad
 h=W(1-\gamma\cdot y),\qquad \Delta=K\det g=-h h_{vv}.                 \tag{2}
$$
Here $y'=i\sigma e^{i\theta}$, $y''=-\sigma p\,e^{i\theta}$, so $h_{vv}=p h_2$ with a fixed smooth $h_2=W\sigma\gamma\cdot e^{i\theta}$. On $[a,b)$ one has $p>0$ and $-\gamma\cdot e^{i\theta}>.32$. Indeed $\gamma_1>.994$, $|\gamma_2|<.506$, $\theta$ differs from $v$ by less than $.0010$, and the worst of the indicated endpoint sectors satisfies $.994\cos(\pi/4+.001)-.506\sin(\pi/4+.001)>.34$. At and beyond $b$ one has $p=0$ through $b+2d$. Just left of $b$ the explicit R1291 flat cutoff makes $p$ increase monotonically with the distance $b-v$. It vanishes to infinite order. In particular, for $J(v)=\int_v^b p(w)\,dw$, $J/p$ is bounded and tends to zero at $b$. Elsewhere on compact interior subintervals division by $p$ is regular.

Take the spatial origin itself for the fixed pole of the squared-distance potential, writing $P_*=|F_*|^2/2$. Use the inward normal $N=-O e^{i\theta}$ and the second form $S_{ij}=\langle F_{ij}-\Gamma_{ij}^kF_k,N\rangle$. The signed support $\Sigma_*=F_*\cdot N$ is strictly negative, uniformly. In fact $C\cdot O e^{i\theta}=-\cos(\theta-P_B)+C_z\sin(\theta-P_B)/W$ with $|P_B|<.0051$, $|C_z|\le.005$; here $P_B$ denotes the Bishop angle. Also $y\cdot e^{i\theta}>.39$ by the R1291 section bounds. Thus $\Sigma_*<-1$ on this strip. The two principal directions of the reference are the coordinate directions, and
$$
 S^*_{qv}=0,\qquad S^*_{qq}=W h(-\gamma\cdot e^{i\theta})>0,\qquad
 S^*_{vv}=\sigma p .
$$
The reference metric, potential and coefficients respect $q\mapsto q+\pi$ and $q\mapsto2q_*-q$, $q_*=\pi/20$. All scalar potentials and scalar inputs below have these two symmetries. When reflected test functions are used, tensor components carry their usual covariant signs.

Let $B_{ij}=\nabla^2_{ij}P-g_{ij}$. The Euclidean radial Darboux equation is
$$
 B_{qq} B_{vv}-B_{qv}^2=\Delta(2P-|\nabla P|_g^2).                    \tag{3}
$$
For an immersion $B=\Sigma S$. Conversely the branch used here has $\Sigma=-\sqrt{2P-|\nabla P|_g^2}$; its reconstruction and actual period are proved below. On the flat side the desired ruling is the $v$ direction. Its two conditions at $b$ are $B_{qv}=B_{vv}=0$. For $P_{vv}$ the second condition is $P_{vv}=\sigma^2$. The first one is a **single integrated boundary condition** on the two traces:
$$
 (P_v)_q=d_0(q)P_q,\qquad d_0=h_v(q,b)/h(q,b).                       \tag{4}
$$
The real function $d_0$ is even about $q_*$ and $\pi$-periodic. Denote by $\mathcal B U$ the zero-mean periodic primitive of $d_0 U_q$ on our symmetric scalars. Its primitive exists since the integrand is odd. The map is of order zero in the angle, including on $L^2$: if $\Pi$ removes the mean and $\partial_q^{-1}$ means the zero-mean inverse, then
$$
              \mathcal B U=\Pi(d_0 U)-\partial_q^{-1}\Pi(d_{0,q}U).
$$
We fix the mean of $P_v(q,b)$ to its reference mean $e_*$. Thus the rim data are $U=P(q,b)$, $E=e_*+\mathcal B U$. This fixes one freely selectable constant; the physical reference obeys it exactly.

Parameterize the potential on the positive strip by the two unrestricted variables $U(q)$ and $Z(q,v)$:
$$
 P=U+(v-b)E+\tfrac12\sigma^2(v-b)^2
                 +\int_b^v(v-w)p(w)Z(q,w)\,dw .                      \tag{5}
$$
Consequently $B_{vv}=pZ$. With $d_v^0=h_v/h$ (a function, not a derivative of $d_0$), define $D=P_{qv}-d_v^0 P_q$. Direct differentiation and (4) give the useful exact identity
$$
       (hD)_v=p(h Z_q-h_2P_q),\qquad D(q,b)=0.                      \tag{6}
$$
In particular $D=O(J)$, with the same bound for every fixed number of angle derivatives. Quotients $D/p$ extend continuously to the rim. The true normalized scalar equation is
$$
 \mathcal N(U,Z)= B_{qq}Z-D^2/p
          -(\Delta/p)\big(2P-P_q^2/h^2-P_v^2/\sigma^2\big)=0,         \tag{7}
$$
where
$$
 B_{qq}=P_{qq}-(h_q/h)P_q+(h h_v/\sigma^2)P_v-h^2,\qquad
                          \Delta/p=-h h_2 .
$$
Use the continuous values specified by (6) at $b$. Near the reference $B_{qq}=\Sigma_* S^*_{qq}$ and $Z=\sigma\Sigma_*$ stay negative and separated from zero. Formula (7) is a nonlinear operator on the whole strip including the true infinitely flat edge. No inverse of $p$ is applied to arbitrary data.

## 2. Fredholm estimate with a free outer circle

For a variation $u=\delta P$ from (5) the rim condition is $u_v=\mathcal B u$ at $b$. Multiplying the derivative of (7) by $p/B_{qq}$ gives an equation of the form
$$
 L u=u_{vv}+2p\beta u_{qv}+p A u_{qq}
                   +p(c_0u+c_1u_q+c_2u_v)=p g,\quad
 A=Z/B_{qq},\quad p\beta=-D/B_{qq}.                                 \tag{8}
$$
The input $g$ is the chosen normalized equation datum divided by $B_{qq}$. All the $c_i$ are smooth functions of the displayed coefficients, $P,P_q,P_v$ and $D/p$. At the reference $\beta=0$ and $A$ has a positive lower bound. In a fixed low-norm neighborhood the principal quadratic form is uniformly comparable to $|\xi_v|^2+p|\xi_q|^2$. Both $\beta$ and $(p\beta)_v/p$ are bounded there, with finite-angle-derivative bounds of every order for smooth arguments. For the last assertion use (6) and differentiate $B_{qq}$ in $v$ using (5). This requires no $Z_v$. Thus rewriting (8) in divergence form introduces only bounded coefficients times $p$ multiplying first derivatives. Its outward conormal at $b$ is $u_v+p\beta u_q$, whose rim value is $\mathcal B u$.

Let $X$ be the completion of smooth periodic functions for
$$
 \|u\|_X^2=\int_a^b\int_{S^1}(|u|^2+|u_v|^2+p|u_q|^2)\,dq\,dv
$$
and $X_D$ the closed subspace with zero trace at $a$. Use the even half-period sector when specified. The bulk inclusion in $L^2$ and the rim trace $X\to L^2(S^1)$ are compact. On every strictly interior substrip this follows from ordinary $H^1$ compactness, also for the trace on a fixed interior circle. The $H^1_v L^2_q$ norm gives a uniform $L^\infty_vL^2_q$ bound, so the mass in an edge collar tends uniformly to zero with its width. Finally the two traces at $b$ and $b-\eta$ differ in $L^2_q$ by at most $\sqrt\eta\|u_v\|_2$. The boundary at $a$ is uniformly elliptic. These estimates prove all the stated compactness including for angular translations.

Use the weak form of $-L$, with the natural $\mathcal B$ term at $b$ and test functions in $X_D$. The principal part controls the two derivative summands. The bounded $p$-weighted first-order terms satisfy Cauchy's inequality with an arbitrarily small derivative coefficient and a bulk zero-order remainder. The boundary term is bounded by $C\|u(b)\|_2^2$ and is compact relative to $X$. This gives a Gårding estimate; adding sufficiently large bulk and rim $L^2$ forms gives a coercive isomorphism on $X_D$ by Lax--Milgram. Both added operators are compact. Consequently the unmodified map on $X_D$ is Fredholm of index zero. The argument uses neither coercivity of a signed curvature potential nor a fictitious ellipticity lower bound on $p$.

Write $\mathcal T:X\to X_D^*$ for this weak operator with **free** trace at $a$. It is onto at the reference. Its range contains a closed finite-codimensional subspace from $X_D$. If $\psi\in X_D$ annihilates the full range, it solves the homogeneous adjoint in the interior. Its trace at $a$ is zero; arbitrary test traces there give zero adjoint conormal at $a$ too. Extending $\psi$ by zero across $a$ gives a weak homogeneous elliptic solution near $a$, by Green's formula, and ordinary interior elliptic regularity improves it to a strong solution there. Interior unique continuation propagates its vanishing through the connected open strip $a<v<b$. Only this **strictly positive** open strip is used for unique continuation. The smooth initial coefficients there satisfy the local strict ellipticity and regularity in Aronszajn's theorem. For the dihedral sector, testing with any smooth function is legitimate after averaging over the finite material symmetry group, since $\psi$ and the reference equation are invariant.

A first consequence is density of the attainable rim traces of the homogeneous solutions, in the sense needed here. If an $L^2$ functional of $u(b)$ annihilates $\ker\mathcal T$, surjectivity and the open mapping theorem write that functional as $\mathcal T^*\psi$ for $\psi\in X_D$. The same Cauchy argument at $a$ and unique continuation in $a<v<b$ give $\psi=0$. The functional then vanishes on every possible rim trace, hence is zero. Smooth homogeneous solutions suffice for testing this density: approximate a weak solution in $X$ by smooth functions, subtract a bounded right inverse applied to their weak residual, or equivalently approximate its outer trace in $H^{1/2}$ and solve the finite-bordered Dirichlet problem described next. In the latter construction the finite-dimensional corrections tend to zero and any homogeneous fixed-Dirichlet kernel component is retained. Smooth data give the tangentially smooth solutions proved in Section 3.

To construct a specific bounded inverse for use in nonlinear analysis, let $m$ be the cokernel dimension in the zero-Dirichlet problem. From surjectivity choose $m$ smooth symmetric outer traces whose smooth lifts pair invertibly with that cokernel. One may approximate arbitrary lifts by smooth ones because only finitely many continuous functionals are involved. Freeing just those $m$ outer coordinates makes the map onto and leaves an $m$-dimensional kernel, including the original fixed-Dirichlet kernel. Impose $m$ independent scalar gauges on this kernel, for example bulk $L^2$ pairings with a basis of it. The resulting bordered weak operator is an isomorphism. Its operator-norm perturbation is small for low-norm changes of $(U,Z)$, by (6)--(8) and the trace bound. The Neumann lemma therefore gives a common bounded inverse on the actual energy spaces near the reference. The same construction works with additional freely prescribed smooth outer traces, by subtracting smooth lifts supported strictly away from $b$. The auxiliary border chooses one solution; it is not a new restriction on the metric.

## 3. Actual angular estimates and recovery of the normalized normal derivative

We record the regularity and the tame dependence of the inverse because (7) is normalized by a flat function. Ordinary elliptic Schauder theory at $b$ would not give the required inverse. Use grades $|U|_{H^j(S^1)}+\sup_v|Z(v)|_{H^j(S^1)}$ with continuity in $v$. Equation data have the second of these grades and smooth boundary data the first. The finite-dimensional parameters have their ordinary norms. Angular smoothing acts uniformly in $v$ and preserves the two symmetries.

Write $X_j$ for the sum of the $X$ norms of $\partial_q^k u$, $0\le k\le j$. We describe the estimate with a fixed surplus of grades; its size carries no scientific assumption. On bounded low-norm balls there are constants $C_j$ such that for all $j$ the aligned bordered solution of (8) satisfies a tame estimate
$$
 \|u\|_{X_j}\le C_j\{|\mathcal D|_{j+4}
                      +(1+|\mathcal S|_{j+8})|\mathcal D|_8\}.        \tag{9}
$$
Here $\mathcal S=(U,Z)$ is the current state, and $\mathcal D$ denotes the independent normalized equation, outer trace and finite gauge data. Grades on the right may always be increased by one fixed common integer. A zero-order norm of the current state controls the Neumann inverse; the finitely many higher base grades needed for the estimates can be bounded by restricting a single open neighborhood.

The following gives details of (9).

* Write the symmetric principal energy matrix after extracting the weights as
$$
 (\partial_v,\sqrt p\,\partial_q)\quad
 \begin{pmatrix}1&\sqrt p\,\beta\\ \sqrt p\,\beta&A\end{pmatrix}.
$$
The lower coefficients in divergence form, after extracting $p$, are combinations of $c_i,A_q,(p\beta)_v/p,\beta_q$. Equations (5),(6) bound their $q$ norms of order $j$, and those of the matrix, by $C_j(1+|\mathcal S|_{j+5})$. All bounds are uniform in $v$. For example $D_v/p=Z_q-(h_2/h)P_q-(h_v/h)(D/p)$ and $D/p$ is a bounded weighted integral with $J/p$ bounded. The reciprocal estimates follow by differentiating the reciprocal on a fixed separated interval and using the product inequality. Products of high derivatives are estimated by the one-dimensional Sobolev product bound and interpolation; each such estimate is linear in the highest grade with constants dependent on fixed low grades.
* For angular derivatives of order $j$, test the differentiated weak equation with that derivative after its prescribed Dirichlet lift is removed. Commute the angle derivative through the coefficients before integrating once by parts. For a coefficient $A_1$ multiplying a weighted gradient $w_1$, the resulting commutator is bounded in $L^2$ by
$$
 C_j\big(\|A_1\|_{C^2_q,L^\infty_v}
             \|w_1\|_{L^2_vH^{j-1}_q}
       +\|A_1\|_{C^{j+1}_q,L^\infty_v}
             \|w_1\|_{L^2_vH^2_q}\big).
$$
This follows by expanding the product and interpolating the intermediate angular factors at fixed $v$, then using Hölder in $v$. Angular derivatives do not hit $p$. Lower-order terms obey the same estimate with their indicated weights and one fewer derivative on the unknown. The boundary commutator with $\mathcal B$ is bounded in $L^2_q$ in the same way with the trace of $u$: use its displayed product and primitive formula, including its mean projection. The gauges and $m$ fixed trace lifts have bounded low energy norm from the bordered inverse; their derivatives of each fixed order are bounded fixed smooth functions. An inhomogeneous outer $H^{j+2}$ trace can be lifted with this grade by a fixed smooth cutoff. All such lifts can be kept off the flat edge.
* The compact $L^2$ and trace remainders in the Gårding estimate cause **no assumed subelliptic power gain**. Given any $\varepsilon'>0$, the simultaneous bulk and rim $L^2$ norm of a function whose angular Fourier modes all exceed $N$ is at most $\varepsilon'\|u\|_X$, for $N$ sufficiently large. Otherwise a bounded high-frequency sequence contradicts the two compact embeddings of Section 2 and weak angular convergence to zero. Apply this estimate to the high part of $\partial_q^j u$ and absorb it; the low part is bounded by $C_{j,N}\|u\|_X$. This works on the full angular space, so odd derivatives of even solutions need no inverse on an odd kernel. Together with the commutator estimate, induction gives (9), starting from the bordered energy bound. At fixed small grades first use the same induction with coefficients uniformly bounded in those grades; at higher grades the high coefficient term then multiplies only the low data grade. To justify the differentiation for a weak solution, use angular translated differences divided by their increment at each induction step. The lower-order commutators have the same bounds by the fundamental theorem of calculus applied to the translated coefficients. In the current highest compact remainder split off modes $\le N$ as above, with their translated-difference bound uniform in the increment. Weak compactness of the energy derivatives in the limit proves the stated derivative and estimate. No normal differentiation of a flat reciprocal occurs.

It follows from the $H^1_v$ trace bound that $u\in C_v H^j_q$ with these estimates for all $j$. The missing part of the inverse is the **true normalized variable** $\delta Z=u_{vv}/p$. Set $y=u_v$. In distributions (8) is the real angular transport
$$
 y_v+2p\beta y_q=p\,[g-Au_{qq}-c_0u-c_1u_q-c_2y],\qquad
                       y(q,b)=\mathcal B u(q,b).                      \tag{10}
$$
The stated initial trace follows first weakly from Green's formula: the conormal $y+p\beta u_q$ has continuous weaker angular trace since the divergence equation integrates in $v$, and $p\beta u_q\to0$. With all angular energy estimates, the same argument applies after any fixed number of angle derivatives. The transport (10) with this trace has a unique solution in $C_vH^j_q$ for every $j$. One can integrate along the real angular flow of $2p\beta$, or take $H^j_q$ scalar products, integrate the top transport term by parts, use the product commutator as above, and apply Gronwall. The low derivative of the speed is uniformly bounded on the fixed finite interval. These estimates bound $y$ tamely by the right side of (9) with a fixed further surplus of grades (two suffice for $u_{qq}$ and one more for the $C_v$ angular product). The weak $y$ agrees with this transport solution by uniqueness. The undivided transport then supplies
$$
 \delta Z=g-Au_{qq}-c_0u-c_1u_q-c_2y-2\beta y_q                   \tag{11}
$$
as a **continuous** function into every angular $H^j$. In particular (9)--(11) provide, for example after enlarging all base grades to $16$, a bound
$$
 |\delta U|_j+|\delta Z|_j+|\delta\boldsymbol\alpha|
 \le C_j\{|\mathcal D|_{j+16}
                +(1+|\mathcal S|_{j+16})|\mathcal D|_{16}\}.          \tag{12}
$$
Here $\boldsymbol\alpha$ are the finite border coefficients. Integrating $u_{vv}=p\,\delta Z$ with the rim values recovers exactly the tangent version of (5). This proves that the regular inverse returns to the stated domain of (7), rather than just yielding an energy potential.

The inverse also has smooth tame joint dependence on the independent data and the current state on this neighborhood. For clarity, at energy level this follows by the norm-resolvent identity for the fixed bordered inverse and its Neumann perturbation. In the normalized grades the difference of two outputs solves the same bordered problem with source the difference of the actual normalized nonlinear derivatives applied to the old output. All those derivatives are smooth tame by (5)--(7); there is no undivided normal forcing at the flat edge. Estimate (12) gives continuity in every grade with a fixed finite surplus. Differentiating the same identity gives $-L_{\mathcal S}^{-1}(D_{\mathcal S}L_{\mathcal S})L_{\mathcal S}^{-1}$ with the full finite border and its finite variations included. Difference quotients followed by (12) justify this identity in the graded spaces, and induction gives every differential. For each fixed differential order, composition of these tame estimates, the polarized product estimates and interpolation give a smooth tame estimate with a finite surplus for that order. The operators here are the inverses at every nearby state; an inverse only at the reference would not suffice.

For reference, the spaces graded as $C_v^0H^\infty_q$ here are tame Fréchet spaces, not Sobolev spaces with a tacit loss in a second variable. One can use positive and negative angular Fourier blocks in $e^j\le1+|n|<e^{j+1}$. Restriction to blocks and reconstruction are continuous linear tame maps to and from exponentially weighted sequences of the Banach space $C^0([a,b];L^2(S^1))$ (include the corresponding block projection on reconstruction). The block sum norms and the stated grades bound one another with a fixed one-grade shift. They compose to the identity on our functions. The boundary spaces are the same construction without $v$, and finite symmetry averaging is a bounded projection. The integral and product formulas also show the claimed smooth tameness of (7) in these spaces.

## 4. Two independent actual finite observations

The nearest half-period action of the developed radial data will be a proper rotation. Its signed half-angle scalar can be defined before solving the equation: traverse the true rim through half the original $q$ period using the oriented material frame, fixed metric connection and the rim shape $S_{qq}=B_{qq}/\Sigma$, $S_{qv}=S_{vv}=0$. Here $\Sigma=-\sqrt{2U-|\nabla P|^2_g}$ is separated from zero. Integrate the $SO(3)$ frame equation along this specified curve and lift its matrix locally to unit quaternions near the actual half-turn, with either fixed choice of lift. Denote the scalar part by $\mathcal H$. At the reference $\mathcal H=0$. Its differential depends only on $\delta U$: the variation of the linear frame ODE is one integral of smooth coefficients times the variations of $U,U_q,U_{qq},E,E_q$. The scalar part is invariant under conjugation, so the cofactor in that trace integral is smooth **half-periodic**, even if the chosen initial frame is changed. More explicitly cycle the lifted half-monodromy in the two-dimensional SU(2) trace against the lifted fundamental solution and its inverse; periodicity of the ODE conjugates both factors by the same matrix. Use integration by parts on the half-circle and the adjoint of $\mathcal B$. It follows that $d\mathcal H$ is integration of $\delta U$ against a smooth symmetric weight, in particular a continuous $L^2_q$ rim functional. The full nonlinear functional and its derivatives are smooth tame by the finite-interval ODE.

This functional is nonzero on the allowed flat data. To verify it without assuming that arbitrary flat data extend through the positive region, start only on the flat band. There the true spherical arclength $l$ and reference vertical component $z_0=(Ot_*)_z$ are those of R1294. Set $z=z_0+\eta$, retaining the true unit speed by
$$
           \lambda_l=\sqrt{1-z^2-z_l^2}/(1-z^2)
$$
for the unwrapped longitude. At $\eta=0$ this recovers the reference. The change of the total longitude has a nonzero derivative of one sign: $z_0<-.69$, $|z_{0,l}|\le.05$ and $1-z_0^2>2z_{0,l}^2$. All coefficients and $\lambda_l$ have the true subperiod $\mathcal L/10$. The new sphere curve rotates by angle $\Theta(\eta)$ per subperiod with $\Theta(0)=2\pi/10$ and $\Theta'(0)\ne0$. Develop $\Gamma_l=-f n_l$. Over the subperiod its vertical translation is zero by reflection; the horizontal translation can be centered uniquely since $I-R_{\Theta(\eta)}$ is invertible on the horizontal plane. Choose that center as the fixed vertical axis through the origin. The construction respects reflection in the vertical plane at $q_*$; the centering agrees with the physical one at zero. Thus the squared-distance potential is genuinely symmetric and periodic, even when the unwrapped window has a rotation after its full material period. At $v=b$ the offset within the flat window is included in the same formula $F=\Gamma+\sigma x n$. An additional vertical translation can and does keep the mean $E=P_v$ fixed: its derivative with respect to that translation is the nonzero mean $\sigma\operatorname{avg}n_z$. This adjustment changes none of the rotational periods. Therefore this is an allowed rim variation in (4),(5). Its actual half-deck angle is $5\Theta(\eta)$, and the derivative of $\cos(5\Theta(\eta)/2)$ is nonzero at zero. This proves the assertion about $d\mathcal H$. By the rim-trace density of Section 2 it is nonzero also on genuine solutions of the full homogeneous linear problem.

The second observation is $P$ at the actual interior mark $x_m=(q=0,v=\pi)$, including its finite symmetry orbit. On $\ker\mathcal T$ the two linear functionals $d\mathcal H$ and $u(x_m)$ are independent. We supply the interior argument rather than infer independence from a count of boundary parameters. Cover the finitely many distinct orbit points by disjoint small disks inside $a<v<b$, with connected exterior touching $a$. In one such disk represent evaluation on homogeneous local solutions by integration against a smooth density compactly supported in the disk. One construction is to take the adjoint local Dirichlet Green distribution for a sufficiently small uniformly elliptic disk, multiply it by a smooth interior cutoff equal to one near its pole, and apply the adjoint operator. The difference from the point mass is a smooth density supported in the cutoff annulus and has the required identity by Green's formula. The local Green distribution can equivalently be obtained by transposition of the ordinary small-disk Dirichlet inverse: its coercivity follows from scaling the smooth bounded lower terms against the principal Dirichlet energy; elliptic interior regularity gives smoothness off the pole. Symmetrize the density over the orbit; this gives the same evaluation on our sector. Local solutions with nonzero value at the pole exist, for instance solve with constant boundary value one in a shrinking disk. After rescaling, the limit is the constant solution for the constant principal matrix, by the ordinary interior and Dirichlet estimates.

If a combination of the two observations vanishes on the kernel, use this density and the rim weight to make it a bounded functional on $X$. It equals $\mathcal T^*\psi$ as before. Adjoint unique continuation gives $\psi=0$ in the connected exterior of the small disks, since the sources there vanish in the interior and both outer Cauchy data are zero. Test with a synchronized tuple of local homogeneous solutions with nonzero orbit value, cut off only where $\psi=0$ (solve on slightly larger disks when choosing the cutoff). The left action on $\psi$ vanishes; the density evaluates the nonzero value and the rim functional vanishes. Its coefficient must be zero. The remaining rim functional was proved nonzero. This proves genuine rank two on the smooth kernel of the actual full-strip derivative.

## 5. Nonlinear inversion and physical reconstruction

Choose two of the smooth homogeneous solutions $u_1,u_2$ just proved to have independent observations. The following border avoids an independence assumption on their Dirichlet traces alone. In addition to the $m$ outer controls of Section 2 introduce two real parameters $\beta_1,\beta_2$. In the Dirichlet equation at $a$, subtract $\sum_j\beta_j u_j(a)$ as well as the original $m$ trace columns. In the $m$ gauge equations subtract $\sum_j\beta_j G_i(u_j)$, where $G_i$ are the fixed scalar gauges of Section 2 applied to the potential increment. Append the two output rows $\mathcal H$ and $P(x_m)$. With zero equation data and the original bordered inverse, the two homogeneous variations generated by the new columns are exactly $u_1,u_2$. The remaining two-by-two derivative matrix at the reference is invertible by Section 4. This proves invertibility of the entire derivative. It persists at nearby states: solve first with the energy border and normalized estimate (12), then solve the finite matrix. Its entries vary continuously by those same estimates in fixed low grades, and its determinant stays separated from zero on a smaller neighborhood. Its inverse and its smoothly varying right-hand sides are smooth tame. None of these finite controls constrain additional material marks.

Apply the Nash--Moser inverse theorem to the map with rows (7), the outer Dirichlet difference, the $m$ gauges, $\mathcal H$, and $P(x_m)$, on the variables $(U,Z,\boldsymbol\alpha,\boldsymbol\beta)$ of (5). Its full derivative has an actual smooth tame inverse for independent data at **every** state in the neighborhood, as established in Sections 2--4 and the last paragraph. The nonlinearity itself is smooth tame: (5),(6) are bounded Volterra and angular operations, the divisions use fixed separated low norms, and the finite monodromy row is an ordinary frame ODE. This is the local inverse theorem of R. S. Hamilton, *The inverse function theorem of Nash and Moser*, Bull. Amer. Math. Soc. 7 (1982), 65–222, Part III, Theorem 1.1.1. The interior unique continuation used above is N. Aronszajn, *A unique continuation theorem for solutions of elliptic partial differential equations or inequalities of second order*, J. Math. Pures Appl. 36 (1957), 235–249, theorem on pp. 235–236. It is applied only after localization in the uniformly elliptic interior, where the principal coefficients of the reference adjoint are smooth. The quoted scope of each theorem is essential here. [Hamilton](https://doi.org/10.1090/S0273-0979-1982-15004-2) · [Aronszajn, original article scan](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf)

Prescribe the reference outputs except for $P(x_m)=P_*(x_m)-\tau$. In particular the normalized equation is zero and $\mathcal H=0$. The result is a smooth small-parameter path through the true $P_*$ with $2P-|\nabla P|^2>0$ throughout. Equations (5),(11) make $P$ twice continuously differentiable on the closed strip, with all angular derivatives and the required mixed derivatives continuous. The spatial regularity at $b$ and the complete world closure can be seen without assuming a smooth second normal derivative of the coefficients of a derived metric.

Set $\Sigma=-\sqrt{2P-|\nabla P|^2}$ and $S=B/\Sigma$. Then $\Sigma_i=-S_{ij}\nabla^jP$, and (3) gives $\det S=K\det g$ right up to $b$. Commuting the covariant derivatives of the Hessian in $B=\Sigma S$ gives the two Codazzi equations: the curvature commutator with $\nabla P$ is exactly canceled by the two derivatives of $\Sigma$ using the two-dimensional Gauss identity. Equivalently $\nabla_i(\Sigma S_{jk})-\nabla_j(\Sigma S_{ik})=R_{ijk}{}^lP_l$ with the convention $[\nabla_i,\nabla_j]P_k=R_{ijk}{}^lP_l$; substitution of $R_{ijkl}=S_{ik}S_{jl}-S_{jk}S_{il}$ in this covector convention gives the cancellation. The differentiations needed in Gauss--Codazzi differentiate $S_{qq},S_{qv}$ in $v$ and $S_{qv},S_{vv}$ in $q$. Those specific derivatives exist continuously by (5)--(7); no $Z_v$ is required. Alternatively the Hessian commutator holds first in distributions, with continuous terms on both sides of both Codazzi equations.

Integrate the oriented Gauss--Weingarten moving frame on the simply connected longitudinal cover. The continuous connection is flat; explicitly integrate along a $q$ circle and then in $v$, and use its Codazzi/Gauss compatibility to propagate the $q$ equation, with the continuous crossed derivatives just identified. Let $e_i$ denote the developed tangent coordinate frame and $\nu$ its unit normal. Define the world point with the fixed pole at the origin by
$$
                         F=\nabla^iP\, e_i+\Sigma\nu .                \tag{13}
$$
Its derivative is $F_i=e_i$: the tangent terms reduce to the identity using $\nabla^2 P=g+\Sigma S$, and the normal terms vanish by the displayed derivative of $\Sigma$. Hence $dF^TdF=g$ and $|F|^2=2P$. Fix the initial frame continuously, agreeing with the reference at $\tau=0$. The half-periodicity of the scalar frame coefficients gives a **single proper rotation** of this frame under $q\mapsto q+\pi$. Formula (13) gives the very same rotation for position, without a translational period. The scalar $\mathcal H=0$ says that its quaternion lift has zero scalar part, hence this rotation is a half-turn and its square is the identity. The frame and the actual position therefore have full $2\pi$ period at every $v$. This conclusion is stronger than periodic curvature tensors.

At $v=b$, $S_{qv}=S_{vv}=0$. Since $\Gamma^i_{vv}=0$ and $g_{vv}=\sigma^2$, extend the world map through the full prescribed flat window by
$$
                   F(q,v)=F(q,b)+(v-b)F_v(q,b),
                      \qquad b\le v\le b+2d.                          \tag{14}
$$
There $h=h(q,b)+(v-b)h_v(q,b)$ in the original fixed metric. The genuine rim relation $F_{qv}=(h_v/h)F_q$ proves $|F_q|^2=h(q,v)^2$, and $F_v$ has constant length $\sigma$ and stays orthogonal to $F_q$. Both rim two-jets agree, including $F_{vv}=0$. Thus (14) produces the whole window from the same world field and gives spatial $C^2$ uniformly in the small time family.

Let $e(\tau)$ be either unit vector along the half-turn axis; its squared projection is unambiguous. The true distance of the two physical labels is now given by
$$
 |F(0,\pi)-F(\pi,\pi)|^2
    =4\big(|F(0,\pi)|^2-[e(\tau)\cdot F(0,\pi)]^2\big)
                  \le 8P_*(x_m)-8\tau=2.8^2-8\tau .                 \tag{15}
$$
In the reference the axis is vertical, $P_B(0)=0$, the true marked section at $v=\pi$ is $-.4$, and the initial point has zero height and horizontal radius $1.4$. Thus equality holds at zero. In particular positive small $\tau$ produces a real marked contraction that survives any common rigid motion. An unlabelled-image separation for the whole torus does not follow from this subannular result.

Finally the reference on compact (1) has a regular injective signed normal product through $[-.317,.317]$ from R1291. The new maps converge to it in spatial $C^2$, including their true flat extension. On $[-.316,.316]$ the signed normal maps are $C^1$ close. A finite covering by coordinate boxes preserves local injectivity by the uniform inverse derivative bound; pairs outside those boxes have positive image separation by compactness. This proves the claimed signed product for all sufficiently small phases. The result keeps every $q$ station and includes the indexed outer material pair; it does not extend the solved strip around the other transverse generator.


## A rotation-height check at the flat boundary

There is a second linear expression for the seam condition, useful for comparing the order of the two boundary unknowns. We provide its signs and the scope of its maximum principle. It is not substituted for the nonlinear inverse above.

For an infinitesimal bending write $dV=\Omega\times dF_*$, $z=\Omega\cdot\nu$. The equation $d\Omega\times dF_*=0$ implies that $d\Omega$ is tangent and its tangential trace is zero. Hence $\Omega_{\rm tan}=-S^{-1}\nabla z$ on the strictly positive side and
$$
             \operatorname{div}(S^{-1}\nabla z)+\operatorname{tr}(S)z=0 .
$$
Here $S$ denotes the shape endomorphism with the same inward normal. Use the sphere coordinate $l$ of R1294 at the rim and write $t=n_l$, $c=n\times t$, $t_l=-n+k_0c$, $c_l=-k_0t$, $k_0<0$. At that rim write $\Omega=Xt+Yn+zc$. Tangency of $\Omega_l$ gives $z_l=-k_0X$. The variation of $S_{lv}$ is $(\Omega_l\times F_v)\cdot c$, so its vanishing gives $X_l+Y-k_0z=0$. Since $\nu_v=-p\,F_v/\sigma$ on the actual reference, $z_v/p\to-Y$. Combining these yields the actual boundary equation
$$
       \left.z_v/p\right|_b=(z_l/|k_0|)_l+|k_0|z.                    \tag{16}
$$
On the shorter positive cylinder starting at $\pi+.02$ the genuine Jacobi function $\phi=\nu\cdot e_z=-\sin(\theta-P_B)/W$ is uniformly positive. It obeys both the interior equation and (16), since $\Omega=e_z$ is a constant rotation field. With $z=\phi u$, the equation is in divergence form with angular coefficient $\phi^2\sigma/(H S_\parallel)$ and normal coefficient $\phi^2 H/p$, where $H$ is the longitudinal speed in $l$. Both are positive. The boundary condition becomes
$$
                    u_v/p=\phi^{-2}(\phi^2u_l/|k_0|)_l .
$$
In its weak form one obtains a positive boundary derivative term with weight $H\phi^2/|k_0|$ and a bounded first-order boundary term from differentiating $H$. The energy has interior weights $1,1/p$ on $(u_l,u_v)$ and also controls the boundary angular derivative. The lower boundary term is a Gårding remainder by Cauchy's inequality and compactness of the boundary $H^1$ inclusion in $L^2$. On imposing zero lower Dirichlet trace the operator is Fredholm of index zero as above. Tangential differences give all angular derivatives of a weak kernel element, by commuting the weights (only $p$ is singular and it is independent of $l$). Integrating the divergence equation then gives a continuous normal flux up to $b$, with smooth angular traces.

The kernel is trivial on this shorter strip. If a homogeneous nonconstant solution has a positive maximum $M$ on the rim, it is strictly smaller on any interior circle $v=v_1$ by the ordinary strong maximum principle. The function $M-u$ dominates a positive multiple of
$$
                     B(v)=\int_v^b p(w)e^{-K(w-v_1)}\,dw
$$
on both boundary circles of $[v_1,b]$. Choose $K$ larger than the supremum of $\partial_v\log(\phi^2 H)$ there. Then $\partial_v(\phi^2H B_v/p)>0$ and $B$ is subharmonic for the grounded divergence operator. Testing the comparison with the negative part (both Dirichlet traces vanish or have the correct sign) propagates the lower bound to the whole substrip. At the maximum station divide it by $\int_v^b p(w)\,dw$ and pass to $b$. Continuity of the normalized flux forces $u_v/p>0$ there. The Wentzell condition gives $u_v/p\le0$ at the same angular maximum, a contradiction. Apply the same reasoning to the negative minimum. Interior extrema are already excluded, and a constant zero-Dirichlet solution vanishes. The sign check uses a weighted Hopf derivative, not an unweighted derivative that vanishes at the flat edge. The full-width nonlinear result uses the free outer Dirichlet controls of Sections 2--5 and does not require $\nu_z$ to keep this sign through the actual marked circle.

**Input identities.** R1291 is 15063 bytes, Git c8cc42a155ca09ba8753370f8bbdc638c1c2af7d. R1294 supplies the reference $n_0$ formulas and the physical flat-window coordinates, 26310 bytes, Git 3fe3cf60860a29430d3b07fb9f878608b04295e2. Its finite macro-contraction belongs to a different constructed family on the window. There is no identification of that terminal field with a member of the small family proved here. The fixed scientific inputs of Run165 are independent.
