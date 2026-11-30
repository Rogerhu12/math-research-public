# R938. An infinite angular curvature field evaluated as a Cartesian surface at each material angle

Use the complete fixed R924 first bridge, both actual open Enneper collars, the other two shoulders and the existing marked stationary shell. The radial source is the publicly resolved 32-coordinate positive Darboux vector from run 46335007763. The independent DOP853 endpoint errors on that vector were $1.3688709305750433\,10^{-8}$ in position and $6.041022793745783\,10^{-8}$ in frame norm. The sampled radius-$0.12$ ordered ratio was at most $0.992656324175849$. The source, grid and cost of these measurements belong to that ray. The smooth axis fit, the two-dimensional return surface and all new shell measurements have separate identities.

Apply the preceding complete Codazzi extension to this axis. Its radial fit first takes the scalar base-field column before indexing the material nodes. Thus its reconstruction compares the three curvature components at each actual registered radius. The earlier finite implementation had interchanged these array axes and stopped during its fit. No closed-surface step was reported by that run.

## Angular tails on the fixed material

For a radius parameter $0<p<1$ and an angular shift $b$, put
$$
G_{p,b}(y)=(1-\cos y)^2\,\frac{1-p^2}{1-2p\cos(y-b)+p^2},\qquad y=\phi-\pi/2 .
$$
All its real-angle derivatives exist, and the value and first three derivatives vanish at $y=0$. Choose a smooth real $v$ supported away from the two hard collars with $\int Dv=\int Uv=\int DHv=0$ as in the preceding construction. Define the three prefix integrals
$$
I(s)=\int_0^s Dv,\qquad J(s)=\int_0^s Uv,\qquad B(s)=\int_0^s DHv .
$$
For each constant coefficient the following three additions solve both homogeneous Codazzi equations:
$$
 \delta k=vG,\qquad \delta\omega=\frac{I}{D^2}G',\qquad
 \delta a=\frac{J G+(B-H I)G''}{D}.
$$
Indeed $(B-HI)'=I/D^2$. All three additions vanish throughout both hard collars. They also preserve all three axial entries for every $s$ at $y=0$. Thus the actual ray and the terminal second-form data of the analytic construction are unchanged.

The planted addition has $p=3/5$, $b=\pi/11$ and coefficient $7/200$. Its radial input is the fourth cubic open-spline basis function on eight controls times the end window used for the fitted ray. The three compact dual functions used to correct its moments vanish for $s<0.09$. This fourth basis function is positive at some points of $(1/2048,0.09)$, because its open cubic support starts at the left endpoint. The planted radial coefficient is therefore nonzero on an open interval. Twelve variable components use parameters $p=8/25$ or $11/25$. Their poles in the complex variable $e^{iy}$ have different moduli from the planted poles; no finite trigonometric term or these twelve variable terms can cancel the planted pole. Multiplication by $(1-\cos y)^2$ does not vanish at that nonreal pole. Thus the specified central curvature data really have infinitely many angular Fourier modes. The no-finite-cutoff theorem gives a necessary feature that this input now possesses. It grants no solution of the remaining Gauss or physical equations.

## The actual position and its derivatives

At each requested real $\phi$, compute the finite Fourier part, the rational functions $G$ and their first four derivatives at that very angle. The transfer is periodic as a function of $\phi$ and analytic in a neighborhood of each real angle. The raw physical position and orthonormal frame solve radial screw steps from the complete true hard frame at the same $\phi$. Each free step is the exact matrix exponential of its constant numerical midpoint coefficient. The hard steps use the actual relative endpoint frame and displacement. Apply the prescribed smooth endpoint pose correction to the resulting frames, radial positions, tangents and curvature vectors. Piecewise quintic Hermite interpolation in $s$ of these common values and their first two $s$-derivatives defines one surface. On each open hard collar use the analytic Enneper patch itself. All radial Hermite knots carry identical spatial $0,1,2$ data from both sides as functions of the full angle, so both mixed and pure angular traces agree too.

No finite Fourier synthesis of Cartesian position is part of this definition. The direct evaluator propagates the normalized angular Taylor coefficients of the physical transfer through order two. On a step, with $S$ the skew generator and $z$ its squared rotation magnitude, it uses $\sin\sqrt z/\sqrt z$, $(1-\cos\sqrt z)/z$ and $(1-\sin\sqrt z/\sqrt z)/z$, with their removable values at zero. Their first and second derivatives and the ordinary product rule give the angular jets of the composed position. At a fixed real material angle every numerical mesh queries the same trigonometric/rational/exponential functions of that angle. Numerical radial transfer resolution and machine error remain observable approximations to the continuous Darboux ODE. The defined finite-radial Cartesian interpolation itself is queried directly at work, independent, and off-grid angular marks.

A shape-direction probe uses holomorphy in the shape variables and takes the imaginary linear coefficient of the same physical six-jet evaluation. The run checks that probe against signed real differences at two sizes. It also checks $X_\phi,X_{s\phi},X_{\phi\phi},X_s,X_{ss}$ against signed differences at actual off-grid points including the representative axis. The initial full-circle solver differentiates the actual Gauss and terminal-pose rows and proposes bounded 8-, 16-, and 36-coordinate steps. It records two radial/angle discretizations, both physical samples, the remaining shoulders and the complete two-by-two material/physical test. The whole-shell coupled direction keeps the real insertion and both original amplitude endpoints available. Join-pose correction, samples from the full static body, opposite-phase triangles and physical defects are included in the resulting measured state. None of these finite evaluations certifies the entire closed surface or an exact nonlinear Gauss–Codazzi solution.
