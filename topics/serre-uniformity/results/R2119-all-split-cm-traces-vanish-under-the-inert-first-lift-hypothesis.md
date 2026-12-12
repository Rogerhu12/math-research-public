# Every split CM trace vanishes under the inert first-lift hypothesis

Use the notation and hypotheses of [the ordinary CM trace theorem](R2119-ordinary-cm-traces-from-the-inert-first-lift-kernel.md). Thus $H$ is the Hasse invariant, $J$ is the elliptic invariant, $f\in S_{p-1}$, $U_f$ annihilates all inert CM traces and $R=f/H\in K(J)$. Let $t_D(R)$ denote the ordinary CM trace at a negative discriminant $-D$ with $(-D/p)=1$, with the usual imprimitive terms and effective automorphism weights.

**Theorem (proved).** For all sufficiently large primes $p$ one has
$$
                       t_D(R)=0
         \qquad\text{for every }D>0\text{ with }(-D/p)=1.          \tag{1}
$$
This holds also for the primitive traces and for every good Hecke translate of $f$. The finite exceptional-prime restriction in the proof is effective.

Put $U_D=D t_D(R)$ for the indicated $D$, and put $U_D=0$ for all other integers, including nonpositive indices and invalid discriminants. The proof uses two recurrences with coefficients
$$
     A(m,z)=15z^2-18mz-8m^2,\qquad
     B(m,z)=z(14z^2-39mz+12m^2).
$$
For every $p>37$, every $m>1$ prime to $p$ and every such $f$, we will prove
$$
       \sum_{s\in\mathbf Z} A(m,s^2)U_{4m-s^2}=0,\qquad
       \sum_{s\in\mathbf Z} B(m,s^2)U_{4m-s^2}=0 .                 \tag{2}
$$
The new issue in removing the size restriction on $m$ is that the two maps of a tame correspondence can have higher-order contact at their fixed points, even on the ordinary locus.

## 1. Four projected trace identities

Use §§1–3 of the ordinary CM trace theorem, with $m$ in place of $n$, excluding the scalar kernel when $m$ is a square. Index the rows by $a=1,2,3,4$. Keep the first two rows of its table (3), and adjoin
$$
\begin{array}{c|c|ccc|ccc}
 a&(r,l)&u_r&e_r&c_r&u_l&e_l&c_l\\\hline
 3 &(6,p-5)& E_4^2&1&1/7 & E_4^2/\Delta&0&-1/5\\
 4 &(8,p-7)& E_4 E_6&1&1/9 & E_6/\Delta&0&-1/7 .
\end{array}                                                       \tag{3}
$$
The same spectral separation holds. For $r=6,8$ the two spaces of representatives are $S_{p+1+r}/\beta$ and $M_l$ since $S_{r+2}=S_r=0$. All lower systems are ordinary by the nonordinary companion in weight $r+2$, where the cusp space is zero. Their inertia exponents are $\{2,r+1\}$ while the two upper blocks have ordinary exponents $\{1,r+2\}$ and $\{r,3\}$. Thus the full lower projection is available. In row three the extra allowed elliptic class is $0$ when supersingular. At this class both $u_i$ have order two, canceling the order-two pole of $G_z=H/(J-J(z))$ when $J(z)=0$. In row four the extra allowed elliptic class is $1728$ when supersingular, and the cancellation is by the simple zero of $E_6$. The normalizing formula (4) of that theorem follows in each case in the same way. At any excluded elliptic class $\partial J/u_i$ vanishes. The cusp check applies unchanged, since the only new inverse cusp factors are single powers of $\Delta^{-1}$.

For $a\ge2$ divide both the projected trace and the differential $\Omega$ in (5) of that theorem by $m^a$, and leave row one unchanged. We continue to use $X=J(x),Y=J(y)$ on the source and target of the tame correspondence. At a fixed point with a chosen identification and differential multiplier $u$, put $t=u^2/m$. The coefficients multiplying $R(Y)dX/(Y-X)$ in these normalized differentials take the values
$$
          C_a(t)=\frac{t^{a+1}}{2a+1}-\frac{t^{1-a}}{2a-1} .        \tag{4}
$$
Indeed for $a\ge2$ the weights of the $u_i$ in the two positions are $2a+2,2-2a$. Row one has the same two weights with reversed order.

At nonelliptic supersingular fixed points with $t\ne1$ the cancellation in (8)–(10) of the ordinary CM theorem applies to all four rows. To check the last step for the new rows, the normalized factor $u^r/m^a$ is $t^a$ and
$$
           -2t^a+\sum_i (k_i-1) C_{a,i}(t)/t=t^{-a}-t^a,
$$
where $C_{a,i}$ denotes the individual signed terms of (4) and $k_i$ is the corresponding weight. This changes sign on the dual isogeny. Row one has the earlier antisymmetric expression. The remaining multiples of $U_f$ sum to zero in the CM classes. For $t\ne1$ the characteristic-polynomial discriminant is a unit modulo $p$, so the fixed-lift and class-group count used there still applies. The elliptic terms with such a chosen scalar contribute zero since $R$ vanishes at both elliptic invariants and $U_f$ is zero above any supersingular elliptic class.

## 2. Cancellation at arbitrary contacts

Take any coefficients $w_a$ satisfying
$$
             \sum_a w_a=0,\qquad \sum_a w_a C_a(1)=0.               \tag{5}
$$
Then $C(t)=\sum_a w_a C_a(t)$ has a zero of order at least three at $1$. Indeed
$$
       C_a'(1)=1+C_a(1)/2,\qquad C_a''(1)=1/2-C_a(1)/4 .
$$

Here are the local computations at contacts of the two maps. For each individual term of weight $k_i$ put
$$
                 v_i(J)=u_i/(\partial J)^{k_i/2}.
$$
This is a rational function of $J$. The coefficient in the corresponding normalized differential is exactly
$$
          c_i \left(\frac{dY}{dX}\right)^{k_i/2}
                            \frac{v_i(Y)}{v_i(X)} .                 \tag{6}
$$
Indeed $(\partial J)(y)=m(dY/dX)(\partial J)(x)$, and the $m$ factors from the quotient rule in the two columns cancel the normalizations just made. This includes the reversed first row, where the constants in the two columns are $-1,1/3$. Denote the sum of (6) over columns and rows with coefficients $w_a$ by $C(x,y)$.

At a nonelliptic fixed point with $t=1$ use $z=X-X_0$ and $E=Y-X$ of order $b\ge2$. Its order is finite since all scalar components have been removed, as also seen from the leading terms at the cusps. Each $v_i$ is a unit there, and $dY/dX=1+O(z^{b-1})$. Equation (5) and the triple zero show
$$
       C(x,y)= E\sum_{a,i} w_a c_i\frac{v_i'}{v_i}(X_0)
                                   +O(z^{b+1}),                    \tag{7}
$$
where the prime denotes $d/dJ$. Indeed $3(b-1)\ge b+1$. Thus the ordinary residue is zero. At a supersingular point use the source Serre parameter instead to express the residue of $R(Y)C(x,y)dX/E$. It is
$$
               \frac{f(x)}{\beta_x}
                         \sum_{a,i} w_a c_i (D_i-k_i L) ,
       \quad D_i=\partial u_i/u_i,\quad L=\partial^2J/(2\partial J).
$$
The projected diagonal terms of (9) of the ordinary CM theorem give exactly this. In fact the $\partial f$ term cancels by $\sum_a w_a=0$, and the remaining expression there uses $D_i-L$ in place of $D_i-k_i L$. The difference is zero by $2C'(1)-C(1)=0$. This argument uses no CM lift at a contact.

At an elliptic fixed point let $e=2$ or $3$ be its effective order. The terms on the supersingular trace side vanish separately when applicable. If $Y-X$ has order $e$ the residue vanishes by $R(Y)=0$ at the point, as before. If $Y-X$ has order $b>e$ in a transverse parameter $z$, then $dY/dX=1+O(z^{b-e})$. Every $v_i(Y)/v_i(X)=1+O(z^{b-e})$ as well, even at a zero or pole, since $X-X_0$ has order $e$. Hence $C(x,y)=O(z^{b-e})$ by (5). As $R(Y)=O(z^e)$ the differential has order at least $e-1$ and contributes zero. This covers a fixed elliptic class irrespective of the identification used to compute the tangent.

## 3. The two polynomial weights

We can now sum the residue theorem as in §4 of the ordinary CM theorem. The supersingular sum cancels against the projected trace. The ordinary nonelliptic transverse terms are precisely the split-discriminant terms. For trace $s$ put $T=s^2/m=t+2+t^{-1}$ and $D_j(t)=\sum_{i=-j}^j t^i$. The paired coefficient for row $a$ is
$$
              P_a(T)=\frac{D_a(t)}{2a+1}+\frac{D_{a-1}(t)}{2a-1}
$$
by summing $C_a(t)/(t-1)$ at $t,t^{-1}$. Thus the sum of the ordinary traces weighted by $\sum w_a P_a(T)$ vanishes whenever (5) holds. Use
$$
                     (w_a)=(1,-8,7,0),\qquad (0,1,-4,3),
$$
which both satisfy (5) since $C_a(1)=-2/(4a^2-1)$. Their respective polynomials, multiplied by $15,105$, are
$$
    (T-4)(15T^2-18T-8),\qquad
    (T-4)(35T^3-120T^2+57T+12).
$$
Twice the second plus three times the first is $5T(T-4)(14T^2-39T+12)$. Using $T-4=-(4m-s^2)/m$ and clearing powers of $m$ proves (2).

## 4. The first possible nonzero traces

Let $\mathcal H$ be the span of all good Hecke translates of the given $f$, including $f$ itself. Every member satisfies (2). We use the imprimitive relation
$$
          t_{4k}(R)= t_k((2T_2 f)/H)
                         -\left(\frac{-k}{2}\right)t_k(R)
                         -2t_{k/4}(R)                              \tag{8}
$$
when $-k$ is a valid split discriminant, with invalid indices taken as zero. This is the ordinary weighted CM divisor identity for the prime two, as in [the first inert trace form theorem](R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction.md). Indeed it holds on characteristic-zero CM divisors, their reductions commute with the tame isogenies, and $R$ has no poles on the ordinary locus. In the normalized quotient frame $H_C=H$, so summing $R(y)$ over the kernels gives $(2T_2 f)/H$. This proves (8).

Suppose (1) fails, and choose the smallest integer $n$ for which $U_{4n}$ or $U_{4n-1}$ is nonzero for some member of $\mathcal H$. Fix such a member and denote its traces by
$$
                 X_j=U_{4(n+j)},\qquad Y_j=2U_{4(n+j)-1}.
$$
The earlier finite range proves $n\ge\lfloor(p-1)/4\rfloor+1$. For $0\le j\le4$ we necessarily have
$$
                 X_j=0\quad\text{if } n+j\equiv0,3\pmod4.         \tag{9}
$$
In fact in these cases $-(n+j)$ is a discriminant, and if it is split, (8) expresses the trace in terms of earlier indices of elements of $\mathcal H$ since $n+j<4n-1$. If it is not split the result is immediate.

For the algebra below use $A_i(m)=A(m,i)$, $B_i(m)=B(m,i)$. Write $X_j=Y_j=0$ for $j<0$. Up to $j=4$, (2) at $m=n+j$ prime to $p$ reads
$$
\begin{split}
 B_1(m)Y_j+2B_4(m)X_{j-1}+B_9(m)Y_{j-2}
                                      +2B_{16}(m)X_{j-4}&=0,\\
 8m^2 X_j=A_1(m)Y_j+2A_4(m)X_{j-1}+A_9(m)Y_{j-2}
                                      +2A_{16}(m)X_{j-4}.&
\end{split}                                                       \tag{10}
$$
All larger squares give earlier indices. At $j=0$ it follows that either $n\equiv0\bmod p$ or
$$
                         B_1(n)=12n^2-39n+14=0\bmod p .
$$

In the first case $X_0=0$ by the split restriction and we normalize $Y_0=1$. Equations (10) then use $m=j$ modulo $p$ for $1\le j\le4$. Over the rationals they give $X_1=Y_1=0$, then
$$
             Y_2=270,\quad X_2=-13451/32,\qquad
             Y_3=1088 X_2/5,\quad 72X_3=-111Y_3-96X_2 .
$$
In particular $X_3>0$. At the next step
$$
          50Y_4=1664X_3+702Y_2,\qquad
             128X_4=-185Y_4-352X_3+439Y_2<0 .
$$
Thus $X_2,X_3,X_4$ remain nonzero modulo all sufficiently large primes, contrary to (9).

In the other case compute over the quadratic number field generated by
$$
                        \alpha=(39+\sqrt{849})/24,
                  \qquad 2.83<\alpha<2.85 .
$$
Set $m=\alpha+j$ in (10) and normalize $Y_0=-1$, which is possible since $n$ is nonzero modulo $p$. The initial $X_0=-A_1(\alpha)/(8\alpha^2)$ is greater than one. At each of the following three steps $B_1(m)>0$, $B_4(m)<0$, $A_1(m)<0$ and $A_4(m)<0$. Thus $Y_1>0$ and $X_1<-1$ by (10), the latter already from $2A_4(m)X_0$ since $-2A_4(m)>8m^2$ for $3.83<m<3.85$. At the second step $B_9(m)<0$, so $Y_2<0$, and $X_2>0$ since $-2A_4(m)>A_9(m)>0$ for $4.83<m<4.85$. At the third step $B_9(m)<0$ and $A_9(m)<0$ for $5.83<m<5.85$. Therefore $Y_3>0$ and $X_3<0$.

All these are fixed algebraic computations, and $849$ is not a square. Excluding the prime divisors of the nonzero norms of the denominators, the divisors used in the recurrence and the indicated nonzero $X_j$, the same nonvanishing holds at either root of $B_1$ modulo $p$. These exclusions also ensure the three indices $n+j$ used in (10) are prime to $p$. Again three consecutive $X_j$ are nonzero, contradicting (9). This proves (1), including the assertion for all Hecke translates. Removing imprimitive terms by triangular inversion proves the primitive assertion.

**Corollary.** Under the same inert hypothesis, for all sufficiently large $p$, every even $k\ge4$ and every element $T$ of the full level-one Hecke algebra, including the operator at $p$,
$$
                  \operatorname{Tr}_{S_k}\big(g\mapsto U_p(f\cdot T g)\big)=0 .
$$
Indeed [the elliptic-point theorem](R2119-the-first-lift-trace-kernel-vanishes-at-both-elliptic-invariants.md) gives both required zeros of $R$, and (1) applies to every sum in [the mixed Hecke and Frobenius trace formula](R2119-tame-hecke-insertions-in-the-ordinary-cm-moment-trace.md).
