# A complete polar frame on the fifty-first paired sphere

The original material position, its construction map, the comparison map and the comparison metric are four different data. In the actual paired state `2350418e44d24431dedd0b1ea5a4f7142d0d69258c262f4ee65879724e13f7ce` the construction retains the original map and the comparison carries all 84 additional layers. The underlying world and comparison tensors are members of artifact `16254266334` from run `48231662050`. The original independent 1,098,768-point test gives a maximum ordinary relative Gram error of about 0.121988 and $r\max|\kappa|=1.002406$. The input has a finite focal violation.

## Polar coordinates of the complete comparison

Write the rotational target in a Euclidean polar orthonormal basis as $[a,b;b,c]$, with $a,b,c$ functions of the squared radius. At positive radius $r_q$ use $u=\theta+\psi(r_q)$ and arclength $l$, where

$$
\psi'=\frac{b}{r_q c},\qquad l'=\sqrt{a-b^2/c},\qquad f=r_q\sqrt c.
$$

Completing the square gives the entire metric $dl^2+f(l)^2du^2$. Set the angular integration constant at the actual Cauchy boundary. Invert the entire comparison map to evaluate the original world at the same point. Both inverse derivative orders follow from differentiating the identity between material and comparison coordinates. At the true polar point use its Cartesian jets. Run `48240224176`, job `148085205984`, trigger `8171d532fc4cc6386310983fc2a95f69b550c881`, restored the original seven inputs and produced artifact `16253693042`, 22,610,255 bytes, SHA256 `b17711192f8e37fa0f1e39a8dfcebb3906141ef625de0a1fb031f390ed541239`. The three grids have 99×96, 141×192 and 195×256 points. Inverse residuals were below $2.0\,10^{-13}$, and the two ordinary Gram spectra computed before and after the change of coordinates differed by less than $2.7\,10^{-12}$. The boundary lies at $r_q=0.9893903300524457$, $l=5.834692279634895$ and construction depth 0.02.

## A relative development that contains the complete parent

Let $a_0=|X_l|$, $V=X_l/a_0$, $c_0=X_u\cdot V$, $d_0=|X_u-c_0V|>0$, $T=(X_u-c_0V)/d_0$, and $N=T\times V$. Define $b_0=X_{ll}\cdot T/a_0$, $n_0=-X_{ll}\cdot N/a_0$ and $m_0=-(X_{ul}\cdot N+c_0 n_0)/d_0$. The orthogonal frame $R_0=(T,V,N)$ obeys $R_0'=R_0B_0$, where the upper entries of the skew matrix $B_0$ are $(b_0,m_0,n_0)$. These identities follow by differentiating the unit tangents and resolving $X_{ul}$ in the moving frame. The measured frame identity has maximum error below $5.2\,10^{-12}$. On the finest grid $\max|a_0-1|=0.06242$ and $\max|b_0|=1.49895$ to the digits shown.

For hypothetical new speed $a_0+v$ and skew control $B_0+H$, solve from either end

$$
 C'=C R_0 H R_0^\top,\qquad
 (\delta X)'=(C-I)a_0V+vCV .
$$

Set $C=I$, $\delta X=0$ at each anchored end. If an immersed $C^2$ annulus has the same end positions and frames, its four controls recover that annulus from each end by ordinary differential equation uniqueness. This assertion uses its actual immersion to supply the controls. It does not prove that prescribed arbitrary controls close. For arbitrary finite trial controls the implemented shape blends the two actual position differences with a quintic cutoff that has two vanishing derivatives at both ends. For this experiment the displacement is one finite trigonometric polynomial in $u$ and one piecewise quintic Hermite interpolation of the shared position, first radial derivative and second radial derivative in $l$. Its derivative slots on the independent grids all come from that same function. The correction vanishes with its first two derivatives at the inner radial grid boundary and extends by zero in the remaining small polar disk. A separate analytic perturbation there and throughout the inner cap is $l(1-l^2/L^2)_+^4 (\cos u,\sin u)S$, where $S$ is a free two-by-three physical tangent matrix and $L=1.55$. Smoothness at the pole follows from the rotational comparison metric's smooth polar Cartesian expression, with $l/r_q$ and $\psi$ smooth in $r_q^2$ near zero. The center of the true comparison fan is the original material point $(-0.0001604385,0.0018879600)$, with eigenvalues $(0.9043365235,1.0812227582)$. If that first jet and the comparison chart were fixed, arbitrary scalar rescaling of the target at the pole would still leave an ordinary relative error of at least $(1.0812227582-0.9043365235)/(1.0812227582+0.9043365235)>0.089$. The physical tangent matrix releases this restriction.

## Same-function numerical result

The solver in run `48240881871`, job `148087359383`, trigger `91a3cab40fd2d3cf227bf600288fec8d2c89a977`, tested 22 optimizer iterations and additional actual damped positions. The zero input recovered all original world position jets bit-for-bit. A full adjoint check against centered differences at nonzero coefficients had absolute error $2.03\,10^{-13}$ at step $10^{-5}$. Interpolation on its defining grid recovered all six slots within $5.23\,10^{-12}$. The only accepted displacement reduced the reference objective from 0.0092392620 to 0.0092033786. At the independent 195×256 points the relative peak changed from 0.12166353 to 0.12148037, $r\max|\kappa|$ from 0.99915228 to 0.99911187, and the positive-flow support remained above 0.093019. The true pole eigenvalues became $(0.90471952,1.08092008)$. Artifact `16253238988`, 1,623,571 bytes, SHA256 `08b44e291844b0b97bb59c2301ff7689f9f16e140548e41298d98acf945c374c`, holds the accepted physical coefficients and the defining position traces. The original million-point focal failure calls for an independent check at its true material feet. The result leaves the whole reach, the one-ppm common metric and frozen-target refinement open.

## Recheck at the original active feet

The first three-grid relative step violated the original 27,096 saved feet in 48241514750/J148089466037. Relative Gram went from .12198827 to .12200848 and scaled maximum curvature from 1.00240594 to 1.00250936. The subsequent independent bank stopped at an empty selection of the upstream primitive, so it supplies no final full-bank bound. The full-stress attempt on that same 51/84 parent, 48245657755/J148103366840, artifact 16255998779/3299 B/SHA d9b2428d6d836cb086a6663dc96e91017692d27f1a8fa9f64ae7e72b1eddccd0, passed its independent relative-displacement derivative check at 3.1e-12 and accepted zero steps. Both results preserve the actual 51/84 parent.
