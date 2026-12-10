# The full marked metric of a two-mirror torus from its signed Gaussian area measure

**Status: proved for the stated regularity and marking.** The criterion applies whenever the actual two-mirror material input of R1631 or a mirror-symmetric correction is an immersion. Solving its scalar equation throughout the required stroke remains open.

## The two material clocks

Use unit periods and mark the meridian and longitude on the material torus. The R1631 input has the material involution $(r,q)\mapsto(r,-q)$ realized by a spatial plane reflection. This action induces $\operatorname{diag}(1,-1)$ on the marked homology. Take any sufficiently smooth immersed physical shape with this same material reflection, and its induced positive definite metric $g$. Let $\alpha,\beta$ be the harmonic forms with periods $(1,0),(0,1)$ on the two chosen generators. Harmonicity, uniqueness and orientation reversal imply $R^*\alpha=\alpha$, $R^*\beta=-\beta$ and $*\alpha=t\beta$ for a scalar $t>0$. Indeed $R^*(*\alpha)=-*R^*\alpha$ and the odd harmonic line is spanned by $\beta$. Since $\int\alpha\wedge\beta=1$, integration gives
$$
\int|\alpha|_g^2\,dA=t,\qquad
\int|\beta|_g^2\,dA=t^{-1},\qquad
\int\langle\alpha,\beta\rangle_g\,dA=0.
$$
The form $\alpha$ has no zeros. In local isothermal coordinates its potential is harmonic and each zero of the nonzero associated holomorphic differential is isolated. The dual gradient vector field at such a zero of order $j\ge1$ has index $-j$. The sum of its indices on a torus is zero. Thus the period-normalized integrals $U=\int\alpha$, $V=\int\beta$ define a local diffeomorphism to the unit torus. Its degree $\int dU\wedge dV$ is one, so compactness gives a global diffeomorphism. The common additive constants specify the material registration. One may vary the phase of $U$ with time provided the *same* phase is used for every position, integral and material mark. For the reflected input set $V=0$ on the first true mirror; the quarter-sector second mirror has $V=1/4$ by symmetry. One then has
$$
g=e^{2u}(dU^2+t^2dV^2).
$$

The two world mirror normals and their actual intersection angle do not enter this intrinsic argument. The R1631 boundary development supplies one physical way to obtain the true torus before measuring it. A numerical solution for $U,V$ must check orientation and the actual material registration before it can represent this diffeomorphism.

## All three Gram entries from one signed density and two numbers

Push $K_gdA_g$ to the normalized torus and write its density against $dU\,dV$ as $\mu$. The conformal curvature formula gives, in the weak sense across regular piecewise smooth seams,
$$
\mu=-t\,u_{UU}-t^{-1}u_{VV}.
$$
For definiteness one may assume $C^3$ position, piecewise smooth with the matching derivatives needed for this identity. Equivalently the argument applies whenever $u$ has the stated distributional curvature and $\mu\in L^2$. The mean of $\mu$ is zero. Write $p=(k,l)\in\mathbb Z^2$ and
$$
\lambda_t(p)=4\pi^2(tk^2+l^2/t).
$$
Then $\hat u(p)=\hat\mu(p)/\lambda_t(p)$ for $p\ne0$. Every coefficient can be evaluated on the actual original material surface as $\hat\mu(k,l)=\int K_g\exp[-2\pi i(kU+lV)]\,dA_g$. This identity avoids differentiating an inverse clock map. The remaining constant is fixed by $A=t\int e^{2u}dU\,dV$.

Consequently the entire marked metrics coincide exactly if and only if $t,A$ and the signed curvature measures in these common clocks coincide. The isometric registration is the inverse of the current physical clock composed with the initial clock, with the stated phases. All physical placements or changes of material marks must be applied to that same map. Uniform spatial scaling changes $A$ quadratically while preserving $t$ and the normalized curvature measure, so the scalar area condition can be satisfied independently.

For two actual states let $a=|\log(A_1/A_0)|$, $d=|\log(t_1/t_0)|$ and
$$
E=\sum_{p\ne0}\left|\frac{\hat\mu_1(p)}{\lambda_{t_1}(p)}
                -\frac{\hat\mu_0(p)}{\lambda_{t_0}(p)}\right|.
$$
The sum converges by Parseval and the square summability of $\lambda_t^{-1}$. In the common clocks set $w=u_1-u_0+\tfrac12\log(t_1/t_0)$. Its difference from its flat mean is bounded by $E$. Its exponential $e^{2w}$ has mean $A_1/A_0$ against the normalized initial area. Hence $\inf w\le\tfrac12\log(A_1/A_0)\le\sup w$, and $|2w-\log(A_1/A_0)|\le4E$ everywhere. The actual relative metric eigenvalues are $e^{2w}t_1/t_0$ and $e^{2w}t_0/t_1$. The spectral error, and therefore each of the three Gram errors in any initial orthonormal frame, are bounded above by
$$
\exp(4E+d+a)-1.
$$
The same bound applies over a stroke if its right side is bounded uniformly in time. It can be tested again on exactly the same physical data at the tighter precision.

There is a direct bound for every omitted spatial frequency. Put $m_j=\min(t_j,1/t_j)$ and take all $|p|_\infty\le N$ for $N\ge1$. The shell $|p|_\infty=n$ has $8n$ elements, and $\lambda_t(p)\ge4\pi^2\min(t,1/t)n^2$. Comparison with $\int_N^\infty x^{-3}\,dx$ yields
$$
E_{\rm tail}\le
 \frac{\|\mu_1-\mu_0\|_{L^2}/m_1+
 (e^d-1)\|\mu_0\|_{L^2}/m_0}{2\pi^2N}.
$$
Indeed subtract the two fractions by first subtracting the densities at denominator $\lambda_{t_1}$; the remaining reciprocal difference is at most $(e^d-1)/\lambda_{t_0}$. Parseval and Cauchy–Schwarz then give the bound. A uniform high-frequency bound on the $|p|_\infty^s$-weighted coefficients gains the factor $1/(\sqrt{1+s}N^s)$ for $s\ge0$ by the same shell sum. A finite sample of low curvature moments alone does not certify the tail, the energy, reach, full material displacement or the image gap.

## Changing the actual conformal modulus

A local control for a genuine change of shape can also be read on a true material mirror. Let $n$ be a unit normal, $S=-dn$ the shape operator, and displace the immersion with normal velocity $fn$. The marked form $\alpha$ minimizes its Dirichlet energy at each shape. Its exact first variation is
$$
t'=\int f\,[2\,II(\alpha^\sharp,\alpha^\sharp)
                    -\operatorname{tr}(S)|\alpha|^2]\,dA.
$$
This follows by differentiating $g'=-2 f II$. Variation of $\alpha$ is exact, and its cross term with the initial harmonic form integrates to zero. On a reflected meridian, $\alpha^\sharp$ is a nonzero tangent and the reflection makes the tangent and conormal principal directions. The bracket there equals $|\alpha|^2(\kappa_{\rm mer}-\kappa_{\rm trans})$. If the true curvatures there differ at a single point, the sign persists on an open set. A smooth even bump of the corresponding sign gives $t'\ne0$; one may add its disjoint symmetry translates. For the original ordered quarter-sector reflection family these translates must preserve the marked cohomology line, as they do for the material reflections of R1631. Thus this normal change and uniform scaling give independent local controls of the rectangular modulus and total area on such an actual input. The statement does not assert the size of the available modulus range or that a shape trajectory can solve the full curvature equation.


## One material point controls the modulus across the selected physical branch

Take the same 13 parameters and two true mirror planes as the physical word recorded in R1631. The center curve has unit speed, curvature $c+(a-(a+b)h)\cos4q$ and torsion $T(\sin2q+t_6\sin6q)$. Write its Frenet rotation on $[0,S]$, $S=\pi/2$, as a unit quaternion $Q=(w,x,y,z)$ with $Q(0)=1$. In the $(T,H,B)$ frame $Q'=\tfrac12Q(\tau,0,\kappa)$. The improper quarter map has linear part $R(Q)\operatorname{diag}(1,1,-1)$ up to a change of frame. Its trace plus one is $2-4z^2$. The positive root is therefore $z=1/\sqrt2$. This is the same physical quarter condition as in the original numerical input.

The original selected closed branch has a unique positive-quaternion quarter root on $0.5\le c\le1.7$, throughout $0\le h\le1$. All $36\times24$ time-and-root rectangles pass. The left and right bracket margins are greater than $.2753$ and $.1141$, and the continuous $c$ derivative exceeds $.08697$. The negative-quaternion root is excluded there. The initial numerical selection $c(0)\simeq1.21792243$ is in that same interval; the certified continuous bracket branch defines the physical input. To check the directed frame calculation, replace the angular velocity on each of $N$ equal subintervals by its exact value at the midpoint and multiply the corresponding unit quaternions. If the physical angular velocity has Lipschitz constant $L_\omega$, variation of constants and the isometry of unit-quaternion multiplication give an endpoint error at most $D=L_\omega S^2/(8N)$. For $W=\partial_c Q$, the exact inhomogeneous equation has forcing $\tfrac12Qe_z$, so $|W(s)|\le s/2$. The midpoint-product derivative differs from the true $c$ derivative by at most $SD$. More generally replacing $(c,h)$ by the center of a parameter box changes $Q(S)$ by at most
$$
D_{\rm box}=\tfrac12 S|\Delta c|+\tfrac12(a+b)|\Delta h|,
$$
because $\int_0^S|\cos4q|\,dq=1$. It changes $W(S)$ by at most $S D_{\rm box}$. These bounds pay the entire continuous parameter cells. The finite arithmetic evaluates the exact midpoint rotations, their derivatives and all error margins with outward Arb enclosures.

At the true marked point $r=q=0$ the first two frame tangents are $B,T$ and the normal is $H$. The meridian derivative has speed $w_0=(\pi R(0)+\delta+.16/(1+w_a))(1+w_a)$ and initial angular derivative $\gamma\pi$. Its principal curvature is $-\gamma\pi/w_0$. The transverse curve is the true Frenet center curve $\Gamma(q)$ itself; its normal curvature is $c(h)+a-(a+b)h$. The mixed entry vanishes on this true reflection curve. The directed value of the meridian curvature lies between $-1.265184$ and $-1.265183$. Thus $\kappa_{\rm trans}-\kappa_{\rm mer}>.105490$ for the entire time interval, even using only the root lower bound $.5$.. Whenever the complete shape is an immersion, the harmonic control in the previous section therefore has a nonzero modulus derivative on the actual material input. This fixes a concrete shape direction through both signs of the Gaussian curvature, with the curvature and reach of a corrected whole movie still to be checked.
