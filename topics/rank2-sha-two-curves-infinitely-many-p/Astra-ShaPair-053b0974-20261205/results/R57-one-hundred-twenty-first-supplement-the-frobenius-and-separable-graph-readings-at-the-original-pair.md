# The Frobenius and separable graph readings at the original pair of elliptic points

Let $E:y^2=x^3-d^2x$ with $d=219,\ P=(-144,1980), Q=(507,10296)$, and $T_\pm=(\pm d,0), T_0=(0,0)$. Use the original Gaussian ray of R57.106 and the additional splitting of R57.112,115,116. In particular $q\equiv13\bmod24,\ \pi=a+bi=-1\bmod 3$, $\Phi=-\pi$ is geometric-coordinate $q$-power Frobenius on $E$, and $E[3]$ is rational over $\mathbf F_q$. We use the same genus-two $C,\ W=(1,0), R_*=(13/5,396/125)$ and the projections $\phi_1,\phi_2$ of R57.119. The automorphism $c(r,s)=(-r,s)$ fixes $\phi_1$ and negates $\phi_2$; $\iota(r,s)=(r,-s)$ negates both. Thus
$$
 (\phi_1,\phi_2)R_*=(P,Q),\quad(\phi_1,\phi_2)cR_*=(P,-Q).
$$
The purpose of using both points over $P$ is to retain the two different translation signs at precisely the original $Q$ and $-Q$.

Write $Y_z=\psi(0,z)$ for $z\in E$. Let $S(U,V)=(-iV,-iU)$, $v=(1,1+i)^t,\ v^\perp=(-1+i,1)^t$, and $H_\lambda$ be the true even function on the original genus-two Jacobian as in R57.115. Retain the rational function on $E$
$$
  u(z)=\prod_{\{T,-T\}\subset E[3]\setminus\{0\}}
      {H_\lambda(Y_z+S\psi(vT))H_\lambda(Y_z-S\psi(vT))
        \over H_\lambda(Y_z+\psi(vT))H_\lambda(Y_z-\psi(vT))}.
$$
Each pair occurs once. One has $u(-z)=u(z)$ and $u(0)=1$: the numerator and denominator at zero agree by $S$-invariance. The original $L_q$ satisfies $L_q^3=\mathcal B_q^8 V^{-12a}$, and $n=(2a-a_q(E_*))/2$ uses the non-CM trace of R57.112. These definitions require no choices of roots of regulator values.

The regularity required at the new pure-axis arguments has a geometric proof. At a sufficiently large prime in the stated ray every genuine old root $R$ has $\Phi^2R=\iota R\ne R$. Its Frobenius orbit has length four. A rational point $Y'\notin L$ cannot lie on $jC+jR+l$ with $l\in L$, since the noncanonical degree-two class $Y'-l+2[W]$ would have a unique effective representative containing $R$. In particular all the translated evaluations at $Y_{2Q}$ in $u(2Q)$, and also $H_\lambda(Y_{2Q})$, are units, outside a fixed finite set of primes: $Y_{2Q}$ is a fixed nontorsion point, and a reduction of any of these points in $L$ would annihilate $[6]Y_{2Q}$. For $z=0$ the noncentral three-division arguments lie away from $L$. The same proof works at $2iQ$. On a variable elliptic axis the functions are genuine rational functions: an old translated genus-two curve cannot contain an elliptic curve. These arguments allow all subsequent readings over the residue field, with products over geometric normalization branches when necessary.

## The two-parameter norm on the original square

Put $k=x(U)-d,\ K_0=2d^2$ on $E_U$. Take the normalization $Z$, with all components, of the degree-four cover
$$
       {r-13/5\over r+13/5}={k^2\over K_0},\qquad
                     x(T')=k^2+K_0^2/k^2+1,\quad R=(r,s)\in C .
$$
Let $g=\phi_1R:Z\to E_X$. It has degree sixteen: $k^2$ has degree four on $E_U$, the auxiliary elliptic square root contributes degree two over a prescribed $R$, and $\phi_1$ has degree two. On $Z\times E_t$ use the variable centre $Y_{t-\phi_2R}$, and set $\widetilde X=(\rho_+(-3T'),\rho_-U)$ as in R57.116. For each of the $q+1$ true rows use $\delta_i\beta=e_\beta\beta'\delta_{++}$ and $\lambda_\beta=\lambda(l_{h(\beta)})$. With $F_i=\operatorname{Nm}_{\delta_i}H_\lambda$, define
$$
 F_t={\prod_\beta
          F_i(\delta_iY_{t-\phi_2R}+e_\beta\beta'\widetilde X)^{\lambda_\beta}
          \over F_{++}(\delta_{++}Y_{t-\phi_2R}+\widetilde X)^{2a}},
 \qquad
 \mathcal M_q(t,X)=\operatorname{Nm}_{1\times g} F_t .
                                                               \tag{1}
$$
The first expression is the full nine-sheet norm over $3T=U$, before any geometric branch is specialized. Equivalently its upper expression uses the original $X_0=\psi(vT+v^\perp T')$. Each $\beta$ permutes the appropriate entire three-division kernel according to R57.116 (4).

The transformation $U\mapsto T_+-U$ sends $k$ to $K_0/k$. Thus $j_0:(U,R,T')\mapsto(T_+-U,cR,-T')$ acts on $Z$ over $E_X$. On the square $\psi(vT_+)=l_{T_+}$, using $(1+i)T_+=T_0,\ FT_+=T_-$; its $\lambda$-sign is negative. Hence $\widetilde X\circ j_0=\delta_{++}l_{T_+}-\widetilde X$. The dyadic translation has negative sign in every transformed row, since every original $\beta$ fixes $L$. Evenness and translation of $F_i$ give $j_0^*F_t=1/F_{-t}$. On a $j_0$-pair the product in (1) therefore uses the exact differences
$$
 {F_i(Z_\beta)\over F_i(Z_\beta-\delta_iY_{2t})},
 \qquad Z_\beta=\delta_iY_{t-\phi_2R}+e_\beta\beta'\widetilde X,
$$
and the same base-row quotient to the exponent $-2a$. This is a pure shift on the second original elliptic leg. The involution $(U,R,T')\mapsto(-U,\iota R,-T')$ negates $g$ and both moving arguments after $t\mapsto-t$. Consequently
$$
   \mathcal M_q(-t,X)=\mathcal M_q(t,X)^{-1},\qquad
   \mathcal M_q(-t,-X)=\mathcal M_q(t,X).
$$
These are identities of rational functions on the original product of elliptic curves.

## The four physical flags and two actual graphs

The fibre of $g$ at $P$ has the markings $R_*$ at $U=T_+$ and $cR_*$ at $U=O$. Above each marking there are two geometric branches for $T'$, each of multiplicity four for $g$. Indeed $k$ has order two or minus two, $r\mp13/5$ has order four, the hyperelliptic cover and $\phi_1$ are unramified here, and the elliptic parameter of $T'=O$ has order two on both branches. No choice of a rational square root for a branch is needed. The nine lifts over the first marking are $T=T_++E[3]$, and over the second they are $E[3]$.

For variable $t$, the entire three-division calculation at these fibres gives the following identity on the axis $X=P$:
$$
      \left.\mathcal M_q(t,X)\right|_{X=P}
              =\left({u(t+Q)\over u(t-Q)}\right)^{8n}.               \tag{2}
$$
In fact the norm at each marking, for a centre $Y_z$ at which all evaluations are regular, is $u(z)^n$ by the true four-slope matrix. The central lift is one because $\sum_\beta\lambda_\beta=2a$. The marking at $T_+$ inverts the whole norm, by the translation sign just proved, and each result occurs with weight $2\cdot4=8$. This proves (2) first at a generic point and hence as a rational function. In particular its limit at $t=Q$ is $u(2Q)^{8n}$.

For the other order of specialization, first set $t=Q$ in (1) at the generic point of $E_X$, then let $X$ tend to $P$. At $R_*$ the centre now has order at least four, by $\phi_2R-Q=O(r-13/5)$ on these branches. At the central lift, the initial orders in a parameter of $U-T_+$ are one for $T-T_+$, two for $T'$, and at least four for this centre. The exceptional row therefore reads its genuine second direction before the centre or its Frobenius term. The central lift gives $L_q^{-1}$, including the sign of $l_{T_+}$; the other eight have product one by $u(0)=1$ and avoidance. Restriction of the remaining two branches at $cR_*$ is regular with value $u(2Q)^n$. This proves
$$
  \left(\left.\mathcal M_q(t,X)\right|_{t=Q}\right)(P)
      =u(2Q)^{8n}L_q^{-8},\qquad
  \left(\left.\mathcal M_q(t,X)\right|_{X=P}\right)(Q)
      =u(2Q)^{8n}.                                                   \tag{3}
$$
The respective restrictions exist at their generic points and the displayed final values are units. For example, at $t=Q$ their finite nonzero leading values on these branches exclude identically vanishing factors on the complete restriction. The two orders need not give the same value at the intersection of the flags. Simultaneous negation preserves the ratio and changing just one sign inverts it. Replacing the centre by $\psi(0,t-i\phi_2R)$ gives the corresponding two readings at $(iQ,P)$: the common factor is $u(2iQ)^{8n}$ and the ratio remains $L_q^{-8}$. Thus both displacement legs $Q,iQ$ used by the canonical Miller product can be retained on their original elliptic curve.

There is a version of (3) on genuine graphs leaving the marked pair. Let $h:E_t\to E_X$ be an endomorphism and take $X=P+h(t-Q)$. If $h$ has nonzero differential, then on the normalized pullback at either marking the parameter of $t-Q$ has order four over a uniformizer of the branch. The centre at $R_*$ again changes only in order at least four, whether or not its first coefficient cancels. Thus the value of this entire graph restriction at $t=Q$ is the first value in (3). If $h=\Phi$ or $-\Phi$, its inseparability order is $q$. On each pulled-back geometric branch a uniformizer gives orders four for $t-Q$ and $q$ for $U-T_+$ (or for the parameter of $U$ at $O$). To see this, the local equation equates a fourth power times a unit to a $q$-th power times a unit. The fourth root of a unit exists after strict henselization and $(4,q)=1$; the resulting one branch has ramification four over the parameter of $t-Q$. Now $\phi_2R-Q$ has order $4q$ on the relevant first marking, whereas the centre has order four along the original second axis. Every central row and the base row have this same nonzero leading direction, ahead of their own varying $X_0$. Its annihilator is rational and avoids every old root. The factors cancel by $\sum\lambda_\beta=2a$, also after the negative dyadic translation. All noncentral terms and the other marking stay regular as above. Multiplication over both $T'$-branches with their degree-four weights gives the second value in (3). The same argument works for a graph of inseparability order $q$ followed by a separable isogeny. In particular the ratio between a separable graph and the Frobenius graph at the actual pair, cubed, is
$$
              L_q^{-24}=\mathcal B_q^{-64} V^{96a}.                   \tag{4}
$$
This uses true graphs through $(Q,P)$; the centre, both global translations and the tangent tests are specified.

## The two exceptional divisors over the first marking

One can compute the varying part of the two transitions in (3). Use the standard parameter $s_0=-x(U-T_+)/y(U-T_+)$ above $R_*$ and $t_0=-x(t-Q)/y(t-Q)$. Write $e=(0,1)^t,\ A(w)=R_\lambda(\operatorname{ann}w)^2$ as a homogeneous rational function of a nonzero tangent direction. In all these formulas the regular lifts at $R_*$ contribute one in the limit, and the entire other marking contributes $u(2Q)^{8n}$ after the full norm. We compute the central lift over a single geometric branch before taking that norm.

Here $k=K_0s_0^2+\cdots$, from $x(T_++T)=d+2d^2/(x(T)-d)$. The elliptic parameter of $T'$ has initial term $c s_0^2$ with $c=1$ or $-1$. On the three-division central lift the parameter of $T-T_+$ starts with $s_0/3$. Set $b_\beta=(d\beta)v/3$, where $d\beta$ denotes the map on tangent vectors in the chosen reduction. At the first scale $t_0=z s_0$ the central reading on the exceptional projective line, as a rational function of $z$, is
$$
       \Psi_1(z)={A(ez+v/3)^{2a}\over
                   \prod_\beta A(ez+b_\beta)^{\lambda_\beta}} .
                                                                  \tag{5}
$$
The negative label $l_{T_+}$ explains the orientation. A term with $b_\beta=0$ is interpreted as the constant $A(e)$. Indeed for generic $z$ its first nonzero vector is $ez$, and similarly for a nonzero $b_\beta$ parallel to $e$ the entire factor extends constantly as a rational function on this exceptional divisor. A path passing exactly through the vanishing vector in such a parallel row can require another chart. The product over the residue field of (5) below is for its actual rational restriction with these common factors removed.

There are exactly two rows of these two types. With $v^\dagger v=3$ they are
$$
  \beta_*=-\bar\pi I-(\pi-\bar\pi) vv^\dagger/3,\qquad
  \beta_0=-\operatorname{diag}(\pi,\bar\pi).
$$
The first has integral Gaussian entries since $3\mid b$. It sends $v,v^\perp$ to $-\pi v,-\bar\pi v^\perp$, is an integral norm-$q$ Hamilton row and has real coordinate $-a=1\bmod4$. Its imaginary diagonal coordinate is $b/3$ and its real off-diagonal coordinate is a multiple of four. Thus $\lambda_{\beta_*}=-1$. The second has $\lambda_{\beta_0}=-1$ as well. A normalized nonexceptional row whose image line is the second coordinate axis has both upper entries divisible by $\pi$. Their Gaussian norms sum to $q$, and the upper right is even while the upper left has odd real part and even imaginary part. This forces upper right zero and upper left $-\pi$. The uniqueness of the first exceptional kernel is equivalently the norm-$q$ sphere bijection with the projective lines at $\pi$. In every other row $b_\beta$ and $e$ are independent over $\mathbf F_q$.

In the actual product normalization of the 48 homogeneous old quadratics,
$$
                      \prod_{w\in\mathbf P^1(\mathbf F_q)}A(w)=1 .
$$
For verification take representatives $(1,t)$ and the point at infinity. Each old homogeneous quadratic has two nonsplit conjugate roots and contributes the negative of its discriminant to this product before taking its exponent: for its affine leading coefficient $a_0$, the finite product is $-\operatorname{disc}/a_0$, and infinity supplies $a_0$. All discriminants equal $-4d$ and the total homogeneous exponent is zero. Applying an annihilator permutes the projective lines. Consequently for independent $w,e$ one has $\prod_{z\in\mathbf F_q} A(ez+w)=A(e)^{-1}$, while a constant factor gives $A(e)^q=A(e)$. Since $v/3$ is independent of $e$, this gives the whole finite-field product of the first chart:
$$
                   \prod_{z\in\mathbf F_q}\Psi_1(z)
                  =A(e)^{-2(\lambda_{\beta_*}+\lambda_{\beta_0})}
                  =A(e)^4.                                         \tag{6}
$$

At the second scale $t_0=z s_0^2$, all nonexceptional rows and the base row have their unchanged true directions. In the exceptional row the first vector is $e z-c\,\bar\pi v^\perp$ in the residue field; the parameter of $\phi_2R-Q$ still has order at least four. This time $e$ and $v^\perp$ are independent. The closure of the original physical path is $z=0$, for which the complete central reading is $L_q^{-1}$. Hence the exact rational restriction and its complete residue-field product are
$$
 \Psi_2(z)=L_q^{-1}
  \left({A(ez-c\bar\pi v^\perp)\over A(v^\perp)}\right)^{-\lambda_{\beta_*}},
 \qquad
 \prod_{z\in\mathbf F_q}\Psi_2(z)
       =L_q^{-1}\big(A(e)A(v^\perp)\big)^{\lambda_{\beta_*}} .         \tag{7}
$$
The factors $\bar\pi$ and $c$ are units in this reduction and their scalar multiples do not affect the projective terms in the full product. Evaluation on the Frobenius graph goes to $z=\infty$ in (5); a separable graph lands at $z=0$ in (7). The first complete product (6) is fixed. The second retains the original scalar, with the varying local direction now belonging to the unique explicitly identified norm-$q$ row. The collision with the second-axis Gaussian row at another point of (5) has not been counted as a new evaluation of the original path.

Finally the three actual graphs through the same point associated with the endomorphisms $a,bi,\pi=a+bi$ consist of two separable graphs and a Frobenius graph. The line through $[a](t-Q),[bi](t-Q)$ divided by the vertical through their sum gives the usual Miller addition function, with its graphs translated by the origin $X=P$. The results above distinguish their original marked readings. They do not evaluate the full proper and exceptional intersections of that line with the divisor of (1). In particular the equality of the full four-colour product with a power of the two-variable Poincaré–Miller value, and the desired infinite-prime nonvanishing, still require this arithmetic comparison or another nonvanishing input.
