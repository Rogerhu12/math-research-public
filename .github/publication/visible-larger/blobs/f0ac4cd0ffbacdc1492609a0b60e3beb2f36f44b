# R1275. Smooth continuation from a true parabolic bank into the negative region, with the remaining world deck kept explicit

**Proved in the stated direction.** For the fixed helix metric of R1273, a smooth actual positive-side solution reaching either true parabolic circle, sufficiently close to the reference in the finite norms specified below, extends uniquely and smoothly to the prescribed negative-side cut at distance $10^{-4}$. The metric is unchanged. A genuinely closed starting bank gives a single-valued extension, with the complete position, frame and second jet at the seam. No analytic Cauchy hypothesis is used.

This does not assert that arbitrary data on the negative cut extend into the positive region. R1274 presently treats a positive region with its two ends trimmed away from the folds. Its extension to the true parabolic boundaries is still required before that result supplies the input of the present theorem.

For a full transverse return, one Euclidean deck remains. In the genuine two-half-turn equivariant class described in Section 8, its six equations reduce to two actual screw parameters. They must be zero; they are not adjustable ambient gauges after the first bank has been aligned.

## 1. A general simple-zero Cauchy problem

Let $(q,x)\in(\mathbb R/2\pi\mathbb Z)\times[0,b]$, with $x>0$ pointing into negative curvature. Fix a smooth positive metric $g$ for which
$$
 -K\det g=x\,d(q,x)^2,\qquad d>0 .
 \tag{1}
$$
All metric coefficients and all their derivatives are fixed inputs. Suppose that the sign of the normal has been chosen so that the desired covariant second-form entry in the $q$ direction is positive. Denote the three entries by $A,B,C$; in the application these are the negatives of the outward second form. Impose Gauss exactly by
$$
 C=\frac{B^2-xd^2}{A},\qquad A>0 .
 \tag{2}
$$

The initial data are two smooth periodic functions $A_0>0,B_0$. Locally they determine a unique smooth solution of Gauss--Codazzi on the negative side. Here and below uniqueness concerns smooth solutions with $A>0$, not the rough extension class of R1249.

A more useful fixed-width version is the following. Suppose that a smooth reference solution $(A_*,B_*)$ of (1)--(2) and Codazzi is given on the entire prescribed interval $[0,b]$, with $\min A_*>0$. For each integer $m\ge4$, data sufficiently close to its trace in $H^{m+3}(S^1)$ have a solution throughout this same interval. On a sufficiently small neighborhood,
$$
 \sup_{0\le x\le b}
 \bigl(\|A-A_*\|_{H^m}+\|B-B_*\|_{H^m}
                  +\|C-C_*\|_{H^m}\bigr)
 \le C_m
 \bigl(\|A_0-A_*(0)\|_{H^{m+3}}
                   +\|B_0-B_*(0)\|_{H^{m+3}}\bigr).
 \tag{3}
$$
For smooth data the solution is smooth in both variables. Higher norms obey the corresponding tame finite-order estimates on the same interval once the low-order neighborhood is fixed. Smooth compact parameter families of sufficiently close smooth data give continuous families in every required finite norm. Normal derivatives follow from the regular normal form in Section 4. The loss of three displayed tangential derivatives is a safe sufficient choice; no sharp loss is claimed.

When a genuine smooth positive-side immersion with this same metric is already given up to $x=0$, its two functions $A_0,B_0$ and its actual world bank provide the data. All normal derivatives at the seam are then determined by the same noncharacteristic equations on both sides. Thus the extension is smooth across that seam. Existence of that positive-side solution up to the seam is a hypothesis.

## 2. The exact singular system

Use indices $1=q,2=x$. Define the following fixed smooth Christoffel combinations:
$$
 \alpha_0=\Gamma^1_{12},\quad
 \alpha_1=\Gamma^2_{12}-\Gamma^1_{11},\quad
 \alpha_2=-\Gamma^2_{11},
$$
$$
 \beta_0=\Gamma^1_{22},\quad
 \beta_1=\Gamma^2_{22}-\Gamma^1_{12},\quad
 \beta_2=-\Gamma^2_{12}.
$$
The two Codazzi equations, including every lower-order term, are
$$
 A_x=B_q+\alpha_0A+\alpha_1B+\alpha_2C,\qquad
 B_x=C_q+\beta_0A+\beta_1B+\beta_2C .
 \tag{4}
$$
These equations also hold for the negative of a second form, as used here.

Put
$$
 D=\sqrt{x}\,d,\quad P=\frac{B+D}{A},\quad Q=\frac{B-D}{A},
 \quad z=\frac{P+Q}{2},\quad \Delta=P-Q,
$$
$$
 f=\alpha_0+\alpha_1z+\alpha_2PQ,\qquad
 j=\beta_0+\beta_1z+\beta_2PQ,\qquad
 a=\frac{d_x}{d},\quad c=\frac{d_q}{d}.
$$
For $x>0$ this change is invertible when $\Delta>0$, with $A=2D/\Delta$, $B=Az$, $C=APQ$. Direct substitution gives
$$
 \begin{split}
 P_x-QP_q&=F_+(q,x,P,Q)+\frac{P-Q}{4x},\\
 Q_x-PQ_q&=F_-(q,x,P,Q)-\frac{P-Q}{4x},
 \end{split}
 \tag{5}
$$
where the complete regular sources are
$$
 F_+=j-Pf+\frac a2(P-Q)-\frac c2P(P-Q),
$$
$$
 F_-=j-Qf-\frac a2(P-Q)+\frac c2Q(P-Q).
 \tag{6}
$$
In particular these regular sources are smooth polynomials in $P,Q$ with fixed smooth coefficients. There is no division by $P-Q$ in (6).

For an algebra check, before replacing $D_x/D$ by $1/(2x)+a$ the extra terms in the first equation are
$$
 \frac{D_x-QD_q}{A}-\frac{2DD_q}{A^2}
 =\frac{D_x}{2D}\Delta-\frac{D_q}{2D}P\Delta .
$$
The analogous expression in the second equation is $-D_x\Delta/(2D)+D_qQ\Delta/(2D)$. This verifies both the $1/(4x)$ coefficient and the nonradial $d_q$ terms. Dropping those latter terms would incorrectly reduce this metric to the radial case of R1249.

The singular state matrix for differences in (5) is exactly
$$
 \frac1{4x}
 \begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
 \tag{7}
$$
It is symmetric, with eigenvalues $0$ and $1/(2x)$. This is the precise source of the power $x_0^{-1/2}$ below. It does not require a uniformly separated characteristic pair at $x=0$.

## 3. The first jet removes the dangerous forcing

The regular equations (2),(4) determine the two first normal jets solely from the given functions and their tangential derivatives. Namely set
$$
 C_0=B_0^2/A_0,
$$
$$
 A_1=(B_0)_q+\alpha_0(q,0)A_0+
                  \alpha_1(q,0)B_0+\alpha_2(q,0)C_0,
$$
$$
 B_1=(C_0)_q+\beta_0(q,0)A_0+
                  \beta_1(q,0)B_0+\beta_2(q,0)C_0 .
 \tag{8}
$$
For a short interval define
$$
 \widehat A=A_0+xA_1,\qquad
 \widehat B=B_0+xB_1,\qquad
 \widehat C=(\widehat B^2-xd^2)/\widehat A .
 \tag{9}
$$
Take that interval small enough that $\widehat A$ stays positive. The approximation satisfies Gauss exactly. Its two Codazzi residuals vanish at zero and are $O(x)$ in every fixed Sobolev norm allowed by the data. It is not being counted as an isometric immersion.

Let $\widehat P,\widehat Q$ be obtained from (9). These have uniformly bounded tangential derivatives down to zero; the explicit $\sqrt{x}$ is harmless for those derivatives. Their two residuals in (5) are
$$
 {\cal R}_\pm=
       \frac{R_B-\widehat P_\pm R_A}{\widehat A},
 \qquad \widehat P_+=\widehat P,\quad
        \widehat P_-=\widehat Q ,
 \tag{10}
$$
where $R_A,R_B$ are the residuals of (4). Thus $\mathcal R_\pm=O(x)$, without an extra factor $x^{-1/2}$. The metric and the first normal jet in (8) are essential here. Starting with constant $A_0,B_0$ and leaving an order-one residual would not give the same seam estimate.

For clarity about orders, initial $H^{m+3}$ data with $A_0$ bounded away from zero give (9) uniformly in $H^{m+2}$ and residuals $O(x)$ in $H^{m+1}$. Fewer derivatives suffice for some steps, but these orders cover every product and the one extra derivative of the fixed comparison functions used below.

## 4. Exact negative-side solutions and their limit

For $x_0>0$, solve the genuine periodic strictly hyperbolic system (5) with data $(\widehat P,\widehat Q)$ at $x=x_0$. Its initial gap is positive. Local solutions are obtained by the usual two scalar characteristic integrations and iteration; on any interval bounded away from zero this is an ordinary smooth quasilinear hyperbolic problem on the complete circle.

Let $Z=(P-\widehat P,Q-\widehat Q)$ and $E_m=\|Z\|_{H^m}$, using the Euclidean norm on the two components. Subtract the equations for the comparison pair. The transport differences multiply only the known tangential derivatives of $\widehat P,\widehat Q$. The source (6) is smooth on a bounded state set. After differentiating $m$ times in $q$ and integrating the principal transport terms by parts, the product and commutator estimates in one dimension give, on a fixed low-order ball,
$$
 \frac{dE_m}{dx}
 \le \left(\frac1{2x}+C_m\right)E_m+C_m x,\qquad
 E_m(x_0)=0 .
 \tag{11}
$$
The coefficient of $1/x$ has not been enlarged to an unspecified constant: (7) commutes with every $q$ derivative and its largest eigenvalue is exactly $1/(2x)$. All other coefficients in (11) are bounded on the selected state neighborhood. For $m\ge4$, the low-order Sobolev bound controls the state and its first tangential derivative. At higher orders the highest derivatives enter linearly once that low-order bound is fixed, so $C_m$ may grow with $m$ without shortening the low-order existence interval.

Integration of (11) gives
$$
 E_m(x)\le
 C_m e^{C_m S}\sqrt{x}
          \int_{x_0}^{x}\sqrt{u}\,du
 \le C'_m x^2,\qquad x_0\le x\le S .
 \tag{12}
$$
The comparison gap is $2\sqrt{x}\,d/\widehat A\ge c\sqrt{x}$. By (12), a sufficiently short fixed $S>0$, independent of $x_0$, keeps the true gap positive and comparable with $\sqrt{x}$. It also improves the low-order state ball. This first-crossing argument supplies continuation to $S$ for every approximation.

There is no hidden derivative blow-up before that time. For a system $P_x-QP_q=S_+(P,Q)$, $Q_x-PQ_q=S_-(P,Q)$, differentiation shows that the quadratic product of the two gradients cancels in the equations for $\Delta P_q,\Delta Q_q$. On $[x_0,S]$ the resulting two transport equations have linear gradient terms and bounded coefficients, with smooth known spatial-source terms. The gap is bounded away from zero there. Higher tangential derivatives follow successively, or equivalently from the preceding tame hyperbolic estimates.

To prove strong convergence, compare starts $x_0<x_1$. At $x_1$ their difference is $O(x_1^2)$ in each fixed $H^m$ by (12). The difference of their two genuine equations has no comparison residual. The same energy estimate, now using the uniformly bounded tangential derivatives of either solution, gives
$$
 \|Z^{x_0}(x)-Z^{x_1}(x)\|_{H^m}
 \le C_m e^{C_m(x-x_1)}
              (x/x_1)^{1/2}x_1^2 .
 \tag{13}
$$
Thus they are Cauchy on every compact interior interval, in every tangential Sobolev norm. Reconstruction by $A=2\sqrt{x}d/\Delta$ and the comparable gap shows
$$
 A-\widehat A=O_{H^m}(x^{3/2}),\quad
 B-\widehat B=O_{H^m}(x^{3/2}),\quad
 C-\widehat C=O_{H^m}(x^{3/2}).
 \tag{14}
$$
These estimates are uniform over the approximations. They extend the reconstructed limiting functions, with all tangential derivatives, continuously to the exact initial values at zero.

The limiting functions solve (2),(4) for $x>0$. The right sides of (4), after substituting (2), are smooth functions of $q,x,A,B,A_q,B_q$ whenever $A>0$. All these arguments have continuous limits at zero. Consequently $A_x,B_x$ extend continuously and equal (8). Differentiate that regular normal form successively: continuity of all tangential derivatives first gives one normal derivative, then two, and so on. This proves a smooth second form on the closed cylinder, not merely continuous limiting invariants. Gauss and Codazzi hold at zero by continuity.

Uniqueness in the smooth class is equally direct. Two such solutions with the same initial data have a difference $O(x)$ in each needed finite tangential norm, since their normal derivatives are bounded; in fact the first jets agree. Apply the homogeneous version of (11) from $x_0$ to a fixed positive $x$. Its right side is bounded by $C(x/x_0)^{1/2}O(x_0)$, which tends to zero. Thus the two solutions coincide. This uniqueness is not a claim for arbitrary merely continuous shape data.

## 5. Stability on a prescribed reference interval

For the fixed-width assertion, use the actual reference solution in the approximation, rather than only its linear Taylor polynomial. Let $\delta A_0,\delta B_0$ be the trace differences, and let $\delta A_1,\delta B_1$ be the differences of the jets computed by (8). Put
$$
 \widehat A=A_*+\delta A_0+x\delta A_1,\qquad
 \widehat B=B_*+\delta B_0+x\delta B_1 ,
 \tag{15}
$$
and impose Gauss by (2). For trace differences of size $\epsilon$ in $H^{m+3}$, the comparison functions are $O(\epsilon)$ from the reference in the necessary finite norms throughout the prescribed compact interval. Their Codazzi residuals are zero at $x=0$ and $O(\epsilon x)$ throughout it. To see the latter bound, differentiate the residual once in $x$: the reference residual is identically zero, and all remaining terms are smooth functions of the finite comparison differences and their derivatives. The relevant norms are therefore bounded by $C_m\epsilon$.

Repeat the construction with (15). The last term in (11) is now $C_m\epsilon x$, so
$$
 \|(P,Q)-(\widehat P,\widehat Q)\|_{H^m}
 \le C_m\epsilon x^2 .
$$
The reconstructed second form differs from (15) by $O_{H^m}(\epsilon x^{3/2})$. Taking $\epsilon$ small enough keeps $A$ positive and the low-order state in its reference neighborhood all the way to the prescribed endpoint $b$. This proves (3) by continuation, rather than choosing a new smaller endpoint after seeing the output.

The same argument between two nearby smooth solutions, using one as the reference, gives local finite-order continuous dependence with the displayed sufficient derivative loss. Differentiating with respect to a smooth external parameter gives linear equations with the same singular matrix (7) and smooth known sources. Matching their initial normal jets before applying (11) gives the corresponding parameter estimates. Iterating at higher parameter orders proves the asserted smooth-family statement in the smooth topology. For a finite required output order, only finitely many input orders are used.

## 6. The two actual helix folds and the world seam

Use precisely R1273:
$$
 \gamma(q)=(1+\tfrac14\cos2q)e_r+\tfrac14\sin2q\,e_z,
 \quad \rho=\frac{69}{200},\quad
 W=|\gamma'|,\quad \omega=W\tau,\quad h=1-\rho\kappa\cos v .
$$
The reference metric and outward second form in $(q,v)$ are
$$
 g=W^2h^2dq^2+\rho^2(dv+\omega\,dq)^2,
$$
$$
 \mathrm{II}=W^2\kappa h\cos v\,dq^2
                         -\rho(dv+\omega\,dq)^2 .
 \tag{16}
$$
At the lower fold set $x=v+\pi/2$; at the upper fold set $x=\pi/2-v$. In both cases $x>0$ is the negative side, $\cos v=\sin x$, and
$$
 -K\det g=x d^2,\qquad
 d^2=W^2\rho\kappa h\,\frac{\sin x}{x}.
 \tag{17}
$$
This is smooth and strictly positive for $0\le x\le10^{-4}$. Changing from $v$ to $x$ changes the sign of the mixed entry at the upper fold in the usual tensorial way; it does not change the $q q$ entry. Apply the preceding theorem to the negative of the outward second form. Its reference longitudinal entry satisfies
$$
 A_*=W^2(\rho\tau^2-\kappa h\sin x).
$$
The already proved bounds $W^2\ge13/16$, $|\tau|>71/1000$, $\kappa<7/5$, and $h\le1$ on this negative side give
$$
 A_*\ge\frac{13}{16}
 \left[\frac{69}{200}\left(\frac{71}{1000}\right)^2
                                  -\frac7{50000}\right]>\frac1{800}.
 \tag{18}
$$
Thus the fixed-width conclusion applies to exactly the two missing negative half-strips, with endpoint $10^{-4}$. It is not an assertion of a uniform neighborhood as a different trim parameter or a different reference is allowed to degenerate.

Suppose now that the true fold is reached by an actual positive-side immersion. Retain its full curve, both first derivatives and normal. Its tangential frame equations coincide with the fixed metric and the limiting shape just constructed. Integrate the flat Gauss--Weingarten connection from this whole bank. Its $q$-generator has identity rotational holonomy and zero translational period because the starting position and frame are genuinely periodic. Flatness transports these identities to every parallel circle. This develops a single-valued immersion on the entire new negative annulus.

At the seam the normal form fixes every derivative of $A,B$, hence also of $C$. The position and frame start at their actual values. In particular
$$
 F_{ij}=\Gamma^k_{ij}F_k+\mathrm{II}_{ij}\nu
$$
has identical limits from both sides for every pair $i,j$. The extension has the full Cartesian second jet, including the mixed derivative; it is not only a Gauss-map or scalar-potential match. Smoothness then follows from the same frame equations.

For close genuine starting banks, (3) and integration of the frame and position imply $C^2$ closeness to the reference over both full circles and the complete fixed-width annuli. Their signed normal maps are $C^1$ close to the reference normal map. R1273 embeds the reference product even at radius $.34$. Compactness and the uniform local inverse therefore give an embedded signed product at radius $.33$ on these entire annuli, including their ends after a small extension. The statement also holds jointly for a finite union of such reference pieces if all retained pieces and their common seams are uniformly close. It does not assign a whole closed-surface tube to an unconstructed positive region or an unmatched return.

## 7. The second generator is still a real Euclidean period

For completeness, the connection that carries this remaining obligation can be written without choosing a Gauss-map sheet. In the original $(q,v)$ coordinates let $L,M,N$ denote the outward second-form entries, and define the actual orthonormal vectors
$$
 e_1=\frac{F_q-\omega F_v}{Wh},\qquad
 e_2=\frac{F_v}{\rho},\qquad \nu .
$$
The column frame $E=(e_1,e_2,\nu)$ has determinant $-1$, as does the reference. Its derivative is $dE=E\Omega$, with
$$
 \Omega_q=
 \begin{pmatrix}
 0&W\kappa\sin v&-(L-\omega M)/(Wh)\\
 -W\kappa\sin v&0&-M/\rho\\
 (L-\omega M)/(Wh)&M/\rho&0
 \end{pmatrix},
$$
$$
 \Omega_v=
 \begin{pmatrix}
 0&0&-(M-\omega N)/(Wh)\\
 0&0&-N/\rho\\
 (M-\omega N)/(Wh)&N/\rho&0
 \end{pmatrix}.
 \tag{19}
$$
The intrinsic tangential connection in (19) is fixed by (16); it is not a second set of unknown shape data. Add the position columns
$$
 \Xi_q=\begin{pmatrix}\Omega_q&(Wh,\rho\omega,0)^T\\0&0\end{pmatrix},
 \qquad
 \Xi_v=\begin{pmatrix}\Omega_v&(0,\rho,0)^T\\0&0\end{pmatrix}.
 \tag{20}
$$
Writing the augmented world frame as $\mathcal U$ gives $\mathcal U_q=\mathcal U\Xi_q$, $\mathcal U_v=\mathcal U\Xi_v$. The flatness equation is $\partial_q\Xi_v-\partial_v\Xi_q+[\Xi_q,\Xi_v]=0$.

If the two shape functions return after a complete $v$ turn, (19)--(20) are periodic, but this alone does not make the world map periodic. At one fixed longitude compute the actual transport $H_v$ through $2\pi$ by (20). The closed surface requires
$$
 H_v=I\quad\hbox{in }\mathrm{SE}(3).
 \tag{21}
$$
The already closed $q$ generator and flatness imply that the same condition at every other longitude is its conjugate. No additional $q$ period is created by a fold. Near the reference, (21) is six real conditions: three entries of the skew Cayley matrix of its rotation and three entries of its translation.

These six are not six arbitrary missing low Fourier coefficients. Their actual sensitivity follows from the connection. If $H'=H\Xi_v$, $H(0)=I$, then
$$
 \delta H(2\pi)H(2\pi)^{-1}
   =\int_0^{2\pi}H(v)\,\delta\Xi_v(v)\,H(v)^{-1}\,dv .
 \tag{22}
$$
With the metric frozen, only the shape entries in the rotation block vary. Formula (22) includes the translational moment induced by the actual position in the conjugation. It does not supply surjectivity of the period map or independent controls after the full function matching.

## 8. Two actual half-turn axes reduce this deck to two scalars

The reference has the material symmetries
$$
 \mathcal A:(q,v)\mapsto(q+\pi,v),\qquad
 \mathcal B_0:(q,v)\mapsto(-q,-v).
$$
Their spatial realizations are respectively the half turns $R_z(\pi)$ and $R_x(\pi)$. On a cover through the other transverse cut use
$$
 \mathcal B_\pi:(q,v)\mapsto(-q,2\pi-v).
$$
Then $\mathcal B_\pi\mathcal B_0$ is precisely the transverse deck $v\mapsto v+2\pi$.

Restrict now to actual developments for which the metric, shape and whole banks have these two corresponding reflection symmetries, and for which the $q$ world generator is already closed. The fundamental theorem then realizes each material involution by an actual proper Euclidean half turn, denoted $A,B_0,B_\pi$, close to its indicated reference. Each square is the identity because it fixes the developed position and frame on an open patch. Moreover $A$ commutes with both $B$'s: the material compositions differ, if necessary, only by the already trivial full $q$ deck.

Normalize the true axis of $A$ to the spatial $z$ axis. A near-$R_x(\pi)$ proper half turn commuting with $A$ must have a horizontal axis meeting that $z$ axis. Here is the affine check. Its rotation has a horizontal $+1$ eigenline because the linear rotations commute and the nearby branch is the perpendicular, not parallel, branch. If its translation is $t$, affine commutation with $A$ says $R_z(\pi)t=t$, so $t$ is vertical. Thus its axis is the horizontal line at height $h=t_z/2$ through the $z$ axis.

Let the two actual axes have angles $\theta_0,\theta_\pi$ in the horizontal plane and heights $h_0,h_\pi$. Their product is exactly
$$
 B_\pi B_0:
 (x,y,z)\longmapsto
 \bigl(R_{2(\theta_\pi-\theta_0)}(x,y),
                         z+2(h_\pi-h_0)\bigr).
 \tag{23}
$$
Consequently in this genuine equivariant class the residual (21) is equivalent, near the reference, to
$$
 \theta_\pi-\theta_0=0\pmod\pi,\qquad h_\pi-h_0=0 .
 \tag{24}
$$
Angles are angles of unoriented half-turn axes, hence the modulus $\pi$. A continuous nearby angle branch makes (24) two ordinary scalar equalities.

This reduction uses actual spatial involutions and the already trivial first generator. Merely imposing parity on two scalar source functions, or declaring the two axes aligned in separate coordinate systems, does not establish its hypotheses. A simultaneous ambient rigid motion changes their common presentation but cannot remove their relative angle or relative height. No image or material displacement bound from an unrelated comparison movie is inferred from (24).

## 9. What this pays and what remains

The new payment is a complete smooth, same-metric passage from either actual parabolic world bank into its prescribed negative-side trim, with uniqueness, parameter stability, all Cartesian seam jets and the real first period. It applies to the explicit noncharacteristic helix folds by (18). It generalizes the radial continuous-shape passage in R1249 in the smooth class and supplies a fixed reference width; it does not reuse that result as an unproved nonradial assertion.

The positive buffered Cauchy graph of R1274 must still be connected to actual smooth banks on both true folds. The complete positive and negative traces must then match, and the remaining world deck must vanish, with (24) available only in the stated equivariant class. A macroscopic closed same-metric movie and its entire normal tube are still unproved. The comparison movie of R1273 and its two exactly preserved metric rows do not fill those obligations.
