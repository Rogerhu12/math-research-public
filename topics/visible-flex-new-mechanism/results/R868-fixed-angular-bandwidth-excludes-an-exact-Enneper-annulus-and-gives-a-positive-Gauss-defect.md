# R868. A finite angular spectrum cannot solve the Enneper annulus Gauss equation

## 1. The actual boundary and the weak formulation

Use the fixed rotational metric and the actual hard rim of R866. In its conformal coordinate $x\in[0,B]$ the metric is $W(x)(dx^2+d\phi^2)$, $W=R^2>0$, $u=R'/R$ and $K=-u'/W$. It suffices that $W\in C^2$ on the closed interval. Piecewise $C^2$ and global $C^1$ with $u$ absolutely continuous also suffice. The Enneper parameter is $T=3/4$. In particular
$$
 R(0)=75/64,\qquad u(0)=43/25>0,\qquad R(B)<75/64.
$$
The last strict inequality holds for each of the retained outer planar radii $1.02$ and $1.05$, including their original binary constants. Only this inequality about the outer end is used below. For the oriented frame of R866 the inner data are $H=0$ and $q=2T^2 e^{2i\phi}$, where $H$ is the real mean curvature and $q=(II_{xx}-II_{\phi\phi})/2-iII_{x\phi}$. Put $V=q-WH$. In terms of coefficients against $e^{ij\phi}$, exact Codazzi and the Gauss defect are
$$
 V_j'=jV_j+(2jW-W')H_j,\qquad
 G=-2WH\Re V-|V|^2-KW^2.                                      \tag{1}
$$
The real condition is $H_{-j}=\overline{H_j}$. The complex field $V$ obeys no such condition. Its inner trace is $V_j(0)=2T^2{\bf1}_{j=2}$.

**Theorem.** No exact solution of (1) with $G=0$ has a fixed finite angular bandwidth for $H$ on this annulus. More strongly, for every integer $J\ge0$ and $C<\infty$ there is $\epsilon(W,J,C)>0$ such that every real field with angular bandwidth at most $J$, $\|H\|_\infty\le C$, exact Codazzi and the stated inner trace satisfies
$$
 \int_0^B\int_0^{2\pi}|G|\,d\phi\,dx\ \ge\ \epsilon(W,J,C).      \tag{2}
$$
One may impose the outer cap moments as additional conditions. The lower bound already holds for the larger class with only the inner trace on $V$. No derivative of $H$ is bounded in this assertion. We allow bounded measurable radial coefficients of $H$, absolutely continuous $V_j$, and almost-everywhere Gauss equality when proving impossibility. For a regular immersion the classical constraints imply these weaker ones.

## 2. The highest angular coefficient

Let $x_*$ be the first interior zero of $W'$. Such a zero exists because $W'(0)>0$ whereas $W(B)<W(0)$, and $W'>0$ on $[0,x_*)$. Codazzi with its initial data makes $q$ have bandwidth at most $N=\max(J,2)$. Suppose $j\ge2$ and both $q$ and $H$ have no modes beyond $\pm j$ on $[0,x_*)$. Define
$$
 A=q_j,\quad D=\overline{q_{-j}},\quad t=WH_j,\quad
 M=(A-D)/2,\qquad s=(A+D)/2-t.
$$
Here $M=(V_j-\overline{V_{-j}})/2$ and $s=(V_j+\overline{V_{-j}})/2$ are Lipschitz. Neither $M,s$ nor the following squares are real in general. The $2j$ coefficient of Gauss gives $t^2=AD$, and the sum and difference of the signed Codazzi equations give, almost everywhere,
$$
 M^2=s(s+2t),\qquad M'=j(s+2t),\qquad s'=jM-2ut .              \tag{3}
$$
On any open component $I$ of $\{M\ne0\}$, the first equality and the bound on $t$ imply that $s$ is bounded away from zero on each compact subinterval. Indeed, if $s$ tends to zero at an interior point where $M\ne0$, then $s(s+2t)$ tends to zero along a full-measure sequence approaching it. Set $r=s/M$. Using (3) and $2t=M(1/r-r)$ gives
$$
 M'/M=j/r,\qquad (r^2)'=2u(r^2-1),\qquad r^2=1+cW             \tag{4}
$$
with a complex constant $c$ on $I$. If a finite endpoint $a\in[0,x_*)$ of $I$ has $1+cW(a)\ne0$, $1/r$ is bounded on the neighboring part of $I$. If $1+cW(a)=0$, then $c\ne0$ and $W'(a)>0$, so $|1/r|\le C_a |x-a|^{-1/2}$. Thus $1/r$ is integrable at either kind of endpoint. On $I$ the equality $(\log|M|)'=j\Re(1/r)$ implies a finite nonzero limiting modulus there. In particular a component cannot begin at an inner zero of $M$ or at $0$ if $M(0)=0$. This argument also covers an infinite sequence of potential connected components accumulating at $0$.

For $j>2$ both $M(0)$ and $s(0)$ vanish. Hence $M$ vanishes on the whole interval. Equation (3) gives $s+2t=0$, $s'=us$ and therefore $s=t=A=D=0$. Descending through the finitely many possible $j>2$ leaves at most the second harmonics. At $j=2$ the true rim has $M(0)=s(0)=T^2$. Formula (4) gives $c=0$ and $r=1$ on the initial nonzero component. It follows that $M=T^2e^{2x}$ there, so this component continues across all of $[0,x_*)$. Thus $H_2=q_{-2}=0$ and $q_2=2T^2 e^{2x}$.

The frequency $3$ of Gauss now gives $q_2\overline{q_{-1}}=0$, hence $q_{-1}=0$. The negative-frequency Codazzi equation then implies $H_{-1}'=H_{-1}$ in distributions: $V_{-1}=-WH_{-1}$ is Lipschitz, and its inner trace gives $H_{-1}(0)=0$. Consequently $H_{\pm1}=q_{\pm1}=0$. The frequency $2$ equation gives $q_2\overline{q_0}=0$ and hence $q_0=0$. Codazzi at frequency zero and the trace of $V_0$ similarly give $H_0=0$. We have proved $H=0$ and $q=2T^2e^{2x}e^{2i\phi}$ on the entire initial interval.

The constant Gauss coefficient there requires
$$
 KW^2=-4T^4e^{4x},\qquad u'=4T^4e^{4x}/W>0.
$$
It follows that $u(x_*)\ge u(0)>0$ by continuity. Since $W'=2uW$, this contradicts the definition of $x_*$. This contradiction uses the actual change of radius across the complete material. Local solvability on a collar that exactly continues the core would be consistent with the initial part of the proof.

## 3. A strictly positive defect for each bounded finite class

If (2) fails, take a sequence $H^{(n)}$ of that bandwidth and uniform bound with $G^{(n)}\to0$ in $L^1$. After taking a subsequence its finitely many coefficients converge weak-star in $L^\infty([0,B])$. They give a real field $H$ of the same bandwidth. With fixed $J$, equation (1) and its initial trace give uniform bounds on $V^{(n)}$ and on each radial derivative $V_j^{(n)\prime}$ even in the growing direction: on the finite interval the integrating factors are bounded by $e^{NB}$. All $V_j^{(n)}$ converge uniformly along a further subsequence. Thus $V^{(n)}$ converges uniformly on the cylinder, $V$ keeps its true initial values and the integral Codazzi equations pass to the limit. Formula (1) for Gauss is affine in $H$ for fixed $V$. Uniform convergence of $V^{(n)}$ and weak-star convergence of $H^{(n)}$ give $G^{(n)}\to G$ in distributions. Hence $G=0$ almost everywhere. Section 2 excluded exactly this bounded weak solution. This proves (2). The same conclusion holds with physical area $W\,dx\,d\phi$ since $\min W>0$.

The argument gives an existence bound for each fixed metric, bandwidth and amplitude bound. It gives neither a numerical value for $\epsilon$ nor a bound uniform in $J$. A finite coefficient model with an explicitly infinite angular tail can fall outside this excluded class. A numerical Fourier truncation of such a model must account for the discarded tail before interpreting a Gauss residual. The theorem alone supplies neither a convergent infinite-angular solution nor the outer pose and whole-shell qualifications.


## 4. A positive gap for the physical metric of a finite-angular position

Fix a finite integer $n$ and $M<\infty$. Consider regular $C^2$ positions $F(x,\phi)$ on this same closed material annulus with the actual inner position and its first radial trace, both as functions of the marked angle. Suppose each Cartesian component of $F$ is a trigonometric polynomial of degree at most $n$ in this **final material angle**, at every radius. Allow arbitrary radial coefficients. Impose $|\kappa_1|,|\kappa_2|\le M$ on the actual position. Write $E=|F_x|^2$, $L=F_x\cdot F_\phi$, $A=|F_\phi|^2$. Then, for this class, there exists a number $\eta(W,n,M)>0$ such that
$$
 \max\{\|E/W-1\|_\infty,\;\|L/W\|_\infty,\;\|A/W-1\|_\infty\}\ \ge\ \eta(W,n,M). \tag{5}
$$
No lower number is specified for $\eta$. In particular this assertion by itself does not compare with a prescribed $10^{-6}$ tolerance. A non-linear inverse angular map generally produces infinitely many harmonics even when its data have finitely many parameters.

Suppose a sequence $F_m$ violates (5). The true first derivatives are uniformly bounded because $W$ is fixed, bounded and positive. The fixed inner position bounds the positions by radial integration. The angular Bernstein inequality for each Cartesian component gives uniform bounds on $F_{m,x\phi}$ from $F_{m,x}$ and on $F_{m,\phi\phi}$ from $F_{m,\phi}$. Thus $F_{m,\phi}$ is uniformly Lipschitz in both coordinates. Let $\nu_m$ be the unit normal oriented by $F_{m,x}\times F_{m,\phi}$. The actual Weingarten equation gives $|\partial_i\nu_m|\le M|\partial_iF_m|$ for both material directions, because the operator norm of the shape operator on the actual tangent plane is at most $M$. By compactness of the closed cylinder we may assume $F_m$, $F_{m,\phi}$ and $\nu_m$ converge uniformly. Their last two limits, denoted $Y$ and $\nu$, are Lipschitz.

The exact decomposition at every point of each immersion is
$$
 F_{m,x}=\frac{L_m}{A_m}F_{m,\phi}
      -\frac{\sqrt{E_mA_m-L_m^2}}{A_m}\;\nu_m\times F_{m,\phi}.
$$
Its coefficients converge uniformly to $0,1$ since $\min W>0$. Thus $F_{m,x}$ also converges uniformly, to the Lipschitz vector $-\nu\times Y$. Integrating along the coordinate lines gives a $C^{1,1}$ limit $F$ with these first derivatives, exact metric $W(dx^2+d\phi^2)$, the required inner first traces and normal $\nu=(F_x\times F_\phi)/W$. The finite angular space is uniformly closed. Accordingly $F$, $F_x$ and $F_\phi$ have angular degree at most $n$, their angular derivatives also converge uniformly by Bernstein applied to differences, and the weak radial second derivatives of $F$ still have degree at most $n$. The last fact follows by angular projection, which commutes with weak radial differentiation. The normal of the exact limit has angular degree at most $2n$. The bounded second-form entries and $H,q$ therefore have degree at most $3n$ almost everywhere. The inner value of
$$
 V=q-WH=-II_{\phi\phi}-iII_{x\phi}
$$
uses just $\nu,\partial_\phi F_\phi,\partial_\phi F_x$. All three have continuous traces by the uniform convergence above. Hence $V(0,\phi)=2T^2e^{2i\phi}$ with the original orientation.

For completeness, the weak Gauss and Codazzi equations follow from the limit immersion itself. Its orthonormal frame $U=(F_x/R,F_\phi/R,\nu)$ is Lipschitz, with skew connection matrices $\Omega_i=U^t\partial_iU$ almost everywhere. On interior subcylinders mollify the entries of $U$. Commuting the two weak derivatives gives
$$
 \partial_x\Omega_\phi-\partial_\phi\Omega_x
   =(\partial_xU)^t\partial_\phi U-(\partial_\phi U)^t\partial_x U
   =-[\Omega_x,\Omega_\phi].
$$
In the first equality the smooth mollifications converge uniformly and their first derivatives converge strongly in every finite $L^p$ on smaller interiors, so both quadratic products converge in $L^1$. The second uses $U^tU=I$ and $\partial_iU=U\Omega_i$ at almost every point of the actual limit. Differentiating the exact metric there gives the conformal tangential connection of §1, while the normal components are the true $II_{ij}=\nu\cdot F_{ij}$. Substituting these components in the matrix identity gives (1) and $G=0$ in distributions, with pointwise equality almost everywhere for the bounded Gauss expression. This avoids taking weak limits of determinants of the original second forms. The limit therefore contradicts §2. The curvature and bandwidth bounds enter at distinct steps, and neither the size of the radial approximation space nor an assumed derivative bound on the approximate metrics enters (5).
