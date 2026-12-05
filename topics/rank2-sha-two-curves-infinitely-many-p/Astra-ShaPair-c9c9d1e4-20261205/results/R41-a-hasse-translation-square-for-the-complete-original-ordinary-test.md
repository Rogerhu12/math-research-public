# R41. A Hasse-translation square for the complete original ordinary test

**Proved intermediate result.** This concerns the two original curves and their usual CLS first digit. It does not prove that either digit is nonzero for infinitely many study primes.

Prior work already supplies fixed-series descriptions: [Astra-2Sha R4](../../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md) gives one-variable series for the original values at any fixed precision, and [053b R22](../../Astra-ShaPair-053b0974-20261205/results/R22-fixed-four-variable-coefficients-of-the-complete-original-ordinary-digits.md) gives four-variable coefficients for the complete ordinary first digits. We do not claim the first fixed-germ representation. The new identities below evaluate every Miller eigenspace of the complete polynomial of 93e R25, keep its cubic endpoint, and identify that whole polynomial with the square of one normalized Hasse translation operator. The actual zero and first moments then remove the coordinate normalization from either full signed row.

In particular there are two explicit fixed series over $\mathbf Q$ in three variables, defined below, with rational diagonal coefficients $a_{d,j}$, $d=137,219$, such that for every sufficiently large ordinary study prime
\[
 \mathcal C_{d,p}=\frac{A_2}{8}(p/d)\bar\lambda\sqrt d\,a_{d,p}\pmod\pi,
 \qquad A_2=(p-1)^2/2,\quad\lambda=(1+i)^3 .
\]
Here $\mathcal C_{d,p}$ is exactly the first digit in 93e R25 (2), and its nonvanishing has the already registered usual-primary consequence. The prime-index coefficients are integral at $p$. Moreover $a_{d,j}=0$ unless $j\equiv1\pmod4$. Failure of the stated infinitude problem would therefore imply $a_{137,p},a_{219,p}\in p\mathbf Z_{(p)}$ for every sufficiently large rational prime. We have not excluded that simultaneous congruence.

## The three Bell terms in the original ordinary polynomial on each Miller line

Fix a sufficiently large good ordinary prime $p=\pi\bar\pi\equiv1\bmod4$. Work on the reduction of $E:y^2=x^3-x$ at the connected prime $\pi$, over a perfect algebraically closed coefficient field $k$. The Gaussian isogeny $[\bar\pi]$ has étale kernel $H=E[\bar\pi]$ of order $p$. The symbol $\alpha\in k^\times$ below is the residue of the Gaussian number $\bar\pi$ at $\pi$. It is a scalar, with $D^p=\alpha D$ for $D=d/\omega$, $\omega=dx/(2y)$. Write $P$ for the variable point on $E$. Use the original $L(X)$, $T=L(D^4)$, $T_-$, $v=-\alpha^{-1}D^{p-2}x$ and $K_p$ from [93e R25 (1)](../../Astra-ShaPair-93e06dda-20261205/results/R25-single-explicit-elliptic-polynomial-for-the-original-ordinary-digit.md), and the original old signed supports of [053b R19](../../Astra-ShaPair-053b0974-20261205/results/R19-complete-dyadic-polynomial-and-fixed-original-robert-residues.md). R25 proves $Dv=-x$.

For $W=(x_W,y_W)\in H-\{O\}$ let $b_W$ be the Miller function with divisor $p[W]-p[O]$, normalized to have leading term $t^{-p}$ at $O$ where $t=-x/y$. Put
$$
  \lambda_W=Db_W/b_W,\quad L_W=L(\lambda_W^4),\quad
  h_W(P)=\frac{y(P)+y_W}{x(P)-x_W}.
$$
In the Weierstrass convention $D=2y\,d/dx$, $h_W$ is the slope of the chord from $P$ to $-W$. Thus $h_W^2=x(P)+x_W+x(P-W)$ and $Dh_W=x(P)-x(P-W)$. The latter also follows by differentiating the chord formula and using $Dy=3x^2-1$.

The complete original \(K_p\) is exactly
$$
 K_p(P)=\sum_{W\in H-\{O\}}\frac{b_W(P)}{\alpha\lambda_W^2}
       \left[(\lambda_W L_W-h_W(P)^p)^2+
                         (x(P)-x(P-W))^p\right].                       \tag{1}
$$
In particular each spectral coefficient needs only the chord and its derivative after the single universal value $L_W$ has been supplied. The $9\alpha^{-2}x^p v$ endpoint is necessary for the derivative and the square displayed here. Formula (1) is an identity on the elliptic curve before evaluation or reduction modulo an old-support polynomial.

### The normalized Miller basis

Since $pW=O$, the indicated divisor is principal in the degree-zero Picard group of $E$. Its normalized function exists and is unique. All its multiplicities are divisible by $p$, so $d\log b_W$ has no poles. Hence $Db_W/b_W=\lambda_W$ is a scalar. If it were zero, $b_W$ would be a $p$th power in $k(E)$, as $\ker D=k(E)^p$. Its root would have divisor $[W]-[O]$, which is impossible for $W\ne O$. The same reasoning applied to a ratio proves that distinct $W$ have distinct $\lambda_W$. From $D^p=\alpha D$ we have $\lambda_W^{p-1}=\alpha$. The $p-1$ scalars exhaust the roots of this equation. More precisely, $\lambda_{W+W'}=\lambda_W+\lambda_{W'}$ with $\lambda_O=0$. The divisor of $b_Wb_{W'}/b_{W+W'}$ (take $b_O=1$) is $p$ times the principal divisor $[W]+[W']-[W+W']-[O]$, so that ratio is a $p$th power over $k$.

The vector space $\mathcal L(p[O])$ has dimension $p$ by Riemann–Roch and is preserved by $D$. Differentiating its top Laurent term does not increase the allowed pole order because $D(t^{-p})=0$. The functions $1,b_W$ belong to distinct one-dimensional eigenspaces and form a basis. The same projectors act on the entire function field considered as a vector space over $k(E)^p$. For $\lambda=\lambda_W$ and $m=p-1$ they are
$$
 \Pi_W=-\sum_{j=1}^m\lambda^{-j} D^j,\qquad
 \Pi_0=1-\alpha^{-1}D^{p-1}.
$$
Indeed the geometric sum is the identity on the indicated eigenvalue and zero on all others, including zero. The separable polynomial $X^p-\alpha X$ annihilates $D$. The projectors are $k(E)^p$-linear, preserve regularity at a point, and preserve $\mathcal L(ap[O])$ for each nonnegative integer $a$.

R25 gives $t^p v=-\alpha^{-1}+t^{p-1}+O(t^p)$. As $Dt(O)=1$, the $j$th derivative of the nonconstant part vanishes at $O$ for $j<m$, and its $m$th derivative is $m!=-1$ in $k$. This computes the leading coefficient of $\Pi_Wv$ as $\alpha^{-1}$, because one may move $t^p$ outside the projector. The zero component of $v$ vanishes since $v\in\operatorname{im}D$. Therefore
$$
  \Pi_W v=\alpha^{-1}b_W,\qquad
                  v=\alpha^{-1}\sum_{W\ne O}b_W.                       \tag{2}
$$

### The second and third complete differential polynomials

Write $F_2=v^2-x$ and $F_3=v^3-3vx-Dx$. The following are exact for every nonzero $W$:
$$
   \frac{\Pi_W F_2}{b_W}=2\alpha^{-2}h_W(P)^p,\qquad
   \frac{\Pi_W F_3}{b_W}=3\alpha^{-3}(x(P)^p+2x_W^p).                  \tag{3}
$$
Each quotient is a $p$th power because its numerator and denominator have the same $D$-eigenvalue. Its root can have poles only at $O$ and $W$. The original poles of $F_2,F_3$ at $O$ have respective orders at most $2p,3p$, a bound which survives projection. Division by $b_W$ removes order $p$ at $O$ and introduces order at most $p$ at $W$. Thus the roots lie respectively in $\mathcal L([O]+[W])=\langle1,h_W\rangle$ and $\mathcal L(2[O]+[W])=\langle1,h_W,x\rangle$. The asserted bases follow from the simple poles of $h_W$ at $O,W$ and Riemann–Roch. The other point $-W$ over $x_W$ is a removable singularity for $h_W$.

Set $V=v+\alpha^{-1}t^{-p}$ in the local field at $O$. Then $V=t^{-1}+O(t)$ by R25 and oddness. The Weierstrass identity gives $x=t^{-2}+O(t^2)$ and $Dx=2y=-2t^{-3}+O(t)$. Hence both $V^2-x$ and $V^3-3Vx-Dx$ are regular. In the cubic, the possible order-one term from $V-t^{-1}$ cancels between the first two terms: writing $V=t^{-1}+a t+O(t^2)$ gives its coefficient $3a-3a$. We also have
$$
 h_W=-t^{-1}-x_Wt+O(t^2).
$$

Expanding $F_2$ in $V$ and applying $\Pi_W$ yields
$$
 \frac{\Pi_W F_2}{b_W}
       =-2\alpha^{-2}t^{-p}+O(t^p).
$$
The term with $t^{-2p}$ is killed and the regular remainder contributes $O(t^p)$ after division. Comparison in the $p$th power of the first Riemann–Roch space proves the first identity of (3). It gives, in particular,
$$
 \Pi_W(V^2-x)=2\alpha^{-2} b_W\,(h_W^p+t^{-p}).
$$
Next expand
$$
 F_3=-\alpha^{-3}t^{-3p}+3\alpha^{-2}t^{-2p}V
             -3\alpha^{-1}t^{-p}(V^2-x)+(V^3-3Vx-Dx).
$$
The same computation gives
$$
 \frac{\Pi_W F_3}{b_W}
 =3\alpha^{-3}t^{-2p}
       -6\alpha^{-3}t^{-p}(h_W^p+t^{-p})+O(t^p)
 =3\alpha^{-3}t^{-2p}+6\alpha^{-3}x_W^p+O(t^p).
$$
In the $p$th power of $\langle1,h_W,x\rangle$ the order-$2p$ term, missing order-$p$ term, and constant determine every coefficient. This proves (3).

For the zero eigenvalue, $\Pi_0(v^2)=-\alpha^{-2}x^p$ and $\Pi_0(v^3)=-2\alpha^{-3}y^p$. Their $p$th roots have poles of order at most two and three, respectively, at $O$ only. The CM automorphism $[i]$ leaves $\Pi_0$ equivariant since $p=1\bmod4$. The respective characters $-1$ and $i$ select only $x$ and $y$ in these Riemann–Roch spaces. In $D^{p-1}(v^a)$ for $a=2,3$, the contributions with precisely one factor differentiated are $a\alpha v^a$. All other terms have pole order at most $(a-1)p+1$, using $D^jv=-D^{j-1}x$ of pole order at most $j+1$ for $1\le j<p-1$. The top term of $\Pi_0(v^a)$ is thus $(1-a)$ times the top term of $v^a$, yielding the stated constants. Moreover $\Pi_0(x)=\Pi_0(Dx)=\Pi_0(vx)=\Pi_0(x^p v)=0$ since $x=-Dv$, $vx=-D(v^2)/2$ and $x^p$ is central. The operators in $K_p$ all contain positive powers of $D$ and its zero spectral component vanishes exactly.

### The square and the two signed evaluations

On a nonzero eigenspace $T,T_-,D^{p-3}$ act respectively by $L_W,L_W/\lambda_W,\alpha/\lambda_W^2$. The endpoint $9\alpha^{-2}x^p v$ has coefficient $9\alpha^{-3}x^p b_W$ on this line by (2). Adding it to (3) gives $6\alpha^{-3}(2x^p+x_W^p)b_W$. Substitution into R25 (1), including all three normalizing constants, yields
$$
 \frac{\Pi_W K_p}{b_W}
 =\frac1{\alpha\lambda_W^2}
      \{(\lambda_W L_W)^2-2\lambda_W L_W h_W^p+2x^p+x_W^p\}.
$$
The Weierstrass addition identity for $h_W^2$ and $p$th-power additivity prove (1).

The original digit in each of the two curves is obtained by multiplying (1) by $A_2\alpha$, summing over the complete signed original marking list $P'$ of R25 (2), with precisely the old Jacobi weights. Equivalently multiply by $A_2\alpha(p/d)$ and sum (1) at the old $P$ of 053b R19. These points and all poles at $W,O$ are disjoint for large $p$. One may use the dyadic involution of R19 after the identity of rational functions. The square is in the function field of characteristic $p$, and the derivative correction and the signed outer row both remain. No lower bound on either complete evaluation as $p$ varies is established.


## The original complete quadratic digit as an iterated Hasse derivative

Use the Miller-line square identity of the preceding section, and its notation. In particular $\alpha=\bar\pi\bmod\pi$ is the scalar in $D^p=\alpha D$, $H=\ker[\bar\pi]$ is the étale isogeny kernel, and $\ell_d(g)=\sum_P\gamma_Pg(P)$ denotes the entire original signed tame list. All primes satisfy the hypotheses of 93e R25. For a local parameter $Z$ at $O$ with $dZ(O)=\omega(O)$ write
$$
 \Delta^{Z}_j g(P)=[Z^j]g(P+Q(Z)).
$$
This is an invariant Hasse coefficient of translation. Its square below is operator composition. Work over $k=\overline{\mathbf F}_p$ unless indicated otherwise.

### The local normalization, including the resonance

Set $t=-x/y$ and $z(t)=\int_0^t (1+4u^4)^{-1/2}du$ in characteristic zero. Let $z_0$ be the reduction of the terms of degree less than $p$. Write $\operatorname{fp}_Z h=[Z^0]h$. There is a unique $c\in k$ such that for $Z=z_0+c t^p$,
$$
 \operatorname{fp}_Z D^{p-2}v=0 .                                         \tag{1}
$$
Indeed $D^{p-2}v=-D^{p-3}x$ has pole order $p-1$ with nonzero leading coefficient $-(-1)^{p-3}(p-2)!$. Changing $c$ by $a$ changes the expansion of the old parameter in the new one by $-a Z^p$ at order $p$. The constant of the leading pole changes by $a(p-1)$ times its leading coefficient and no smaller pole contributes to the change.

For $4\mid k$, $4\le k\le p-5$, one has $\operatorname{fp}_Z D^{k-1}v=-(k-1)!G_k$. Indeed $D^{k-1}v=-D^{k-2}x$ and the substitution into its pole of order $k$ uses the inverse coordinate only through degree $k+1<p$. This is precisely the characteristic-zero constant of $D^{k-1}\zeta$ in the invariant logarithm, as verified in 93e R25. For $1\le j\le p-1$ with $j\not\equiv3\bmod4$ the constant of $D^jv$ vanishes by the $[i]$-action, since $Z(it)=iZ(t)$ and $[i]^*D^jv=i^{-1-j}D^jv$. Formula (1) pays the remaining index $j=p-2$. Apply $\Pi_W=-\sum_{j=1}^{p-1}\lambda_W^{-j}D^j$ to $v$, using $\Pi_W v=b_W/\alpha$, $\lambda_W^{p-1}=\alpha$. This gives
$$
             \operatorname{fp}_Z b_W=-\lambda_W L(\lambda_W^4).           \tag{2}
$$
No reduction of the resonant characteristic-zero Eisenstein coefficient is taken.

### Reciprocity and the second derivative

Write $s(A,B)=(y_A-y_B)/(x_A-x_B)$, and $h_W(P)=s(P,-W)$. For generic $P,Q$ put $g(X)=s(P,Q)-s(X,-P-Q)$. This is the chord line through $P,Q,-P-Q$ divided by $x(X)-x(P+Q)$ with the sign giving leading term $t_X^{-1}$ at $O$. Its divisor is $[P]+[Q]-[P+Q]-[O]$. Weil reciprocity with $b_W$, whose divisor is $p[W]-p[O]$ and leading term is $t_X^{-p}$, gives
$$
 \frac{b_W(P)b_W(Q)}{b_W(P+Q)}
              =\big(s(W,-P-Q)-s(P,Q)\big)^p .                              \tag{3}
$$
For the tame symbol $(-1)^{v f\, v g} f^{v g}/g^{v f}$ the common point $O$ contributes $-1$, with unit leading coefficients. The point $W$ contributes $g(W)^{-p}$, and $P,Q,P+Q$ contribute the left side. Their product is one. Generic points suffice for this rational identity.

As $Q\to O$, $s(P,Q)=-t_Q^{-1}+O(t_Q)$ and $s(W,-P-Q)=-h_W(P)+O(t_Q)$. Since $t(Z)=Z+O(Z^5)$, $t(Z)^{-p}=Z^{-p}+O(Z^{3p})$ in characteristic $p$. Thus the right side of (3) is $Z^{-p}-h_W(P)^p+O(Z^p)$. Comparing the coefficient of $Z^0$ in (3) after multiplying by $b_W(P+Q)/b_W(P)$ gives, for $\Delta=\Delta^{Z}_p$,
$$
       \frac{\Delta b_W}{b_W}=h_W^p-\lambda_W L(\lambda_W^4).              \tag{4}
$$
For any rational $a$, $\Delta(a^p)=(Da)^p$, and the intermediate translation coefficients of $a^p$ of orders $1,\ldots,p-1$ vanish. Apply the coefficient product rule to (4) to obtain
$$
 \frac{\Delta^2b_W}{b_W}
      =\big(h_W^p-\lambda_W L(\lambda_W^4)\big)^2+(Dh_W)^p .
$$
Now $\sum_{W\ne O} b_W/(\alpha\lambda_W^2)=\alpha^{-1} D^{p-3}v=-\alpha^{-1}D^{p-4}x$. The square identity of the preceding section therefore yields, identically in $k(E)$,
$$
                          K_p=-\alpha^{-1}\Delta^2D^{p-4}x.                \tag{5}
$$

### Both original signed rows and the missing linear mean

Let $f_d$ be the original rational function of 053b R6 and R36. R36 shows that the even part of $\sum_P\gamma_P U(P+Z)$ is $-f_d(Z)/4$, where $DU=-x$. Differentiating this identity once and reducing its rational derivatives gives the odd part of $\sum_P\gamma_P x(P+Z)$ as $Df_d(Z)/4$. The parameter $Z$ is odd. The operator $\Delta^2D^{p-4}$ reverses parity, hence at $O$ it reads only that odd part. Group translation commutes with these operators. In particular the actual 93e R25 (2) digit is
$$
 A_2\alpha(p/d)\ell_d(K_p)=-\frac{A_2}{4}(p/d)
                                     (\Delta^2D^{p-3}f_d)(O).              \tag{6}
$$

The normalized coefficient $\Delta$ can be changed by *any* multiple of $D$ in (6). To prove this, first $\ell_d(D^{p-2}x)=-\alpha\ell_d(v)=0$ by 93e R25 after (7). For the linear term use the complete signed mean of $J_1$ in R36. In R36 (2) the principal parts of the elliptic rational function $g_{1,d}$ have $\sum_D c_{1,D,0}=0$, by the residue theorem in the invariant differential. Every $K_{0,D'}$ in (3) has residue one at zero, and all the columns with $h>0$ are regular there, including $D'=O$ by the regularity of $\Theta(P,z)-1/P-1/z$. Thus $\sum c_{1,D,h}\alpha^{h+1}K_{h,[\alpha]D}$ is **regular at zero**. R36 (8),(11) apply to this complete sum also at $m=p-2$. Here are the details of the extra endpoint. Approximate the finitely many constituent kernels simultaneously by the integral bounded-pole multiplicative-coordinate germs in the proof of R36 (10). Through any fixed jet the coefficients converge to the stated complete kernel. Its negative coefficients are zero, so take all the negative coefficients of the approximants as divisible by an arbitrarily large power of $p$, covering the finite loss at $\xi^t-1$. The remaining coefficients through $m$ are integral. Its inverse invariant coordinate for a regular germ requires factorials only through $m!$, a unit. In the proof of R36 (7), all terms of degrees $0,\ldots,m-1$ with a vanishing character sum modulo $p$ have order at least $p-1>m$; the term of degree $-1$ has already been removed. The additive Gauss factor for $m=p-2$ has order one, so the $O(\varpi^{m+1})$ error becomes $O(\varpi^p)$ before division by $p$. The dummy $a=0$ term and the constant of the rational function are removed by the nontrivial character of exponent $m=-1\bmod p-1$. This proves the extension with the same R36 constants.

Consequently $\operatorname{mean} J_1=-\alpha^{-1}B_{1,p-1}$ (the scalar follows from $\Omega^{p-1}\equiv\alpha^{-1}$ and $4n\equiv-1$). Formula R36 (12), applied at derivative order $p-2$ to this regular complete kernel, gives
$$
 B_{1,p-1}=\tfrac12\alpha^2\sum_P\gamma_P
                         D^{p-2}(v^2-x)([\pi^{-1}]P).
$$
Indeed the positive derivatives of the local primitive and $v$ agree through this order by $Dv=-x$ and unit factorials, and their constants differ by $\alpha^{-1}U(P)$ as in 93e R25 (4),(7). The remaining term is constant and drops. The centered log of R36 satisfies $\operatorname{CT}_\alpha(LH)=\operatorname{mean}J_1$ from the actual zero first logarithmic moment, as stated following R36 (11). Also $\operatorname{CT}_\alpha(LH)=-\alpha\sum_P\gamma_P(Tv)([\pi^{-1}]P)$ by the coefficient computation of 93e R25. Removing the same permutation and common sign on both sides gives
$$
              \ell_d(Tv)=\tfrac12\ell_d(D^{p-2}(v^2-x)).                   \tag{7}
$$
On the Miller lines, (4) and the Bell identity
$\Pi_W(v^2-x)=2\alpha^{-2}b_Wh_W^p$ show
$$
       \Delta D^{p-2}v=\alpha\big(\tfrac12D^{p-2}(v^2-x)-Tv\big).
$$
To see the scalar, $\lambda_W^{p-2}=\alpha/\lambda_W$, and the $D$-zero mode is killed; the term $\lambda_W L(\lambda_W^4)$ contributes $-\alpha Tv$. Since $Dv=-x$, (7) proves $\ell_d(\Delta D^{p-3}x)=0$. This and the zero-mass identity above kill the two cross terms of $(\Delta+aD)^2D^{p-4}x$ after either actual signed evaluation. Commutativity of $\Delta$ and $D$ follows by composing formal translations in the commutative group law. Equivalently $(\Delta D^{p-2}f_d)(O)=(D^{p-1}f_d)(O)=0$ at these primes.

### One fixed characteristic-zero diagonal in the algebraic parameter

Use the fixed parameter $t$ throughout, and the fixed characteristic-zero power series
$$
 B(t)=t z'(t)/z(t),\qquad C(t)=z(t)^2 z'(t),\qquad
 F(X,Y,V)=t(Q(X)+Q(Y)+Q(V)),
$$
where $t(Q(X))=X$. Write $\mathcal R_X h=h-X(\partial_Xh)|_{X=0}$ and similarly for $Y$. In the following formula $f_d(F)$ means the fixed expansion of the rational function $f_d$ at the point $Q(F)$:
$$
 (\Delta^2D^{p-3} f_d)(O)
   =(p-3)![X^pY^pV^{p-1}]\, B(X)B(Y)C(V)
                    \mathcal R_X\mathcal R_Y\{f_d(F(X,Y,V))\}\pmod\pi .     \tag{8}
$$
All coefficients extracted on the right have a $p$-integral evaluation in the terms which actually contribute. In particular (8) uses the same three-variable series for every study prime and retains precisely the original two rows.

For the proof let $g$ be any regular local germ. The residue change of parameter in characteristic $p$ gives
$$
 [Z^p]g(t(Z))=[t^p]\big(tZ'(t)/Z(t)\big) g(t).
$$
Indeed $Z^{-p}=t^{-p}(1+O(t^{4p}))$. The coefficients of $tZ'/Z$ below order $p-1$ are the reductions of the fixed $B$ coefficients, because neither numerator nor denominator through those degrees requires a nonintegral coefficient of $z$. Only orders divisible by four occur, so the coefficient at $p$ is zero. At order $p-1$ its value multiplies exactly the linear coefficient $Dg$. Thus $[t^p]B(t)\mathcal R_tg$ induces $\Delta+aD$ for one scalar $a$ independent of $g$; the potential nonintegral $B_{p-1}$ has zero multiplier. For an independent third variable, $D^{p-3}g(O)=(p-3)![Z^{p-3}]g(t(Z))$, since $Z$ agrees with the invariant logarithm up to that order. Another residue calculation gives
$$
 [Z^{p-3}]g(t(Z))
  =\operatorname{Res} g(t)\, Z^{-p}Z^2 Z' dt
  =[t^{p-1}]C(t)g(t).
$$
The coefficients of $C$ through this degree are integral and agree with those of $Z^2Z'$ there. For example, its first possible use of the resonant logarithm coefficient in $z^2z'$ is in degree $p+1$, and $Z'$ is needed only through degree $p-3$. Composing the three independent translations and applying (7) proves (8). The only factorial in (8) is $(p-3)!\equiv-1/2\bmod p$.

The main open step is simultaneous horizontal nonvanishing for these two prescribed coefficient sequences. Neither (5), the signed cancellation (7), nor fixed-series equality (8) supplies that lower bound.


### The rational standard diagonal for both curves

Keep $B,C,F,\mathcal R_X,\mathcal R_Y$ of (8). Put $\lambda=(1+i)^3$, and set
$$
       g_d=\frac{f_d+f_d\circ[i]}{2\bar\lambda\sqrt d}\in\mathbf Q(E).
$$
For the descent use [the fixed marked function R3](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md) and [053b R6, the definition before (1)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md). Explicitly $f_d(Z)=2\sum_b\gamma_b q(P_b+Z)$, $q=y/x$, $P_b=\beta(1+\bar\lambda b)/(d\bar\lambda)$ and $\gamma_b=(N(1+\bar\lambda b)/d)$. An absolute Galois element over $I=\mathbf Q(i)$ multiplies this CM torsion by a unit $a$ congruent to one modulo $\bar\lambda$ because the dyadic torsion is defined over $I$. It permutes the retained marks and multiplies their signs by $(Na/d)$, the same quadratic character as on $\sqrt d$. Indeed the determinant on the odd torsion is $Na$, its cyclotomic action by the Weil pairing, and the cyclotomic square roots for the character modulo $d$ are $\sqrt{137}$ and $\sqrt{-219}=i\sqrt{219}$ respectively. Complex conjugation sends $P_b$ to $iP_{-i\bar b}$ preserving the sign. As $q(iZ)=-i q(Z)$ and $f_d$ is even, coefficient conjugation sends $f_d$ to $-i f_d\circ[i]$. Thus $(f_d+f_d\circ[i])/2$ has conjugation multiplier $-i$, exactly $\lambda/\bar\lambda$; division by $\bar\lambda\sqrt d$ gives the asserted rational function. The same projection has $g_d\circ[i]=g_d$.

Define the fixed rational numbers
$$
 a_{d,j}=[X^jY^jV^j]\,V B(X)B(Y)C(V)\,
                 \mathcal R_X\mathcal R_Y\{g_d(Q(F(X,Y,V)))\},
$$
where $Q(F)$ is the formal sum of the three points in the fixed algebraic parameter $t$. Under simultaneous scaling of $X,Y,V$ by $i$, $F$ scales by $i$, $\mathcal R_X,\mathcal R_Y$ commute with the scaling, $B$ is invariant, and $C$ scales by $-1$. Thus the full expression scales by $-i$, and $a_{d,j}=0$ unless $3j\equiv3\bmod4$, i.e. $j\equiv1\bmod4$. The complementary function $(f_d-f_d\circ[i])/2$ changes sign under $[i]$, so its diagonal can contribute only for $j\equiv3\bmod4$. For every sufficiently large split study prime, (6),(8) therefore give precisely
$$
       \text{original first digit}_d
          =\frac{A_2}{8}(p/d)\bar\lambda\sqrt d\,a_{d,p}\pmod\pi.
$$
Here $(p-3)!\equiv-1/2$, and all rational coefficients at these prime indices are $p$-integral by the linear-term deletion in (8). Thus failure of the infinitude in the question would give $a_{137,p},a_{219,p}\in p\mathbf Z_{(p)}$ for every sufficiently large rational prime; the inert indices vanish exactly. This congruence has not been ruled out.

### A divided invariant derivative and a second proof of the lower cancellations

Let $a_p=p+1-\#E(\mathbf F_p)$ for $E:y^2=x^3-x$ and let
$$
                U_p=(D^p-a_pD)/p!
$$
on the characteristic-zero good model at an ordinary study prime. It takes integral local functions with regular reduction to integral local functions on the corresponding smooth open: the numerator vanishes on the special fiber by $D^p=\alpha D$ and $a_p\equiv\alpha\bmod p$, and $p!/p$ is a unit. The same holds after an unramified scalar extension. Therefore $U_p$ induces a residue operator $\overline U_p$ that can be iterated.

We prove $\overline U_p=\Delta+c'D$ for a scalar $c'$ independent of the function. Over the local integral ring of a generic or regular base point, lift its translation germ to $h(t)=\sum_{j\ge0} (D^jh)(O)\,z(t)^j/j!$, writing $O$ for the origin of the translating variable. Use the linear-deleted coefficient $[t^p] B(t)\mathcal R_t h$, which is $\Delta$ plus a fixed scalar times $D$ by (8)'s proof. The constant has zero contribution since $4\nmid p$. For $1\le j\le p$ one has over characteristic zero
$$
         [t^p]B(t)z(t)^j=(p/j)[t^p] z(t)^j.
$$
For $2\le j<p$ the latter coefficient of $z^j$ is integral: it can involve $z$ only through degree $p-j+1<p$. The corresponding summands are therefore divisible by $p$ since $j!$ is a unit. For $j=p$ the coefficient is one. For $j=1$ the linear deletion subtracts the same scalar $[t^{p-1}]B(t)$ times $Dh(O)$. We obtain
$$
 [t^p]B(t)\mathcal R_t h
   = U_ph(O)+c_pDh(O)+p\,(\text{integral quantity})
$$
where $c_p=p[t^p]z(t)-[t^{p-1}]B(t)+a_p/p!$. All operations were first performed in characteristic zero. This $c_p$ is integral: take $h(t)=t$ in the same formula, using the integrality of the left side, $U_pt$ and $Dt(O)=1$. Reducing gives the asserted identity of operators, with possibly a different scalar due to the earlier choice of $\Delta$.

There is an independent way to verify the signed lower cancellations directly for this operator. In the unchanged measure of [053b R6, (4),(5)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md) one has $(D^{j(p-1)}f_d)(O)=\Omega^{-j(p-1)}\int x^{j(p-1)}d\mu_d\in p^2\mathcal O$ for $j=1,2$. On units this follows by expanding the constant and linear terms in $\exp(j(p-1)\log_p x)$, whose integrals vanish exactly; the rest is in $p^2$. On nonunits the integrand is divisible by $p^{p-1}$. Thus $(D^{p-1}f_d)(O)=0\bmod p$ and $(U_pD^{p-2}f_d)(O)=(D^{2p-2}-a_pD^{p-1})f_d(O)/p!=0\bmod p$. The same cancellations hold with $\Delta$ in place of $\overline U_p$. In particular either signed first digit in (6) also has the exact residue formula
$$
 -\frac{A_2}{4}(p/d)
 \frac{(D^{3p-3}-2a_pD^{2p-2}+a_p^2D^{p-1})f_d(O)}{(p!)^2}\pmod\pi .
$$
The integrality of the divided operator applies before the signed evaluation. This three-weight expression also follows at the level of scalar moments from the original measure; it is not an independent horizontal nonvanishing assertion.
