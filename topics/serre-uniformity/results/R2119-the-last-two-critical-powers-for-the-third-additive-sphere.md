# The last two critical powers for the third additive sphere

Work with the noncyclic second projective field in [the high additive test](R2119-the-high-additive-selmer-test-and-restriction-from-one-level-lower.md) and [the lower-level differential](R2119-a-lower-level-meromorphic-differential-for-the-last-additive-difference.md). Let $m=3$, $n=p+1$, $d=n-j$, $\Delta=T^p$, and use one sibling multiplicity throughout. Choose a second vertex $u_x$ over each initial line $x$ and a child $v_x$ of $u_x$. Put $\lambda_x=\lambda_{v_x}$, using the rooted normalizations. Choose $a'_x$ as in §1 of [the second-field additive test](R2119-exact-additive-descent-in-the-noncyclic-bad-second-field.md), scaling the common factor so that
$$
                      r_x=(a'_x)^{p-1}\in\mu_n.
$$
For a row $c=(c_x)$ define
$$
                  M_h(c)=\sum_x c_x\ell_x(J) r_x^h .
$$
Opposite indices are paired by Frobenius. The moments are periodic modulo $n$.

**Theorem.** The entire space $\Delta T^{d-2} B_3$ passes the $q$-finite condition. Modulo it a vector $\Delta T^{d-3}\sum_x c_x\lambda_x$ passes exactly when
$$
                           M_h(c)=0\qquad(1\le h\le j+1).                  \tag{1}
$$
In particular this critical quotient has dimension $1+\max(0,n-2j-3)$.

If $2j+2\ge n-1$, these spaces exhaust the finite part of $B_3$, of dimension
$$
                            n(p^2-p-d+2)+1.                               \tag{2}
$$
In the remaining case $j=n/3-1$, a finite vector of leading order $\Delta T^k$ with $k<d-3$ must have its leading row supported in moment indices
$$
                             p-k\le h\le n-p+k .                          \tag{3}
$$
In particular $k\ge n/2-1$. The statements hold with simultaneous testing at all places and on all indicated sibling inputs.

## 1. The translation of the cutoff

Let $H=L_2$, $t'=p^2$, $B'=j+dt'$, $J_*=B'+jp^3$. Write $F=F_x$ for the second leaf field so that $v_H=t' v_F$. By (1) of the lower-level differential the required lower-level test on $A=\sum c_u\ell_{x(u)}(J)R(X_u)$ is
$$
                 {\rm wt}_H dA>Q_H=p^4-(1-p^{-2})J_* .
$$
For a differential in a single $F$ its weight $w$ becomes $t'w+j(t'-1)$ by §3 of [the multiplicative calculation](R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field.md). Thus the cutoff in $F$ is
$$
 Q_F=\frac{Q_H-j(t'-1)}{t'}=(d-2)p-1+\kappa,\qquad
                      \kappa=j/p+d/p^2+j/p^4\in(0,1).
$$

We give also a value version of the criterion. Since $T$ has lower jump $B'$ over $H$ and $v_H(A)\ge-t'$, terms of exponent divisible by $p$ in its residue expansion contribute to $TA$ only at orders at least
$$
                  -t'+\min(pB',B'+v_H(p)).
$$
This exceeds $Q_H+B'$ for sufficiently large $p$, since $pB'/t'=pd+j/p$ and
$$
                          (Q_H+B')/t'=(d-1)p+\kappa .
$$
Terms of exponents prime to $p$ are shifted up by exactly $B'$ with distinct leading exponents, as in §2 of the multiplicative calculation. Hence the finite test is equivalent to
$$
                           v_H(TA)/t'>(d-1)p+\kappa .                     \tag{4}
$$
All the precision bounds are below $v_F(p)-2=pn-2$ in $F$-units, which allows the computation after clearing the poles. In applying $T$ to $A$, we may use the local axis generator since $H/K$ has the full first projective group. The changes of the lower markings and the chosen coordinates are common on the fixed auxiliary path, so the operator acts just by translating each $u$.

## 2. Coefficients of the meromorphic function

Write $s_x$ for the parameter of the second transverse point above $x$, $z_x=s_x^{p-1}$, $Y_x=z_x^{-n}$. These are the parameters of the second-field additive test. We have
$$
             R(X_{u_x})=\gamma\sum_{h=-1}^{p-2} f_{h+1}^p z_x^h
                                    +O_F(p-1) ,                           \tag{5}
$$
where $\gamma\ne0$ is common on the fixed path and $f_i$ are the logarithmic coefficients of the pointed unit on the terminal special curve in §3 of the high additive test.

Here are details. In §1 of the lower-level differential use $w$ for the third transverse point. On the characteristic-$p$ branch the coefficients of the deformation start at $w^{p(p-1)}$. The denominator $D_0(w)$ is $w^p$ times a unit series in $w^{p(p-1)}$. Indeed its tangent pairing vanishes on the relative Frobenius kernel in the first variable. The kernel is its own annihilator by duality of Frobenius and Verschiebung. Equivalently the map $P\mapsto e_p(P,-)$ restricted in the second variable to the Frobenius kernel factors in the first variable through Frobenius, by the dual-isogeny formula. Consequently $D_0$ comes from a series in $w^p,X$ on the branch. Use the scalar character and the leading order $p$ from that calculation. The numerator $G(w)$ is the pointed logarithmic derivative times the inverse invariant differential coefficient in the chosen coordinate. This latter multiplier is one modulo relative weight $p$ in $w$-valuation normalized by $v(w)=1/(p-1)$, by the additive special law and the deformation order. Hence the ratio $U(w^{p-1})$ there has coefficients proportional to $f_{h+1}$ at indices $-1\le h\le p-2$. By the dual comparison of §1 of the high additive test, $w^p$ agrees with $s_x$ modulo order $p$ in the present $F$-units. More precisely the third-to-second dual comparison gives order $p^2$ in third leaf units. Substituting this comparison in the $p$-th power of $U$ loses at most $1+1/(p-1)$ in the present units. The difference of the two sides in (5) belongs to $F$, so its integer order is at least $p-1$. This proves (5).

By the last-pair test we can take $f_2=f_0^p\ne0$ on a suitable path. The same path variations as in §1 of the second-field additive test give
$$
      s_x=a'_x U_1+(a'_x)^p V_1+O_F(p),\qquad
       v_F(U_1)=1/(p-1),\quad v_F(V_1)\ge p/(p-1) ,
$$
with $V_1$ replaced by $V_1+bU_1^p$ for $b\in\mathbf F_{p^2}$ while these $f_i$ are fixed. The special coordinates can be chosen by successive dual Frobenius as there. We extend $v_F=v_H/t'$ throughout the compositum in these formulas.

## 3. The critical power

Every application of $T$ in the individual $F$ increases the weight by at least $n$. The pole in (5) therefore shows that $\Delta T^{d-2} B_3$ passes (4), since $(d-1)n-1>(d-1)p+\kappa$.

For $\Delta T^{d-3}$ apply (4) with $K=d-2$ powers of $T$ on the lower-level function. The remaining relative cutoff is
$$
                        (d-1)p+\kappa-Kn=j+1+\kappa .
$$
Since $TY_x=A_*+O_F(p)$ with $A_*$ a common nonzero residue lift, by §2 of the second-field additive test we have
$$
 T^K z_x^h=(-A_*/n)^K h(h+n)\cdots(h+(K-1)n) z_x^{h+Kn}
                                     +O_F(h+Kn+p).
$$
Here the first coefficient is computed in the residue field in the range used. The formula follows by iterating the one-step binomial expansion, each operation increasing the lower bound on the error by $n$. The factors kill $h=-1,0$ since $K\ge2$, and are all nonzero for $1\le h\le j+1=p-K$. The errors from (5) and this formula lie beyond the cutoff.

Use $z_x^{h+Kn}=s_x^{(p-1)h+K(p^2-1)}$. In its expansion using $U_1,V_1$ above, a term with $i$ factors of $V_1$ increases the order by at least $i$ over the initial $h+Kn$. Its coefficient after summing over $x$ contains precisely $M_{h+i}(c)$. The error in $s_x$ has relative order at least $p-1/(p-1)$, so this proves sufficiency of (1). Conversely if $M_l$ is the first nonzero required moment, vary $b$ at weight $Kn+l$. The highest power $b^{l-1}$ comes from $h=1$, with coefficient a nonzero multiple of
$$
                       f_2^p\binom{p-1-K}{l-1} M_l(c).
$$
Indeed the exponent $(p-1)+K(p^2-1)$ reduces to $p-1-K$ modulo $p$, and $l-1\le j=p-1-K$. This detects the moment. A different choice of $u_x$ only adds terms at the next power, already finite.

## 4. Stability and the earlier powers

The stated moment restrictions are unaffected by transport. The residual normalizer changes the labels $r_x$ by a common factor and possibly inversion. The change of frame on $\lambda_x$ is the square of the scalar on the initial generator, up to a common factor from the pairing. This square is also exactly the change of $\ell_x(J)$ under that rescaling. Conjugation preserves the axis up to scalar in the first principal layer, so that modulo the next power the conditions use the same normalized moments. These assertions are the transport rule of §4 of the second-field additive test together with the action on the augmentation filtration in §4 of the high additive test. Frobenius accounts for inversion and the auxiliary group permutes the full set of tests.

By the high additive test all finite vectors belong to $\Delta B_3$. On the leading row each additional operator $g-1$ multiplies the coefficient at $x$ by $\ell_x(A)/\ell_x(J)$ and advances the order by one, where $A$ is its leading matrix. After extension of scalars these multipliers span $1,r_x,r_x^{-1}$. Indeed in the two conjugate eigen-coordinates of the nonsplit Cartan, the numerator runs over all quadratic forms in the coordinates while the denominator is proportional to their product. The ratio of the coordinates is $r_x$ or $r_x^{-1}$ up to a common factor. Thus a surviving row below order $d-3$ has moment support $S$ such that $S$ and every shift by at most $d-3-k$ in either direction lie in the set allowed by (1). This removes index zero for $k<d-3$ and leaves precisely the necessary range (3), empty when $2j+2\ge n-1$.

Finally the nonzero diagonal factors and the Fourier matrix on $\mu_n$ give dimension over $\mathbf F_p$ equal to the number of allowed indices, by the Frobenius pairing. There are $n$ cyclic blocks of length $p^2$ in $B_3$ and $\Delta=T^p$, giving (2).
