# R1415 — Full rim height return and the positive-cap curvature disk

**Status: proved.** This is an exact interface theorem for two actual isometric patches. It supplies a scalar formulation of their whole boundary return and a pointwise curvature budget. It does not assert existence of a closed receiver or replace any all-time condition in the topic README.

Use the actual positive-cap Dirichlet construction of [R1412](R1412-a-centred-closed-response-for-an-imperfect-squared-radius-word.md) only where its hypotheses hold. Throughout, $q\in\mathbb R/(2\pi\mathbb Z)$ is the same material parameter and, near the common circle $s=s_0$,
$$
g=ds^2+r(s)^2dq^2,\qquad r=r(s_0)>0,\quad p=r_s(s_0).
$$
The coordinate $s$ has the same continuation direction on both sides. Write
$$
U=F_s,\qquad T=F_q/r,\qquad N=U\times T,\qquad
\ell=\mathrm{II}(U,U),\quad m=\mathrm{II}(U,T),\quad n=\mathrm{II}(T,T).
$$
Both patches are $C^2$ up to the circle, so these fields have the stated continuous traces and $U$ has a $C^1$ trace. The common metric supplies its Gaussian curvature $K$ there.

## 1. A complete height function fixes the physical return

Fix one center $o$ on one ambient axis, with an oriented orthonormal horizontal coordinate system. Suppose two actual patches $F_1,F_2$ have boundary curves
$$
\Gamma_i=F_i(s_0,\cdot)-o
 =(P_i\cos\phi_i,P_i\sin\phi_i,z_i),
\qquad w_i=\tfrac12|\Gamma_i|^2.
$$
Assume $P_i>0$, the unwrapped azimuths have $\phi_{i,q}>0$ and degree one, and their compatible normal convention gives $n_i>0$. If the **whole functions** $w_1=w_2$ and $z_1=z_2$ agree, one constant rotation about the fixed axis makes the complete Cartesian two-jets of the two patches agree along the circle.

Indeed,
$$
P_i=\sqrt{2w_i-z_i^2},\qquad
\phi_{i,q}=\frac{\sqrt{r^2-P_{i,q}^2-z_{i,q}^2}}{P_i}.
$$
These follow from $|\Gamma_{i,q}|^2=r^2$ and the positive angular branch. Thus $P_1=P_2$ and $\phi_{1,q}=\phi_{2,q}$. One constant axial rotation aligns the curves as $C^2$ functions; it aligns $T$ and
$$
k=\frac{T_q}{r}=\frac{\Gamma_{qq}}{r^2}.
$$
The common intrinsic connection gives
$$
k=-aU+nN,\qquad a=p/r.
$$
Consequently $n=\sqrt{|k|^2-a^2}>0$ is determined by the aligned curve and the common metric. Since $T\times k=aN+nU$,
$$
U=\frac{-ak+n(T\times k)}{|k|^2}.
$$
This aligns $U$ and $N$ on the entire circle. Each actual trace of $U$ is already $C^1$, so equality as functions implies equality of $U_q$. It follows that
$$
m=\frac{U_q\cdot N}{r},\qquad
\ell=\frac{K+m^2}{n}
$$
agree. The last identity is Gauss' equation. Finally,
$$
F_{ss}=\ell N,\qquad F_{sq}=pT+rmN,\qquad
F_{qq}=-rpU+r^2nN
$$
show equality of every second derivative, along with the already equal positions and first derivatives. The piecewise patches therefore weld in $C^2$.

No third derivative was taken: differentiation of the equal $U$ traces is legitimate because both traces separately are $C^1$. The theorem uses actual isometry and the sign of $n$; an off-equation trial or an unspecified normal branch does not satisfy its assumptions.

## 2. Recovering the constant height by winding

Suppose instead that $w_1=w_2=w$ and that all nonconstant modes of $z_1,z_2$ agree. Equivalently, $z_2=z_1+c$ for a constant $c$. Set $z=z_1$ and, for constants $v$ in an interval containing $0,c$, define
$$
Z_v=z+v,\qquad
P_v=\sqrt{2w-Z_v^2},\qquad
b_v=\frac{\sqrt{r^2-P_{v,q}^2-z_q^2}}{P_v},\qquad
\Phi(v)=\int_0^{2\pi} b_v\,dq.
$$
Require $P_v>0$ and $b_v>0$ throughout this interval and circle. Direct differentiation gives
$$
\partial_v P_v=-Z_v/P_v,\qquad
\partial_v P_{v,q}=-z_q/P_v+Z_vP_{v,q}/P_v^2,
$$
hence
$$
\Phi'(v)=\int_0^{2\pi}
\frac{P_{v,q}z_q/P_v+
 Z_v\{b_v^2-(P_{v,q}/P_v)^2\}}
 {P_v^2b_v}\,dq.
$$
Both actual degree-one endpoints have $\Phi(0)=\Phi(c)=2\pi$. If the displayed integral has one strict sign throughout the interval, $\Phi$ is strictly monotone and $c=0$. Section 1 then supplies the whole $C^2$ return. If only $\Phi'(0)\ne0$ is known, the conclusion is local uniqueness near $0$. A sign sampled at finitely many values does not establish the interval assertion.

## 3. The full angular derivative enters a curvature disk

For one actual positive-curvature patch, suppose additionally
$$
h=-\Gamma\cdot N>0,\qquad K>0,\qquad n>0,
\qquad u=w_s.
$$
The chosen normal is inward on this branch. The tangential decomposition of $\Gamma$ gives
$$
H:=2w-u^2-\frac{w_q^2}{r^2}=h^2>0.
$$
For any tangent vectors $V,W$,
$$
\nabla_g^2w(V,W)=g(V,W)-h\,\mathrm{II}(V,W).
$$
Using the radial connection in the orthonormal frame $(U,T)$ therefore yields the exact formulas
$$
n=\frac{1-w_{qq}/r^2-pu/r}{\sqrt H},\qquad
m=\frac{pw_q/r-u_q}{r\sqrt H},\qquad
\ell=\frac{K+m^2}{n}.
$$
In particular, a small discrepancy of $u$ alone does not control the curvature: its entire angular derivative $u_q$ also enters.

For a proposed upper principal-curvature bound $C_*>0$, both eigenvalues of
$$
S=\begin{pmatrix}\ell&m\\m&n\end{pmatrix}
$$
are positive because $\det S=K>0$ and $n>0$. Both are at most $C_*$ **if and only if**
$$
C_*\ge\sqrt K,\qquad
\frac K{C_*}\le n\le C_*,
\qquad
m^2\le(C_*-n)\left(n-\frac K{C_*}\right).
$$
To prove necessity, $C_*I-S$ is positive semidefinite. Substitute $\ell=(K+m^2)/n$ in its determinant inequality to obtain the last inequality; its right side and $n>0$ give the displayed bounds. Also $K$ is the product of the two eigenvalues, so $K\le C_*^2$.

Conversely the stated inequalities imply
$$
\ell=\frac{K+m^2}{n}
 \le C_*+\frac K{C_*}-n\le C_*,
$$
and
$$
\det(C_*I-S)
 =\frac{C_*}{n}
 \left\{(C_*-n)\left(n-\frac K{C_*}\right)-m^2\right\}\ge0.
$$
The two nonnegative diagonal entries and determinant make $C_*I-S$ positive semidefinite, proving sufficiency. Equivalently, $(n,m)$ lies in the closed disk
$$
\left(n-\frac{C_*+K/C_*}{2}\right)^2+m^2
 \le\left(\frac{C_*-K/C_*}{2}\right)^2.
$$
This criterion includes its degenerate boundary cases and is pointwise on the actual metric and actual second form.

## 4. Quantitative scope

On a bounded set of $C^2$ boundary data with uniform positive lower bounds for $P$, $\phi_q$ and $n$, reconstruction in section 1 is locally Lipschitz from $(w,z)$ in $C^2$ to the aligned $\Gamma$ in $C^2$ and $U$ in $C^0$. Square roots and divisions have bounded derivatives on these positive ranges; integration of the reconstructed $\phi_q$ after fixing one initial azimuth gives the claimed bounds. The formula for $U$ then uses only the first two derivatives of $\Gamma$ and the common metric.

It does not give a quantitative $C^1$ bound for $U$ from those norms alone. Such a bound, and hence a quantitative estimate of all surface second jets by this route, needs additional derivative or compactness information. Alternatively, the complete $(w,u)$ return controls $m$ through $u_q$ as in section 3. Agreement of a few height modes or an $L^\infty$ height residual alone gives neither conclusion.

These results reformulate the return of already existing actual patches. The entire fixed metric, both caps, global embedding, material amplitude, positive image change and all-time normal tube remain requirements on one final closed family.
