# A finite normal graph and an angular initial value problem for the full metric of a physical cap

On a compact regular annular chart let \(X(t,u)\) be a specified oriented immersion of class \(C^4\), with \(u\) of period \(2\pi\). Write \(g\) for its first fundamental form, \(N\) for its unit normal and \(b_{ij}=N\cdot X_{ij}\). The two coordinates of the circle registration below can be recovered from the computed position. This gives a scalar shape equation which uses the actual displaced shape to all orders. It is relevant when a pure change of the material angle on one frozen set of latitudes has left a large Schur defect, as in the [registered whole-cap computation](../notes/R938-the-actual-registered-normal-step-and-the-remaining-latitude-obstruction-on-the-complete-wide-sphere.md).

## The two undivided physical equations

Let \(Y=X+fN\), with \(f\) a real \(C^3\) function on the annulus. Assume \(I-fg^{-1}b\) is nonsingular there. Put
\[
 h=g-2fb+f^2bg^{-1}b,\qquad q=h_{tu}/h_{uu},\qquad s=h_{tt}-h_{tu}^2/h_{uu}.
\]
Then \(h\) is positive definite. The first fundamental form of \(Y\) is \(h+df\otimes df\). Denote its entries in the order \(tt,tu,uu\) by \(E,F,G\), and set \(V_\perp=Y_t-FY_u/G\). A prescribed rotational metric can be written in the form \(\lambda(t)^2dt^2+P(t)^2d\alpha^2\), with \(\lambda,P>0\). A radial twist alone can always be integrated into the choice of \(\alpha\), with any prescribed end lift accounted for separately.

**Claim.** With \(v=f_u\), the full two local metric requirements, allowing a degree-one angular registration, are
\[
 s+\frac{(f_t-qv)^2}{1+v^2/h_{uu}}=\lambda^2,\qquad
 V_\perp\cdot Y_{uu}=-kG,\quad k=P'/P. \tag{1}
\]
For a single-valued registration of degree one also impose \(P=(2\pi)^{-1}\int_0^{2\pi}\sqrt G\,du\) at one latitude. When the angular registrations are prescribed at both ends, impose their actual end values, with their specified winding if lifted.

Indeed, expanding the determinant of \(h+df\otimes df\) over its \(uu\) entry gives the first equality, namely \(|V_\perp|^2=\lambda^2\). For an orientation-preserving angular coordinate the remaining required differential is
\[
 d\alpha=\frac{\sqrt G}{P}\,du+\frac{F}{P\sqrt G}\,dt. \tag{2}
\]
At every position
\[
 \partial_t\sqrt G-\partial_u(F/\sqrt G)
   =-V_\perp\cdot Y_{uu}/\sqrt G .
\]
Thus the second equality in (1) is exactly closedness of (2). It preserves the initial period. Integration of (2) gives a longitude of positive angular derivative and period \(2\pi\), hence a global circle diffeomorphism on each latitude. Its additive constant is fixed at one end. Conversely the two rows of a pullback by this diffeomorphism give (1). This is the [fixed-annulus registration criterion](R937-a-global-closed-form-test-for-angular-registration-and-physical-shape-correction.md) evaluated on the finite displaced position.

## Elimination on a nonsingular branch

Consider a connected patch on which \(\lambda^2>s\). Choose one of the two signs \(\epsilon\); a differentiable solution cannot change this sign in the patch. At independent variables \((t,u,f,v;\lambda,k)\) set
\[
 V=qv+\epsilon\sqrt{(\lambda^2-s)(1+v^2/h_{uu})}.
\]
Compute \(Y_t=X_t+fN_t+VN\), \(Y_u=X_u+fN_u+vN\), \(F=Y_t\cdot Y_u,\ G=h_{uu}+v^2\) and \(V_\perp\) from these expressions. Then
\[
 d=V_\perp\cdot N=\frac{V-qv}{1+v^2/h_{uu}}\ne0,\quad
 W=\frac{-kG-V_\perp\cdot(X_{uu}+fN_{uu}+2vN_u)}{d}. \tag{3}
\]
All expressions in (3) are explicit functions of the independent variables. In particular \(W_k=-G/d\ne0\). Equations (1) become
\[
 f_t=V,\qquad f_u=v,\qquad v_u=W. \tag{4}
\]
The last two equations require just one two-dimensional ordinary differential equation along each real material circle. They retain all angular modes of the physical base through its coefficients.

Here is the compatibility needed to turn these independent angular problems into a solution on a band. Let
\[
 {\cal U}=\partial_u+v\partial_f+W\partial_v,\quad
 L={\cal U}V,\quad
 R=W_t+V W_f+L W_v-{\cal U}L, \tag{5}
\]
where \(W_t\) holds \((u,f,v,\lambda,k)\) fixed. On every regular solution, the two common time functions satisfy the entire set of scalar equalities
\[
 W_\lambda(t,u)\lambda'(t)+W_k(t,u)k'(t)=-R(t,u)
      \quad \text{for every }u. \tag{6}
\]
In (5) and (6), first differentiate the coefficient functions on their independent variables and then evaluate them on the angular solution. No derivatives of the unknown angular data enter \(R\). In particular for any two angles \(u_i\) with distinct \(W_\lambda/W_k\), their rows of (6) uniquely determine \((\lambda',k')\). The actual remaining rows and closure of \((f,v)\) after a turn give further tests. If all rows are collinear, (6) instead requires \(R/W_k\) to be constant along that latitude. This alternatives test applies to the actual chosen \(X,f,v,\lambda,k,\epsilon\).

Conversely choose \(C^1\) functions \(\lambda,k\), radial traces \(f_0(t),v_0(t)\) at \(u=0\), and solve \(f_u=v,\ v_u=W\). Suppose all solutions stay in the chosen regular branch, return to the two initial values after \(2\pi\), and satisfy (6) everywhere. Assume the initial traces obey \(f_0'=V_0,\ v_0'=L_0\). The solution depends differentiably on \(t\). Define \(a=f_t-V,\ b_*=v_t-L\). Differentiation of the angular ordinary differential equation gives
\[
 a_u=b_*,\qquad (b_*)_u=W_f a+W_v b_*+
                 R+W_\lambda\lambda'+W_k k'.
\]
Linear uniqueness from \((a,b_*)=(0,0)\) at \(u=0\) gives (4) on the entire band. Taking \(P'/P=k\) with the period initialization above and integrating (2) gives all three entries of the desired metric exactly. Continuity and the displayed equations supply \(C^2\) regularity of \(Y\) in this construction. Higher regularity follows when the data admit it. An imposed second mirror boundary requires the actual normal graph to satisfy the mirror traces there; it is not inferred by dropping the full-circle return.

## What this reduction permits for a closed cap

The system distinguishes changing a physical latitude by \(fN\) from moving its material angle by (2). It is local in the *geometric* choice of a normal graph and retains exact finite powers of \(f\) and its derivatives. The sign, both angular ODE end values, and any upper polar disk traces have to be compatible on the same surface. On \(\lambda^2=s\), (1) remains necessary and sufficient together with the period and registration conditions, but \(d=0\) and the angular initial value problem (3) cannot be used there. A true \(C^2\) clamp with \(f=df=0\) on an initially isometric collar is an important instance of this degeneracy. At a material pole regularity must be verified in an actual two-coordinate Cartesian disk chart. Different latitudes, graphs beyond a regular normal tube, and nonsmooth choices need their own treatment. No existence for a full closed wide-waist carrier or geometric tube bound is asserted by (3)–(6).