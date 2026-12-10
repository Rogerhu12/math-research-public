# R1538. The full periodic infinitesimal kernel of a family of thick closed tubes

**Status: proved.**

For $0\leq\epsilon\leq1/4$, take the circular tube of radius $\rho=2/5$ about
$$
 C(q)=(\cos q,\sin q,\epsilon\sin 2q),\qquad q\in\mathbb R/(2\pi\mathbb Z).
$$
Write its center arclength as $s$, of period $L$, and use a periodic Bishop frame and the material angle $v$ on each circular section. Every periodic spatial $C^2$ vector field whose linearized three Gram entries vanish is a single ambient infinitesimal Euclidean motion. This includes both the original $\epsilon=.005$ input and the proposed $\epsilon=.20$ input. There is no finite angular bandwidth assumption and no half-period symmetry condition on the field.

## 1. The actual periodic frame and its coefficients

Put $a=2\epsilon,\ h=a\cos 2q,\ J=ds/dq=\sqrt{1+h^2}$, and let $e_r,e_\theta,e_z$ be the ordinary cylindrical orthonormal basis. The unit tangent is $T=(e_\theta+he_z)/J$. The initial oriented normal basis $N_1=-e_r,\ N_2=(e_z-he_\theta)/J$ has normal connection $N_{1,q}\cdot N_2=h/J$. Thus take
$$
 \beta=\tfrac12\arcsin(a\sin(2q)/\sqrt{1+a^2}),\quad
 E_1=N_1\cos\beta-N_2\sin\beta,\quad E_2=N_1\sin\beta+N_2\cos\beta.
$$
Indeed $\beta_q=h/J$, and every displayed field is periodic. With a prime denoting $d/ds$, write $T'=k_xE_1+k_yE_2,\ E_i'=-k_iT$. Explicitly,
$$
 A_0=J^{-2},\quad B_0=-2a\sin(2q)/J^3,\quad
 k_x=A_0\cos\beta-B_0\sin\beta,\qquad k_y=A_0\sin\beta+B_0\cos\beta.
$$
The bounds needed below are
$$
 0<k_x\le5/4,\qquad |k_y|/k_x<13/20.                                      \tag{1}
$$
For $y=a|\sin 2q|,\ d=|B_0|/A_0=2y/J,\ p=|\tan\beta|=y/(\sqrt{1+a^2}+J)$, one has $d\ge p$, and $B_0\sin\beta\le0$. Consequently $k_x=A_0\cos\beta(1+dp)>0$ and $k_x\le1+y^2\le5/4$. Also
$$
 \frac{|k_y|}{k_x}=\frac{d-p}{1+dp}
 \le \frac{(2-1/\sqrt5)y}{1+4y^2/5}<\frac{39}{25}\frac5{12}=\frac{13}{20}
$$
when $y>0$; the ratio is zero at $y=0$. Here $1\le J\le\sqrt5/2$, so $d\le2y,\ p\ge y/\sqrt5,\ dp\ge4y^2/5$. The function $y/(1+4y^2/5)$ increases up to $y=1/2$. The use of a radius tube is regular since $\rho |T'|\le (2/5)\sqrt 2<1$, by the formulas for $A_0,B_0$.

## 2. Two periodic equations on the whole high Fourier chain

Let $R=E_1\cos v+E_2\sin v,\ D_0=R_v,\ k=k_x\cos v+k_y\sin v,\ H=1-\rho k$. The immersion $X=C+\rho R$ has derivatives $X_s=HT,\ X_v=\rho D_0$. Write an infinitesimal variation $V$ in this moving frame. The zero transverse Gram entry is $V_v\cdot D_0=0$, so for the two real $C^2$ coefficients $u=V\cdot T,\ w=V\cdot D_0$,
$$
 V=uT-w_vR+wD_0.
$$
The mixed and longitudinal equations now give
$$
 u_s=-k w_v+k_v w,\qquad \rho w_s=-H u_v+H_v u.                          \tag{2}
$$
Use complex Fourier coefficients with $e^{inv}$ and the usual conjugation symmetry. For $n\ge2$, let
$U_n=\sqrt{(n-1)n(n+1)}\,u_n,\ W_n=\sqrt{(n-1)n(n+1)}\,w_n$.
On the sequence space indexed by $n=2,3,\ldots$, define
$$
 D e_n=n e_n,\quad J_+ e_n=\sqrt{(n-1)(n+2)}e_{n+1},\quad J_-=J_+^*,\quad
 K=(J_++J_-)/2,\quad Y_0=(J_+-J_-)/(2i).
$$
Write $\lambda=1/\rho=5/2,\ A=k_xK+k_yY_0,\ B=\lambda D-A$. Then (2) yields a closed system on all positive high modes,
$$
 U_s=-iA W,\qquad W_s=-iB U.                                               \tag{3}
$$
For example if $c=(k_x-ik_y)/2$, the $n$-th coefficient of the first right side of (2) is $-i[(n-2)c\,w_{n-1}+(n+2)\bar c\,w_{n+1}]$. At $n=2$ its first term vanishes exactly. Reality will recover the negative modes.

## 3. A coercive integral identity

Write $\mathcal S(C,M)=(CM+MC)/2$ for the symmetrized product. The real symmetric nearest-neighbor matrix $L_0$ has entries $(L_0)_{mn}=2K_{mn}/(m+n)$. In particular $\mathcal S(D,L_0)=K$. Put $M=I-L_0$, use the complex product $U^*W$, and differentiate
$$
 2\operatorname{Re}(U^*Y_0W)-\operatorname{Im}(U^*M W).
$$
Since $i[K,Y_0]=D,\ i[D,Y_0]=K$, and (3) holds, integration over one longitudinal period gives
$$
 0=\int_0^{L}\big(U^*Q_U U+W^*Q_WW\big)\,ds,\quad
 Q_U=i[B,Y_0]+\mathcal S(B,M),\quad Q_W=i[A,Y_0]-\mathcal S(A,M).          \tag{4}
$$
In particular
$$
 Q_W=k_xD-A+\mathcal S(A,L_0),\qquad Q_U-Q_W=(\lambda-2k_x)D.             \tag{5}
$$

These identities hold for the stated $C^2$ fields. In fact their angular $H^2$ regularity gives $\int\sum_{n\ge2}n(|U_n|^2+|W_n|^2)\,ds<\infty$. First insert cutoffs on both sides of each multiplier in the differentiated scalar, equal to one through $N$, decreasing linearly to zero at $2N$. All sums before differentiation are then finite. With $\chi=\chi_N(D)$, the difference between $[\cdot,\chi Y_0\chi]$ and $\chi[\cdot,Y_0]\chi$ is a sum having one cutoff commutator. For $A$ or $B$ that commutator has entries bounded by $C n/N$, supported on $N-1\le n\le2N+1$; the neighboring $Y_0$ entries have size at most $Cn$. Every error has bounded bandwidth and entries at most $Cn$ on this tail. The same argument applies to the two symmetrized products with the bounded $M$. Cauchy–Schwarz bounds the integrated errors by $C\int\sum_{n\ge N-3}n(|U_n|^2+|W_n|^2)\,ds\to0$. The terms in (5) themselves have bounded bandwidth and entries $O(n)$, so their integrals converge too.

To bound (5) from below, define
$$
 P=D^{-1/2}KD^{-1/2},\quad Y=D^{-1/2}Y_0D^{-1/2},\quad
 Z=D^{1/2}L_0D^{-1/2}=P+E.
$$
The positive off-diagonal of $P$ is $b_n=\frac12\sqrt{1-2/(n(n+1))}\le1/2$; at the lower edge $b_1=0$. Its row sums are at most one. A complex diagonal change of phase gives $\|k_xP+k_yY\|\le\sqrt{k_x^2+k_y^2}$. Also
$$
 E_{mn}=(m-n)P_{mn}/(m+n),\qquad \|E\|\le1/5,\qquad
 P^2+Y^2= I-2(D^2-I)^{-1}\le I.                                         \tag{6}
$$
Indeed $|E_{mn}|\le P_{mn}/5$ on nearest neighbors. In $P^2+Y^2$ all second-off-diagonals cancel and the $n$-th diagonal is $2(b_{n-1}^2+b_n^2)=1-2/(n^2-1)$.

Writing $\operatorname{Re}S=(S+S^*)/2$ for an operator, (5) gives exactly
$$
 D^{-1/2}Q_W D^{-1/2}=k_xI-\operatorname{Re}[(k_xP+k_yY)(I-P-E)].
$$
For a unit vector $\psi$, let $t=\psi^*P\psi,\ z=\|P\psi\|^2\ge t^2$. By (6) and the arithmetic-geometric mean inequality,
$$
 |\operatorname{Re}\langle Y\psi,(I-P)\psi\rangle|
 \le \sqrt{1-z}\sqrt{1-2t+z}\le1-t.
$$
Thus, with $r=|k_y|/k_x$, the normalized quadratic form divided by $k_x$ is at least
$$
 (1-r)(1-t)+t^2-\tfrac15\sqrt{1+r^2}
 \ \ge\ \tfrac7{20}-\tfrac14(\tfrac7{20})^2-\tfrac15\sqrt{1+(\tfrac{13}{20})^2}
 \ >\ \tfrac2{25}.
$$
For the last strict inequality one can use $\sqrt{569}<239/10$, verified by squaring. The middle step uses $1-t\ge0$ and completes the square. By (1) and (5) we obtain $Q_U\ge Q_W\ge(2/25) k_xD$. Equation (4) forces $U=W=0$ on the entire period. Continuity of the Fourier coefficients removes any exceptional stations.

## 4. The rigid field and the marked obstruction

Only modes $0,\pm1$ of $u,w$ remain. Write $u=u_0+u_c\cos v+u_s^*\sin v$ and $w=w_0+c_1\cos v+c_2\sin v$. Then
$$
 V=V_0(s)+\Omega(s)\times\rho R,\qquad
 V_0=u_0T-c_2E_1+c_1E_2,\qquad \rho\Omega=u_s^*E_1-u_cE_2+w_0T .
$$
Subtracting a pointwise rigid velocity from the two longitudinal derivative equations gives
$$
 P_0\cdot D_0+\rho\Omega'\cdot T=0,\qquad
 P_0\cdot T-\rho\Omega'\cdot D_0=0,\qquad P_0=V_0'-\Omega\times T.
$$
The angular means and the two first harmonics give $\Omega'=P_0=0$. Hence $V=b+\Omega\times X$ with constant $b,\Omega$.

At the original R1285 start of the physical phase, the four positions in the four-point frame are $\sigma(1-j\rho)e_x$ up to a common translation, with $\sigma,j=\pm1$. The four material velocities prescribed by differentiation in physical phase $\alpha$ at zero equal $j\rho e_z$ up to a common velocity. The mean over $\sigma$ of a single rigid field is independent of $j$. These four derivatives are incompatible with zero full linearized metric even when every angular frequency is available. Axial phase rotations or translations of the initial tube give the same conclusion by changing coordinates.

There is also a finite-order consequence. Choose three noncollinear material points of the initial immersion. From their first point, the normalized difference of the first two, and the unit normal to the ordered triangle, construct an oriented orthonormal frame. For nearby immersions this is a real-analytic function of the three positions. Its proper rigid adjustment fixes the first point, puts the second on the initial oriented line and puts the third in the initial oriented plane. Distances between these material points may vary. An infinitesimal rigid field in this gauge is zero: translation at the first point is fixed, the second rules out rotations transverse to the initial line, and the third rules out rotation about that line. If a gauged exact family has its first nonconstant spatial $C^2$ Taylor term at order $j$, the coefficient of order $j$ in the three Gram identities is the zero-strain equation for that term. The theorem and the gauge force its coefficient to vanish. Hence a time-real-analytic path into spatial $C^2$ consists of rigid motions on its entire connected parameter interval, first locally by its convergent series and then by analytic continuation. More generally departure with a finite first nonrigid Taylor term is impossible.

The obstruction applies to derivatives in spatial $C^2$ at this base point. A merely continuous exact movie can have no such derivative, and a differentiable curve can depart with zero nonrigid velocity. The coercivity here is for the homogeneous linearized equations. Quantitative exclusion of a one-ppm nonlinear movie, nonlinear local isolation without a frequency bound, and a solution of the closed-body task all remain open.

[Original R1285 closed torus and four marks](R1285-a-closed-inner-loop-thickness-obstruction-and-a-revised-thick-torus-with-four-controlled-material-marks.md) · [R1536 finite-degree nonlinear local isolation](R1536-a-fixed-finite-angular-degree-cannot-carry-the-original-torus-flex.md)
