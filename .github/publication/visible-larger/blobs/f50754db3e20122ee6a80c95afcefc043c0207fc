# R1274. The entire buffered positive-curvature cylinder has an exact nonlinear two-bank compatibility graph

**Status: proved.** This result concerns the fixed metric of the actual $b=1/4$, $\rho=69/200$ torus in R1273. It constructs all sufficiently close Gauss–Codazzi solutions on the complete positive-curvature cylinder trimmed by $10^{-4}$ at each parabolic circle. The construction solves a nonlinear problem across this fixed width; it is not a short Cauchy extension. Its boundary data form a nonlinear graph over the closed Cauchy-data space of a specified linear elliptic operator.

This graph does not establish a nonzero common-metric closed torus. It must still meet the actual negative-curvature return, both physical transition strips, and the remaining spatial period. In particular, estimates on the trimmed positive cylinder do not assert regularity at a true parabolic circle. Section 10 gives the exact assembly conditions without assuming those additional solutions.

## 1. The fixed reference, coordinates and quantitative margins

Use the center and right Frenet frame of R1273:
$$
\begin{gathered}
\gamma(q)=\left(1+\frac14\cos 2q\right)(\cos q,\sin q,0)
             +\frac14\sin 2q\,(0,0,1),\\
s(q)=\int_0^q|\gamma'(u)|\,du,\qquad
\ell=s(2\pi),\qquad \rho=\frac{69}{200},\\
T=\gamma_s,\qquad T_s=\kappa N,\qquad B=T\times N,\qquad B_s=-\tau N .
\end{gathered}
\tag{1}
$$
Here $\ell$ denotes the longitudinal period; the letter $L$ below denotes a second-form coefficient. R1273 proves
$$
0<\kappa<\frac75,\qquad \tau<-.071,\qquad
-\int_0^\ell\tau\,ds>10.70,\qquad \ell<7.12,
\qquad -\bar\tau>\frac1{2\rho}+.05,
\tag{2}
$$
where $\bar\tau=\ell^{-1}\int_0^\ell\tau\,ds$. These are properties of the one explicit curve (1), not adjustable data in this result. The nonvanishing determinant of $\gamma',\gamma'',\gamma'''$ in R1273 also ensures that $\kappa$ has a strictly positive minimum.

Set
$$
e=N\cos v+B\sin v,\qquad
X_0(s,v)=\gamma(s)+\rho e,\qquad h=1-\rho\kappa\cos v .
$$
We use outward normal $e$ and $\mathrm{II}_{ij}=e\cdot(X_0)_{ij}$. The fixed first and second forms are
$$
g=h^2ds^2+\rho^2(dv+\tau ds)^2,\qquad
\mathrm{II}_0=\kappa h\cos v\,ds^2-\rho(dv+\tau ds)^2,
\qquad K=-\frac{\kappa\cos v}{\rho h}.
\tag{3}
$$
Define the periodic analytic function
$$
d(s)=\int_0^s(\tau-\bar\tau)\,du,\qquad y=v+d(s).
\tag{4}
$$
In $(s,y)$, the squared one-form in (3) becomes $dy+\bar\tau\,ds$. All occurrences of $h,\kappa\cos v$ retain $v=y-d(s)$. Thus
$$
\begin{gathered}
L_0=\kappa h\cos v-\rho\bar\tau^2,\qquad
M_0=-\rho\bar\tau,\qquad N_0=-\rho,\\
\Delta=K\det g=-\rho\kappa h\cos v=L_0N_0-M_0^2 .
\end{gathered}
\tag{5}
$$
For real $z=\kappa\cos v$, $z(1-\rho z)\le1/(4\rho)$. Consequently
$$
L_0\le-c_0,\qquad
c_0=\rho\bar\tau^2-\frac1{4\rho}>.05+.0025\rho>0
\tag{6}
$$
on the entire torus.

Fix, once and for all,
$$
\delta=10^{-4},\qquad
\Omega=\{(s,y):s\in\mathbb R/\ell\mathbb Z,\ 
d(s)+\pi/2+\delta<y<d(s)+3\pi/2-\delta\}.
\tag{7}
$$
Its actual two banks are $v=\pi/2+\delta$ and $v=3\pi/2-\delta$. It has the full fixed transverse width $\pi-2\delta$. On its closure,
$$
\Delta\ge \rho(\min\kappa)\sin\delta>0 .
\tag{8}
$$
The coordinate map $(s,v)\mapsto(s,y)$ flattens these two boundaries to a product for Sobolev norms, without altering which physical curves they represent.

All reference coefficients are real analytic on a neighborhood of $\overline\Omega$: (1) is trigonometric, $|\gamma'|$ and $\kappa$ never vanish, the arclength change is an analytic local diffeomorphism, and the primitive (4) is periodic analytic. There is a slightly wider annulus obtained by replacing $\delta$ by $\delta/2$, still strictly inside $K>0$. This analytic extension is used for a zero-boundary uniqueness argument. No cutoff used in the negative-curvature time coordinate is introduced here.

## 2. Exact nonlinear equations and their elliptic linearization

Let the unknown second form in $(s,y)$ be
$$
\mathrm{II}=L\,ds^2+2M\,ds\,dy+N\,dy^2,\qquad
U=(L,M),\qquad N(U)=\frac{M^2+\Delta}{L}.
\tag{9}
$$
All solutions considered stay near $U_0=(L_0,M_0)$, so that $L<-c_0/2$. Equation (9) imposes the exact Gauss equation. Since $\Delta>0$ and $L<0$, the resulting second form is negative definite on $\Omega$.

Write $\Gamma^k_{ij}$ for the Christoffel symbols of the fixed metric (3) in $(s,y)$, with indices $1=s,2=y$. Define
$$
\begin{aligned}
C_1(L,M,N)&=\Gamma^1_{12}L+
(\Gamma^2_{12}-\Gamma^1_{11})M-\Gamma^2_{11}N,\\
C_2(L,M,N)&=\Gamma^1_{22}L+
(\Gamma^2_{22}-\Gamma^1_{12})M-\Gamma^2_{12}N .
\end{aligned}
$$
The exact Codazzi residual is
$$
\mathcal F(U)=
\begin{pmatrix}
L_y-M_s-C_1(L,M,N(U))\\
M_y-\partial_s N(U)-C_2(L,M,N(U))
\end{pmatrix}.
\tag{10}
$$
For example, $\nabla_2\mathrm{II}_{11}=\nabla_1\mathrm{II}_{12}$ gives the first line, including the displayed signs. The other equality gives the second. Thus $\mathcal F(U)=0$, together with (9), is precisely the full nonlinear Gauss–Codazzi system for this fixed $g$.

Fix an integer $m\ge6$ and use real Sobolev spaces
$$
\mathcal X_m=H^m(\Omega;\mathbb R^2),\qquad
\mathcal Y_m=H^{m-1}(\Omega;\mathbb R^2).
$$
On an open $\mathcal X_m$ neighborhood of $U_0$ with $L$ separated from zero, $\mathcal F:\mathcal X_m\to\mathcal Y_m$ is a smooth, indeed real analytic, map. This follows from the two-dimensional Sobolev product estimates and composition with $1/L$. No unknown has more than one derivative in (10).

Let $A=D\mathcal F(U_0)$. Since
$$
DN(U_0)[l,\mu]=-\frac{N_0}{L_0}l+\frac{2M_0}{L_0}\mu ,
$$
the principal part of $A$ is
$$
A=\partial_y-C\,\partial_s+\text{zeroth-order terms},\qquad
C=
\begin{pmatrix}
0&1\\
-N_0/L_0&2M_0/L_0
\end{pmatrix}.
\tag{11}
$$
Put $\alpha=M_0/L_0$ and $\beta=\sqrt{\Delta}/|L_0|>0$. Its real characteristic determinant is
$$
\det(\eta I-\xi C)=(\eta-\alpha\xi)^2+\beta^2\xi^2.
\tag{12}
$$
This is strictly positive for every nonzero real covector $(\xi,\eta)$. Compactness and (8) give a uniform ellipticity constant on $\overline\Omega$.

For clarity, the real change of unknown with matrix
$$
J=\begin{pmatrix}1&0\\\alpha&\beta\end{pmatrix}
$$
conjugates $C$ to $\left(\begin{smallmatrix}\alpha&\beta\\-\beta&\alpha\end{smallmatrix}\right)$. The principal part is therefore a real generalized Cauchy–Riemann system. This observation alone is not being used to assert unique continuation for arbitrary smooth systems. For the actual analytic reference, Section 3 proves the particular uniqueness needed through analytic elliptic regularity.

After flattening (7) to $(s,v)$, (11) has principal part
$$
(I+d'(s)C)\partial_v-C\partial_s .
\tag{13}
$$
The coefficient of $\partial_v$ is invertible because the eigenvalues of $C$ are nonreal. Thus the two physical banks are noncharacteristic for this elliptic system, even though their graphs need not be horizontal in $(s,y)$.

## 3. The two auxiliary Dirichlet inverses really exist

The formal adjoint $A^*$ is taken for the fixed real $L^2(ds\,dy)$ inner products. Other fixed smooth positive densities give equivalent constructions. Both $AA^*$ and $A^*A$ have positive definite principal symbol: for example,
$$
\sigma(AA^*)(\zeta)=\sigma(A)(\zeta)\sigma(A)(\zeta)^*
\ge c|\zeta|^2 I .
\tag{14}
$$
They are strongly elliptic second-order systems. Their full two-component Dirichlet conditions on both banks are legitimate auxiliary conditions. They are not Dirichlet conditions imposed on the physical unknown $U$.

We give the kernel, coercivity and regularity arguments, since a scalar maximum principle would not justify this step.

### 3.1. Zero trace and analytic continuation

Suppose $z\in H^1_0(\Omega;\mathbb R^2)$ and $A^*z=0$. Extend $z$ by zero across the two banks into the slightly wider analytic positive annulus. A zero-trace $H^1$ function has an $H^1$ zero extension; distributional first derivatives have no boundary delta. The extended function therefore satisfies $A^*z=0$ distributionally across either boundary, and hence $AA^*z=0$ there.

Analytic elliptic regularity for systems makes this distributional solution real analytic on that connected wider annulus. It vanishes on its nonempty exterior open subset, so it vanishes identically. This is the analytic regularity theorem of Morrey and Nirenberg, applied to the strongly elliptic system in (14), followed by the identity principle for analytic functions. It proves
$$
z\in H^1_0,\quad A^*z=0\quad\Longrightarrow\quad z=0 .
\tag{15}
$$
The same proof, using $A^*A$, proves the corresponding assertion with $A$ in place of $A^*$. This argument uses the verified analytic reference coefficients. It does not assume a general unique-continuation theorem for a nonlinear solution or a merely smooth arbitrary system.

### 3.2. Coercivity

Ellipticity first gives
$$
\|z\|_{H^1}\le C(\|A^*z\|_{L^2}+\|z\|_{L^2}),\qquad z\in H^1_0.
\tag{16}
$$
One way to obtain (16) is to freeze the principal coefficients in small coordinate balls, use the Fourier inequality supplied by their invertible symbols, and absorb their variations. For boundary balls extend $z$ by zero first. A partition of unity and the zeroth-order commutators give the remaining $L^2$ term.

If the $L^2$ term could not be removed, there would be $z_j\in H^1_0$ with $\|z_j\|_{H^1}=1$ and $\|A^*z_j\|_{L^2}\to0$. A subsequence converges weakly in $H^1$ and strongly in $L^2$. Its limit is in the kernel (15), hence is zero. Equation (16) then forces $\|z_j\|_{H^1}\to0$, a contradiction. Consequently
$$
\|z\|_{H^1}\le C\|A^*z\|_{L^2}.
\tag{17}
$$
The same reasoning gives this estimate for $A$ on $H^1_0$.

The form $(z,w)\mapsto\langle A^*z,A^*w\rangle$ is bounded and coercive on $H^1_0$. Lax–Milgram therefore supplies the unique weak solution of $AA^*z=f$ for every $f\in H^{-1}$, with zero Dirichlet data. Similarly $A^*A$ has a unique weak Dirichlet inverse.

### 3.3. Boundary regularity and the exact derivative count

The strongly elliptic systems in (14) with these Dirichlet conditions satisfy the complementing condition. For completeness, freeze at a bank and Fourier transform in its tangential variable. A decaying half-line solution of the homogeneous principal second-order equation with zero value at the endpoint has zero energy after integration by parts. It solves the corresponding first-order adjoint equation. The invertible normal principal matrix then turns that equation into an ordinary system whose zero initial value forces the solution to vanish. This proves the required principal boundary uniqueness; the argument with $A$ and $A^*$ interchanged is identical.

The elliptic Dirichlet estimates for systems therefore apply. In the present smooth domain they yield, for integers $r\ge0$,
$$
(AA^*)_D^{-1}:H^r\longrightarrow H^{r+2}\cap H^1_0,\qquad
(A^*A)_D^{-1}:H^r\longrightarrow H^{r+2}\cap H^1_0
\tag{18}
$$
boundedly. The estimates up to the boundary are the standard system estimates of Agmon, Douglis and Nirenberg; the hypotheses have just been checked. The absence of a kernel removes the additional low norm from their estimates.

In particular
$$
R=A^*(AA^*)_D^{-1}:\mathcal Y_m\longrightarrow\mathcal X_m,\qquad AR=I
\tag{19}
$$
is a bounded right inverse across the entire domain (7). The inverse in (18) gains two derivatives and $A^*$ uses one, so (19) gains exactly one. Its norm may be very large for the chosen small trim; no estimate uniform as $\delta\downarrow0$ is claimed.

## 4. The actual linear Cauchy-data space is closed

Let $\operatorname{tr}$ give the values on the two physical banks, in their common periodic $s$ parameter. Its target is
$$
\mathcal B_m=
H^{m-1/2}(S^1_\ell;\mathbb R^2)
\oplus H^{m-1/2}(S^1_\ell;\mathbb R^2).
\tag{20}
$$
Each bank carries both components $(l,\mu)$, so this is a space of four real functions. The loss of one half derivative is essential.

For every $u\in H^m(\Omega;\mathbb R^2)$,
$$
\|u\|_{H^m}\le C_m\bigl(\|Au\|_{H^{m-1}}
                   +\|\operatorname{tr}u\|_{\mathcal B_m}\bigr).
\tag{21}
$$
Here is a direct derivation using the other inverse in (18). Extend the boundary data by a bounded trace right inverse $E:\mathcal B_m\to H^m$ and set $z=u-E(\operatorname{tr}u)$. Then $z$ has zero Dirichlet value and
$$
A^*Az=A^*(Au)-A^*AE(\operatorname{tr}u).
$$
The right side is in $H^{m-2}$. Applying $(A^*A)_D^{-1}$ with $r=m-2$ proves (21). Thus (21) is an estimate with full trace for an already given function. It is not an assertion that every full trace is the trace of a solution of $Au=0$.

Set
$$
\mathcal K_m=\ker(A:\mathcal X_m\to\mathcal Y_m),\qquad
\mathcal C_m=\operatorname{tr}\mathcal K_m\subset\mathcal B_m .
\tag{22}
$$
The trace is injective on $\mathcal K_m$ by (21). If traces of a sequence in $\mathcal K_m$ converge in $\mathcal B_m$, (21) makes the sequence Cauchy in $H^m$. Its limit remains in $\mathcal K_m$ and has that trace. Hence $\mathcal C_m$ is closed and
$$
S_m=(\operatorname{tr}|_{\mathcal K_m})^{-1}:
\mathcal C_m\longrightarrow\mathcal K_m
\tag{23}
$$
is bounded.

Choose the fixed Fourier Sobolev Hilbert inner product in (20). There is a bounded orthogonal projection
$$
\Pi_m:\mathcal B_m\longrightarrow\mathcal C_m,\qquad Q_m=I-\Pi_m.
\tag{24}
$$
Equivalently, $\Pi_m b$ is the unique closest trace $\operatorname{tr}h$, $Ah=0$, in that Hilbert norm. This defines a concrete reference Cauchy projection, including all of its global and low-frequency restrictions. We do not need to assert that this particular Sobolev-orthogonal projection has a chosen pseudodifferential symbol or is independent of $m$. Calling $\mathcal C_m$ the Cauchy or Calderón data space refers to (22), whose closedness and trace order have been proved here.

## 5. There is actual infinite-dimensional linear input, not just a formal count

Equation (19) gives bounded projections
$$
P_{\rm int}=I-RA,\qquad
\mathcal X_m=\mathcal K_m\oplus\operatorname{Ran}R.
\tag{25}
$$
Thus any trial field $f\in H^m$ supplies an actual homogeneous field $P_{\rm int}f$. This is one operational definition of the allowable interior input; it uses only the fixed linear Dirichlet problems already specified.

The kernel $\mathcal K_m$ is infinite dimensional. A short local construction verifies this, without assuming that arbitrary bank values are allowed.

Take an ordinary coordinate patch at either bank, with inward coordinate $r\ge0$ and tangential coordinate $t$. Freeze the principal part as $E\partial_r+F\partial_t$. Ellipticity implies that $E$ is invertible and that the two eigenvalues of the real matrix $E^{-1}F$ are a nonreal conjugate pair. Choose an eigenvector $z\in\mathbb C^2$ and a number $\lambda$ with $\Re\lambda>0$ satisfying
$$
(-\lambda E+iF)z=0 .
$$
With cutoffs supported inside this patch, equal to one near its central bank point, form
$$
u_n(t,r)=\Re\{\chi(n^{1/2}t)\,\chi_0(r)\,
                  e^{int-n\lambda r}z\}.
\tag{26}
$$
The leading frozen derivatives cancel. Tangential localization produces a factor only $n^{1/2}$ instead of the leading $n$; coefficient variation on that support is $O(n^{-1/2})$, and the exponentially weighted normal variable has scale $n^{-1}$. Derivatives of the normal cutoff are exponentially small. The same estimates after at most $m-1$ derivatives give
$$
\|Au_n\|_{H^{m-1}}\le C n^{-1/2}\|u_n\|_{H^m}
\tag{27}
$$
for all sufficiently large $n$. The nonzero real part has its usual oscillatory $L^2$ lower bound since its tangential support contains an increasing number of oscillations. Normalizing to $\|u_n\|_{H^m}=1$, these fields tend weakly to zero in $H^m$: their top derivatives concentrate in a shrinking patch, while lower derivatives tend strongly to zero.

Now $h_n=P_{\rm int}u_n\in\mathcal K_m$ and (19), (27) give
$$
\|h_n-u_n\|_{H^m}\to0 .
$$
Consequently $h_n$ tend weakly to zero while their norms tend to one. This is impossible in a finite-dimensional subspace. It proves the claim and, by (23), also the infinite dimension of $\mathcal C_m$.

This construction describes small linear inputs on the whole annulus after applying $P_{\rm int}$. It does not provide a global torus bending, a large amplitude, or prescribed independent values on its two banks.

## 6. A contraction solves the full nonlinear problem over every small kernel input

Write $U=U_0+u$ and
$$
\mathcal F(U_0+u)=Au+\mathcal R(u),\qquad
\mathcal R(0)=D\mathcal R(0)=0 .
\tag{28}
$$
The Sobolev estimates for (10) yield, on a sufficiently small fixed ball,
$$
\begin{aligned}
\|\mathcal R(u)\|_{H^{m-1}}&\le C_m\|u\|_{H^m}^2,\\
\|\mathcal R(u)-\mathcal R(v)\|_{H^{m-1}}
 &\le C_m(\|u\|_{H^m}+\|v\|_{H^m})\|u-v\|_{H^m}.
\end{aligned}
\tag{29}
$$
The only rational denominator is $L$, already separated from zero by (6); derivatives of its reciprocal are controlled by the same Sobolev composition estimate.

For $h\in\mathcal K_m$ seek $u=h+w$, $w\in\operatorname{Ran}R$, through
$$
w=-R\mathcal R(h+w).
\tag{30}
$$
Let $C_R$ be the norm in (19). For small enough $\|h\|_{H^m}$, the right side maps
$$
\|w\|_{H^m}\le4C_RC_m\|h\|_{H^m}^2
$$
into itself and is a contraction, by (29). The radius can be chosen smaller than $\|h\|$, and the Lipschitz constant smaller than $1/2$. Its unique fixed point satisfies
$$
w(0)=0,\qquad Dw(0)=0,\qquad
\|w(h)\|_{H^m}\le4C_RC_m\|h\|_{H^m}^2 .
\tag{31}
$$
The fixed-point equation and its invertible derivative in $w$ also give smooth dependence on $h$. Applying $A$ to (30), and using $AR=I$ and $Ah=0$, proves
$$
\mathcal F(U_0+h+w(h))=0 .
\tag{32}
$$
Gauss was imposed exactly in (9), so this is a genuine nonlinear second form for the original, unchanged $g$ on every point of the full domain (7).

The construction exhausts nearby solutions. Indeed, if $\mathcal F(U_0+u)=0$, decompose $h=P_{\rm int}u$ and $w=RAu$. Equation (28) forces (30). For $u$ sufficiently small, (29) first gives $\|w\|\le C_RC_m\|u\|^2$ and then $\|u\|\le2\|h\|$. Thus $w$ lies in the contraction ball in (31), and is its unique fixed point. Also
$$
P_{\rm int}(h+w(h))=h,
$$
so two distinct inputs cannot give the same solution.

For smooth $h$ the constructed solution is smooth up to these buffered boundaries. To justify this without an unsupported regularity assertion, write $w=A^*z$, $z\in H^{m+1}\cap H^1_0$, using (19). Equation (32) becomes the second-order quasilinear Dirichlet system
$$
\mathcal F(U_0+h+A^*z)=0,\qquad z|_{\partial\Omega}=0 .
\tag{33}
$$
Its principal linearization is $D\mathcal F(U)A^*$, a small perturbation of the strongly elliptic Dirichlet system $AA^*$. Strong ellipticity and its complementing boundary condition persist under this small coefficient change. Tangential difference quotients in the flattened charts, the Dirichlet estimates, and the invertible second-normal principal matrix bootstrap (33) one derivative at a time when $h$ is smooth. The terms with the highest derivatives are linear in those derivatives; lower derivatives are already bounded. This proves the stated smoothness, and the same argument applies to smooth finite-dimensional parameter families. At each fixed Sobolev order the theorem also applies to finite-regularity inputs; smoothness at a true parabolic circle is not part of this argument.

## 7. The exact nonlinear two-bank graph and its uniqueness

Let
$$
b=\operatorname{tr}(U-U_0)\in\mathcal B_m .
$$
Using the actual solutions of Section 6, define
$$
\Psi(h)=\Pi_m\,\operatorname{tr}(h+w(h)),
\qquad h\in\mathcal K_m .
$$
Its derivative at zero is $\operatorname{tr}|_{\mathcal K_m}$, the bounded isomorphism (23). The Banach inverse-function theorem gives a local inverse $h=h(a)$ for $a\in\mathcal C_m$, with
$$
h(a)=S_m a+O(\|a\|_{\mathcal B_m}^2).
$$
Define the fixed nonlinear operator
$$
\mathcal N_m(a)=Q_m\,\operatorname{tr}(h(a)+w(h(a))) .
\tag{34}
$$
It is smooth and satisfies
$$
\mathcal N_m(0)=D\mathcal N_m(0)=0,\qquad
\|\mathcal N_m(a)\|_{\mathcal B_m}\le C\|a\|_{\mathcal B_m}^2 .
\tag{35}
$$

**Two-bank theorem.** In sufficiently small neighborhoods of the displayed reference data, a pair of full bank traces $b\in\mathcal B_m$ is realized by a solution of the full nonlinear Gauss–Codazzi system on $\Omega$ if and only if
$$
Q_m b=\mathcal N_m(\Pi_m b).
\tag{36}
$$
The second-form solution realizing such a trace is unique within that neighborhood. Every sufficiently small $a\in\mathcal C_m$ occurs, with $b=a+\mathcal N_m(a)$, and its solution is exactly (32) with $h=h(a)$. Every nearby solution is captured.

Necessity follows from the exhaustion in Section 6 and the definition of $\Psi$. For sufficiency, take $a=\Pi_m b$ and construct $U$ from $h(a)$. Its projected trace is $a$ and its complementary trace is $\mathcal N_m(a)$, so (36) gives its full trace equal to $b$. If two nearby solutions have the same trace, they have the same $\Psi(h)$, hence the same $h$ and the same $U$. This proves all three assertions.

Equation (36) uses both actual bank functions at both ends. It is not an arbitrary prescription of $L$ on both ends, nor a rule permitting an independently chosen outgoing frame. The reference projection and the nonlinear correction encode the missing functional restrictions. The half-derivative trace spaces in (20) are the ones used in this equivalence. For smooth input families parameterized by the smooth $h$ of Section 6, their actual smooth traces lie on (36). We make no separate assertion that an arbitrary smooth element of a chosen Sobolev projected subspace has a uniform analytic extension beyond a bank.

## 8. Conversion to physical bank components and world development

Negative-side and transition data may be presented in $(s,v)$ rather than $(s,y)$. If $(L_v,M_v,N_v)$ denote their actual coefficients, then, because $dv=dy-d'(s)ds$,
$$
\begin{aligned}
L_y&=L_v-2d'M_v+(d')^2N_v,&
M_y&=M_v-d'N_v,&N_y&=N_v,\\
L_v&=L_y+2d'M_y+(d')^2N_y,&
M_v&=M_y+d'N_y.&
\end{aligned}
\tag{37}
$$
These exact tensor identities specify the input conversion for (36). The third component at each bank comes from its actual Gauss equation. No change of the first form or new free normal coefficient is introduced.

A solution of (9)–(10) gives a flat Euclidean Gauss–Weingarten connection on the universal cover of $\Omega$, together with the torsion-free position differential. Choose one initial Cartesian frame and point. Integrating produces the unique corresponding immersion on that cover. These statements follow directly by differentiating the frame equations: their curvature coefficients are precisely Gauss and Codazzi, and the compatibility of the position equations is the symmetry of the second form and the Levi–Civita connection.

Periodic second-form coefficients alone do not force the developed immersion to be periodic in $s$. If the incoming bank comes from an actual closed space curve with its actual compatible full world frame, as in R1273 Section 6, its frame and position monodromy around $s$ are identity and zero. Flatness transports this identity to all homologous longitudinal loops in $\Omega$. The developed immersion is then single valued on the entire positive cylinder. Its outgoing curve and frame are the values produced by that development. They cannot be reset independently to prescribed Cartesian values.

The result therefore gives a real positive-cylinder boundary relation for physical inputs once their genuine incoming frame and curve are supplied. It does not automatically remove either generator's world monodromy for a merely periodic algebraic trace. In particular, the as-yet unassembled transverse generator of the whole torus has not been checked here.

## 9. The high-frequency distinction relevant to the negative scattering

At a flattened bank point, (13) determines the two complex roots used in (26). For a chosen nonzero tangential frequency, exactly one decays into the positive cylinder and the conjugate root grows. This is the local elliptic separation underlying the restrictions in $\mathcal C_m$. The whole projection (24) includes the coupling between the two banks and all lower-order terms over the finite width.

In contrast, the negative cylinder of R1273 has two real characteristic families and a two-function, two-way evolution between its banks. One cannot identify that real evolution with two independently specifiable elliptic bank functions. In a global assembly the output of the real evolution must land on (36), with the actual transitions included. The elliptic graph and the hyperbolic scattering are genuine operators of different kinds. Neither their separate existence nor an algebraic count of functions establishes a nonzero intersection.

## 10. The complete assembly equations, including what remains to be solved

Use the four physical cuts
$$
\begin{array}{ll}
c_0:\ v=-\pi/2+\delta,&c_1:\ v=\pi/2-\delta,\\
c_2:\ v=\pi/2+\delta,&c_3:\ v=3\pi/2-\delta.
\end{array}
\tag{38}
$$
After the second transition strip, the cut $c_4$ at $v=3\pi/2+\delta$ is identified with $c_0$ by the original $2\pi$ angular period.

Let $\mathcal S_-$ denote the full nonlinear negative scattering of R1273 from $c_0$ to $c_1$, including actual frame and position development from a genuine closed entrance curve. Let $\mathcal B_+$ be the relation of actual same-$g$ solutions on the strip from $c_1$ to $c_2$ through $v=\pi/2$, and $\mathcal B_-$ the corresponding relation from $c_3$ to $c_4$ through $v=3\pi/2$. Writing them as relations deliberately does not assert that arbitrary data enter or leave the elliptic side of a fold.

For a proposed small full solution, write $z_i$ for its physical pair $(L_v,M_v)$ on $c_i$, and let $T_i$ convert that pair and its Gauss-determined third component by (37). Its exact tensor matching requirements are
$$
\begin{gathered}
z_1=\mathcal S_-^{\rm II}(z_0),\qquad
(z_1,z_2)\in\mathcal B_+^{\rm II},\qquad
(z_3,z_4)\in\mathcal B_-^{\rm II},\qquad z_4=z_0,\\
b=(T_2z_2-U_0|_{c_2},\,T_3z_3-U_0|_{c_3}),\qquad
Q_m b=\mathcal N_m(\Pi_m b).
\end{gathered}
\tag{39}
$$
The maps $T_i$ here include the fixed metric and Gauss formula, so they need not be linear in the displayed pair.

All segments in (39) must be developed with the one incoming world anchor, passing their actual frame and position to the next segment. The incoming $s$ loop is genuinely closed. It remains closed along all four segments by flatness, without six independent adjustments at a bank. At the end of the complete transverse circuit let its actual Euclidean deck motion, based at one point, be $(R_{\rm tr},t_{\rm tr})\in SE(3)$. Near the reference, the second world-period condition is exactly
$$
\log R_{\rm tr}=0,\qquad t_{\rm tr}=0 .
\tag{40}
$$
These are three rotational and three translational real equations. Because the connection is flat, identity at that basepoint makes the entire transverse generator identity.

Conditions (39) and (40), with genuine smooth solutions on the two transition strips, are necessary and sufficient for these nearby pieces to develop into a same-$g$ immersion on the full material torus. To see sufficiency, matching the full second form at a cut also matches its third coefficient by Gauss. The cuts in (38) are noncharacteristic for the corresponding local Codazzi form; for smooth pieces its equations then successively match the normal jets. The metric and frame equations glue. Their flatness, the known first period, and (40) make the world development single valued. Necessity follows by restricting any actual full immersion to these pieces. The analogous finite-order statement uses sufficient matching regularity for a $C^2$ immersion.

A sufficiently small smooth full solution, if obtained this way, would retain a positive margin in the reference embedded normal product. This follows from compact $C^2$ stability as in R1273, rather than from adding separate stripwise reach bounds. It would still give only a small isometric deformation until a material displacement bound were separately proved.

There are two precise limitations here. First, this paper establishes (36) only on (7). Its right-inverse norm and the nonlinear neighborhood may degenerate when a bank approaches $K=0$; taking $\delta$ to zero in these estimates is not a proof of a smooth solution up to a fold. A transition construction requiring such an elliptic-side solution therefore retains that hypothesis. Second, the reference gives the zero solution of (39)–(40), but this paper does not exhibit a distinct solution of that coupled system. The macroscopic comparison movie in R1273 changes a metric row and is not a solution of (39). None of its displacement bounds is assigned to the local exact solutions constructed here.

## 11. Sources and exact scope of the analytic input

The geometry, characteristic traversal and genuine closed-curve input are R1273, “A thick helix tube with transverse parabolic circles and two-way isometric propagation across its negative-curvature region,” 2026, Sections 2–6. The complete source used here is the 23243-byte text with Git blob b97115aad28c204ac49e7653dba28f74e16dcb0e and SHA-256 0c25d3aef25ab486238d9368b0dd58c1538ba535ec1f920d33294da940293ac7.

The two classical analytic ingredients are stated at the precise places where they enter:

- C. B. Morrey Jr. and L. Nirenberg, “On the analyticity of the solutions of linear elliptic systems of partial differential equations,” *Communications on Pure and Applied Mathematics* 10 (1957), 271–290, [DOI 10.1002/cpa.3160100204](https://doi.org/10.1002/cpa.3160100204). We use interior analytic regularity for the analytic elliptic systems $AA^*$ and $A^*A$ on the slightly enlarged domain. The zero-extension argument in Section 3 supplies the required solution there.
- S. Agmon, A. Douglis and L. Nirenberg, “Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II,” *Communications on Pure and Applied Mathematics* 17 (1964), 35–92, [DOI 10.1002/cpa.3160170104](https://doi.org/10.1002/cpa.3160170104). We use the integer Sobolev regularity of strongly elliptic second-order systems with complementing Dirichlet data. Coercivity, absence of a kernel and the complementing condition for the actual operators were supplied in Section 3.

The trace right inverse, the Hilbert-space orthogonal projection, Lax–Milgram, Sobolev multiplication, the contraction principle and the Banach inverse-function theorem are used in their usual real spaces at the explicit orders above. The proof supplies the closed Cauchy space and the nonlinear graph directly, and requires no separate unproved Calderón-projector formula. All calculations here are analytic derivations. No numerical solution or scientific run is asserted.
