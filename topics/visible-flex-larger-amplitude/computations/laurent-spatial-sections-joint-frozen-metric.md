# Run165. A four-mark ten-wave torus with closed spatial Laurent sections

**Original scientific contract, prepared and unexecuted.** Run165 is assigned to this independent input. Execution requires the separate root-owned public launch request. Its numerical output is unknown. Its full target metric is fixed by a single analytic embedding before all twelve designs. The previous tube computations, their targets and their raw returns remain separate. The model below defines a genuine closed periodic position at every finite coefficient word. Immersion, embedding, metric convergence and thickness of a fitted word are scientific questions.

## 1. Initial metric and four material marks

Write $\rho=2/5,\epsilon=1/200,b=73/100$ and let $q,v$ be independent material variables modulo $2\pi$. At time zero the center is
$$
C_0(q)=(\cos q,\sin q,\epsilon\sin(10q)).
$$
Take the oriented frame specified below, and set $F_0=C_0+\rho O_0(\cos v,\sin v,0)$. The one target is $g_0=dF_0^T dF_0$. It is already determined independently of every seed. Its full initial diameter is less than $2\sqrt{1+\epsilon^2}+2\rho<2.801$. The meridional speed is $\rho$ and $g_{qv}=0$. The speed in the other direction is at least $1-\rho\sqrt{1+(100\epsilon)^2}>.552$, since the material center speed is at least one and its curvature is at most $\sqrt{1+(100\epsilon)^2}$.

Use $S(x)=z^3(10-15z+6z^2)$, $z=\max(0,\min(1,x))$. On the first quarter, with $\sigma=S(4T)$, the planar center remains the unit circle and its height changes to $\epsilon[(1-\sigma)\sin(10q)+\sigma\sin(2q)]$. On the second quarter the height becomes $\epsilon\sin(2q+\chi)$, with $\chi=(\pi/2)S(4T-1)$. On the final half $\chi=\pi/2$, $\alpha=(\pi/2)S(2T-1)$ and $a=1-\cos\alpha$. Earlier $\alpha=a=0$.

The planar center on this last stage is traversed at horizontal unit speed in $q$. In its planar outward normal angle $\theta$ its radius of curvature is
$$
r(\theta)=1-a+a\big[r_*+(1-r_*)\cos^{2n}\theta/c_n\big],\quad
n=1024,\quad c_n=4^{-n}\binom{2n}n,\quad
k=[(2n+1)c_n]^{-1},\quad r_*=(b-k)/(1-k).
$$
The origin station is $(1-a+ab,0)$. Integrate $r(-\sin\theta,\cos\theta)$ from there and invert $q=\int_0^\theta r$. The source implements the full finite Fourier series with ratios $d_j/d_{j-1}=(n-j+1)/(n+j)$ and $d_0=1$. It uses every $1\le j\le1024$. All quarter stations satisfy $\theta=q$. Positive $r>559/775$ gives a unique smooth inverse. Binary64 bracketed Newton evaluates that inverse in 64 rounds. Its first two analytic derivatives are $1/r$ and $-r_\theta/r^3$. The position and derivatives in the source refer to this real inverse, with ordinary floating evaluation error.

Let $e_\theta$ be the planar unit tangent, $E$ the inward planar normal, $h=\partial_q C_z$, $T_c=(e_\theta+h e_z)/\sqrt{1+h^2}$ and $D=T_c\times E$. For a pure vertical wave of frequency $j$ and phase $\psi$ set
$$
P_j(q,\psi)=\frac1j\left[
\arcsin\frac{j\epsilon\sin(jq+\psi)}{\sqrt{1+j^2\epsilon^2}}
-\arcsin\frac{j\epsilon\sin\psi}{\sqrt{1+j^2\epsilon^2}}\right].
$$
Use $P=(1-\sigma)P_{10}(q,0)+\sigma P_2(q,0)$ in the first quarter and $P=P_2(q,\chi)$ subsequently. The columns of $O$ are $E\cos(P-\alpha)-D\sin(P-\alpha)$, $E\sin(P-\alpha)+D\cos(P-\alpha)$ and $T_c$. This is a periodic frame through all stages. At $T=0$, $P'_q=h/\sqrt{1+h^2}$ gives the parallel frame. The mixed first-quarter height and the later shaped center need only the actual periodic frame. The source differentiates this formula, including its actual spin and center speed.

The uncorrected image is the entire radius-$\rho$ tube at all phases. In the first quarter the radius estimate for a graph over the unit circle applies uniformly. For a chord through angle $w$ the error from the endpoint tangent in the vertical coordinate is bounded by
$$
\epsilon[(1-\sigma)10^2+\sigma 2^2]\,|e^{iw}-1|^2/2.
$$
Indeed $|e^{ijw}-1-ij\sin w|\le j^2|e^{iw}-1|^2/2$, by telescoping $e^{ijw}-1-j(e^{iw}-1)$ and using $|e^{iw}-1-i\sin w|=|e^{iw}-1|^2/2$. For a normal at the first point, subtract the center tangent times $\sin w$ from the chord. The remaining horizontal radial component has magnitude $|e^{iw}-1|^2/2$, and the preceding bound controls the vertical component. The full chord is at least the horizontal one. The ordered-normal/chord reach formula therefore gives center reach $\ge1/\sqrt{1+.5^2}$. Its complete tube has reach at least $\min(\rho,1/\sqrt{1+.5^2}-\rho)=.4$. During the last two phases the uncorrected *images* are the actual R1285 center tubes with their original parameters. Neither the frame clock nor the change from normalized length to horizontal $q$ changes those images. R1285 yields reach $\ge277/870>.318$ and all diameters $<3.119$ there. The first-quarter sphere bound gives diameter $<2.801$. These estimates pertain to the specified uncorrected movie. Each fitted word must pay its own all-phase normal bound.

Only $q=0,\pi$ and $v=0,\pi$ in combination are position constraints. At the first and last phases their coordinates, up to the last common translation $\epsilon e_z$, are the four points with paired labels
$$
p_{s,j}=s(1-j\rho)e_x,\qquad p'_{s,j}=s b e_x+j\rho e_z,\qquad s,j\in\{\pm1\}.
$$
After removing the means, the sum of products $\sum p_{s,j}{p'_{s,j}}^T/4$ has just its $xx$ entry $b$. Hence the minimum four-point RMS over all of $O(3)$ and translations is $\sqrt{(1-b)^2+2\rho^2}=\sqrt{3929/10000}>.626>.2D_0$. Each constrained word has these same labels. Their last two pair midpoints are at distance $1.46$. R1286 gives image noncongruence if the terminal embedding achieves the whole specified metric tolerance. If its whole reach is also at least $.30$, that result gives image Hausdorff separation at least $10^{-4}$ modulo $E(3)$. Those are distinct from finite measurements.

The four hard marks pass the following actual metric necessary conditions. Same-station separation is $.8<\pi\rho$. For opposite stations with the same inner label, the final-half chord is $2(.73-.13\cos\alpha)\le1.46<.552\pi$. With the same outer label the doubled length is at most $2.8$, its initial Euclidean chord. With differing $v$ labels the half-chord squared in the last half is $.6929+.3942\cos\alpha-.0871\cos^2\alpha\le1$. The material lower bound for these mixed pairs is $\pi\sqrt{.552^2+.4^2}>2$. Earlier stages have their original chord lengths, up to a translation. The old $\rho=.46$ closed-inner-curve obstruction has slack on this input. At time zero $|P_{10}|<.0051$ and the inward curvature component lies between $.994$ and $1.0026$ (write it as $\cos P/(1+h^2)-h'\sin P/(1+h^2)^{3/2}$). The inner curve consequently has length $>2\pi(1-.4\cdot1.0026)>3.76$. At terminal width $1.46$ the particular R1285 lower bound with curvature radius $.317$ is $2(1.46)+2(\pi-2)(.317)<3.65$. These are necessary comparisons, not an isometric extension theorem.

## 2. Closed spatial sections and the six genuine controls

Use local body tangent $u_0=(-\sin v,\cos v,0)$ and a body word that may depend on $q,T$. A vector $w$ specifies the orientation-preserving quaternion $(1,w)/\sqrt{1+|w|^2}$. The four ordered banks use $(e,\sigma)=(e_x,+),(e_x,-),(e_z,+),(e_z,-)$ and two transverse components per generator. For each bank define
$$
B_{e,\sigma}(v)=\prod_{j=1}^m
[R_e(\sigma jv)A_jR_e(-\sigma jv)]
=\left(\prod_{j=1}^m[R_e(\sigma v)A_j]\right)R_e(-\sigma mv).
$$
Use the displayed left-to-right order, followed by one constant Cayley rotation. Apply the product to $u_0$. The result $u$ has unit length and is a genuine full spatial loop of tangent directions. Quaternion multiplication uses complex polynomial coefficients but the rotation at real $v$ is real. If $z=e^{iv}$, the quaternion for $R_e(\sigma v)A$ has the form
$$
e^{-iv/2}\left[(1,i\sigma e)A/2+(1,-i\sigma e)A z/2\right].
$$
The source computes each bank as a balanced tree of full polynomial convolutions, retains every coefficient and then applies the actual terminal inverse rotation. After cancellation of the half-frequency factors a bank quaternion has degree at most $m$ in $e^{iv}$. Acting on vectors doubles the bound. The four-bank tangent has degree at most $8m+1$.

Write $\langle f\rangle=(2\pi)^{-1}\int_0^{2\pi}f$ and $J(f)=\pi^{-1}\int_0^\pi f$. The target quantities are $\langle u\rangle=0$ and $J(u)=J(u_0)=(-2/\pi,0,0)$ at the two marked stations. For the first four corrections take paired rotations conjugated at frequencies $(1,1,1,2)$; their infinitesimal angular axes are, in order,
$$
e_z\cos v,\quad e_z\sin v,\quad e_x\cos v,\quad e_z\sin 2v.
$$
For $d\cos jv$ rotate $d$ around an orthogonal axis $e$ through $\pm jv$, with Cayley vectors $pR_e(\pm jv)d/4$. For $d\sin jv$ replace $d$ by $d\times e$ and flip the coefficient sign on the negative bank. The last two rotations have constant Cayley vectors $p e_z/2$ and $p e_y/2$. These ten ordered actual rotations are placed on the left of the raw tangent. Their contribution to the angular degree is at most $2(2+2+2+4)=20$, so the complete position and all its fixed-material spatial derivatives have angular degree at most
$$
D=8m+21 .
$$
Spatial coefficient derivatives do not change this bandwidth.

Apply $(\langle\cdot\rangle,J-\langle\cdot\rangle)$ to the actual tangent difference from $u_0$. At zero the six columns are averages of $\omega\times u_0$ and the derivative is the diagonal
$$
(-1/2,-1/2,1/2,-4/(3\pi),-2/\pi,2/\pi).
$$
For example the $x$ component of $(e_z\sin 2v)\times u_0$ has half-mean $-4/(3\pi)$. The first three columns have equal half and whole means. This is a parameter-independent real six-dimensional inverse at *both* marked stations and at *every* phase because all coordinates are calculated in the moving orthonormal body frame.

Here are uniform constants for an actual nonlinear branch. If the raw tangent differs from $u_0$ in sup norm by at most $10^{-6}$, the stacked moment map has derivative at zero within $3\sqrt6\,10^{-6}$ of this matrix. Its moment operator norm from $L^\infty$ to $\mathbb R^6$ is $<3$. Each single control differentiates its product of rotations with norm $\le1$ and every pair of derivatives has operator norm at most $3$. Indeed a Cayley rotation about a fixed unit direction has angle $2\arctan(cp)$, first derivative bounded by $2|c|$, second by $4c^2$, and the product rule sums the bounds over its one or two factors. Thus the stacked second derivative is bounded by $54$ in Euclidean operator norm. The inverse of the displayed diagonal derivative at zero has norm $<3$. On the Euclidean ball $|p|\le10^{-3}$ the fixed-preconditioner map $p\mapsto p-D_0^{-1}F(p)$ has Lipschitz constant $<.17$. Its center displacement is $<9\cdot10^{-6}$. It maps this closed ball into itself, giving a unique smooth actual small root with $|p|<1.1\cdot10^{-5}$. This estimate applies uniformly in $q,T$, including nonstationary time clocks. With the last three parameters interpolated from the two roots by $(1\pm\cos q)/2$, their magnitude stays below that bound. For the remaining three mean equations the perturbation of the tangent at zero is at most $10^{-6}+\sqrt3(1.1\cdot10^{-5})<2.1\cdot10^{-5}$. Their diagonal derivative again has inverse norm $\le2$. The same radius, second-derivative bound and contraction argument give all-periodic angle controls. Smooth dependence follows by the same finite-dimensional inverse on the whole compact parameter set. The conclusion is local in raw amplitude. No shooting residual at large coefficients is asserted to vanish.

For evaluation use six explicitly fixed damped Gauss–Newton rounds per root. The $6\times6$ or $3\times3$ solves differentiate the same actual rotations ($2c/(1+(cp)^2)$ times the current rotated vector field). At each marked station compute the six-step six-parameter word, keep its last three components, then perform the same three-parameter six-step root used at any other station. With the actual final tangent $u_*$ and that rule's two measured discrepancies $e_j=(J-\langle\cdot\rangle)(u_*(q_j)-u_0)$, define
$$
\widetilde u=u_*-\langle u_*\rangle-\frac{\pi}{2}\sin v\sum_{j=0,1} L_j(q)e_j,\qquad L_j=(1+(-1)^j\cos q)/2.
$$
At exact roots $\widetilde u=u_*$. At an inexact root it is still integrable to a periodic position of zero endpoint drift and exact anchored half-period. The field's actual transverse speed is then $\rho|\widetilde u|$. The algorithm includes its full Gram discrepancy together with the other two. In particular it does not silently normalize the corrected tangent again.

The genuine body section and world surface are
$$
r=\rho\left[\int_0^v\widetilde u-\tfrac12\int_0^\pi\widetilde u\right],\qquad
F=C+d+Or,\qquad
d=d_{\rm raw}-\sum_j L_jd_{\rm raw}(q_j).
$$
Its distinct open parts can be nonplanar and noncentrally symmetric. Each of the four label positions agrees with the stated comparison, and both torus generators close even when the finite roots are inaccurate. True world derivatives give
$$
G_{qv}=\rho(c+\omega\times r+r_q)\cdot\widetilde u,\quad
G_{qq}=|c+\omega\times r+r_q|^2,\quad G_{vv}=\rho^2|\widetilde u|^2,
$$
where $c=O^T(C_q+d_q)$ and $(O^TO_q)x=\omega\times x$. The three center velocities do not eliminate the two whole angular functions. Each whole function enters the scientific cost. No whole $q$ cut, corresponding arc or section plane is fixed.

## 3. Independent design words and true physical derivatives

Every stage has its original $2n_r$ periodic hierarchical cubic $q$ functions and $n_t$ distinct functions $T\cos(k\arccos(2T-1))$. Each angular column flattens $2n_m\times3$ words. The first three are world center components and the next three are a constant body rotation. The remainder are ordered pairs of tilt parameters in ascending harmonic, then bank, then transverse coordinate. A partial last group is zero-padded. The collection is a convenient rotation chart; a claim of independent coordinates at every singular word is unnecessary.

The distinct 19200-word D3 design reservoir *is* identifiable at the circular word. It uses the first 80 real Fourier functions in $q$ in order $1,\cos q,\sin q,\ldots,\cos40q$. For each of $j=6,\ldots,65$ the four columns preceding the moment correction have rotation fields $e_z\cos jv,e_z\sin jv,e_x\cos jv,e_x\sin jv$. They are realized by the same signed pair-of-banks rule above. Their tangent differential has components $-(\cos v,\sin v,0)A(v)+e_z\cos v\,B(v)$ with independent real high-frequency coefficients for $A,B$. Any changes from solving the six linearized moment equations and the final explicit moment projection have degree at most three. The displayed high-frequency two groups have all frequencies at least five. If their total vanishes, then $A=B=0$ by their separate Cartesian directions and continuity. The real Fourier functions in $q$ are linearly independent. The design temporal factor $T(1-T)\sin(7\pi T)$ differs from every linear combination of the movie's $T$-weighted Chebyshev polynomials on an open interval, as follows from real analyticity. At the origin the body rotation and tangent moment linearizations are independent of phase. Multiplying position variations by $O^{-1}$ and differentiating in $v$ also removes center translations. These observations give joint first-order independence of the 19200 design columns modulo the movie columns. The stage activation is the original $24^2,48^2,80^2$ entries per Cartesian triple. D3 freezes the selected moving reservoir, and the manifest retains a separate hash of the ten-wave target independent of any design result.

Every spatial derivative comes from the same field, including all six finite root iterations, implicit *analytic* planar inverse, actual rotation generators and explicit periodic repair. Shape controls, $C,O$ and their $q$ jets are evaluated from the finite position definition. Nested forward differentiation on the exact second-order Taylor data of the B-splines and cardinal at each station obtains the two local derivatives of its Fourier coefficients. The true coefficients for $\partial_v$ and $\partial_v^2$ are obtained by multiplying by the exact frequency. For positive tangent coefficients $c_k$, integration of the mean-free correction uses
$$
2\Re\sum_{k\ge1}\frac{c_k}{ik}\left[e^{ikv}-\frac{1+(-1)^k}{2}\right].
$$
A circular term is added analytically; hence the whole word has the declared spatial two-jet.

## 4. All angular residuals, scientific budget and recovery

At a fixed material $q,T$ each component of $F$ has finite angular degree $D$. Each unnormalized Gram difference has degree at most $2D$. The original training angular count $4n_m+8$ is refined by its smallest integral multiple $M\ge4D+1$. Its original grid is a subset. The corresponding held-out count starts from $2(4n_m+8)$, takes the smallest multiple at least $6D+1$, and scales the original phase offset by that multiplier. Thus no old off-grid point is lost. There is no angular alias in the physical Gram in this real arithmetic model. The new objective contains the original three whitened entries *and* the three complete raw entries scaled by $(1,\sqrt2/\rho,1/\rho^2)$. At each station the squared raw contribution is the exact angular average by trigonometric quadrature since its degree is at most $4D$. The whitened entries involve nonconstant denominators and are genuinely sampled on the enlarged grid.

The A1 audits for F1, F2 and F3 share precisely the same $q,v,T$ data, enlarging the 384-point grid against the *highest* F3 bandwidth. A2 enlarges the original 640-point grid. For each sampled $q,T$ the source recovers every Fourier coefficient of all three unnormalized entries. Per component it takes the smaller of $\lvert c_0\rvert+2\sum_{k\ge1}|c_k|$ and the largest grid magnitude plus $(2\pi/M)\sum k|c_k|$. In exact arithmetic these bound the entire angle, by the pointwise triangle inequality and nearest-grid derivative estimate respectively. As $g_{qv}=0$, $\sqrt{g_{qq}}>.552$ and $\sqrt{g_{vv}}=.4$, the largest absolute row sum after division by these lower bounds gives a whole-$v$ upper bound for the relative operator norm. The program reports the binary64 numerical evaluation, all above-bandwidth noise and its extended-precision derivative check. Status records do not present non-directed floating evaluations as verified interval bounds.

The twelve design workers each execute D1, D2, D3, followed by one comparison/selection of twelve original completed D3 records. The same frozen selected word continues through F1, F2 and F3. Stage tuples $(n_r,n_m,n_t;\text{outer},\text{Krylov ceiling})$ are $(12,12,3;96,64),(24,24,4;128,96),(40,40,5;160,128),(56,56,6;160,160),(72,72,7;192,192),(88,88,8;224,224)$. All original angular, meridional, phase, signed-chord, mesh and material budgets are retained or enlarged as specified. All trials use the same true field. The signed-normal and focal objective is measured against the conservative continuous $D_0$ bound 2.801. A failed D3 comparison still proceeds through the full refinement and audit as a failed best attempt.

The solver uses the full physical derivative of its residual with right preconditioner $P$. To avoid storing every enlarged row in memory it accumulates $PJ^Tr$ and $(PJ^TJP+\lambda I)d$ over every actual angular grid, two successive original meridional stations and one original phase at a time. It solves the damped normal equations by conjugate gradients with the original stage's Krylov budget, positive damping and its reported natural residual tolerance. Every accepted trial is judged using the complete actual objective, with ten possible line-search factors. Each $q,T$ tile includes every angular sample. This is a streamed normal-equation method; it has a different roundoff history from LSMR. Nonfinite gradients or nonpositive measured damped curvature are actual numerical failures. The ordinary iteration budget remains unconditional.

The atomic stream-progress NPZ records actual partial sums, all PCG vectors, trial number, mode, next complete tile, original bindings and digests. Walltime segmentation changes no science budget or summand. Every 150 seconds or at a forced public continuation it records complete tile boundaries; a process failure can require replay only from the latest complete checkpoint. Workers return after 2400 seconds or 32 further outer iterations and resume the identical parent. An administrator must preserve the entire original raw tree, including this file even when an outer iteration has not yet completed. Output protocols require the original four CLI modes and full checkpoint/parent membership. The environment, complete source identities, selected reservoir, whole fixed metric, state and root run bindings travel with subsequent workers. An unfinished iteration, holdout, or partially uploaded tree is not a successful design.

The final audit retains $3\times33$ A1 phases, 65 A2 phases, 17 complete ordered-normal-chord phases and five genuine full labeled meshes, including topology, contact diagnostics and full raw data. The scientific evaluator reports the actual observed trend, original failures, long-double disagreement and any measured floor. It does not infer a machine floor from a preset target. Continuous all-$q,T$ metric and reach certification and a sufficiently strong convergent sequence remain separate requirements for the research objective. No claim that this input achieves them is made here.
