# Polynomial reduction of the physical first and cubic conditions when flat conical lengths vary

Take a rotational reference in the dimensionless canonical coordinate of [the inverse construction](R938-a-functional-inverse-construction-of-closed-inputs-with-an-exact-waist-mode.md). Its potential \(q(s)\) is continuous, zero on an initial cylindrical waist collar, and identically 1 on a genuine spherical tail. The same construction applies to an existing round-ended material by first rescaling its pole radius to one. Select finitely many fixed cuts where \(q=0\). Insert intervals of the same zero potential, of individually adjustable canonical lengths \(L_i\). A positive original zero interval may instead be shortened, up to its original length. Adjacent curved portions retain their original potential as a function of translated canonical distance. Continuity is enough for a \(C^2\) physical meridian. For a \(C^\infty\) result take the cuts inside open zero intervals of a smooth profile.

Write \(Y''=qY,\ (Y,Y')(0)=(1,0)\), and \(D_0=Y^2-Y'^2\) at the start of the constant tail. We use only the domain where \(Y>0\) throughout the cap and \(Y>|Y'|\) on entering the tail. Then \(D_0=\chi^2>0\). The reconstructed true embedded reference has waist radius one before scaling, radii \(p=1/Y\), and \(z'=\chi/Y^2\); it is rescaled by its own \(\chi\) for the following unit-sphere shape calculation. Its original initial reach and diameter are tested separately by the explicit true-meridian formulas in the inverse result. In particular \(D_0\) here is a squared tail normalization, rather than the spatial diameter.

For each integer \(j\ge2\), let \(H_j=j(h_j+g_j)\) at the actual spherical seam, where the homogeneous cosine/sine coefficients satisfy
\[
 h_j'=j g_j,\qquad g_j'=j q h_j,\qquad (h_j,g_j)(0)=(1,0).
\]
Each \(H_j\) is a polynomial of degree at most one in each \(L_i\). There is a polynomial \(N(\boldsymbol L)\), of degree at most ten in each variable, such that the complete true cubic obstruction on \(H_2=0,\ H_4\ne0\) is
\[
 I_3(\boldsymbol L)=\frac{N(\boldsymbol L)}{D_0(\boldsymbol L)^2 H_4(\boldsymbol L)} .
\]
If the original first mode is regular and its sine coefficient vanishes at **every** selected cut, the first mode remains regular for all admissible lengths and the degree bound for \(N\) improves to six in each variable. An internal open zone \(w=0\) in the inverse exact-first class provides such a cut. A cut inside the initial flat waist alone leaves every transfer from its waist vectors unchanged and supplies no control.

## Homogeneous trace and quadratic closure

Propagation on the inserted \(i\)-th interval has the exact shear
\[
 (Y,V)\mapsto(Y+L_i V,V),\qquad
 (h_j,g_j)\mapsto(h_j+j L_i g_j,g_j).
\]
On each intervening old block its fixed linear transfer multiplies this state. This proves the multiaffine assertion, and shows that \(D_0\) has degree at most two in each variable. At a relative point \(0\le r\le1\) of a variable interval use \(rL_i\) in the shear.

Write \(a=h_2,\ b=g_2,\ S=(D_0+V^2)/D_0,\ T=YV/D_0\); in the finite equations \(S=\sigma^{-2}\) and \(T=CS\). The time coefficients are ordinary powers, without factorials. The first harmonic is \(a\cos2u,b\sin2u\). Direct Fourier expansion gives
\[
 W_{20}=\tfrac12 S(b^2+qa^2),\qquad
 W_{24}=\tfrac12 S(qa^2-b^2).
\]
The fixed mean at second order is exactly
\[
 A_{20}=\frac{Y^2 b^2+V^2a^2-4YVab}{12D_0}.
\]
It is zero at the waist. Differentiating the displayed numerator with \(Y'=V,\ V'=qY,\ a'=2b,\ b'=2qa\) gives \(-6YV(b^2+qa^2)\), the prescribed quadratic mean equation. The fourth harmonic obeys
\[
 A_{24}'=4B_{24}-\tfrac12 T(qa^2-b^2),\qquad
 B_{24}'=4q A_{24}-2S(qa^2-b^2).
\]
Let \((P,G)\) solve this forced system from zero waist data and use \((h_4,g_4)\) for its homogeneous solution. The regular sphere has \(b=-a\), so \(W_{24}=0\) there. Its regular frequency-four equation requires \(B_{24}=-A_{24}\). Consequently the physical waist correction is \(c=-4(P+G)_{\rm seam}/H_4\), and \((A_{24},B_{24})=(P,G)+c(h_4,g_4)\). The mean tends to zero at the regular pole by its closed formula.

## A closed algebraic formula for the actual spherical tail

On the old annulus the frequency-two cubic Wronskian density from [the cubic compatibility theorem](R938-quadratic-closure-and-the-cubic-resonance-at-a-regular-waist-mode.md), in these units, is
\[
 (4aS-2bT)
 \left[b B_{24}+2qa(A_{20}+A_{24}/2)-a(W_{20}+W_{24}/2)\right].       \tag{1}
\]
The same density applies on the whole sphere in canonical distance. Let \(u=(Y+V)_{\rm seam}/2,\ v=(Y-V)_{\rm seam}/2\), so \(D_0=4uv\). Put \(A=a_{\rm seam},\ B=(A_{24})_{\rm seam}\). In the true spherical tail let \(t=e^{-2(s-s_{\rm seam})}\). Then \(Y=u/\sqrt t+v\sqrt t,\ V=u/\sqrt t-v\sqrt t,\ a=At,\ b=-At,\ A_{24}=Bt^2,\ B_{24}=-Bt^2\). The two factors in (1) are
\[
 \frac A{D_0}(6u^2+8uv t+2v^2t^2),\qquad
 A\left[(2B-2A^2uv/D_0)t^3-\frac{4A^2v^2}{3D_0}t^4\right].
\]
Indeed \(W_{24}=0,\ W_{20}=S a^2\), and \(2A_{20}-S a^2=-A^2[2uvt^2+(4/3)v^2t^3]/D_0\). The full physical pole contribution therefore equals
\[
 I_{\rm disk}=\frac{A^2}{2D_0}
 \sum_{i=0}^2 d_i\left[\frac{2B-2A^2uv/D_0}{i+3}
 -\frac{4A^2v^2}{3D_0(i+4)}\right],\qquad (d_0,d_1,d_2)=(6u^2,8uv,2v^2).  \tag{2}
\]
This integral includes the actual regular polar fields. It only uses the auxiliary continuation \(b=-a,\ B_{24}=-A_{24}\) off the locus \(H_2=0\) to define a polynomial extension for interpolation. Off that locus this continuation can jump at the seam and has no interpretation as a global first jet.

## Degree and recovery of every cubic root on the physical branch

Fix all lengths except one, denoted \(L\). All homogeneous pairs and \((Y,V)\) are affine in \(L\) at corresponding points. On original blocks, multiplying the quadratic forcing by \(D_0\) gives degree at most four. On the variable interval its inlet \((a_i,b_i,Y_i,V_i)\) does not depend on \(L\), \(b_i,V_i\) are constant along it, and \(q=0\). The incoming \(D_0(P,G)\) has degree at most two, because before this cut the only dependence is through \(D_0\). There \(D_0G'\) is constant in distance with coefficient of degree at most two in \(L\); \(D_0P'=4D_0G+(Y_i+sV_i)V_i b_i^2/2\). Integration out to \(s=rL\) gives degree at most three for \(D_0G\) and four for \(D_0P\). Fixed downstream transfers and fixed-distance forcing keep both degrees at most four, including downstream adjustable segments whose lengths are held fixed in this degree count. Thus \(D_0 H_4(A_{24},B_{24})\) has degree at most five everywhere. \(D_0 H_4 A_{20}\) and \(D_0 H_4 W_{2j}\) have the same bound.

In (1), \(D_0(4aS-2bT)\) has degree at most three and \(D_0 H_4\) times the second factor has degree at most six. On fixed blocks the integral of the cleared density has degree at most nine; on the variable block use \(s=rL\) with \(ds=L\,dr\) to obtain degree at most ten. In (2) the displayed denominator clears with \(D_0^2 H_4\); the highest possible degree is nine using \(A,Y,V\) affine and \(D_0H_4 B\) of degree at most five. The claimed polynomial thus exists even if \(H_4\) has zeros. Its applications to cubic closure must require \(D_0>0,\ H_2=0,\ H_4\ne0\). These same arguments with signed increments follow by representing the full cone length as its original positive length plus the increment.

If every selected cut has \(b_i=0\), the true pair \((a,b)\) is independent of all lengths on the labelled old blocks, and the inserted intervals have \(b=q=0\). Both quadratic forcings vanish there. The pair \(D_0(P,G)\) now has degree at most two before our cut and at most three after its single shear. Consequently \(D_0H_4(A_{24},B_{24})\) has degree at most four; the cleared mean and quadratic forcings satisfy the same bound. The first factor in (1) cleared by \(D_0\) has degree at most two and the second cleared by \(D_0H_4\) has degree at most four. It vanishes identically on the entire variable block, including any transported nonzero second harmonic, since every term includes \(q,b\), or a quadratic forcing. The integral thus has degree at most six, as does the cleared polar expression (2).

With two general cuts \(H_2=\alpha+\beta L_1+\gamma L_2+\delta L_1L_2\); each first-resonant pair with nonzero denominator has \(L_2=-(\alpha+\beta L_1)/(\gamma+\delta L_1)\). The vanished-denominator cases are found directly from the two affine factors. For interior stationary-first cuts, a single interval of the new metric gives at most six cubic roots counted with multiplicity unless \(N\) vanishes identically. The coefficients are computable from the fixed-block integrals above or by exact polynomial interpolation, with an independent physical evaluation at each proposed root. Floating-point interpolation by itself cannot certify that every root was found. These reductions guide material selection for the higher-order or nonlinear full-cap equations. They provide no general cubic sign, finite bending, or macroscopic amplitude.
