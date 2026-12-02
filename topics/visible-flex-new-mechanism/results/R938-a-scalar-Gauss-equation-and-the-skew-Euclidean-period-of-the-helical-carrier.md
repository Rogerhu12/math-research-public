# A scalar Gauss equation and the skew Euclidean closing condition for the helical carrier

For the actual signed constant-torsion core, the two Codazzi equations can be integrated before solving the global problem. A single scalar Gauss equation remains on a half strip. One boundary has the exact prescribed open binormal ribbon. The other has a Euclidean matching condition with a free longitudinal shift. This supplies a direct fixed-metric construction criterion. Existence of a solution of the boundary problem, embedding and the two numerical margins remain open.

## Metric, periods and core

Let \(s\) have period \(L\). The smooth periodic unit-speed space curve \(\gamma(s)\) has smooth signed Frenet data
\[
 T_s=kN,\qquad N_s=-kT+B,\qquad B_s=-N .
\]
Inflections are permitted. The core of the implemented problem is the corrected rank-four return in public Action 46868420228, job 143415851612. The formulas apply to any such data. The physical symbol \(k\) always denotes this given signed curvature.

On the core ribbon \(F(s,u)=\gamma(s)+uB(s)\) choose the normal \((N+uT)/\sqrt{1+u^2}\). Its metric is \(du^2+(1+u^2)ds^2\). Continue the metric in the form
\[
 g=du^2+a(u)^2 ds^2,\qquad a>0.
\]
For a complete torus introduce \(U=2V>0\) and \(h\in\mathbb R/L\mathbb Z\). The deck generators on the universal cover are
\[
 A(s,u)=(s+L,u),\qquad D_h(s,u)=(s-h,u+U).
\]
Consequently \(F(s,u+U)=F(s+h,u)\) is the required transverse periodicity. The orthogonal transverse curves need not be closed coordinate lines. Indeed, for any free isometric circle action on an orientable torus, choose an arc-length coordinate on its orbit space and lift its unit field orthogonally to the circle orbits. Its time-\(U\) flow acts on the initial orbit by a single rotation because it commutes with every circle translation. This gives the shift \(h\). Length along an orbit depends only on \(u\). This proves the asserted gauge on the universal cover, after fixing \(s\) to have unit speed on the given core.

For the following half-strip criterion assume the actual core half-turn symmetries
\[
 \gamma(-s)=Q_0\gamma(s),\qquad
 \gamma(s+L/2)=P\gamma(s).
\]
Here \(Q_0,P\) are the actual proper Euclidean half-turns with intersecting perpendicular axes, as checked in the core closure. Choose their intersection as origin if writing them as linear maps. Under \(s\mapsto-s\) the normal \(N\) is carried by \(Q_0\), and \(T,B\) receive the extra factor \(-1\). Use the corresponding abstract isometries \(J(s,u)=(-s,-u)\) and \(S(s,u)=(s+L/2,u)\). This is an explicit symmetry restriction on the completed data.

## Exact elimination

Write
\[
 \ell=II_{ss}/a,\qquad \mu=a\,II_{su},\qquad \eta=II_{uu}.
\]
The smooth Gauss and Codazzi equations in this gauge are exactly
\[
 \ell_u=\mu_s/a^2+a'\eta,\qquad
 \mu_u=a\eta_s,\qquad
 a''=\mu^2/a^3-\ell\eta.                                             \tag{1}
\]
For example the nonzero connection coefficients are
\(\Gamma^s_{su}=a'/a\) and \(\Gamma^u_{ss}=-aa'\), and \(K=-a''/a\).
The exact core collar has
\[
 a=\sqrt{1+u^2},\quad \ell=k(s),\quad\mu=-1,\quad\eta=0.
\]
Integrating the second equation of (1) along the periodic \(s\) coordinate therefore gives \(\int_0^L\mu\,ds=-L\) on every orbit.

For any smooth positive \(a\), choose a fixed \(C>\max_u(a'^2+a^{-2})\) and a sign. Set
\[
 \ell_0=\pm\sqrt{C-a'^2-a^{-2}},\qquad
 \eta_0=(a^{-3}-a'')/\ell_0 .
\]
Then \(\ell_0'=a'\eta_0\), and \((\ell_0,-1,\eta_0)\) solves all three equations (1). In the prescribed collar \(\ell_0\) is constant and \(\eta_0=0\). This reference can be used for either sign. Its ambient orbit direction is a screw with angular speed \(\sqrt C\) and axial speed \(1/\sqrt C\): in the frame \(e_1=F_s/a,\ e_2=F_u,\ n=-e_1\times e_2\) the spatial angular vector of the \(s\) evolution is \(-(\mu/a)e_1+\ell_0e_2+a'n\), has squared norm \(C\), and has scalar product \(1\) with \(F_s\). Its constancy in space follows by uniqueness under \(s\) translations of the \(s\)-independent fundamental forms. Thus the homogeneous reference itself has a nonzero translational period and does not close the core.

Let \(\psi(s,u)\) be periodic and zero-mean in \(s\), and let \(b(u)\) be scalar. Use
\[
 \begin{split}
 \mu&=-1+\psi_s,\\
 \eta&=\eta_0+b+\psi_u/a,\\
 \ell(s,u)&=\ell_0(u)+k(s)-\ell_0(0)
   +\int_0^u\left[\frac{\psi_{ss}(s,w)}{a(w)^2}
             +a'(w)b(w)+\frac{a'(w)}{a(w)}\psi_u(s,w)\right]dw .
 \end{split}                                                         \tag{2}
\]
Require \(a=\sqrt{1+u^2},\ \psi=b=0\) on the exact open collar. Both Codazzi equations now hold identically. Conversely, given any smooth fundamental forms satisfying both Codazzi equations, the collar, and the circle periods, the primitive \(\psi_s=\mu+1\) exists and has a unique zero-\(s\)-mean normalization. The second equation gives \(\eta-\psi_u/a\) independent of \(s\), and the initial value in the first gives precisely (2). Thus no solutions in this class are lost by the scalar potential. The remaining local equation is
\[
               a''-\mu^2/a^3+\ell\eta=0.                             \tag{3}
\]

Take \(a,b\) even and \(U\)-periodic. Take \(\psi\) invariant under \(S,D_h\) and odd under \(J\); these symmetries follow from its mean normalization for symmetric data. Thus \(\mu,\eta\) are even under \(J\). On the half strip integrate (2) from \(0\) to \(V\); impose
\[
                   \ell(s,V)=\ell(-s-h,V).                          \tag{4}
\]
Reflection gives the other half. This value condition suffices for smooth gluing of \(\ell\): the right-hand side of its first Codazzi equation is odd under the reflected coordinate \((s,u)\mapsto(-s-h,2V-u)\); hence all higher transverse derivative matches follow by differentiation. The other fields already have the lift and parity just specified. The arbitrary \(h\) is necessary even when all these reflection symmetries hold. Numerically, an angular variable \(2\pi s/L+(h/L)(2\pi u/U)\) coupled to \(2\pi u/U\) implements the skew lattice.

## The Euclidean period

Fix the physical frame \((e_1,e_2,n)=(T,B,N)\) and point \(\gamma\) on \(u=0\). With vectors as columns, the rotational connection along \(s,u\) is
\[
 A_s=\begin{pmatrix}0&a'&-\ell\\ -a'&0&-\mu/a\\ \ell&\mu/a&0\end{pmatrix},
 \qquad
 A_u=\begin{pmatrix}0&0&-\mu/a^2\\0&0&-\eta\\\mu/a^2&\eta&0\end{pmatrix}.
\]
The translation columns are \((a,0,0)^t\) and \((0,1,0)^t\). The matrix frame obeys \(\partial_iE=EA_i\), and \(F_s=a e_1,\ F_u=e_2\). The rotational compatibility \(\partial_u A_s-\partial_s A_u+[A_u,A_s]=0\) gives (1); the translation compatibility follows from the displayed columns. The fundamental theorem of surfaces, or integration of this flat Euclidean connection on the simply connected cover, develops a unique immersion with the prescribed initial frame and point. Integration along \(u\) alone for every \(s\) produces the same immersion when (3) holds. The actual closed position and frame on the core force the entire \(A\)-period to be the identity by uniqueness.

For every \(s\) the remaining Euclidean seam is exactly
\[
 \begin{split}
 F(s,V)&=Q_0F(-s-h,V),\\
 (e_1,e_2,n)(s,V)&=Q_0^{\rm lin}(e_1,e_2,n)(-s-h,V)
                         \operatorname{diag}(-1,-1,1).                \tag{5}
 \end{split}
\]
Indeed \(F(s,V)=F(s+h,-V)\) and reflection develops as the known \(Q_0\). Conversely (4) and (5) glue the two reflected half developments on the torus. They already agree in a neighborhood by the fundamental equations with identical initial frames, positions and smooth coefficients. Equivalently the developed \(D_h\)-period has identity rotation and translation. These implications concern genuine solutions of (3), and (5) cannot be derived from a small fitting cost.

There is also a reduction for checking an exact period near identity. For symmetric data let \(H\) be the Euclidean holonomy associated to \(D_h\). The lifts \(S,D_h\) commute and \(JD_hJ=D_h^{-1}\). Uniqueness yields \(PH=HP\) and \(Q_0 H Q_0=H^{-1}\). In the identity component of the orientation-preserving Euclidean centralizer of a half-turn, a motion is a rotation about its axis followed by a translation along that same axis. To see this, put the axis through the origin, write \(H(x)=Rx+t\), and commute with the half-turn: \(R\) preserves its one-dimensional \(+1\) eigenspace and \(t\) belongs to it. In the identity component \(R\) preserves the oriented axis and acts by a planar rotation on its orthogonal complement. The other half-turn reverses the first axis, so the inverse relation is then automatic. Closure on this component therefore asks for a vanishing rotation modulo \(2\pi\) and a vanishing translation. Formula (5) remains valid on every component and is the more robust numerical test.

A necessary global metric check on an embedded solution is
\[
 \int K_+\,dA=L\int_0^U(-a'')_+\,du\ \ge 4\pi .
\]
For instance the outer normal of supporting planes covers the sphere on points of nonnegative curvature; Sard's theorem and the Gauss-map area formula give the lower bound. This check alone controls neither the period nor embedding.

The scientific implementation records the scalar equation, both independently differenced Codazzi equations, the full physical seam, longitudinal tangent transport and the induced Gram error in separate fields. A developed half strip and its reflection supply only two point clouds unless the seam is closed. A closed immersion still requires injectivity and the complete normal-tube bounds.

Related repository proofs are [the conserved flux](R935-Codazzi-flux-and-transverse-closing-of-constant-torsion-binormal-ribbons.md) and [the material marker mechanism](R938-transporting-four-material-marks-on-one-long-helicoidal-rail.md).
