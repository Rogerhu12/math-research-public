# An exact relative flex coordinate and a finite binomial square and dilogarithm for the complete order-$74$ source

Use the [two original order-$74$ tests, (1)–(4)](2026-12-07-three-exact-kronecker-functions-on-the-original-order-seventy-four-marks.md). Thus $E:y^2=x^3+1$, $\eta=dx/(2y)$, $D=d/\eta$, $Du=-x$, $V=\partial_u$, and $X$ as a subscript below is an original order-$74$ mark with coefficient $c_X=e_{X+(0,1)}$. We use $p=6l-1>7$, $C=C_p$, $R=D^{p-2}x$ on the special fibre and $K=-C^{-1}$. In particular $DR=C^{-1}$. Formulas on the relative family or with the divided differential operator are taken over the integral ring before reduction.

## The fixed affine curve to base order two

Consider $y^2=x^3+tx+1$ with the actual flex $(r,s)$ deforming $(0,1)$, and put $m=(3r^2+t)/(2s)$, $z=x-r$, $b=s+mz$. Its tangent has triple contact, so $y^2-b^2=z^3$. The canonical extension coordinate at the flex is $-m/3$ by its doubling law. With $T=(y-b)/(y+b)$,
$$
                    f_t=\tfrac16D_t\log T=s/z+m/3 .
$$
For the computation use $r=t^2/12+O(t^3)$, $s=1+O(t^3)$ and $m=t/2+O(t^3)$ from the flex equations. In the affine coordinate ring modulo $t^3$, make the actual change of variables
$$
              x_0=z/b^{2/3},\qquad y_0=y/b,\qquad a=t/6 .
$$
The root of $b$ with constant coefficient $1$ is defined by its binomial polynomial. Thus $y_0^2=x_0^3+1$ exactly in that ring, and $T=(y_0-1)/(y_0+1)$. The change is invertible since it is the identity modulo $t$. With $\eta_0=dx_0/(2y_0)$ one has $\eta_0=x_0 f_t\eta_t$, as follows by differentiating $x_0$ along the fibre. Inverting $x_0=z(1+mz)^{-2/3}$ through $m^2$ gives $z=x_0+2m x_0^2/3+m^2 x_0^3/3$. Consequently
$$
       \eta_t=(1+a x_0)\eta_0,\qquad
       D_t=(1+a x_0)^{-1}D,\qquad
       f_t=(1+a x_0)^{-1}g,\quad g=1/x_0 .                       \tag{1}
$$
This is an affine trivialization; the second-kind differential $x_0\eta_0$ has a pole at $O$. Below $x,y$ without a subscript denote the fixed coordinates $x_0,y_0$ in (1).

The marking also moves. In this affine trivialization its displacement in the fixed elliptic logarithm is $a a_X-a^2 x_Xa_X$ modulo $a^3$, where $a_X$ is the canonical extension coordinate. Indeed $x_0=x_{\rm old}-t x_{\rm old}^2/3+t^2(5x_{\rm old}^3/36-1/12)$ and the [marked derivatives (13)–(15)](2026-12-07-a-divided-eisenstein-form-and-two-invariant-operators-on-one-fixed-deformation.md) give $x_0'(X)=y_X a_X/3$ and $x_0''(X)=x_X^2 a_X^2/6-x_X y_Xa_X/9$. Use $Dx=2y$ and $D^2x=6x^2$; here $y_X\ne0$.

On the fixed extension write $\Psi F(P,u)=F((P,u)+e)$ with formal horizontal log displacement $e$ defined by $e=a\,u((P,u)+e)$. Thus $e=au-a^2xu$, and scalar evaluation of $\Psi$ at $X$ is exactly evaluation at the moving mark above. Implicit differentiation gives $1+De=(1+a x(P+e))^{-1}$ and $Ve=a(1+De)$. In particular $\Psi D_tF=D\Psi F$ and $V\Psi F=aD\Psi F$ for a scalar $F$ from (1). With the original integral Hasse lift $H_*(t)=\kappa a\bmod a^3$, put $L_t=(D_t^p-H_*D_t)/p$ and $\widehat L=(D^p-\kappa V)/p$. The preceding identities give $\Psi L_tF=\widehat L\Psi F$, and the same equality holds on applying the operators a second time because $L_tF$ is scalar. All equalities take place coefficientwise in characteristic zero through degree two. Finally direct expansion gives $\Psi f_t=g+aD(ug)+a^2D^2(u^2g)/2$. Therefore the actual quadratic coefficient of the complete scalar operator on each moving mark is
$$
       [a^2]\big(L_t^2D_t^{p-3} f_t\big)(X(t))
              =\tfrac12\big(\widehat L^2D^{p-1}(u^2/x)\big)(X,a_X).
                                                                        \tag{2}
$$
The conversion back to the normalized $h_{3,j}$ uses the factors in the linked original test and the complete marked sum. The next computation gives the entire input to the two divided operators in (2).

## Compact Laurent formulas on the flex quotient

Work now in characteristic $p$ on the fixed curve and let
$$
 N=(p-2)/3,\qquad
 T=(y-1)/(y+1),\qquad P(T)=4^{-N}T^{-N}(1-T)^{2N}=x^{2-p}.
$$
Here $x^3=4T/(1-T)^2$ and $DT=6T/x$. Write $P=\sum a_nT^n$. Its constant is $K$: by the central coefficient this is $(-1)^N4^{-N}\binom{2N}{N}$ modulo $p$, or by the residue argument below. Define two Laurent polynomials of support $[-N,N]$,
$$
                  I(T)=\sum_{n\ne0}a_n T^n/n,\qquad
                  J(T)=\sum_{n\ne0}a_n T^n/n^2 .
$$
Every denominator is invertible; $I(1/T)=-I(T)$, $J(1/T)=J(T)$.

The complete function occurring on the right of (2), before applying the two divided operators, is
$$
 \boxed{\displaystyle
 D^{p-1}(u^2/x)=
       -x^p\big(u/x^p+I(T)/6\big)^2
       -\frac{K x^p}{18}\big(J(T)-J(1)\big).}                      \tag{3}
$$
To prove this, $g\eta=d\log T/6$ gives $C_{\rm Cart}(g\eta)=g\eta$ for the Cartier operator, so $D^{p-1}g=-g^p$ by the invariant differential frame on this supersingular curve. Since $D^p=KV$ on the fixed vector extension, write
$$
 D^{p-1}(ug)=-ug^p+V_1,\qquad
 D^{p-1}(u^2g)=-u^2g^p+2uV_1+V_0 .
$$
Applying $D$ gives $DV_1=K/x-x^{1-p}$ and $DV_0=2xV_1$, with $V_1,V_0$ scalar. Both have poles only at the flexes $\pm(0,1)$ and are regular at $O$. For $V_1$, the potentially order-$p$ term at a flex is precisely the separated $-ug^p$, by Leibniz' rule. The same reasoning using the terms with at least one derivative of $u$ bounds the scalar $V_0$ strictly below $p$ at each flex. At $O$ use the regular extension coordinate $u-(-x/y)^{-1}$: $ug$ and $u^2g$ are regular in this frame and the invariant derivation there is regular. Moreover $V_1$ is odd, regular at $O$ and zero there, so $uV_1$ is regular as well.

Let $\partial=T\,d/dT$. Then $6\partial V_1=K-P(T)$. Equivalently this equality of differentials follows directly even before choosing the scalar primitive. Its residues give $K=a_0$, and $V_1=-I/6$. For uniqueness the candidate has pole order at most $3N=p-2$ on the elliptic curve, and the difference is an everywhere-regular $p$th power since both inputs have pole order $<p$ at the two flexes. Oddness kills its constant. Write $V_0=x^p U$. The second equation becomes $3\partial U=P V_1$, and a particular solution is
$$
                U=-I^2/36-K(J(T)-J(1))/18 .
$$
The largest exponent one needs here is $2N<p$. This solution is zero at $T=1$ and its derivative has order at least $2N+1$ there, since $P$ has order $2N$ and $V_1(1)=0$. Thus $x^pU$ is regular at $O$ (indeed the order in $T-1$ is at least $2N+2$: the Laurent polynomial has denominator $T^{2N}$, and a possible undetected term of order $p$ cannot lower this bound). At a flex its pole order is at most $6N-p=p-4$. The remaining everywhere-regular $p$th-power difference is constant and is zero by the nontrivial cubic-unit character of $V_0$ and $x^pU$. This proves (3).

The constant $J(1)$ itself equals $-K\sum_{i=1}^N i^{-2}$. Indeed
$\sum_{n=-N}^N a_n/(s+n)=K s^{-1}\prod_{i=1}^N(1-s^2/i^2)^{-1}$
by partial fractions. Compare the coefficients of $s$. This identifies the constant used in the original normalization. The values $J(T_X)$, the square and both divided operators in (2) still occur on every marked point.

## Relative scalar reduction before the marked transport

The scalar reduction can also be checked entirely on (1). One has
$$
 C_{\rm Cart}(Rg\eta)=0,\qquad C_{\rm Cart}(R^2g\eta)=b_p\eta
$$
for some scalar $b_p\in\mathbf F_p$. Indeed $R$ vanishes at the two flexes, and $g$ has only simple poles there. At $O$ the pole of $Rg$ has order $p-2$, and the possible residue vanishes. For $R^2g$ the possible double pole after Cartier would use the exponent $-p-1$ before it, excluded by the cubic-unit action (the leading term of $R$ is $Y^{-p}$ and $g$ has exponent $2\bmod6$). Again the residue vanishes. The remaining holomorphic term for the first expression is excluded by its character. Apply the invariant Cartier formula and $DR=C^{-1}$ first to $Rg$ and then $R^2g$ to obtain
$$
 D^{p-2}g=-CRg^p,\qquad
 D^{p-3}g=-C^2(R^2g^p+b_p^p)/2.                                  \tag{4}
$$
In particular modulo a constant the latter is the marked Atiyah substitution of $-C^2u^2/(2x)$.

The relative frame in (1) gives $D(D_t^{p-2}f_t)=-g^p+a(Kg-xg^p)$ by the relative Cartier formula, since $f_t\eta_t=d\log T/6$ and the relative Frobenius target is independent of $a$ through degree two. It follows that
$$
 D_t^{p-2} f_t=-C R g^p+a V_1,\qquad
 D_t^{p-3} f_t=-C^2R^2g^p/2+a U_1+a^2 V_0/2+\text{base constants},   \tag{5}
$$
where $U_1$ is the scalar coefficient of $D^{p-2}(ug)=-C u Rg^p+U_1$; differentiation gives $D U_1=V_1-CxRg^p$. The displayed primitives are determined up to base constants: the poles at both flexes are $<p$, and each coefficient before base degree three has pole at $O$ of order $<2p$. For the latter bound expand (1): each of the at most two factors $ax$ beyond the ordinary iterates adds at most two to the pole bound, while each $D$ adds at most one. Any $p$th-power difference therefore has root with at most a simple pole at $O$ and no other poles, hence is constant. The first line is odd and has no such constant. Equations (2)–(5) retain the mark transport and the two divided operators. They do not determine the horizontal nonvanishing of either native readout.