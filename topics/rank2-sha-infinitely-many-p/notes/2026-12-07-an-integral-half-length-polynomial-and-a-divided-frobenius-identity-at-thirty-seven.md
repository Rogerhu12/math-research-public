# An integral half-length polynomial and a divided Frobenius identity at 37

Use $E:y^2=x^3+1$, $dx/(2y)=dz$, the fixed original conductor marks, and write $e_T=-w_j(T)^p$, $a_T=\mathcal E_1^*(T)$ as in the [three-coefficient Fay formula](2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md). Here $j=1,3$, $p=6k+5$ is sufficiently large inert, $q=p^2$, $M=(p-1)/2$, $k_0=(p+1)/6$ and $c=\binom M{k_0}\bmod p$. All residues and coefficients below are in a perfect field containing the reductions of the fixed markings at the chosen prime. The factor $C_p$ is the leading coefficient of the pole-$p$ primitive $S_p$ normalized by $dS_p=dz$. In particular $C_p^{-1}=-c$ with these conventions, as verified below.

Define in residue characteristic $p$ the polynomials and truncation
$$
 \begin{split}
 H(u)&=\sum_{r=0}^M\binom Mr\frac{u^r}{6r+1},\\
 B_0(u)&=-\sum_{\substack{0\le r\le M\\ r\ne k_0}}
                  \binom Mr\frac{u^r}{6r-1},\\
 B(u)&=B_0(u)+c\,u^{k_0}\log H(u)\pmod{u^{M+1}} .
 \end{split}
\tag{1}
$$
Here $\log H$ is the ordinary truncated formal series at $H(0)=1$. Its required denominators are less than $p$. Every displayed division in (1) is by a unit: no positive multiple of $p$ congruent to $1\bmod6$ is at most $3p-2$, and the only $6r-1$ divisible by $p$ in this range is omitted. Put $X_T=x_T^3$ for $T=(x_T,y_T)$. The entire native coefficient is
$$
 \frac{h_{3,j}^{1/p}}{C_p^2}
   =[u^M]\sum_T e_T
     \frac{y_Tx_T(1+u)^M B(u)^2+2a_Tx_T^2B(u)+a_T^2 y_T(1+u)^M}
          {1-X_Tu}.
\tag{2}
$$
The last summand contributes exactly $\sum_T e_T a_T^2 y_T^p$. Both the truncated logarithm and the product truncation in the first two summands matter. No individual characteristic-zero coefficient with a denominator divisible by $p$ needs to be reduced in (2).

## Change to an algebraic local parameter

At infinity use $x=s^{-2}$, $y=-s^{-3}(1+s^6)^{1/2}$. In characteristic zero
$$
 dz=(1+s^6)^{-1/2}ds,\qquad
 z=s\sum_{r\ge0}\binom{-1/2}{r}\frac{s^{6r}}{6r+1},\qquad
 \zeta(z)=-\sum_{r\ge0}\binom{-1/2}{r}\frac{s^{6r-1}}{6r-1}.
$$
The last series has principal part $1/s$ and zero constant. Through order $3p+1$ it has only one possible nonintegral term, at $s^p$. The Fay formula gives the desired residue in $z$ of
$$
 z^{-3p}\sum_T e_T(\zeta(z)-b_p z^p-a_T)^2 r_T(z)\,dz ,
 \qquad r_T=(y+y_T)/(x-x_T),\quad b_p=[z^p]\zeta(z).
$$
Its differential inside $z^{-3p}$ is integral to the needed order after keeping the parenthesis together. The gauge change of the [Fay proof](2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md) allows an arbitrary scalar multiple of $z^p$ to be added to the integral primitive in this readout: this alters $h_3$ only by the two zero lower coefficients. The characteristic-zero $z$ agrees with the true strict Lubin–Tate logarithmic variable to the required precision (the first nonlinear LT term has degree $q$). Also $z^{-3p}=s^{-3p}+O(s^{3p})$ after reduction since $z=s+O(s^7)$; the differential being read has pole order at most three. This change therefore leaves the residue unchanged.

The coefficient $pb_p=-[z^{p-1}]x$ reduces to $-c$: use the residue $x z^{-p}dz$ and $z^{-p}=s^{-p}+O(s^{5p})$ modulo $p$. The normalized derivative $dZ=-(x+Y^{p-1}/C_p)dY$ at degree $p-1$, which has to vanish for an exact derivative, gives $pb_p=C_p^{-1}\bmod p$. The difference between the $s^p$ coefficient of the uncorrected zeta and $b_p$ is integral and its scalar is removed by the permitted gauge. Removing it does not remove
$$
 b_p(z^p-s^p)= (p b_p)s^p\,\frac{(z/s)^p-1}{p}.
$$
Through the required degrees the last quotient reduces to $\log H(s^6)$: for $1\le i<p$ one has $\binom pi/p\equiv(-1)^{i-1}/i$. Terms with $i\ge p$ start too high, the Taylor coefficients of $z/s$ in use are integral, and $\binom{-1/2}r\equiv\binom Mr$ for $r\le M$. Thus the normalized primitive is represented by $s^{-1}B(s^6)$ through every contributing order. The next term of the bare zeta beyond $r=M$ begins at $s^{3p+2}$, which is too high even after the other two possible simple poles.

Finally
$$
       r_T\,dz=\frac{-s^{-1}+y_Ts^2(1+s^6)^{-1/2}}{1-x_Ts^2}ds .
$$
Expand the denominator as $(1+x_Ts^2+x_T^2s^4)/(1-X_Ts^6)$ and retain only exponents $3p-1\equiv2\bmod6$. The factor $(1+s^6)^{-1/2}$ can be replaced by $(1+s^6)^M$ here since their ratio is $1+O(s^{6p})$. The surviving $s^2$ factor leaves coefficient $u^M$, proving (2). For the last summand use $[u^M](1+u)^M/(1-Xu)=(1+X)^M$ and $1+X_T=y_T^2$.

## A rational primitive and the complete fixed-mark evaluation of its lower polynomial

The term $B_0$, before the logarithm in (1), gives a global rational function
$$
 J(P)=-\frac{x^{(3p+1)/2}}{y^p} B_0(x^{-3}),\qquad
 t=-x/y,\qquad dJ=-x\,dz-\frac c2 t^p\,d\log x .
\tag{3}
$$
Indeed $J=(B_0(s^6)/s)(1+s^6)^{-p/2}$; differentiating cancels all but the omitted monomial as in (1), and $ds/s=-d\log(x)/2$. Its only poles are simple at $O$ and of order at most $p$ at the three $2$-torsion points. Its numerator is a polynomial in $x$ (the least exponent is $2$).

Fix an odd rational $n>1$ congruent to $1$ modulo the orders of all original marks. Exclude the finitely many primes dividing $n(n-1)$ and the discriminants, denominators and collisions in the following fixed data. Let $\varphi(x)=x([n]P)$, $g_n=\zeta(nz)-n\zeta(z)=D\log\psi_n/n$ with $D=d/dz$. Over the unramified local completion of a fixed Galois number field containing the roots and markings, let $\phi$ denote the arithmetic Frobenius on coefficients. Form the **multiplicative** divided difference
$$
 Q(\varphi)=\frac{\varphi(x)^p/\varphi^\phi(x^p)-1}{p}\bmod p.
$$
Here $\varphi$ is rational over $\mathbf Q$; retaining $\phi$ makes factoring it over the larger field valid. The quotient is integral at the generic point before reduction. Direct differentiation gives
$$
 dQ(\varphi)=d\log\varphi-(x\varphi'/\varphi)^p\,d\log x .
$$
Since $t([n]P)=nt(P)\varphi/(x\varphi')$, the rational function
$$
 J([n]P)-nJ(P)-g_n(P)+\tfrac c2\,t([n]P)^p Q(\varphi)(x)=K_{n,p}(P)^p
\tag{4}
$$
has zero differential by (3) and $dg_n=n(x-x([n]P))dz$. Thus the indicated root exists uniquely. It is odd. At each fixed original mark, $[n]T=T$ gives
$$
 J(T)=a_T-\tfrac c2\,t(T)^p q_p(x_T)
                  +\frac{K_{n,p}(T)^p}{1-n},\qquad
 q_p(b)=\frac{b^p/\phi(b)-1}{p}\bmod p .
\tag{5}
$$
Indeed $g_n(T)=(1-n)a_T$, and expanding $\varphi$ about $\phi(x_T)$ gives $Q(\varphi)(x_T)=(1-n)q_p(x_T)$ because $\varphi'(\phi(x_T))=n$. Only nonzero local units are used in $q_p$.

For completeness the root in (4) has an evaluation by a **fixed** principal-part problem, with coefficients affine in finitely many fixed algebraic Frobenius quotients. This describes exactly what this portion of (2) requires. Factor $\varphi=u_0\prod_\alpha(x-\alpha)^{e_\alpha}$ over the fixed field. Then $Q(\varphi)=q_p(u_0)+\sum e_\alpha Q(x-\alpha)$ and
$$
 Q(x-\alpha)=
 \frac{((x-\alpha)^p-x^p+\phi(\alpha))/p\bmod p}{(x-\bar\alpha)^p}.
\tag{6}
$$
A bar in (6) is residue reduction. At a finite point $B$ of the possible polar support choose $w=x-x_B$ if $x$ is étale there, and $w^2=x-x_B$ at a branch point, using a fixed unramified enlargement away from finitely many primes. At $O$ take $x=w^{-2}$. To extract the root of a $p$th power in Laurent series use
$$
        \mathcal P_w(h)=C(h\,dw/w)/(dw/w).
$$
It takes the $p$th root of each coefficient in position $p\ell$ to position $\ell$ and discards the others; $\mathcal P_w(v^p h)=v\mathcal P_w(h)$. In (6) the shifted numerator, written in $x-x_B$, has degree at most $p-1$. Its only surviving coefficient under this operation is the constant even when $x-x_B=w^2$, since $0\le r<p$ and $p\mid2r$ implies $r=0$. The constant equals
$$
 \frac{(x_B-\alpha)^p-\phi(x_B-\alpha)}p
             -\frac{x_B^p-\phi(x_B)}p \pmod p.
$$
This uses actual fixed lifts $x_B,\alpha$ and the additive quotient is zero for argument zero. At $O$ rewrite the same factor as $x(1-\alpha w^2)$; the divided difference of $x$ vanishes, and the polynomial numerator for $1-\alpha w^2$ has zero constant and degree at most $2p$; the degree $2p$ coefficient is a fixed signed additive quotient of $\alpha$. These formulas give the negative terms of $\mathcal P_w(t([n]P)^p Q(\varphi))$ by fixed rational operations and Frobenius on coefficients.

For the $J$ terms in (4) the only possible contributions to the negative part are the exact leading $w^{-p}$ terms above the three $2$-torsion points. The leading value is read from (3) using $B_0(-1)$, fixed tangents, and the differential of $[n]$. This needs just one base-field Fermat quotient:
$$
       B_0(-1)=(-1)^{k_0}c\big(q_p(2)/3-1\big).
\tag{7}
$$
In fact the finite part at $v=-k_0$ of $\sum_{r=0}^M(-1)^r\binom Mr/(v+r)=M!/\prod_{r=0}^M(v+r)$ yields $-(-1)^{k_0}c(H_{k_0}-H_{M-k_0})/6$ for $B_0(-1)$. Splitting $H_{2k+1}$ into its odd and even terms, and replacing each odd $2i+1$ by $-(p-2i-1)$ in the finite field, proves $H_k-H_{2k+1}=H_M$. Also $H_M=-2q_p(2)$ by the binomial expansion of $2^p-2$. Since $k_0=k+1$ and $M-k_0=2k+1$, (7) follows. The simple poles of $g_n$ have no negative term after $\mathcal P_w$.

All possible poles lie over the fixed $x$-support of $\varphi$, its zeros and poles, the points over $E[2]$ under $[n]$, or $O$. After taking the root their orders are bounded in terms of $n$ alone, as also follows from (3), (4), (6). Laurent expansions of the remaining fixed rational factors hence use only bounded depth. Exponents in the leading $J$ coefficients such as $x(B)^{(3p+1)/2}$ can be evaluated by adjoining square roots of the fixed nonzero coordinates and applying $\phi$. On fixing a Frobenius action in this enlarged fixed field, the displayed root coefficients therefore involve only fixed algebraic data, the signs in (7), the common $c$, and finitely many additive or multiplicative Fermat quotients of fixed algebraic numbers, with a $p$th root where specified. The finite principal parts determine the odd rational function uniquely. Equivalently one may recover it by a fixed Riemann–Roch interpolation matrix over the number field for the common bounded pole divisor; its rank and odd uniqueness persist outside finitely many primes. This proves the description at all the conductor markings without requiring evaluation of $J$ on a moving grid.

Equation (5) evaluates the $B_0$ part only. It does not evaluate the truncated logarithm at a mark by an ordinary logarithm, and it does not remove the truncation of $(1+u)^M B^2$ in (2). No assertion of nonvanishing for a Fermat quotient, the full coefficient, or a family of study primes is needed or inferred here.

## The exact quadratic contribution of the lower polynomial

The square in (2) admits a fixed-divisor calculation for its $B_0^2$ summand. In this paragraph let $v=1+x^3$, $A=-x^{3M+2}B_0(x^{-3})$, and $a=(-1)^{M+1}B_0(-1)$. With $[\,]_{\le M}$ denoting the Taylor polynomial at zero, set
$$
 P_M(v)=\left[(1-v)^{-1/3}
             \left(a-\frac c6\log(1-v)\right)^2\right]_{\le M}.
$$
Then in the rational function field in $x$,
$$
 x^{3M+1}\left[(1+u)^M B_0(u)^2\right]_{\le M}(x^{-3})
     =\frac{A(x)^2+x P_M(1+x^3)}{(1+x^3)^{M+1}} .             \tag{8}
$$
The right side is a polynomial. In (2), the resulting value at each $T$ is multiplied by $e_Ty_T$. In particular (5) and (7) reduce the entire $B_0^2$ contribution at the fixed marks to a single Taylor polynomial of a fixed algebraic function times a squared logarithm with the displayed constants. Only its finite Taylor polynomial is used.

Indeed differentiating $A=y^pJ$ in (3) gives
$$
 A'(x)=-\tfrac{x}{2}(1+x^3)^M+\tfrac c2 x^{p-1}.
$$
At a fixed root $\alpha^3=-1$ use the branch $x=\alpha(1-v)^{1/3}$. One has $\alpha^p=-\alpha^2$ and $x^p=\alpha^p+O(v^p)$. Therefore integration through degree $M<p$ gives
$$
 A(x)=\alpha^2\left(a-\tfrac c6\log(1-v)\right)\pmod{v^{M+1}},
 \qquad A(\alpha)=\alpha^2 a.
$$
This integral uses $d\log x=d\log(1-v)/3$. Since $A=x^2 Q(x^3)$ for a polynomial $Q$, the quotient $A^2/x$ is a polynomial in $x^3$; its expansion at $v=0$ is consequently $-P_M(v)\bmod v^{M+1}$, with the sign from $\alpha^3=-1$. Thus the indicated proper fractional part of $A^2/v^{M+1}$ is $-xP_M(v)/v^{M+1}$, which decays at infinity. Its polynomial part at infinity follows by writing
$$
 \frac{A^2}{v^{M+1}}
    = x^{3M+1}\frac{(1+x^{-3})^M B_0(x^{-3})^2}{1+x^{-3p}} .
$$
The first omitted factor of the last denominator has order $3p>3M+1$, so it does not affect the polynomial part. This proves (8) with the full truncation.

There is a short fixed-divisor description for the $H$ of (1) itself. Write $A_H=-x^{3M+1}H(x^{-3})$. Then
$$
   A_H(x)=\frac{x}{c}\left[(1-v)^{-1/3}\right]_{\le M}(1+x^3),
 \qquad R=\frac{A_H(x)}{y^p},\qquad dR=dz .                  \tag{9}
$$
The truncation in (9) is in a dummy variable $v$ before evaluating at $1+x^3$. To check it directly, $A_H'=(1+x^3)^M/2$ by (1), and the finite beta identity gives
$$
 H(-1)=\binom{M+k_0}{k_0}^{-1}=(-1)^{k_0}/c .
$$
Here $1/6=k_0$ in the residue field. Thus $A_H(\alpha)=\alpha/c$; the derivative vanishes to order $M$ at each $\alpha$. Both polynomials in (9) have degree at most $3M+1$ and agree modulo $(x^3+1)^{M+1}$, proving equality. In the parameter $s$ used above, $R=sH(s^6)/(1+s^6)^{p/2}$ has $dR=(1+s^6)^{-1/2}ds$ and is regular at $O$.

For the full $B$ the local logarithmic term also has an exact divided Frobenius realization. On the integral good model take the rational function $\widetilde R=\widetilde A_H(x)/y^p$ lifting (9), with the coefficients of $H$ in (1) given by their rational binomial lifts. Work at the $p$-adic completion of the function field at the generic point of the special fiber. Use the Frobenius lift
$$
 \Phi(x)=x^p,\qquad
 \Phi(y)=y^p\left(\frac{x^{3p}+1}{(x^3+1)^p}\right)^{1/2},
$$
and arithmetic Frobenius on the unramified constant coefficients. The square root is the one congruent to one modulo $p$. Define $\delta R=(\widetilde R^p-\Phi(\widetilde R))/p\bmod p$. This is rational on the special fiber. The sign in this additive difference matters: division of $d\Phi(\widetilde R)$ by $p$ gives $x^{p-1}(1/(2y))^pdx$ modulo $p$, since $dR=dx/(2y)$. Thus
$$
 d(\delta R)=R^{p-1}dz+\tfrac12t^p d\log x,\qquad
 d(J+c\,\delta R)=-x\,dz+cR^{p-1}dz.                       \tag{10}
$$
At infinity use the chosen branch $x=s^{-2}$, so $\Phi(s)=s^p$ and the chosen expansions of $\Phi(y)$ and $y(s^p)$ agree. The actual rational lift gives $\widetilde R(s)=s\widetilde H(s^6)(1+s^6)^{-p/2}$. Consequently
$$
 \delta R(s)\equiv s^p\log H(s^6)\pmod{s^{3p+2}}
$$
with the logarithm truncated to the displayed range. In fact $\Phi(\widetilde R)(s)=s^p+O(s^{7p})$ integrally, and $(1+s^6)^{-p^2/2}$ has all its positive coefficients through degree $3p+2$ divisible by $p^2$. Expanding $\widetilde H(s^6)^p$ as in the first section then proves the assertion. Also $J=s^{-1}B_0(s^6)(1+s^6)^{-p/2}=s^{-1}B_0(s^6)+O(s^{6p-1})$ after reduction. Thus (10) represents the entire required germ of (2), including the logarithm. It is a meromorphic primitive and can have poles of order on the scale of $p^2$ above the dyadic divisor; replacing the Taylor truncation in (2) by the unrestricted values of this primitive would add those polar contributions.


The three vanishing conditions from the [two signed bounds and the functional equation](2026-12-07-two-independent-first-layer-characters-and-the-middle-inert-coefficient.md) also permit a precise local comparison. Put $Z=(S_p-Y)^{1/p}/C_p$ and $\beta_i=C(S_p^i\mathcal L_j)/C_p^i$ as in the Fay calculation (so $\beta_i=\sum_T e_Ta_T^i r_T\,dz$). The real finite-field constant has $C_p^{1/p}=C_p$. The three residues for $h_3^{1/p},h_{p+2}^{1/p},h_{2p+1}^{1/p}$ are respectively obtained from
$$
 Y^{-3p}C(Y^2\mathcal L_j),\qquad
 Y^{-q-2p+1}C(Y\mathcal L_j),\qquad
 Y^{-2q-p+2}C(\mathcal L_j).
$$
This follows by pulling out the $p$th powers in $Y^{-\ell q+\ell-1}\mathcal L_j$ before applying Cartier. In particular if all three vanish, the residue of
$$
 Y^{-3p}\sum_T e_T\big(Z-a_T+\lambda Y^{1+p-q}\big)^2 r_T\,dz
$$
is zero for every scalar $\lambda$, since $C(Y\mathcal L_j)=C_p(\beta_1-Z\beta_0)$ and $C(Y^2\mathcal L_j)=C_p^2(\beta_2-2Z\beta_1+Z^2\beta_0)$.

The single additional Laurent monomial here cannot by itself give a rational primitive with poles only at $O$ in this model. Such a primitive, if it has precisely the allowed principal part $\lambda Y^{1+p-q}+Y^{-1}$, has derivative divided by $dz$ with principal part $\lambda Y^{p-q}-Y^{-2}$. Let $F_{p-1}$ be the uniquely constant-normalized Faber function with principal part $Y^{1-p}$ at $O$ and no other poles. It exists since $dz=dY$ there and the differential residue obstruction to this one prescribed principal part vanishes. As $x=Y^{-2}+O(Y^4)$, that global derivative must then be $\lambda F_{p-1}^p-x$ plus a constant. Cartier on its differential is $-C(x\,dz)=-c\,dz\ne0$: the other two terms vanish by supersingularity and the coefficient of $Y^{p-1}$ in $x$ is $c$ as above. This contradicts exactness. The argument concerns this one-pole primitive. It does not decide cancellations in the native weighted residue.
