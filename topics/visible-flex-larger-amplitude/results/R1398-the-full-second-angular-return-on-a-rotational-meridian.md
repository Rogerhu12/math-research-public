# The full second angular return on a rotational meridian

Let a regular meridian segment have monotone Cartesian height $z$ with $dz/ds\ne0$, where $s$ is oriented meridian arclength. Write $X_0(z,q)=r(z)e_r(q)+ze_z$, $r>0$, and use the fixed material coordinates $(z,q)$ of the reference. Primes in this note denote $d/dz$, $e_\theta=\partial_q e_r$, and $v=r''/r$. The zeroth metric is $(1+r'^2)dz^2+r^2dq^2$. The formulas include $r'=0$. At a horizontal polar tangent or flat end use the actual regular limiting traces, or cut at interior circles and use their radii and derivative conventions when transferring the data.

Take an integer $k\ge2$ and a reflection-even single first harmonic of an isometric deformation through first order. In the moving cylindrical frame write
$$Y=-kB\cos(kq)e_r+B\sin(kq)e_\theta+Z\cos(kq)e_z.$$
Use the coefficient convention $X=X_0+\epsilon Y+\epsilon^2 U+o(\epsilon^2)$ in the spatial first derivatives. The angularly constant part of the second metric may also be designed. The conclusion below concerns its entire $j=2k$ component. A $q$-independent second metric contributes zero to this component. Other first harmonics, if present, have their respective quadratic cross terms.

**The second-order return.** The first equations are
$$rB'=-d r'B+kZ,\qquad Z'=kr'B',\qquad B''+d vB=0,\quad d=k^2-1.$$
Indeed $2X_{0,q}\cdot Y_q=0$ fixes the displayed radial coefficient of $Y$; the mixed and meridional rows give the first two equalities. Their derivative gives the third.

Write the whole $j$ part of $U$ as
$$P\cos(jq)e_r+Q\sin(jq)e_\theta+W\cos(jq)e_z.$$
Define
$$A=\frac{d^2B^2+k^2Z^2}{4r},\qquad D=\frac{d B'^2+Z'^2}{4},\qquad L=\frac{k}{2}(d BB'+ZZ').$$
The two independent Cauchy coordinates for this harmonic are $(Q,Q')$. They solve
$$ Q''+(4k^2-1)vQ=k^2v Z B'. \tag{1}$$
The other two physical components are recovered by
$$P=A-jQ,\qquad jW=rQ'+(j^2-1)r'Q-jr'A-L.\tag{2}$$

To verify the three Gram rows, differentiate the full cylindrical vectors including their angular frame. In particular $Y_q=(dB e_r-kZ e_z)\sin(kq)$. Its squared norm has $j$ cosine coefficient $-(d^2B^2+k^2Z^2)/2$. The $j$ cosine coefficient of $|Y_z|^2$ is $(d B'^2+Z'^2)/2$. The $j$ sine coefficient of $Y_z\cdot Y_q$ is $-k(dBB'+ZZ')/2$. Substitution into the exact quadratic Gram expansion gives, respectively,
$$ P+jQ=A,\qquad W'=jr'Q'-r'A'-D,\qquad rQ'=-(j^2-1)r'Q+jW+jr'A+L.$$
Differentiate the last row and use the preceding one:
$$r Q''+(j^2-1)r''Q=j r''A+L'-jD.$$
The two square-derivative terms in $L'$ cancel $jD$, so $L'-jD=k(dBB''+ZZ'')/2$. Now $B''=-dvB$ and $Z''=kr''B'-kd r'vB$. The $B^2$ terms cancel; the rest equals $k^2 r''Z B'$ by $kZ=rB'+d r'B$. This proves (1). Conversely solving (1) and using (2) reproduces the mixed and angular rows and, upon differentiating (2), the meridional row. These identities use no division by curvature or radial slope. If $U$ is defined as the second derivative, all displayed quadratic sources must be doubled.

**Two genuine end traces.** Let $z_-<z_+$ be two regular circles, let $T(z,t)$ be the homogeneous transfer matrix of (1), and set $f=k^2 vZB'$. The exact affine outgoing state is
$$ y_+=T(z_+,z_-)y_-+\int_{z_-}^{z_+}T(z_+,z)(0,f(z))^t\,dz,\qquad y=(Q,Q')^t.\tag{3}$$
End data in actual cylindrical components are first converted by (2) with each end's own $A,L,r,r'$, after using one common pose, phase, and increasing-$z$ convention. If a regular polar solve supplies an affine Cauchy line, transport the entire line. Its offset includes the quadratic response of that polar solve. A matched line direction alone omits that offset. With two fixed end states (3) requires two scalar equalities. For every homogeneous solution $\psi$ it equivalently gives
$$[\psi Q'-\psi'Q]_-^+=k^2\int_{z_-}^{z_+}\psi vZB'\,dz.\tag{4}$$
Two independent $\psi$ give the full fixed-state condition. If one incoming parameter varies along a genuine line and the outgoing line is given, one may take $\psi$ to span the outgoing direction there. When the transported incoming direction is transverse, (4) uniquely determines the incoming parameter. When these directions coincide, the offset equality in (4) is necessary and sufficient, and the homogeneous parameter remains free. Two independent inhomogeneous global interfaces or extra real position constraints must each be returned in their own variables.

**What radial design can buy.** In the threefold problem the distributed sixth-harmonic source is $9vZB'$. The local angular correction in (2) still costs $(64B^2+9Z^2)/(4r)$; it can enter through physical radial displacement or material tangential displacement. Equation (4) distinguishes that local cost from the accumulated return, which weights a signed product. A conical or cylindrical open subsegment with $r''=0$ introduces no distributed source. It still transports $(Q,Q')$ and has the end corrections (2). Placing curvature changes near zeros of $Z B'$ or where the weighted contributions cancel is an actual design criterion. Changing $r$ changes the first field and the adjoint too. The integral must be recomputed on that same meridian.

There is an exact cancellation on a symmetric subsegment: if $r(z_c+t)=r(z_c-t)$ and $B$ has either parity about $z_c$, the first equations make $Z$ and $B'$ have the same parity, and $vZB'$ is even. Every odd homogeneous adjoint $\psi$ has identically zero contribution in (4) between symmetric ends. In particular, for a symmetric two-ended linear boundary problem with reflection-related regular end conditions and a sole odd homogeneous kernel, the distributed even forcing has zero projection on that kernel. The actual affine end offsets also have to satisfy the reflection relation; this follows if they are derived from the same reflection-equivariant cap data and the same first mode. An even kernel, an independent end pose or noncongruent caps require their own checks.

These are exact identities for the reference and the first two orders. A bounded transfer for the higher harmonics, finite-amplitude static closure, a positive image change, diameter and the full normal tube still require one actual complete surface.

## Exact finite-amplitude Cartesian return and residual bound

On a reference sleeve use Cartesian meridian height $z$, $X_0=r(z)e_r(q)+ze_z$, $r>0$, and $v=r''/r$. Keep the same material coordinate on the candidate $X=X_0+Y$; $z$ need not equal its spatial height. This calculation makes no expansion in $Y$. Under threefold material shifts and one vertical reflection, write the cylindrical Fourier components of $Y$ at $j=3,6,\ldots$ as $P\cos(jq)e_r+Q\sin(jq)e_\theta+W\cos(jq)e_z$. Form $S_{ab}=Y_a\cdot Y_b$ using actual Cartesian derivatives (including derivatives of $e_r,e_\theta$), all harmonics and the zero modes. Use $[f]_{\cos j}=\pi^{-1}\int_0^{2\pi}f(q)\cos(jq)\,dq$ and the analogous sine coefficient. Put
$$A=-[S_{qq}]_{\cos j}/(2r),\quad D=[S_{zz}]_{\cos j}/2,\quad L=-[S_{zq}]_{\sin j},\quad T=Q'-L/r,\quad e=j^2-1.$$
For this harmonic the three actual nonconstant metric rows vanish precisely when
$$P+jQ=A,\quad jW=rT+er'Q-jr'A,\quad Q'=T+L/r,\quad T'=-evQ+jvA-jD/r+r'L/r^2.\tag{5}$$
The third equation defines $T$. Indeed $X_a\cdot X_b=X_{0,a}\cdot X_{0,b}+X_{0,a}\cdot Y_b+Y_a\cdot X_{0,b}+S_{ab}$ exactly. The three uncombined equations are $P+jQ=A$, $W'=jr'Q'-r'A'-D$, and $rQ'=-er'Q+jW+jr'A+L$. Substitution and one derivative of the mixed row give (5); differentiating its expression for $W$ proves the converse. No derivative of a quadratic source occurs in (5).

For each homogeneous solution $\psi''+ev\psi=0$ one obtains
$$[\psi T-\psi'Q]_-^+=\int_{z_-}^{z_+}[jv\psi A-j\psi D/r+(r'\psi/r^2-\psi'/r)L]\,dz.\tag{6}$$
On a single interval two independent $\psi$ give its complete end-state transport for these sources. For interior equivalence require (6) on all subintervals and impose the algebraic reconstruction, or solve (5) there. Use all nonzero harmonics. For the prescribed radial metric $g=E(z)dz^2+G(z)dq^2$ also impose $\langle X_z\cdot X_z\rangle=E$ and $\langle X_q\cdot X_q\rangle=G$. Reflection gives $\langle X_z\cdot X_q\rangle=0$. In a free design the means may instead define $E,G$, after which both complete functions must remain fixed during refinement. Without the reflection or threefold shift, retain the other quadratures and all harmonics permitted by the actual symmetry, and check the mean mixed term separately. A closed body still needs both true cap states in common materials, polar limits, and one compatible spatial pose.

For an actual world put $R_{ab}=X_a\cdot X_b-g_{ab}$ and $u=[R_{qq}]_{\cos j},\ b=[R_{zz}]_{\cos j},\ c=[R_{zq}]_{\sin j}$. Define $\mathcal E_\psi$ to be the left side of (6) minus its right side at the original $A,D,L,T$. The substitutions $A+u/(2r)$, $D-b/2$, $L+c$, $T-c/r$ give the exact identity
$$\mathcal E_\psi=[\psi c/r]_-^++\int[(j\psi/(2r))(vu+b)+(r'\psi/r^2-\psi'/r)c]\,dz.\tag{7}$$
A uniform bound $\|g^{-1/2}Rg^{-1/2}\|_{\rm op}\le\eta$ gives $|u|\le4\eta G/\pi$, $|b|\le4\eta E/\pi$, and $|c|\le4\eta\sqrt{EG}/\pi$. Thus $|\mathcal E_\psi|$ is at most $4\eta/\pi$ times
$$\sum_{z=z_-,z_+}|\psi|\sqrt{EG}/r+\int[(j|\psi|/(2r))(|v|G+E)+|r'\psi/r^2-\psi'/r|\sqrt{EG}]\,dz.$$
This prices an observed discrepancy against the full Gram norm of the actual world and permits signed contributions from different sleeves to be inspected. Recompute the sources after each world update. A finite set of tested integrals does not certify the pointwise error, and this integral formulation on its own supplies no convergence theorem for an iterative correction.

## Third-order resonance: the radial mean acts through normal displacement

Retain the first-order field and notation above, and put \(d=k^2-1\), \(\alpha=r'/r\), \(v=r''/r\). Suppose its regular endpoint line is resonant, so the same \(B\) is an admissible adjoint homogeneous solution. Change only the second-order angular mean by
\[
Y_{2,0}=\mathsf A(z)e_r+\mathsf W(z)e_z,
\]
where both functions are smooth and compactly supported in an interval with \(r>0\). The resulting change of the third-order, frequency-\(k\) Wronskian compatibility, in the orientation of the finite-amplitude formula above, is exactly
\[
\boxed{\quad
\Delta J=\int \mathcal K(z)\,[\mathsf A-r'\mathsf W]\,dz,\qquad
\mathcal K=\frac{2d}{r}\left[k^2vB^2-(B'-\alpha B)^2\right].
\quad}
\]
This formula measures the third-order coefficient. A different normalization or orientation of the endpoint row multiplies the entire identity by its corresponding scalar.

To verify it, the frequency-\(k\) terms generated by the cross product of the first variation and this mean have
\[
\mathcal A=0,\qquad
D=-kB'\mathsf A'+Z'\mathsf W',\qquad
L=-B'\mathsf A-dB\mathsf A'+kZ\mathsf W'.
\]
Here \(\mathcal A=-S_{qq}^{[k]}/(2r)\); it vanishes because \(Y_{1,q}=dB\sin(kq)e_r-kZ\sin(kq)e_z\), whereas \(Y_{2,0,q}=\mathsf A e_q\). Inserting these expressions into the exact integral identity with \(\psi=B\) gives
\[
\Delta J=\int(C_A\mathsf A'+C_0\mathsf A+C_W\mathsf W')\,dz,
\]
where
\[
C_A=\frac{(2d+1)BB'-d\alpha B^2}{r},\quad
C_0=\frac{B'^2-\alpha BB'}r,\quad
C_W=-B'^2-2d\alpha BB'+d\alpha^2B^2 .
\]
The relations \(B''=-dvB\), \(\alpha'=v-\alpha^2\),
\(kZ=rB'+dr'B\), and \(Z'=kr'B'\) imply
\[
C_0-C_A'=\mathcal K,\qquad C_W'=r'\mathcal K.
\]
Integration by parts has no endpoint terms and proves the boxed identity.

The reference unit normal is
\(N_0=(e_r-r'e_z)/\sqrt{1+r'^2}\). Thus the physical second-order normal displacement is
\(f=(\mathsf A-r'\mathsf W)/\sqrt{1+r'^2}\), and
\[
|\Delta J|\le \|f\|_\infty
\int_{\operatorname{supp} f}|\mathcal K|\sqrt{1+r'^2}\,dz.
\]
Whenever the denominator is nonzero, this gives the necessary minimum normal amplitude for canceling a specified third-order compatibility defect. A purely tangential mean, \(\mathsf A=r'\mathsf W\), has exactly zero effect. The bound permits comparing several wide normal controls with a single inefficient radial bump. It does not exclude compensation by other third-order inputs or higher finite-amplitude terms. Changing this angular mean also changes the radial metric at second order; the complete physical reference and all boundary data must use that changed metric in any proposed realization.
