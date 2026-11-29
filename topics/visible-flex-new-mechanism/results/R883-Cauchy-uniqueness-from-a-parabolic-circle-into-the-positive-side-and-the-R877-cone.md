# R883. Cauchy uniqueness from a parabolic circle into the positive-curvature side and the obstruction at the R877 rotational cone

Let the fixed marked metric be \(dt^2+R(t)^2d\phi^2\) around a full circle, \(U=R'\), \(K=-U'/R\). Let \(F\) be a \(C^2\) isometric immersion, and prescribe on a full material circle the position and the transverse first derivative of one rotational immersion \(F_0=(R\cos\phi,R\sin\phi,Z)\), after a single Euclidean motion. Write \(v=\sqrt{1-U^2}>0\) at this circle. The sign of \(Z'=\pm v\) is fixed. Assume \(R\in C^2\), and \(K\) is \(C^1\) locally on the strictly positive side. Orient \(t\) from the prescribed circle into that side, with \(t=0\) at the circle. If \(K(0)=0\), suppose \(c=\sqrt K\) is increasing or nondecreasing on a short interval \(0<t<t_1\). A one-sided simple zero with \(K\) continuing \(C^1\) to the endpoint satisfies this hypothesis. Finite or infinite order of vanishing on its own is not a monotonicity condition.

Then \(F=F_0\) throughout the connected positive component reached from this side while \(v>0\). It suffices instead to start on a circle where \(K>0\), in either transverse direction. A full conical interval \(K=0,\ |U|<1\) also propagates the same prescribed rotation. All boundary data are at the original angular labels. The theorem tests the fixed rotational data at a particular circle. It does not presume these data for an arbitrary completion with the given outer hard rim.

## 1. Two conservation laws on a fixed period

Choose the unit normal making \(b_{\phi\phi}/R=v>0\) for the reference. The prescribed \(F,F_t\) give \(b_{\phi\phi}/R=v,\ b_{t\phi}=0\) for the actual immersion at the boundary, by angular differentiation. Uniformly for a short band \(\rho=b_{\phi\phi}/R>0\). Write \(p=-b_{t\phi}/R,\ Q=(p^2+K)/\rho\). The weak Codazzi laws and pointwise Gauss at this regularity are those of R875 §1. The orthonormal frame is \(C^1\) and its weak Maurer–Cartan identity follows by mollification. With \(z=\int_0^\phi \rho\,d\phi,\ a=1/\rho,\ b=p/\rho\), write
\[
 g=RU(b^2+K a^2),\qquad G=p(t,0)+\int_0^z g(t,\zeta)\,d\zeta .
\]
The \(C^1\) mass coordinate has period \(B(t)=\int_0^{2\pi}\rho\,d\phi>0\), and \(G(t,z+B)=G(t,z)+B'\). The conservation laws on the cover are
\[
 a_t+(Ga-b)_z=0,\qquad b_t+(Gb+Ka)_z=-2Ub/R .
\]

Let \(\Phi_t=G(t,\Phi)\), \(\Phi(0,y)=y\), and \(J=\Phi_y\). Since \(G_z=g\) is continuous bounded and \(G\) grows at most linearly, this flow exists on the cover, \(J_t=g(t,\Phi)J\), and \(0<j_-\le J\le j_+\) on compact time strips. Quasiperiodicity gives \(\Phi(t,y+B(0))=\Phi(t,y)+B(t)\). All subsequent functions are pulled back through this flow and live on one fixed \(y\)-circle. Testing the two conservation laws against the inverse flow gives
\[
 (Ja)_t=b_y,\qquad (Jb)_t=-(Ka)_y-2UJb/R .
\]
Both equalities are distributional. This proof uses \(J_t\), with no derivative of \(J\) in \(y\).

Put \(a_0=1/v\), \(g_0=RU K a_0^2\), and \(A=a-a_0\). The reference identity is \(a_0'=-g_0a_0\). For \(t>0\), set
\[
 Y=(cA,b)^T,\quad B_0=\begin{pmatrix}0&\partial_y\\-\partial_y&0\end{pmatrix},
 \quad P=\operatorname{diag}(1,0),\quad \omega=c'/c .
\]
On the fixed periodic circle \(B_0\) is selfadjoint on \(H^1\). Subtraction yields
\[
 JY_t=cB_0Y+J(\omega PY+VY),\qquad
 V=\begin{pmatrix}
 -g-a_0RU c^2(a+a_0)&-ca_0RU b\\
 0&-g-2U/R
 \end{pmatrix}.                                                     \tag{1}
\]
Here \(JY_t=(JY)_t-J_tY\). All entries of \(V\) stay bounded up to the parabolic initial circle. In particular there is only one term of size \(c'/c\).

## 2. Interior energy identities at \(C^2\) regularity

On a compact strictly positive time interval write \(l=J/c\). Both \(l,l^{-1}\) are bounded, \(l_t\) is bounded, and \(lY_t-B_0Y=l(\omega PY+VY)\). To see \(Y\in H^1_{\rm loc}\), mollify only in \(t\), leaving the full periodic angular variable in place. For a time kernel \(\eta_\epsilon\), the commutator \((lY_t)*\eta_\epsilon-l(Y*\eta_\epsilon)_t\) equals, up to sign, the integral of \(\partial_r[\eta_\epsilon(t-r)(l(r,y)-l(t,y))]\) against \(Y(r,y)-Y(t,y)\). Subtracting the latter constant in \(r\) is valid by compact support. The \(L^1(dr)\) norm of the differentiated kernel is bounded by \(\|l_t\|_\infty(\|\eta\|_1+\|u\eta'(u)\|_1)\). Uniform continuity therefore sends the commutator uniformly to zero on smaller strips. The regularized equation gives the angular first derivative of \(Y_\epsilon\) as a continuous function for each fixed \(\epsilon\).

For \(W=\chi(t)Y_\epsilon\) supported inside the strip, periodic integration by parts gives the exact identity
\[
 \iint l^{-1}|lW_t-B_0W|^2
 =\iint l|W_t|^2+l^{-1}|B_0W|^2 .
\]
The integrated cross term is the change of \(\int W\cdot B_0W\,dy\), which vanishes. This can also be checked by smoothing \(W\) in both variables after obtaining its first derivatives. The regularized equation uniformly bounds the left side, proving the claimed interior \(H^1\) regularity. Passing to the weak first derivatives in (1) now gives the equation almost everywhere.

Use \(\langle u,w\rangle=\int J u\cdot w\,dy\), \(H=\langle Y,Y\rangle\), \(S=J^{-1}B_0\), and \(D=\int Y\cdot B_0Y\,dy\). The latter has an absolutely continuous representative on compact interior time intervals with \(D'=2\int Y_t\cdot B_0Y\,dy\). To justify differentiation, smooth in \(t,y\) in local \(H^1\). Products of convergent \(L^2\) first derivatives converge in \(L^1\), so the differentiated identities pass against time tests. Likewise \(H'=2\langle Y,Y_t\rangle+\langle gY,Y\rangle\). The time dependence of \(J\) has dropped out of \(D\).

## 3. Bounding the angular frequency at the parabolic boundary

On any open interval where \(H>0\), put \(N=D/H\), \(\alpha=\langle PY,Y\rangle/H\), and \(L^2=\|(S-N)Y\|^2/H\). Selfadjointness gives \(\langle SY,Y\rangle=D\). The constant projections satisfy \(PB_0+B_0P=B_0\), whence \(2\langle SY,PY\rangle=D\). Substituting (1) in the two differentiated identities yields, almost everywhere,
\[
 \begin{aligned}
 H' &=2cNH+2\omega\langle PY,Y\rangle+
                   2\langle Y,VY\rangle+\langle gY,Y\rangle,\\
 N' &=2cL^2+\omega(1-2\alpha)N+
        2\langle(S-N)Y,VY\rangle/H-N\langle gY,Y\rangle/H .
 \end{aligned}                                                     \tag{2}
\]
Near the initial zero \(c>0,\ c'\ge0\). Since \(0\le\alpha\le1\), for \(N>0\) completing the square in \(L\) gives
\[
 N'\ge-(c'/c+C)N-C/c,\qquad (cN^+)'\ge-C(cN^++1).
\]
The second inequality holds almost everywhere also where \(N\le0\). Integrate it backwards from a fixed interior point of a component of \(H>0\). It gives a uniform upper bound for \(cN^+\) all the way to the component's left endpoint. If this endpoint is interior, \(c'/c\) is bounded there; the first equation of (2) implies \(H'\le C_1H\), incompatible with growth from zero. The same interior argument works with \(|c'|/c\) on intervals without monotonicity, taking the latter term in the bound for \(N^+\).

It remains to consider a component starting at \(0\). Boundary agreement and continuity imply \(A(t,\cdot)\to0\), \(b(t,\cdot)\to0\) uniformly, and \(H(t)\to0\). From (2) and the backward bound just obtained,
\[
 H'\le C_1H+2cc'\int J A^2\,dy .
\]
The integral on the right tends to zero. Integrating from a positive cutoff and sending the cutoff to zero gives \(H(t)=o(c(t)^2)\), since \(\int_0^t2cc'=c(t)^2\). On the other hand, \(\langle PY,Y\rangle\le H\) gives \(H'\le(C_1+2c'/c)H\). Thus for \(0<s<t\),
\[
 H(t)\le H(s)e^{C_1(t-s)}\,c(t)^2/c(s)^2 .
\]
Sending \(s\) to zero contradicts positivity. Consequently \(Y=0\) in a full boundary neighborhood. At a strictly positive initial circle the same backwards estimate from any putative positive component reaches its left interior endpoint directly. Equality continues through the connected region by compactness of the circle and \(v>0\). The first and second forms then equal the reference forms. The radial frame and position ordinary differential equations with their given initial values identify the actual marked immersion with the reference.

## 4. The actual zero cone and positive bridge

On a whole interval \(K=0\) the same fixed-period pullback gives \((Jb)_t=-2UJb/R\). From \(b=0\) at any one circle one gets \(b=0\) throughout the interval while \(\rho>0\); then \(g=0\), \(J=1\), and \((Ja)_t=0\). The reference has constant \(U,v\), so equality continues along the complete cone with its given frame, including both limiting circles.

Apply this observation when the full rotational position and transverse tangent at the cone end \(s_c=.43+B\) of the genuine R877 extended material are imposed (R878 §5). It forces the whole cone to \(s=.43\). Here \(U=-3/4,\ v=\sqrt7/4>0\). Write \(d=.15,\ m=-.75,\ x=(s-.28)/d\) on the cubic left transition. Its slope function is
\[
 U(x)=U_-+dA_-x+[3(m-U_-)-2dA_-]x^2+[2(U_--m)+dA_-]x^3 .
\]
It has \(U_x(1)=0,\ U_{xx}(1)=6(U_--m)+2dA_->0\) from the R877 bounds \(U_->1.49,\ |A_-|<.8\). The density \(K=-U_x/(dD)\) therefore has a simple zero and increases on moving a short distance inward from this end. Reversing the transverse material direction in §§1–3 changes the sign of \(U\) and of the prescribed transverse tangent consistently. In the original orientation the left bridge has \(A=U_s<0\) from the \(U=1\) crossing to the cone: explicitly \(U_x=(1-x)[6(m-U_-)x+dA_-(1-3x)]\), with the bracket affine, negative at \(x=1\), and negative at the downward crossing. The latter follows from strict decrease after the unique maximum when \(A_->0\); when \(A_-\le0\) the bracket is negative on \(0<x<1\). Thus no further parabolic circle intervenes. The positive-side theorem forces the rotational immersion up to the first \(U=1\) crossing. Its meridional curvature has magnitude \(|A|/\sqrt{1-U^2}\), which diverges there because \(A\ne0\). This prescribed entire Cauchy circle cannot extend as a \(C^2\) immersion across the bridge.

The previously measured strict same-angle chord slack and exterior ball clearance still hold on their original pieces. The present obstruction uses the complete rotational frame at the specified cone circle. A different periodic nonaxisymmetric Cauchy curve and transverse field, or a solve prescribing only the outer rigid boundary, remain separate cases. In particular R879 does not impose the excluded circle on either actual candidate.
