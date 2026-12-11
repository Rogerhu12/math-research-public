# A nonlinear right inverse for the complete low angular metric on a physical middle cylinder

**Status: proved within the stated fixed-band, local scope.**

Fix a finite angular order $N$ and take the exact physical sphere and the nonzero bending coefficients in [R1695](R1695-no-common-distributional-stress-and-the-complete-low-angular-response-of-the-two-mode-sphere.md), with $m>2N+2$. On a compact material meridian interval $[a,b]$ avoiding the poles and containing an open subinterval of the real physical seed on which $Q a_m' h_m'\ne0$, let $f(x,q)$ be one of the actual finite-amplitude positions. Here $a_m=r h_m$. Write $P_N$ for projection onto the real longitude harmonics $|n|\le N$ in each of the three material rows $xx,xq,qq$. If a sufficiently small smooth change to these *entire projected rows* is supported in a prescribed compact subset of $(a,b)$, it can be achieved exactly by an actual smooth physical position correction supported inside $(a,b)$. The radius variable is continuous throughout this assertion. The correction may be taken to use only Cartesian angular harmonics $|j|\le m+N+1$. The unchanged original portions of the two hemispheres supply the rest of the same closed material surface. The projection neighborhood and all estimates depend on the fixed physical coefficients and cutoff.

## Surjectivity of the radial velocity at one latitude

Let $B_N$ be the real angular polynomials through order $N$, and take $E=(B_{m+N+1})^3$ in fixed Cartesian coordinates. At each $x$ prescribe the three angular rows
$$
K Z=\big(2 P_N(f_x\cdot Z),\,P_N(f_q\cdot Z),\,2P_N(f_q\cdot Z_q)\big),\qquad Z\in E.
$$
An annihilator $(\alpha,\beta,\gamma)\in(B_N)^3$ gives, by integration by parts on the longitude circle, the vector identity
$$
2\alpha f_x+(\beta-2\gamma_q)f_q-2\gamma f_{qq}=0. \tag{1}
$$
Indeed the vector on the left already belongs to $E$. Its normal component makes $\gamma\,\mathrm{II}(q,q)=0$. At every finite latitude the angular second form is nonzero on an open arc: in the actual formula of R1693 it is the sum of $j/\sqrt d$ and a smooth multiple of $w_q$, with $j>0$, $d>0$, and $w_q$ a derivative of a periodic function. At a zero of $w_q$ the first term is positive. The angular polynomial $\gamma$ therefore vanishes identically. The immersion has independent $f_x,f_q$, so $\alpha=\beta=0$. Hence $K$ is onto, and
$$
R=K^T(KK^T)^{-1},\qquad J=I-RK
$$
are smooth matrices on the whole compact interval after choosing fixed real Fourier bases.

## The end conditions for the linearized rows

For $Z(x)\in E$, the physical first variation $\mathcal L Z=P_N\,D(g_f)Z$ has rows
$$
2P_N f_x\cdot Z',\qquad P_N(f_q\cdot Z'+f_x\cdot Z_q),\qquad
K_3 Z=2P_N f_q\cdot Z_q .
$$
Primes denote the meridian derivative. The middle expression is the variation of the off-diagonal metric entry. For prescribed $H=(H_1,H_2,H_3)$ compactly supported in $(a,b)$ and initial $Z(a)=0$, solve
$$
Z'=R\begin{pmatrix}H_1\\ H_2-P_N(f_x\cdot Z_q)\\ H_3'-K_3' Z\end{pmatrix}
    +Jc(x). \tag{2}
$$
The first two equations give the requested rows directly. The third differentiates $K_3 Z=H_3$ and the initial equality fixes its integration constant. The ordinary differential equation is finite-dimensional because only the angular variable was truncated.

Let $\mathcal U\subset E$ be the linear space of endpoint values for $H=0$ and smooth controls $c$ compactly supported inside $(a,b)$. Every such value lies in $\ker K_3(b)$. For arbitrary $H$, the value of (2) at $b$ with $c=0$, modulo $\mathcal U$, is a continuous linear functional with values in a finite-dimensional quotient. It vanishes whenever $H=\mathcal L Z$ for a compactly supported variation $Z$: use the compact control $c=Z'$ to recover that solution of (2). If this quotient map were nonzero, composing with a linear functional would give a nonzero distribution on $(a,b)$ with angular order at most $N$ annihilating all such $\mathcal L Z$. The cylinder proof in R1695 excludes this. That proof is local in the meridian apart from propagating the two constants on the connected interval; the included good subinterval sets both constants to zero. Testing only $Z\in E$ suffices, since the ambient equilibrium vector for a bandlimited distribution has no angular modes outside $E$. No polar regularity or missing boundary traction is assumed here. Thus every endpoint defect of (2) belongs to $\mathcal U$.

In fact $\mathcal U=\ker K_3(b)$. Given $e$ in that kernel, solve (2) backwards for $H=c=0$ on a neighborhood of $b$ with value $e$. It satisfies $K_3Z=0$ there. Smoothly cut off this variation toward the interior so it vanishes near $a$, and set $H=\mathcal L Z$. The new $H$ is compactly supported, and the resulting endpoint class is $e$ modulo $\mathcal U$. The preceding vanishing gives $e\in\mathcal U$.

Select finitely many fixed compact controls whose endpoint values are a basis of this kernel. Their coefficients solve a fixed nonsingular finite-dimensional system, so (2) gives a linear right inverse with compactly supported output. For each integer $s\ge1$ its output obeys
$$
\|Z\|_{C^s_x}\le C_s\big(\|H_1\|_{C^{s-1}_x}+\|H_2\|_{C^{s-1}_x}+\|H_3\|_{C^s_x}\big).
$$
The $C^s_x$ norms here take values in the fixed angular spaces. All physical angular derivatives on this band have their finite Fourier factors. The compact supports may be chosen inside a single fixed subinterval of $(a,b)$ after the target support and the finitely many controls have been fixed.

## Nonlinear position and compact support

Let $Z(x)$ be the position change and $y$ its meridian derivative. For the complete target rows $g_i=P_N(g_f)_i+H_i$ impose the exact radial velocity equations
$$
\begin{split}
 P_N |f_x+y|^2&=g_1,\\
 P_N (f_x+y)\cdot(f_q+Z_q)&=g_2,\\
 2P_N(f_q+Z_q)\cdot(f_{xq}+\partial_qy)&=g_3'.
\end{split} \tag{3}
$$
Their derivative in $y$ at the reference is $K$. Set $y=Rt+Jc(x)$ and solve for $t$ by the ordinary finite-dimensional implicit function theorem, uniformly for $x\in[a,b]$. The resulting smooth equation $Z'=y(x,Z,H_1,H_2,H_3',c)$ has a solution on the whole interval for sufficiently small data and controls by ordinary parameter dependence and compactness. The initial value is zero. The last equation in (3) is the derivative of the complete angular Gram row. Its initial value thus enforces the entire row at every meridian point.

Restrict $c$ to the finite compact control list chosen above. Near the reference the endpoint belongs to the fixed smooth manifold
$$
\mathcal M=\{e\in E:\ P_N|f_q(b)+\partial_q e|^2=P_N|f_q(b)|^2\}.
$$
Its defining derivative is $K_3(b)$, which is onto. The tangent space at zero is $\ker K_3(b)$. The derivative of the control endpoint map at the reference is the isomorphism already proved onto this tangent. In a chart of $\mathcal M$ a second implicit function theorem therefore selects controls making the endpoint exactly zero. The parameters $H_1,H_2,H_3'$ may be treated in the uniform topology for this endpoint step; the ordinary differential equation is smooth in them. The velocity law is zero at $Z=H=c=0$, so uniqueness both forwards and backwards extends $Z=0$ on neighborhoods of the two ends. For smooth target data $Z$ is smooth. Smooth compact families of reference phases have uniform local neighborhoods after a finite covering and a smooth spanning list of controls, and the data and corrections can be made smooth in the phase parameter.

This produces an exact nonlinear projected metric on the entire middle cylinder and preserves the unaltered pole regions. The smallness topology includes the first meridian derivative of the angular target row. Uniformly small higher norms preserve the open embedding and geometric margins of the original physical family. The result does not bound the norm of the inverse uniformly in $N$ or in the high coefficient. In particular, a local target neighborhood at the macroscopic physical input has not yet been shown to contain its full fourth-mode stroke defect. Exact low angular rows in this construction still permit errors in the complementary angular orders.

## The full physical waist data for a continuation

Both endpoint positions and the relative-stress theorem above are exact on the same two-mode mother. One can also produce a single uniform, nonzero-width actual common-metric belt connecting their waist data through the whole macro stroke. This is the two-mode application of the belt construction in R1600; the surrounding connection to the polar caps remains separate.

Choose the genuinely nonzero higher amplitude sufficiently small for $(m^2-1)|e_m|<.001$ beyond all preceding margins, and take the effective low coefficient at most $.332$. On $x=0$ the angular derivative of the real planar waist has the form $e_q-k(q)e_r$, with $k=\sum_n e_n(n-1/n)\sin(nq+\psi_n)$. Its planar curvature numerator is $1+k'+k^2\ge 1-3(.332)-(m^2-1)|e_m|>.003$ for the whole analytic phase family (one can take the additional high phase to be $(\pi/2)\sin(\pi t)$). It also applies when the physical coefficients are multiplied by $\cos\pi t$ along the second interpolation to the same two endpoints. Denote the resulting smooth convex curve by $\gamma_t$. Rescale it by its initial length divided by its current length, and use the unique orientation-preserving reparametrization fixing $q=0$ that equates its cumulative arclength to that of the initial waist. The speed of the resulting curve is exactly $\sqrt{(g_0)_{qq}(0,q)}$ at every parameter. At either endpoint the length ratio is one and the reparametrization is the identity because the original opposite finite positions have identical metrics.

Use the constant transverse vector $F_x(0,q)=L e_z$ in addition to these planar positions. The two-mode coefficient $b_m=(u h_m-h_m'/m^2)/L$ obeys $b_m'=u(rh_m)'/(Lr)$. In particular $b_m'(0)=0$, as $u(0)=Q(0)=h_m'(0)=0$. The same identities hold for the lower mode. Thus the transverse data match the original $g_{xx}=L^2,g_{xq}=0$ and both original endpoint positions. In fact $X_{xx}=Y_{xx}=F_{xq}=0$ along the waist as well: $Q=O(x^2)$, $u=O(x^3)$, and the even $h_n$ have $h_n'=O(x^3)$. The tangential components of $\gamma''_t$ in the chosen frame are the required ones because its speed is the initial one and its transverse vector is vertical. The mixed second form initially vanishes, and the angular second form $\mathsf N$ is strictly positive with the inward unit normal $F_x\times F_q/|F_x\times F_q|$.

Now take the one frozen metric $g_0$ of the physical initial surface. Its coefficients are analytic in an equatorial collar, since the spectral control is supported away from the waist and the base meridian there is the given analytic polynomial construction. Write the mixed and meridian second form entries $\mathsf M,\mathsf L$. Gauss gives $\mathsf L=(K\det g_0+\mathsf M^2)/\mathsf N$. With $\Gamma$ the actual Christoffel symbols of $g_0$, Codazzi gives the first-order analytic system
$$
\partial_x\mathsf M-\partial_q\mathsf L
=\Gamma^p_{xx}\mathrm{II}_{qp}-\Gamma^p_{qx}\mathrm{II}_{xp},
\qquad
\partial_x\mathsf N-\partial_q\mathsf M
=\Gamma^p_{xq}\mathrm{II}_{qp}-\Gamma^p_{qq}\mathrm{II}_{xp}.
$$
The true analytic periodic waist data are uniformly away from $\mathsf N=0$. Cauchy--Kowalevski, uniqueness on overlaps, and compactness of the phase-time circle or interval yield one fixed positive collar on both sides of the waist for all times. Develop the flat Euclidean Gauss--Weingarten system there using the known closed waist position and its periodic frame. Its longitude monodromy is the identity because it is the identity on the waist and the connection is flat. The resulting actual periodic embeddings locally have all three rows of $g_0$ identically. Uniform compact embeddedness of the stabilized convex waist and the transverse frame give an embedded collar after shrinking this fixed positive width if necessary. In the two endpoint collars uniqueness recovers the original exact positions $F_\pm$.

The four waist labels at the endpoints retain their original macroscopic lower bound, measured against the initial closed physical diameter of R1678. This construction gives no estimate that the continued collar reaches the polar solution at its prescribed phase and complete Cauchy data.
