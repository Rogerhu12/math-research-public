# Effective individual pole depths and total height from a lattice of pole exponents

Let $p$ be a sufficiently large nonsplit-normalizer prime of a non-CM curve over $\mathbf Q$. Write
$$
       J=j(E),\quad H=h(J),\quad H_\infty=\log^+|J|,\quad
       \operatorname{den}J=\prod_{q\in S}q^{p m_q}>1 .
$$
The $m_q$ are positive integers. Choose **any** divisor $d\ge3$ of $(p-1)/2$, and write $F$ for the degree-$d$ subfield of $\mathbf Q(\zeta_p)^+$, with regulator $R$ and class number $h$. All constants below are absolute and effective, including when $d$ varies.

Take any linearly independent integral vectors $u_1,\ldots,u_k$ in $\mathbf Z^S$ whose **rational** span contains $m=(m_q)$. Set
$$
    L_j=\sum_{q\in S}|u_{jq}|\log q,\qquad
    r=d-1+k,\qquad
    k_q=\operatorname{rank}\big((u_{jt})_{1\le j\le k,\ t\in S,\ t\ge q}\big).
$$
Thus $1\le k_q\le k$. There is an explicitly specified subgroup of the class group of $F$, of order $b\mid h$, such that with
$$
       T=(Cr)^{Cr}R b\prod_{j=1}^k L_j,\qquad
       C_q=\frac{q}{(\log q)^2}
                   \left(\frac{\log q}{\log p}\right)^{r-k_q}
$$
one has
$$
 \boxed{\quad H_\infty\le pT\log(2pH),\qquad
               m_q\le T C_q\log(2pH)\quad(q\in S).\quad}              \tag{1}
$$
In particular
$$
     H\ll X\log(2pX),\qquad
          X=pT\left(1+\sum_{q\in S} C_q\log q\right).                \tag{2}
$$
In these formulas one can always use
$$
             R b\le (b/h)\,p^{(d-1)/2}(C\log p)^{d-1}.              \tag{3}
$$
The cost of the class group occurs only once, even if the exponents vary independently. No assumption on the actual Cartan quadratic field, size at infinity, common divisor of the exponents or number of poles is needed.

For example, if $p\equiv1\bmod3$ take $d=3$. Taking $u_j$ to be the separate coordinate vectors gives, for $n=|S|$,
$$
        m_q\le (Cn)^{Cn}p q
                 \left(\prod_{t\in S}\log\max(q,t)\right)\log(2pH).
                                                                    \tag{4}
$$
In particular for $Q=\max S$ the full height is at most
$$
                  (Cn)^{Cn}p^2 Q(\log Q)^{n+2}.                      \tag{5}
$$
Alternatively write $\operatorname{den}J=B^{pD}$ for **any** positive integer $D$ and integral $B$. In the same congruence class,
$$
             D\ll p\,(\min S)\log B\ \log\big(2p(\min S)\log B\big). \tag{6}
$$
The smallest pole suffices and the implicit constant is independent of $n$. This complements the [primitive cubic estimate at infinity](R2119-a-linear-bound-in-the-primitive-logarithmic-denominator-from-one-cubic-fractional-ideal.md) by bounding the finite exponent itself.

## 1. Two nonzero rows over a field of the chosen degree

Use the notation of [the common ray order calculation](R2119-a-common-order-bound-for-groups-of-oriented-pole-classes-in-real-cyclotomic-ray-fields.md), writing $\mathcal C=\mathbf F_p^\times/\{\pm1\}$ and $D_0$ for its quotient of order $d$. For $i\in D_0$ put
$$
        P_i=\prod_{a\mapsto i}V_a,\qquad t_i=\sum_{a\mapsto i}v_a,\qquad
        G_i(c)=\prod_{[y^2]\mapsto i/c}(1-\zeta_p^y)^{12}\quad(c\in D_0).
$$
These elements $P_i,G_i(c)$ belong to $F$. Indeed an automorphism indexed by $z\in\mathcal C$ permutes their indices by the images of $z,z^2$ respectively. At each pole choose the prime in the cited calculation and denote its restriction to $F$ by $\mathfrak q$. Since $q\equiv\pm1\bmod p$, all $d$ primes $\mathfrak q_x=\sigma_x^{-1}\mathfrak q$, $x\in D_0$, are distinct with completion $\mathbf Q_q$. Then
$$
       v_{\mathfrak q_x}(P_i)=m_q t_{xi},\qquad
       P_i=G_i(c_q)T_q^{t_i}(1+O(T_q))\quad\text{at }\mathfrak q,
                                                                    \tag{7}
$$
with a common label $c_q$ and $v_q(T_q)=m_q$. The error is integral after dividing by $T_q$.

Let $\Lambda$ be the integer augmentation lattice on $D_0$ and put $(Mw)_x=\sum_i t_{xi}w_i$. The nonconstant Fourier coefficients are exactly those on $\mathcal C$ for the lifted characters. They are nonzero of magnitude $\asymp p^2$ by §1 of the common ray calculation. Choose two distinct elements $a,b_0$ different from the identity of $D_0$ and, for even $d$, in the same nonsquare coset (there are at least two nonsquares). There exist $w\in\Lambda$ and an integer $A>0$ with
$$
             Mw=A(e_a-e_{b_0}),\qquad
                    A+\max_i |w_i|\le p^{O(d)}.                      \tag{8}
$$
Indeed use the determinant and adjugate on the difference basis of $\Lambda$, whose matrix entries are $O(p^3)$ by the Bernoulli order formula. When $d$ is even, the quadratic coefficient of $w$ vanishes since that of the right side vanishes. Thus
$$
                        \prod_i G_i(c)^{w_i}
$$
is an ordinary unit for **every** $c$. The only possible support is over $p$, where the valuation of each factor $G_i(c)$ is proportional to the number of $y$ in its defining product. This number is constant for odd $d$ and a multiple of $1+\chi_2(i/c)$ for even $d$, with $\chi_2$ the quadratic character. This is why the choice of the two rows matters.

Define
$$
       W_c=\prod_i(P_i/G_i(c))^{w_i},\qquad
       \mathfrak a(u)=\prod_{q\in S}(\mathfrak q_a/\mathfrak q_{b_0})^{u_q}.
$$
The $P_i$ have equal valuation at the unique prime over $p$ by conjugacy and are units elsewhere outside the poles. Consequently
$$
        (W_c)=\mathfrak a(m)^A,\qquad
        v_{\mathfrak q}(W_{c_q}-1)\ge m_q.                            \tag{9}
$$
The second assertion uses the zero identity row in (8). In particular every $W_c$ is nontorsion, even for a single pole.

Allow a common translation of the indices of $w$ at infinity. For one label $c_\infty$, when $H_\infty\ge C d p\log p$, we have
$$
         0<|\log |W_{c_\infty}||\le p^{O(d)}e^{-H_\infty/p}.
                                                                    \tag{10}
$$
In the reduced complex frame the norm form is $C_0((y+ux)^2-\lambda x^2)$ for a nonsquare $\lambda$. Translating $y$ and scaling it by a square root of the ratio of nonsquares makes the orders a common translate of $(t_i)$. Translate $w$ accordingly in (10), and take the corresponding leading label from the row $x=0$. Its ideal is a Galois conjugate of $\mathfrak a(m)^A$ and the leading product is still a unit. The Siegel phase has modulus one. The remaining logarithms per vector are $O(e^{-H_\infty/p})$ by the product expansion since the period parameter has log absolute value $-H_\infty+O(1)$. The strict inequality follows by reality and the nontrivial ideal. For every $c$, with or without translation, the real logs of all conjugates are bounded in absolute value by $p^{O(d)}H$, by (3) of [the complex estimate](R2119-a-finite-pole-count-for-every-large-coefficient-prime-over-the-common-real-cyclotomic-field.md) and the elementary $O(\log p)$ bound per cyclotomic factor.

## 2. One index for arbitrary exponent relations

Let $U=\operatorname{span}_{\mathbf Q}(u_1,\ldots,u_k)\cap\mathbf Z^S$. Take $b$ to be the order of the image of $U$ under $u\mapsto[\mathfrak a(u)]$ in the ordinary class group. Conjugating all ideals leaves this order unchanged. Take the elements $\alpha\in F^\times$ with $(\alpha)=\mathfrak a(u)$, $u\in U$. Modulo signs they give a rank-$r$ lattice in the product of the real log hyperplane and $U_{\mathbf R}$ by
$$
          \alpha\longmapsto v(\alpha)=((\log|\tau\alpha|)_\tau,u).
$$
Indeed the projection onto $U$ has index $b$ and the kernel is the ordinary unit lattice. Give this space the norm
$$
           \|(z,u)\|=\tfrac12\sum_\tau |z_\tau|+\sum_{q\in S}|u_q|\log q .
$$
Then $\|v(\alpha)\|=d h(\alpha)$ by norm one in absolute value and the two opposite finite valuations at each pole.

Choose independent vectors $v(\alpha_i)$ at the successive minima $\lambda_i$. We have
$$
           \prod_i\lambda_i\le (Cr)^{Cr}R b \prod_j L_j.              \tag{11}
$$
Indeed take coordinates omitting one real log and using $u_j$ as the finite basis. The covolume is at most $R b$ since $\sum\mathbf Z u_j\subset U$. The unit ball contains the cross-polytope with radii one in the log coordinates and $1/L_j$ in the finite coordinates. Now apply Minkowski's second theorem. This also shows that the right side of (11), with a large enough constant, dominates one. To see the needed lower bound on the minima, every nonzero vector has norm $\gg\log p$. This is immediate for nonzero $u$. For a nontrivial unit generating a field of degree $f>1$, the discriminant of that field is $p^{f-1}$ by tame total ramification and no other ramification. The product of squared differences of conjugates gives
$$
                p^{f-1}\le 2^{f(f-1)}\exp(2f(f-1)h(\alpha)).
$$
Also $h(\alpha)\gg1$ since for real $x$ the ratio $|x(x^2-1)|/\max(1,|x|)^4$ has maximum strictly below one. Take the norm of the nonzero algebraic integer $\alpha(\alpha^2-1)$. These facts give $d h(\alpha)\gg\log p$ in both ranges of $f$.

The index $I$ of the successive minima vectors in the lattice is at most $r!$. Indeed the cross-polytope with vertices $\pm v(\alpha_i)/\lambda_i$ is in the norm ball, so this follows from Minkowski's upper bound on the product of minima times ball volume. Replacing one vertex pair by any $\pm z/\|z\|$ gives the same determinant estimate. Hence by Cramer's rule each product $W$ of (9) or (10), in its corresponding lattice, satisfies
$$
          W^{2I}=\prod_{i=1}^r(\alpha_i^2)^{n_i},\qquad
                 |n_i|\lambda_i\le r!\,\|v(W)\|\le r!\,p^{O(d)} H .  \tag{12}
$$
At least $k_q$ of the independent vectors have a nonzero finite coordinate at some $t\ge q$ by the rank of this projection. Those minima are at least $\log q$. Since $q\ge 2p-1$, we get
$$
       \prod_i\max(h(\alpha_i^2),\log q)
          \le C^r\left(\frac{\log q}{\log p}\right)^{r-k_q}
                                             \prod_i\lambda_i.       \tag{13}
$$
Finally (3) follows from the analytic class number formula for $F$ and the abelian factorization, since the discriminant is $p^{d-1}$ and each nontrivial $|L(1,\chi)|\ll\log p$ by periodicity and partial summation.

## 3. Both places and elimination of the unknown height

At $\mathfrak q$ every $\alpha_i$ of the untranslated lattice is a local unit, since its divisor avoids the identity row. Apply K. Yu, [*p-adic logarithmic forms and group varieties II*](https://bibliotekanauki.pl/articles/1390501.pdf#page=1), Acta Arith. 89 (1999), p. 337, consequence of Theorem 1, with (1.2) and (1.8), to (12) for $W_{c_q}$. When $q\equiv1\bmod4$ adjoin $i=\sqrt{-1}$, which already lies in the completion, so the degree is at most $2d$ and the ramification index and residue degree remain one. The product is not one by (9). The quoted upper bound for its order of contact with one is at most
$$
      (Cr)^{Cr}\frac{q}{(\log q)^2}
              \prod_i\max(h(\alpha_i^2),\log q)\,\log(2pH),
$$
using (12) for the exponent parameter. Omitted zero exponents do not increase this bound. The lower bound $m_q$ follows from (9), even if $q\mid I$. Thus (11) and (13) give the finite part of (1).

At infinity take the translated product for (10). By Matveev's real estimate in [Bugeaud, Mignotte and Siksek, Theorem 9.4](https://arxiv.org/pdf/math/0403046#page=16) applied to (12),
$$
       -\log |W^{2I}-1|\le (Cr)^{Cr}\left(\prod_i\lambda_i\right)\log(2pH).
$$
Here the bases are positive, their modified heights are $O(\lambda_i)$, and the product is not one. When $H_\infty/p$ exceeds a sufficiently large multiple of $d\log p+r\log(2r)$, (10) gives $|W^{2I}-1|\ll r!\,p^{O(d)}e^{-H_\infty/p}$. This proves (1) after enlarging $C$, and the remaining smaller range is absorbed directly. Adding the two contributions using $H=H_\infty+p\sum m_q\log q$ gives (2) by the elementary implication $x\le Y\log(2px)\Rightarrow x\ll Y\log(2pY)$ for $x,Y\ge1$.

For (4), $k_q$ counts the primes $t\ge q$, so (13) costs two factors of $\log q/\log p$ and one more for each smaller pole. Those two factors cancel the denominator $(\log q)^2$ and the regulator estimate's $(\log p)^2$. More precisely, in (13) for the separate coordinate vectors, the remaining minima can be paired with their individual lower bounds. For each threshold $y\le\log q$ at least $\#\{t:\log t\ge y\}$ minima are at least $y$, by the same projection argument. Thus the smallest two minima are $\gg\log p$, and in increasing order the next $n$ dominate the ordered $\log t$. This replaces the extra factors by $\prod_{t<q}(\log q/\log t)$ in the proof of (1), giving (4). Summing and absorbing the last logarithm as in (2) proves (5), since $n\le Q$.

For (6) take $k=1$, $u_1=m/D$ and let $q_0=\min S$. Then $L_1=\log B$, $r=3$ and $k_{q_0}=1$. By (1),
$$
       D\le m_{q_0}\ll p q_0\log B\log(2pH),\qquad
       H\le p D\log B+O(p^2\log^2 p\log B\log(2pH)).
$$
Substitution into the second inequality gives
$H\ll p^2 q_0(\log B)^2\log(2pH)$, whence $\log(2pH)\ll\log(2p q_0\log B)$. This gives the claim.
