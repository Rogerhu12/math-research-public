# A global order-$p$ differential operator for the two Frobenius roots of the inert kernel

Use the notation of the [special-fiber primitive](2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md) and the [original four coefficients](2026-12-07-four-native-coefficients-for-the-inert-plus-quadratic-term.md). The good prime $p\ge5$ is inert, $q=p^2$, $M=q-1$, and the $j=1728$ or $0$ curve is in its short model with $\omega=dx/(2y)$. Write $D=d/\omega$ and $Y$ for the reduced strict Lubin–Tate coordinate, so $\omega=dY$. The odd primitive $S=S_p$ has $dS=\omega$ and unique pole $pO$ with leading coefficient $c=C_p\in\mathbf F_p^\times$. Write $R$ for the primitive with poles on the two or three marked points of $E[2]$, and $d$ for their number.

For $m\ge2$ let $F_m$ have unique polar part $Y^{-m}$ at $O$ and constant Laurent coefficient zero. Riemann–Roch gives existence: the only obstruction to a prescribed principal part on a genus-one curve is the sum of residues after multiplication by $\omega$, and here the residue is zero. Uniqueness follows after prescribing the constant. Thus $F_{pm}=F_m^p$ for $m\ge2$. When $p\nmid m$, $DF_m=-mF_{m+1}$ up to a constant, which is zero if $\mu_w$ gives the two functions a nontrivial character. In particular $F_2=x$, $F_3=-y$ in both models. Put
$$
 K=\sum_{l\in\{2p+1,p+2,3,2\}} b_l F_{l M+1},
 \qquad (b_{2p+1},b_{p+2},b_3,b_2)=(1,2,1,2).
$$
Then the original signed scalar is $\operatorname{Res}_O K G\omega$ for the native conductor function $G$. Only the $l=3$ term has nonzero second derivative, so $D^2K=2F_{3q}=-2y^q$. A possible regular constant has the wrong unit character. There are unique rational functions $X_0,Y_0$ with
$$
 Y_0^p=DK+2Sy^q,\qquad X_0^p=K-S\,DK-S^2y^q,\qquad
 K=X_0^p+S Y_0^p-S^2y^q .
 \tag{1}
$$
Both right-hand sides defining the roots have zero derivative. They have poles only at $O$, and their respective roots have exact pole orders $q+2p-1$ for $Y_0$ and $2q+p-2$ for $X_0$.

## The correction of the formal parameter

Set $W=-x^2/y$. It equals $-d^{-1}\sum_{T\in D_2}(y(P)-y(T))/(x(P)-x(T))$, where $D_2$ consists of the $d$ fixed two-torsion poles of $R$. Indeed the logarithmic derivative of $x^3+B$ gives the sum for $j=0$, and the logarithmic derivative of $x^2+A$ gives it for $j=1728$. Its only poles are $O$ and $D_2$. The coefficient of the simple pole of $W$ is $1$ at $O$ and $-1/d$ at each $T\in D_2$, in translated strict parameters. Thus $S/c=R/c+W^p$: all possible principal parts agree by (6) in the preceding note and oddness fixes the constant.

In characteristic zero, write $\widetilde R$ for the same explicit formula (1) of the preceding note, with rational coefficients and the same short model. In the $j=0$ case the coefficient of $x^{p-1}$ in $(x^3+B)^{(p-1)/2}$ is zero by degree modulo $3$. For $j=1728$ the exponents in $(x^3+Ax)^{(p-1)/2}$ are odd and $p-1$ is even. Every other denominator in that polynomial primitive is prime to $p$. Differentiation over characteristic zero gives the exact identity
$$
 d\widetilde R=\omega-p\widetilde R\,d\log y.
$$

Define $Z=((S-Y))^{1/p}$ in the Laurent series field. Then one has the full identity
$$
 dZ=-(c x+Y^{p-1})\,dY.
 \tag{2}
$$
To prove it, put $B_0=(R-Y)^{1/p}$. If $\widetilde B$ lifts $B_0$, then $\widetilde R-Y=\widetilde B^p+pH$ for an integral formal $H$. Hence Cartier gives $dB_0=C((d\widetilde R-dY)/p\bmod p)$. For the integral invariant differential in the strict parameter, write $\ell'=1+pJ$. The equation $\ell'(Y)=(1-pY^{q-1})\ell'(Y^q-pY)$ implies $J=-\sum_{i\ge0}Y^{(q-1)q^i}\bmod p$. Thus $C(JdY)=-Y^{p-1}dY$. We also have
$$
 C((R/c)d\log y)=dW+x\omega .
$$
Indeed both sides have at $D_2$ exactly the double-pole coefficients $1/d$ and zero residues, and have no other poles: at $O$ the negative terms of $dW$ and $x\omega$ cancel, and $R\,d\log y$ is regular. The differential character $\nu^{-1}$ under the unit group rules out a holomorphic difference. Accordingly $dB_0=-Y^{p-1}dY-c(dW+x\omega)$. Since $Z=B_0+cW$, this proves (2). Applying Cartier in (2) also yields $C(x\omega)=-c^{-1}\omega$.

## The two root derivatives

The global Hasse derivative $\partial_S^{[j]}$ means the coefficient of $h^j$ in Taylor expansion with respect to the separating parameter $S$. It exists on the function field by separability; away from the single pole, $dS=\omega$ makes $S-S(P)$ an étale local parameter. Put
$$
 \mathcal D=\partial_S^{[p]}-c x^pD.
$$
Using $S=Y+Z^p$, compare the $h^p$ coefficients of $f(Y+h)$ and of expansion in $S(Y+h)-S(Y)=h+(DZ)^ph^p+O(h^{p+1})$. By (2) the exact result is
$$
 \mathcal D=\partial_Y^{[p]}+Y^{q-p}D .                          \tag{3}
$$
In particular $\mathcal D(f^p)=(Df)^p$. This operator preserves regularity off $O$. In a Laurent principal part it sends $Y^{-m}$ to
$$
 \binom{-m}{p}Y^{-m-p}-mY^{-m+q-p-1}.
 \tag{4}
$$
It is skew-adjoint under $\operatorname{Res}_O(fg\,dY)$, by the binomial formula for the first summand in (3) and $D(Y^{q-p})=0$ for the other.


The operator also has the translation-invariant description $\mathcal D f(P)=[Y(T)^p]f(P+T)$. Indeed
$
 S(P+T)-S(P)-S(T)=c\left(\frac{y(P)-y(T)}{x(P)-x(T)}\right)^p .
$
The difference has zero partial differentials, so it is a $p$th power. Its three generic polar coefficients along $P=O$, $T=O$, $P+T=O$ agree with those on the right, and the remaining constant is odd. The addition slope has first regular coefficient $-x(P)Y(T)$ at $T=O$, by expansion of $x(T),y(T)$. The weight of $S$ forbids a $Y^p$ term in $S(T)$. Comparing Taylor expansions now gives the asserted operator. Further,
$
 \mathcal D^p=-D .
$
To check the identity directly, decompose series on the basis $1,Y,\ldots,Y^{p-1}$ over $k((z))$ with $z=Y^p$. Formula (3) acts as $\partial_z+z^{p-1}D$, where $\partial_z$ differentiates the coefficients in this basis and $D$ is the constant matrix acting on it. On $z^a$ times a basis element, a derivative at the $i$th step has coefficient $a-i\bmod p$, irrespective of how many of the preceding steps selected $z^{p-1}D$. The coefficients multiplying $D^j$ in the $p$th iterate, before adjoining their monomials in $z$, are the coefficients of $T^j$ in $\prod_{i=0}^{p-1}(T+a-i)=T^p-T$. Since $D^p=0$, just $-D$ remains.

By inspecting the four exponents one gets
$$
 DK=2(F_{(p+2)q-p}+F_{3q-1}+F_{2q}),\qquad
 \mathcal D(DK)=2(F_{(p+2)q}+F_{2q+p}) .
$$
Both characters here are nontrivial. Formula (4) also gives
$$
 \mathcal D K=2(F_{(2p+1)q-p}+F_{(p+2)q-1}
                   +F_{(p+1)q}+F_{2q+p-1}+F_{q+p})+\kappa,\qquad \kappa\in k .
 \tag{5}
$$
Since $\mathcal D(S)=-c x^p$ and terms in $y^q$ have trivial positive Hasse derivatives through order $p$, the first root in (1) satisfies exactly
$$
 DY_0=2(F_{p+2}^{p}+F_{2p+1}-cxy^p).                            \tag{6}
$$
Here $F_{p+2}=-\mathcal D x$ also follows from (4). For the second root, the only Hasse product correction in $\mathcal D(S\,DK)$ is $\partial_S^{[p-1]}DK$, zero since $D^3K=0$ and $(p-1)!$ is a unit. Hence
$$
 (DX_0-cxY_0)^p=\mathcal D K-S\,\mathcal D(DK).                 \tag{7}
$$
For $m=q+2p$ or $2p+1$ let $P_m=(F_{pm-1}-SF_{pm})^{1/p}$. The differentiated numerator is zero, using its nontrivial character to eliminate an additive constant. Taking roots in (5)–(7) gives
$$
 DX_0=cxY_0+2(F_{2q+p-1}+F_{p+1}^p+F_{p+1}+P_{q+2p}+P_{2p+1})+\kappa^{1/p}.
$$
The principal part of $P_m$ is the negative-power part of $-Z Y^{-m}$. Its derivative thereby involves the fixed $x$ and the explicit monomial in (2). These identities determine derivatives and keep the residual $p$th-power information visible.

## The individual coefficient at $(p+2)M$

For $J=F_{(p+2)q-p-1}$, put $h=q+2p-1$. Now $D^2J=0$ and the two successive decompositions are
$
 J=P_h^p+S F_h^p,\qquad F_h=P_{p+2}^p+S F_{p+2}^p .
$
Here $P_m=(F_{pm-1}-S F_{pm})^{1/p}$ as above for the additional indicated values $m=h,p+2$. Indeed $DJ=F_h^p$ and $DF_h=F_{p+2}^p$, with the unit characters excluding any additive constants. For the first root, applying (4) to $J$ yields
$
 D P_h=cx F_h+P_{q+2p}+F_{p+1}^p+\kappa_1
$
for some scalar $\kappa_1$. Also
$
 D P_{q+2p}=c x F_{p+2}^p+F_{q+p+1},\qquad
 D^2 P_h=2c y F_h+2c x F_{p+2}^p+F_{q+p+1}.
$
For the first identity in the last display, differentiate the principal part $-Z Y^{-q-2p}$ using (2). Replacing $Y^{-q-2p}$ by $F_{p+2}^p$ in the term with $x$ changes only the regular part, since $F_{p+2}$ has zero constant. The unit character excludes a holomorphic constant. The formula for $F_h$ in particular gives a second reduction to functions with pole orders $p+2$ and $p+3$ for the entire second term of $J$. The first term retains the indicated root $P_h$.

## A nonzero summand on a positive-density set for $y^2=x^3+39x$

For a fixed primitive conductor marking let $z(Q)=A_n(Q)/(1-n)$, with $A_n=D\log(\psi_n)/n$ and any odd $n>1$ equal to $1$ modulo the order of the marking. By (7) of the preceding note, $S(Q)/c=z(Q)^p$ in good residue characteristics outside fixed denominators. Thus the contribution of $-S^2 y^q$ in (1), divided by $c^2$, is
$$
 -\sum_b w_b\,z(T_b)^{2p}y(T_b)^{p^2}.
 \tag{8}
$$
Indeed the only poles of that function are at $O$, and both the function and its weight are odd with respect to replacing $T_b$ by $-T_b$. The global residue theorem on $G\omega$ gives the sign in (8).

For the [same conductor-48672 arithmetic certificate](../scripts/certify_inert_four_coefficients_e39_at_7.mjs), at $p=7$ one has $c=1$, since $[x^6]\,x(x^3+4x)^3=-1\bmod7$. The calculation evaluates
$$
 R=(6x^{10}+6x^8+4x^6+x^4)/y^7,\qquad S=R+(-x^2/y)^7
$$
on the same $1152$ primitive unit-orbits and obtains (8) equal to $5\bmod7$. The original $B_7$ is $2$, so the other two terms together contribute $4\bmod7$.

To obtain a statement across primes, take the fixed normal number field containing the CM field, all marked conductor points and weights, and their $z$-values. One may use the normal closure of the conductor division field; good reduction and the conductor prime to $7$ give unramifiedness there. Fix a prime above $7$ consistent with the arithmetic marking, and let $g$ be its arithmetic Frobenius. For a prime above any unramified rational prime with the same Frobenius element, expression (8) is the reduction of the single fixed algebraic number $-\sum_b w_b\,g(z(T_b))^2g^2(y(T_b))$. This number is nonzero by the calculation at $7$. Outside its finite set of prime divisors all such reductions are nonzero. Chebotarev supplies a positive-density set of rational primes, all inert in the CM field because $g$ restricts there to conjugation. An arbitrary choice of primitive generator at $7$ differs by a finite character unit and preserves nonvanishing. Since $c$ is always nonzero, the indicated summand of the actual kernel (1) is nonzero on this set.

For comparison, the four functions $(R/c)^{l-1}(S/c)^{pl}$ each have only a pole at $O$. The same original $p=7$ conductor certificate gives their four marked pairings $5,4,3,4$, with weighted sum $3$. Their weighted sum therefore does not give the original $B_7$. The discrepancy is also visible in principal parts. After scalar normalization, the $l=2p+1$ term has an additional nonzero principal term $c^{-1}Y^{-p(2q-3)}$ beyond its prescribed leading term, before any pole order of the other three functions is reached. Formula (1) retains the two actual remaining contributions. Their possible cancellation with (8) across the positive-density set is unresolved.
