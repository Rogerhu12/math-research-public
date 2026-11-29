# R824. An exact odd-sector boundary kernel, two physical diameter rays and a finite-angle even-sector requirement

Keep the single radial metric, two complete flat rims, orientation, reflection and notation of R821. Thus \(r=r_i e^x,\ 0\le x\le L,\ e=\sqrt E,\ \eta=1/e,\ w=\sqrt{1-e^{-2}},\ H=w w_x\). The true shape matrix
\[
 S=\begin{pmatrix}a&y\\y&b\end{pmatrix}
\]
satisfies the two linear Codazzi equations \(b_x=a+e y_\phi,\ y_x=e a_\phi-y\) and the pointwise Gauss equation \(\det S=H\). The actual principal curvatures are the eigenvalues of \(S/r\). All shape entries vanish at both rigid rims. For reflection about \(\phi=0\), \(a,b\) are even in \(\phi\) and \(y\) is odd in \(\phi\). Throughout this note “even sector” and “odd sector” refer to **half-turn** parity under \(\phi\mapsto\phi+\pi\), a different operation which commutes with this reflection.

## The entire odd subsystem is one homogeneous linear problem

Set
\[
 P(x,\phi)=\tfrac12[S(x,\phi)+S(x,\phi+\pi)],\qquad
 Q(x,\phi)=\tfrac12[S(x,\phi)-S(x,\phi+\pi)].
\]
Each matrix satisfies both complete Codazzi equations and the true rim limits separately. For two symmetric \(2\times2\) matrices write \([P,Q]=P_{11}Q_{22}+P_{22}Q_{11}-2P_{12}Q_{12}\), the polarization of the determinant. Applying Gauss at the two opposite angular labels and adding or subtracting gives the exact equivalence
\[
 [P,Q]=0,\qquad \det P+\det Q=H.                                  \tag{1}
\]
There is no series expansion, size restriction or angular cutoff in this identity. The first equation is a homogeneous linear equation for the *entire* odd sector after the even matrix is fixed. Conversely, (1) with both Codazzi equations and rim conditions reconstructs the actual field by the complete periodic frame development in R821. If \(P\) is definite at a point, \([P,Q]=0\) implies \(\det Q\le0\). To see this, conjugate by the square root of \(|P|\); the resulting symmetric matrix for \(Q\) is traceless. In particular at a radius of strictly positive Gaussian curvature within an exact solution, both opposite matrices are definite of the same sign by continuity around the circle, so \(P\) is definite there and \(\det P\ge H\).

The R821 potential coordinates give each sector its own true clamped linear space. One may use \(m=w e^{q(x)}\) as the angular mean of \(b\) in the even sector, with bounded smooth \(q,q_x\) through both rims; the corresponding mean of \(a\) is \(m_x\). The full even Gauss equation in (1), **including its mean**, is then still charged. For all remaining modes use \(y=V_\phi,\ a_n=\eta(V_n'+V_n),\ b_n=\eta V_n+J_n,\ J_n'=e(c-n^2)V_n\) in the R821 cosine convention, \(c=\eta^2-\eta\eta_x\). The one exact cap moment on \(V_n\) and the indicated endpoint limits ensure the actual two rigid shore conditions. Even positive frequencies and odd positive frequencies have disjoint support and both can be infinite. A seed with just one matched odd low mode by itself gives no estimate of the odd problem for a finitely modified even field.

For a known odd kernel element \(Q_*\), (1) in the one-dimensional direction \(Q=tQ_*\) leaves
\[
 \det P-H+t^2\det Q_*=0.                                           \tag{2}
\]
If \(\det Q_*\) is nonzero in a chosen real \(L^2\) norm, its orthogonal projection fixes \(t^2=-\langle\det P-H,\det Q_*\rangle/\|\det Q_*\|^2\) when that number is nonnegative. One must still pay the complete orthogonal complementary residual in (2). More generally if \(Q=\sum t_j Q_j\) belongs to a known finite-dimensional odd kernel, \(\det Q=\frac12\sum_{j,k} t_jt_k[Q_j,Q_k]\). The even equation is linear in the positive semidefinite rank-one matrix \(t t^{\mathsf T}\); dropping its rank-one condition cannot produce a physical shape. The same formulas can be used with approximate kernels only if the actual linear odd residual is retained after scaling.

## Two opposing true meridians determine independent signed-angle constraints

Let \(A_0=\int_0^L e\,a(x,0)dx,\ A_\pi=\int_0^L e\,a(x,\pi)dx\). By reflection \(y=0\) on these two meridians. The outer-to-inner meridian frame is a plane rotation there, with angular rotation parameter \(\beta_+(x)=\int_L^x e a(s,0)ds\) on the first meridian, and \(\beta_-(x)=\int_L^x e a(s,\pi)ds\) on the second. In the outer world coordinate plane \((X,Z)\) the two radial unit tangents are
\[
 C_+(x)=(\cos\beta_+,\sin\beta_+),\qquad
 C_-(x)=(-\cos\beta_-,\sin\beta_-).
\]
On the *same rigid inner circle*, \(C_-(0)=-C_+(0)\). Therefore \(A_0+A_\pi=2\pi k\) for an integer \(k\), and the actual inner rotation about the fixed \(y\)-axis is \(R_y(\theta)\), with \(\theta=A_0\bmod 2\pi\). The integer is constant along a continuous path of these normalized frames starting at the rotational state; on such a path \(k=0\). For arbitrary candidates it has to be retained.

Let \(V^+\) and \(V^-\) be the half-turn-even and half-turn-odd parts of the mean-zero R821 potential. The actual decomposed constraints are
\[
 \pi k=\frac{A_0+A_\pi}{2}
       =\int_0^L V^+(x,0)\,dx-\int_0^L e_x(m-w)\,dx,\qquad
 A_0=\pi k+\frac{A_0-A_\pi}{2}=\pi k+\int_0^L V^-(x,0)\,dx.       \tag{3}
\]
Use \(e a=e m_x+V_x+V\), the clamped potentials at the rims, and \(\int e w_x=0\). In every winding branch \(|\sin\theta|=|\sin\int V^-(x,0)dx|\). A field with no odd part has parallel unoriented inner and outer planes. On the branch \(k=0\), when the even field already pays its condition, the *finite* signed tilt prescribes the linear functional \(\ell(V^-)=\int V^-(x,0)dx\). A kernel element with \(\ell=0\) cannot be scaled to reach a nonzero prescribed tilt. In particular for any original true matched infinitesimal height mode \(f_j(r)\cos(j\phi)\), R821 gives \(V_j=f_j'-f_j/r\), and \(\int V_jdx=[f_j/r]_{r_i}^{r_o}=0\). The real mixed mechanism must change the odd eigenfunction at the new even field.

The first equation in (3) can be imposed without changing \(m\) or either rim. Choose an even \(n\ge2\), a compact interval where \(d_n=e(c-n^2)\ne0\) and \(d_n'\) has one strict sign, and a nonnegative nonzero smooth compact bump \(J_n\). The correction \(V_n=J_n'/d_n\) has exact rim moment and \(\int V_n=\int d_n' J_n/d_n^2\ne0\). Its scalar multiple supplies precisely the desired even angle correction. Such an interval exists, for example, on any smooth piece where \(e_x\ne0\) by choosing an even \(n\) sufficiently large, since \(d_n'=(ec)'-n^2e_x\). The odd operator is then evaluated on the corrected even coefficients.

## The entire *positions* of the two diameter rays give a finite-amplitude constraint

Put \(p=(\beta_++\beta_-)/2,\ q=(\beta_+-\beta_-)/2\). The full physical centre displacements must agree when read from the two opposite rim points. Since \(F_x=r e C\) and the two rigid rim diameters have the actual ordered directions \(1\) and \(e^{-i\theta}\) in the complex \(X+iZ\) plane, this condition is exactly
\[
 \int_0^L r e\cos p(x)\,e^{i q(x)}\,dx
       =r_o-r_i e^{-i\theta}.                                      \tag{4}
\]
Indeed \(C_--C_+=-2\cos p\,(\cos q,\sin q)\), so integration of that difference from the outer circle gives precisely the two components of (4). A fit that pays just the two endpoint normals may still miss the real or imaginary part of (4). Conversely it gives equality of the two opposite registered *positions* when the two endpoint orientations already match. Periodicity and position elsewhere still use the complete angular equations.

Only the even field enters \(p\). The variable \(q\) is fixed entirely by the odd sector:
\[
 q(x)=V^-(x,0)+\int_L^x V^-(s,0)\,ds,\qquad
 \int_0^L r q(x)\,dx=r_i\int_0^L V^-(x,0)\,dx .                  \tag{5}
\]
For the latter identity differentiate \(r\int_L^x V^-(s,0)ds\) and use the actual endpoint radii. In particular (4) imposes the necessary even-sector test
\[
 \int_0^L r e|\cos p(x)|dx\ \ge\
 \sqrt{(r_o-r_i)^2+2r_o r_i(1-\cos\theta)} .                       \tag{6}
\]
At the unmodified rotational even state \(p=\arcsin w\), so the left side is exactly \(r_o-r_i\). No selection or scaling of an odd sector at that *unchanged even state* can yield the matching diameters for \(\theta\notin2\pi\mathbb Z\). With \(r_o=.22,r_i=.075,\ |\sin\theta|=.22\) the right side exceeds \(.1476\) even on the smaller positive-cosine branch: \(\cos\theta=\sqrt{1-.22^2}<.976\). The rotational value is \(.145\). Thus the even world meridians must provide a positive, measured change in this integral before a true odd kernel can give the selected macroscopic tilt. This total horizontal projection condition is different from a labelled single-material witness.

## An explicit first-harmonic transfer within the infinite odd equation

Use ordinary real cosine amplitudes for \(a,b\), sine amplitudes for \(y\), denoting them by \(a_n,b_n,y_n\). Define \(\delta a=a-w_x,\ \delta b=b-w,\ f=y^2-\delta a\,\delta b\). Exact Gauss reads \(w\delta a+w_x\delta b=f\). At \(n=1\) set \(V_1=-y_1,\ W=e w\) and \(U=b_1/e-V_1\). Direct use of Codazzi gives
\[
 U'=-W f_1,\qquad (r w b_1)'=r(f_1+W U),\qquad
 V_1=\frac{r w b_1}{rW}-U.                                        \tag{7}
\]
For the first identity start from \(b_1'=a_1-eV_1,\ V_1'=e a_1-V_1\) and use \(e_x/e=e^2w w_x\). The second follows by differentiating its left side and using \(w a_1+w_x b_1=f_1\). There is no high-frequency divisor in these identities. Use either true endpoint for the two integrals; on a full clamped solution both \(\int Wf_1=0\) and \(\int r(f_1+W U)=0\) follow. The quotient in (7) is taken only in the open annulus; genuine cap limits require the appropriate vanishing rate.

At finite amplitude the first odd equation at a given radius takes the particularly informative form
\[
 (b_0+b_2/2)a_1+(a_0+a_2/2)b_1-y_2y_1
   =-\tfrac12\sum_{j\ge2}(a_j b_{j+1}+a_{j+1}b_j-2y_jy_{j+1}).  \tag{8}
\]
The absolutely convergent convolution here is justified already by Cauchy–Schwarz for square summable angular coefficients. Given the other modes and \(b_0+b_2/2\ne0\), (8) and the two first-mode Codazzi relations are a genuine forced linear two-dimensional radial problem. The product of the actual second and third modes appears explicitly. Equation (8) does not replace the other odd equations or the even residual.

For a finite collection of complete clamped odd trial potentials on an independently fixed even field one can solve a useful constrained linear problem without accepting zero motion: minimize the norm of \([P,Q]\) and its angular derivative with \(\ell(Q)=\theta-\pi k\). All its residual columns are the complete real bilinear expressions. A nullspace vector contributes to the target only through its actual \(\ell\). After that solve one still evaluates the full even equation, (4), positive shape/graph bounds, and the actual closed Cartesian orbit against its true phase-zero metric. In particular a small constrained singular value at one even field, or a fitted positive-tolerance trial with a finite evaluated angular cutoff, does not by itself construct an exact tilted isometric shell.
