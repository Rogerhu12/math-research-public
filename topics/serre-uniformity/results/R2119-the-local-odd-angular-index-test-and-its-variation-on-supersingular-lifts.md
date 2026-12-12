# The odd angular units at the supersingular prime

Suppose $E/\mathbf Q$ is a non-CM integral-$j$ source at an actual nonsplit-normalizer prime. Use the angular units $Y_{v,w}$, $W_m$, the index quotient $C_m$ and the character $\psi=\omega\epsilon_K$ of [the angular regulator theorem](R2119-all-odd-angular-regulators-and-their-exact-order-class-number-factors.md). Let $p>37$. Suppose $E$ has good supersingular reduction over $\mathbf Q_p$, or acquires it by a quadratic twist over $\mathbf Q_p$. A twist does not change the ratios of $x$-differences or the Cartan marking up to the scalars $\{\pm1\}$, so use a good short equation
$$
                   y^2=x^3+A x+B,\qquad \omega_E=dx/(2y).
$$
We use $L=K(\mu_p)^+$ and put $X(z)=\wp(z)$ for the Laurent series of $x$ in the parameter $z=\int_O^P\omega_E$, with $X(z)=z^{-2}+O(z^2)$. Write $X_i=[z^i]X$. We use the notation $\psi^j$ also for the Teichmüller lift.

**Theorem (proved).** For every odd $3\le j\le p-2$ put $k=(p+1)j$. Then
$$
 \boxed{\quad W_{p-1}\text{ spans the local }\psi^j
        \text{ unit lattice over }\mathbf Z_p
          \quad\Longleftrightarrow\quad X_{k-2}\not\equiv0\pmod p.\quad}   \tag{1}
$$
Here the local unit lattice is the pro-$p$ completion at the unique place over $p$. All the coefficients used in (1) are integral. Nonvanishing implies both that $W_{p-1}$ is saturated on the global $\psi^j$ component and that the global units localize onto this local component. In the range of the angular regulator theorem, the $\psi^j$ component of $C_{p-1}[p^\infty]$ vanishes in this case. Vanishing of the coefficient alone need not imply failure of global saturation. For $m\mid p-1$ with odd quotient one has the same conclusions on every $\psi^j$ factoring through $\operatorname{Gal}(A_m/\mathbf Q)$. On $j=1$ local and global saturation already follow from the primitive first wild character in [the Miller calculation](R2119-first-cartan-exit-and-the-two-divided-classes-of-the-actual-pole-ideal.md), outside the division by $k-1$ used below.

For a fixed supersingular special fibre over $\mathbf F_p$ the coefficient in (1) is an explicit polynomial of one freely varying first-order lifting parameter $c\in\mathbf F_p$. Its degree is bounded by
$$
 \begin{array}{c|c}
   j&\text{degree bound}\\ \hline
   j<(p-1)/2&j\\
   j=(p-1)/2\text{ or }(p+1)/2&(p+1)/2\\
   j>(p+1)/2&p-j .
 \end{array}                                                        \tag{2}
$$
The middle bound is attained unconditionally, for the one of these two integers which is odd. The first bound is attained if $X_{2j-2}\not\equiv0$, and the last if $X_{2j-p-1}\not\equiv0$. These low coefficients are independent of the lift. In particular the middle angular character is locally saturated for at least $(p-1)/2$ of the $p$ lifting parameters, and the same root count with the corresponding degree applies to every row when the stated low coefficient is nonzero. The full polynomial formula below tests the other cases too. These are statements on the local lifting parameter, without any presumption that an actual global source has a generic parameter.

## 1. A coordinate on the entire nonzero torsion orbit

Use the odd parameter $t=-x/y$. On the special fibre $[p]$ is the negative of the square of Frobenius since $a_p=0$. Thus the full multiplication series over $\mathbf Z_p$ has the form
$$
                 [p](t)=-t^{p^2}+p L_0(t),
                \qquad L_0(t)\in t+t^2\mathbf Z_p[[t]].
$$
Set $M=p^2-1$ and choose $\lambda^M=p$. There is a unique series $t(T)\in T+T^2\mathbf Z_p[[T]]$ satisfying
$$
                     t(T)=T\big(L_0(t(T))/t(T)\big)^{1/M}.
$$
This follows by integral binomial expansion and series inversion at a unit derivative. The $p^2-1$ points of parameters $t(\lambda[v])$, $v\in\mathbf F_{p^2}^\times$, are exactly the nonzero $p$-torsion, where $[v]$ denotes Teichmüller lifting. Indeed these give distinct nonzero solutions of $[p](t)=0$, distinguished by $t/\lambda$ on reduction. The label is additive since the formal addition law has linear part $t_1+t_2$. Inertia acts on these labels through all of $\mathbf F_{p^2}^\times$, by multiplication, since $T^M-p$ is Eisenstein over the unramified quadratic field and this field contains $\mu_M$. Thus its multiplicative Cartan is the chosen Cartan. More explicitly the sign field is unramified at $p$, so inertia lies in the chosen Cartan and the orders agree. Two such field coordinates differ by multiplication and possibly conjugation, which only permutes the labels in the saturation test.

The formal logarithm $z(t)$ is integral through degree $p^2-1$ and
$$
                     z(t)\equiv L_0(t)\pmod{p,t^{p^2}}.             \tag{3}
$$
To see this, use $z([p](t))=p z(t)$ and truncate before degree $p^2$. The term of degree $r\ge2$ in the outer logarithm contributes after division by $p$ a series of valuation at least $r-1-v_p(r)$, since the coefficients of $dz/dt$ are integral. The linear term gives $L_0$. In characteristic $p$ the power series $(L_0(t)/t)^{-1/M}$ agrees with $L_0(t)/t$ modulo $t^{p^2}$ since $-1/M\in1+p^2\mathbf Z_p$. Thus the inverse coordinate $T=t(L_0(t)/t)^{-1/M}$ agrees with $z(t)$ modulo $(p,t^{p^2})$. Inverting, we obtain
$$
                 T^2 x(t(T))\equiv T^2 X(T)\pmod{p,T^M}.           \tag{4}
$$
In particular the Laurent coefficients needed in (1) are integral. These computations take place in truncated power series, and do not evaluate the formal logarithm at a nonzero torsion point.

## 2. Logarithmic derivatives on the tame local quotient

The local field $L_{\mathfrak p}$ has ramification degree $p-1$ and residue field $\mathbf F_p$. Its inertia acts by $\psi$ on a uniformizer modulo its square, since the leading parameter $\lambda$ above has inertia multiplier $u$ and the norm gives $u^{p+1}$. The completion of $K(\mu_p)$ is the compositum of the unramified quadratic field and $\mathbf Q_p(\mu_p)$. The involution cutting out $L$ acts by inversion on $\mu_p$, so $L_{\mathfrak p}$ contains no $\mu_p$. For the principal local units $U_1$ one has $U_1^p=U_p$, where $U_s=1+\mathfrak p^s$. The inclusion follows by the binomial theorem and both indices in $U_1$ equal $p^{p-1}$ by the torsion-free local unit rank and the residue field. In particular reduction modulo $p$ detects the full unit quotient modulo $p$th powers at every nontrivial inertia character, since $U_{p-1}/U_p$ has trivial character.

Over the unramified quadratic field adjoined $\lambda$, reduction of the integer ring modulo $p$ gives $\mathbf F_{p^2}[T]/(T^M)$ with $T$ the image of $\lambda$. Positive exponents from local units of $L$ must be multiples of $p+1$ by inertia. For such a unit represented by $f(T)$, the coefficient
$$
                   [T^k]\,T\frac{f'(T)}{f(T)}
$$
is additive under multiplication and has character $\psi^j$ under inertia when $k=(p+1)j$. It detects that component modulo $p$th powers. Indeed each of the $p-2$ nontrivial characters occurs once in the graded principal unit quotient modulo $p$ by the valuation filtration. On the grade $j$, differentiating a leading term of degree $k$ multiplies it by the nonzero scalar $k\bmod p$. Distinct characters separate since $p-1$ is prime to $p$.

For $v,w$ nonzero with $v\ne\pm w$ put
$$
      G_{v,w}(T)=
       \frac{T^2(X([v]T)-X([w]T))}{[v]^{-2}-[w]^{-2}}.
$$
By (4) the reductions of these series compute the normalized $x$-differences. The constant factors of a ratio do not affect this logarithmic derivative. The Weierstrass addition formula gives
$$
 \frac{d^2}{dT^2}\log\big(X(VT)-X(WT)\big)
  =-(V+W)^2 X((V+W)T)-(V-W)^2 X((V-W)T)
                    +2V^2X(VT)+2W^2X(WT).
$$
Here $V=[v],W=[w]$ and the identity is on formal Laurent series in characteristic zero. For instance one can differentiate the sigma addition identity twice, or expand the two addition formulas for $X(u\pm v)$ and use $(X')^2=4(X^3+AX+B)$. The normalization by $T^2$ changes only the coefficient at $T^{-2}$ of the second derivative. Comparing the coefficient at $T^{k-2}$ and reducing modulo $p$ gives
$$
 (k-1)[T^k]\,T\frac{G'_{v,w}}{G_{v,w}}
   =-X_{k-2}\big((v+w)^k+(v-w)^k-2v^k-2w^k\big).                  \tag{5}
$$
In this formula $k-1\equiv j-1\ne0\bmod p$. The expression in parentheses is
$$
                 N(v+w)^j+N(v-w)^j-2N(v)^j-2N(w)^j.
$$
It is unchanged on multiplication by the norm-one group or simultaneous conjugation, and negated on multiplication by the element of norm $-1$. Consequently the left hand coefficient for the complete product $Y_{v,w}$ is the one for $G_{v,w}$ multiplied by $4(p+1)$. The bracket is nonzero for some pair, since by the angular lattice calculation the ideal of the four-term differences in $\mathbf Z[G]/(1+[-1])$ has mod-$p$ quotient supported only on the character $[b]\mapsto b$. Equivalently if the bracket always vanished then the map $v\mapsto N(v)^j$ would be a norm-one invariant quadratic form over $\mathbf F_p$, hence a multiple of $N(v)$, which is impossible for the present $j$. This proves (1). Relative norms to $A_m$ multiply each retained component by the prime-to-$p$ scalar $[L:A_m]$. Since the corresponding global unit component has rank one by Dirichlet, a nonzero local class forces the claimed global saturation.

## 3. Variation over the lifts

Fix a reference lift and reduce its coefficients $X_i$ modulo $p$. For any other lift of the same short special fibre write its logarithm as $z_1(t)$. The composite of $z_1$ with the inverse of $z$ is additive modulo $p$ through degrees strictly less than $p^2$, since the two formal laws have the same reduction and (3) allows integral truncation. An additive series in this range with linear term one is $T+cT^p$. This follows by comparing the mixed binomial coefficients, which all vanish modulo $p$ only for a $p$-power exponent. Therefore the new Laurent series is
$$
                    X(T-cT^p)
$$
after multiplication by $T^2$ and reduction modulo $(p,T^M)$. This uses that the original $x(t)$ expansions agree after reduction. It gives the following formula for the coefficient in (1):
$$
       P_j(c)=\sum_{r=0}^{\lfloor k/(p-1)\rfloor}
                  \binom{k-2-r(p-1)}{r}
                         X_{k-2-r(p-1)}(-c)^r .                  \tag{6}
$$
Use the usual generalized binomial coefficient at $-2$ and set $X_{-1}=0$.

The parameter is
$$
              c\equiv [t^p](z_1-z)=
                  \frac{\mathcal H(A_1,B_1)-\mathcal H(A,B)}p
                          \pmod p,\qquad
  \mathcal H(A,B)=[x^{p-1}](x^3+Ax+B)^{(p-1)/2}.
$$
Indeed Lagrange inversion with $u=x^{-1/2}$, $t=u/(1+A u^4+B u^6)^{1/2}$ and $dz=du/(1+A u^4+B u^6)^{1/2}$ gives $[t^p]z=\mathcal H/p$. The comparison of the two logarithms gives the first equality. The differential of $\mathcal H$ in $A,B$ is nonzero at a smooth supersingular fibre. To verify this over the algebraic closure, write the fibre in Legendre form, translate to a short cubic, and vary its Legendre parameter. Translation does not change the coefficient at $x^{p-1}$ modulo $p$ for polynomials of degree below $2p-1$, by binomial coefficients. A fixed nonzero scaling only multiplies the Hasse coefficient by a unit. The Legendre polynomial for this coefficient up to sign is
$$
                      \sum_{r=0}^b\binom{b}{r}^2 z^r,
                          \qquad b=(p-1)/2.
$$
It has nonzero values at $0,1$ and satisfies $z(1-z)f''+(1-(1-2b)z)f'-b^2f=0$ by coefficient comparison. A double root away from $0,1$ would force all derivatives through degree $b<p$ to vanish. This proves simplicity and the assertion on the differential. Hence changing $A,B$ modulo $p^2$ above the given special fibre makes $c$ range over $\mathbf F_p$, with equal fibre sizes.

## 4. Top coefficients in the two ranges

For $j<(p-1)/2$ the highest possible power in (6) is $r=j$, with coefficient $\binom{2j-2}{j}X_{2j-2}$ in powers of $-c$. The binomial is a unit. For $j=(p-1)/2$ the highest possible power is $r=(p+1)/2$, with coefficient $\binom{-2}{r}X_{-2}$, a unit as well.

For the other half we record two coefficient identities on the special fibre. Write $D=d/\omega_E$ and $\Xi=D^{p-2}x$. One has
$$
  X_{p-1}\ne0,\qquad X_{sp-1}=0\quad(2\le s\le p-2),\qquad
  X_{(s+1)p-2}=-X_{s-1}/s\quad(2\le s\le p-2)                    \tag{7}
$$
in $\mathbf F_p$. For the first two assertions, $D^{p-1}x$ is constant. It has no pole at infinity since the principal term $z^{-2}$ has zero derivative of order $p-1$ in characteristic $p$, and $D$ is regular elsewhere. The constant is nonzero, as can be checked using Cartier on $x\omega_E$. In more detail, in short or translated monic coordinates $y^2=f(x)$ its relevant Cartier coefficient is $[x^{p-2}]f^{(p-1)/2}$, since $x\omega_E=x f^{(p-1)/2}dx/(2y^p)$ and the numerator has degree below $2p-1$. In the local coordinate of the formal logarithm this coefficient is nonzero exactly when $X_{p-1}$ is nonzero. One may use the truncated integral coordinate (3), whose differential agrees with $\omega_E$ to order well beyond $p+1$. Translation of $x$ adds only a multiple of $\omega_E$, whose Cartier image vanishes. To see the coefficient is nonzero, choose Legendre coordinates so that $f=x(x-1)(x-\lambda_0)$ with $\lambda_0\ne0,1$. For $g=f^{(p-1)/2}=\sum h_i x^i$ one has $2fg'+f'g=0$. If $h_{p-2}=h_{p-1}=0$, comparing $x^r$ for $r=p-1,p-2,\ldots,(p+3)/2$ successively gives $h_{r-2}=0$, since its coefficient is $2r-1$, a unit in this range, and the other terms have larger indices. This contradicts $h_{(p-1)/2}\ne0$. The vanishing at the higher indices in (7) now follows by comparing positive-degree terms of the constant $D^{p-1}x$ in the same coordinate.

For the last assertion in (7), choose an integer $a$ generating $\mathbf F_p^\times$ modulo $p$, $2\le a<p$. Use the rational elliptic function
$$
                      f_a(z)=\zeta(a z)-a\zeta(z),
$$
where $\zeta'=-X$ and the Laurent series is odd. Its construction needs no analytic uniformization in the residue field. In characteristic zero it is the sum of the chord slopes obtained from the addition formula for $\zeta((r+1)z)-\zeta(rz)-\zeta(z)$, $1\le r<a$, using the tangent for $r=1$. Thus it reduces to a rational function on the good fibre, odd with at most simple poles, with residues in $\mathbf F_p$ in the local coordinate for $\omega_E$. More explicitly these poles lie on $E[a]$, with residue $1/a$ at nonzero points and $1/a-a$ at zero. To justify the reduction, the chord formulas reduce at the generic point since the denominators for $r>1$ do not vanish identically. Horizontal poles outside $E[a]$ cancel on the generic fibre, and on the smooth good model the divisor bound by the étale $E[a]$ extends by normality since there is no vertical pole. The same formulas or the generic residues then give the residue assertions on reduction.

In characteristic $p$ the function $D^{p-1}f_a+f_a^p$ has no poles. Indeed in the translated coordinate (3) a simple pole of residue $b$ contributes $-b z^{-p}$ and $b^p z^{-p}$, respectively. The function is odd and hence zero. Since $D f_a=-a x([a]P)+a x(P)$, we get the rational identity
$$
                         \Xi([a]P)-a\Xi(P)=f_a(P)^p .
$$
For $2\le s\le p-2$, compare terms in degree $sp$ using (3). In this range $[a]$ is multiplication by $a$ on the truncated logarithm and the coordinate error in a pole of order $p$ is beyond the degrees used. The coefficient of $\Xi$ at degree $sp$ is $X_{(s+1)p-2}$ by $(p-2)!=1$ modulo $p$. The coefficient of $f_a$ at degree $s$ is $-(a^s-a) X_{s-1}/s$ by its first derivative. Since $a^{sp}-a=a^s-a\ne0$, this proves the last formula of (7).

For $j\ge(p+1)/2$ the formal maximum of $r$ in (6) is $j+1$. If $r>p-j+1$, the binomial vanishes modulo $p$, since the upper index has residue $j+r-2-p<r$ and is nonnegative. At $r=p-j+1$ the index is $(2j-p)p-1$. This gives a unit times $X_{p-1}$ when $j=(p+1)/2$, proving the middle assertion in (2). For $j>(p+1)/2$ this term vanishes by (7). The term at $r=p-j$ has coefficient
$$
                  \binom{p-2}{p-j}\,X_{(2j-p+1)p-2}
                    =-\binom{p-2}{p-j}\frac{X_{2j-p-1}}{2j-p}
$$
in powers of $-c$. This proves (2) and all the stated leading-coefficient tests.


## 5. The remaining potential-good cases at an actual prime

For an actual integral source the local test extends to every other reduction case. For a minimal short equation let $\delta$ be the discriminant valuation, and pass to the good short equation by dividing $A,B$ by $p^{\delta/3},p^{\delta/2}$ respectively. This is the same scaling used in [the coordinate unit theorem, §1](R2119-all-exact-order-class-numbers-on-the-actual-torsion-coordinate-field.md). For $\delta=0,6$ the preceding argument already applies. For the other possibilities use the following equations in (1):
$$
 \begin{array}{c|c|c}
       \delta&\text{good scaled coefficients}&
       \text{coefficients to use in (1)}\\ \hline
     2,4,8,10 &(A',B')&(0,B')\\
     3,9 &(A',B')&(A',0).
 \end{array}                                                        \tag{8}
$$
The equation in the last column is a good CM lift over $\mathbf Z_p$ with the actual unit coefficient. Thus all the nontrivial odd local readings reduce exactly to the corresponding readings for the indicated CM lift. This statement only identifies the local test.

Indeed the scaled coefficients are integral over $\mathbf Q_p(p^{1/12})$, and in each row the coefficient retained in the last column is a rational $p$-adic unit. The other coefficient, denoted by $b$, has positive nonintegral valuation $w$ if nonzero. The special fibre is supersingular by the local comparison in [the coordinate unit theorem, §1](R2119-all-exact-order-class-numbers-on-the-actual-torsion-coordinate-field.md). In the first row this forces $p\equiv-1\bmod3$, and in the second $p\equiv-1\bmod4$, also seen by the Hasse polynomial. The Hasse coefficient has nonzero derivative in the direction of $b$. Indeed its full differential is nonzero by §3 and scaling preserves vanishing, with the scaling tangent in the direction of the retained unit.

We claim $w>1$. If $0<w<1$, the coefficient of $t^p$ in the multiplication series has valuation exactly $w$. In fact it is congruent to $\mathcal H$ modulo $p$ by the logarithm identity through degree $p$ and the formula for $[t^p]z$ in §3. More explicitly the coefficients of $[p]$ in degrees below $p$ are divisible by $p$ over the universal short equation, and the nonlinear logarithm terms involving them in degree $p$ are divisible by $p$ as well. The polynomial $\mathcal H$ has the simple zero just described at $b=0$ modulo $p$. For every exponent strictly between $p$ and $p^2$, the multiplication coefficient has valuation at least $w$, by comparison with the integral CM lift in the last column of (8), where these coefficients are divisible by $p$. The coefficient at $p^2$ is a unit. Since $w\le 2/3<p/(p+1)$, the Newton polygon therefore has an edge from $(p,w)$ to $(p^2,0)$. It gives nonzero torsion parameters of valuation $w/(p(p-1))$. The denominator is divisible by $p$, contrary to tameness of the scaling extension and the prime-to-$p$ order of the residual normalizer. This proves the claim.

Let $\mathcal O$ be the ring of integers after the scaling extension and the unramified quadratic extension, and work first over $\mathcal O/p\mathcal O$ with a **formal** variable $T$. Since $w>1$, the multiplication series is again $-t^{p^2}$ modulo $p$, so the torsion coordinate and (3)–(4) remain valid over this coefficient ring. Its residue field gives the same additive labeling by $t/\lambda$ as before. This labeling uses the actual Cartan up to multiplication and conjugation. Indeed inertia fixing the scaling field acts by all twelfth powers of $\mathbf F_{p^2}^\times$ on the labels, since $12\mid M$ and one can take $p^{1/12}=\lambda^{M/12}$. This subgroup contains a nonscalar for $p>37$ and its centralizer is the full multiplicative Cartan. It lies in the given Cartan since the sign field is unramified at $p$.

Over $\mathcal O/p\mathcal O$ the comparison in §3 gives the same substitution $T-cT^p$ relative to the good CM reference lift, with $v_p(c)\ge w-1$ for a lift of $c$. The proof of additivity there works over this coefficient ring, since every nonzero binomial coefficient modulo $p$ is a unit. The bound on $c$ follows from $\mathcal H/p$. In the first row $c^3=0$ in this ring and in the second $c^2=0$. The CM expansion has $X_i=0$ unless $i+2$ is divisible by $6$ in the first row and by $4$ in the second, by the corresponding automorphism. For $k=(p+1)j$ the indices in (6) can therefore contribute only for $3\mid r$ in the first row and $2\mid r$ in the second. All the positive powers of $c$ there vanish. This proves the coefficient comparison for every such $k<M$.

To justify passage back to actual local units in the presence of nilpotents, take the normalized products of the $G_{v,w}(T)$ in §2, including the norm-one orbit, the denominator and the conjugate pair. They are invariant under multiplying $T$ by every Teichmüller lift of norm one. Thus only powers $(p+1)j$ occur before $T^M$. The coefficient comparison via (5) gives identical logarithmic derivatives in those degrees for $2\le j\le p-2$. At $j=1$ one cannot divide by $k-1$, so we verify this coefficient separately. The leading discrepancy between the two $X$ expansions through weight $p+1$ can only be
$$
                 (T-cT^p)^{-2}-T^{-2}=2cT^{p-3}
                         \pmod{T^{p}},
$$
since the CM short series has no constant term. Each normalized difference starts with $1+O(T^4)$, so this discrepancy can change the individual normalized factors only at weight $p-1$ in degrees at most $p+1$, with no effect at $p+1$ including in their products or inverses. The weight $p-1$ disappears after the norm-one product. This proves agreement also at $p+1$. All the positive exponents $(p+1)j<M$ are prime to $p$, so the two normalized products agree modulo $(p,T^M)$ by comparing the logarithmic derivative of their quotient. Their constant multipliers agree by construction. Only now evaluate at $T=\lambda$, where $T^M=p$. The two actual products agree modulo $p$ in the common local extension, hence in the subfield $L_{\mathfrak p}$ under the tame norm character. The criterion in §2 proves (8).
