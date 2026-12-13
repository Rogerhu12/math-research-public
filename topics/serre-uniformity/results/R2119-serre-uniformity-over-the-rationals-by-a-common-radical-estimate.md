# A common proof of the two radical estimates for a nonsplit normalizer

**Proved.** Let $E/\mathbf Q$ be non-CM and $p>37$ a prime for which the representation on $E[p]$ is not surjective. Write
$$
 J=j(E)=A/B,\quad (A,B)=1,\quad B>0,\quad T=A-1728B,\quad H=h(J).
$$
All heights are absolute and logarithmic. For $q\nmid 6p$ put $w_3(q)=v_q(J)$, $w_2(q)=v_q(J-1728)$ and
$$
 W_r=\sum_{\substack{q\nmid6p,\ w_r(q)>0\\ r\nmid w_r(q)}}w_r(q)\log q
 \qquad (r=2,3).
$$
We prove, for $p$ sufficiently large and absolute $c>0$,
$$
 B=b^p,\qquad W_2+W_3\ll H\exp\left(-c\frac{\sqrt{\log p}}{\log\log p}\right).
 \tag{1}
$$
This gives the [five-sixths radical estimate](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md) at all heights. We use the [weighted jet method](R2119-a-weighted-many-target-jet-inequality-on-the-four-point-line.md) and the [sums over split kernels](R2119-uniform-saving-for-all-outside-inertia-by-summing-the-split-isogeny-kernels.md). Taking the full set of changes of basis carrying a fixed matrix into the normalizer allows the same argument for both elliptic values. It dispenses with the separate rectangular determinant and all lower bounds on Galois orbit sizes.

## 1. Height and local data

By [Le Fourn and Lemos, Theorem 1.1](https://arxiv.org/pdf/2002.02714#page=2), in a basis $\mathcal B$ of $E[p]$ the image lies in the normalizer $\mathcal N$ of a nonsplit Cartan. In coordinates on $\mathbf F_{p^2}$ its elements are $x\mapsto ax$ and $x\mapsto ax^p$, $a\ne0$. The second kind have trace zero. By [Le Fourn, Theorem 4.2](https://arxiv.org/pdf/1212.4713#page=20) with a single Cartan prime over $\mathbf Q$,
$$
 p \ll 1+\max(0,h_F(E))\ll 1+H.
 \tag{2}
$$
Here $h_F$ is the stable Faltings height. We record also the bound used below for an isogeny of degree $m$,
$$
 h(j(E'))\ll 1+h(j(E))+\log m \qquad(E\longrightarrow E').
 \tag{3}
$$
Indeed, the standard discriminant formula gives $h_F\le h(j)/12+O(1)$ and $h_F\ge h(j)/24-O(1)$. After semistable extension the finite terms agree with those of $h(j)/12$. At a complex embedding in the usual reduced period domain the difference from $\log^+|j|/12$ is $-\tfrac12\log \operatorname{Im}\tau+O(1)$, bounded below by $-\tfrac1{24}\log^+|j|-O(1)$ by the expansion at the cusp. Faltings's isogeny formula gives $|h_F(E')-h_F(E)|\le\tfrac12\log m$ by pullback of integral invariant differentials over semistable models, with archimedean norm factor $\sqrt m$, and application to the dual.

At any pole of $J$ a quadratic twist is a Tate curve with parameter of valuation $-v_q(J)$. Twisting preserves containment in $\mathcal N$. At $q=p$ the two diagonal characters on inertia of the Tate curve have ratio the cyclotomic character, surjective onto $\mathbf F_p^\times$. This is impossible since a split semisimple element of $\mathcal N$ with distinct eigenvalues has ratio $-1$. For $q\ne p$ the twisted inertia action is unipotent and $p\nmid |\mathcal N|$, so it is trivial. The Tate parameter therefore has a $p$th root over an unramified extension, proving $p\mid v_q(J)$, including at $2,3$. This proves the assertion about $B$.

Fix $r$ and use the following CM curve $C$ and order $e$ of an automorphism.
$$
 \begin{array}{c|c|c}
 r & C & e\\ \hline
 3& y^2=x^3+1 & 3\\
 2& y^2=x^3+x & 4
 \end{array}
$$
Fix a prime occurring in $W_r$, a local embedding and set $w=w_r(q)$. There is a good model of $E$ over a finite extension isomorphic to $C$ modulo the ideal of valuation at least $w/r$, with $v_q(q)=1$. Here and below the truncated base means the ring of integers of a sufficiently large finite local extension modulo the indicated valuation ideal. An order-$e$ automorphism of $C$ in this identification acts on the identified $p$-torsion by a matrix $\gamma_q\in\mathcal N\cap\mathrm{SL}_2(\mathbf F_p)$.

To see this, start with a minimal short equation over $\mathbf Q_q$, let $\delta$ be its discriminant valuation, and divide its coordinates by $u^2,u^3$ for $u=q^{\delta/12}$. The new discriminant is a unit. The two short coefficients have valuations $v_q(J)/3$ and $v_q(J-1728)/2$, both nonnegative. One coefficient vanishes modulo the stated ideal. Normalize the other to $1$ by a unit scaling. Indeed for $r=3$ we have $\delta=2v_q(c_6)$, and for $r=2$ we have $\delta=3v_q(c_4)$. Thus the surviving coefficient, after division by $u^6$ or $u^4$ respectively, belongs to $\mathbf Z_q^\times$. Its required sixth or fourth root is available over an unramified extension by Hensel's lemma. The identity $c_4^3-c_6^2=1728\Delta$ yields $\delta\equiv-w\bmod3$ in the first case and $\delta\equiv-w\bmod2$ in the second. Thus $12/\gcd(12,\delta)$ is divisible by $e$. Over the maximal unramified extension inertia gives all these roots of unity as $\sigma(u)/u$. Comparing specialization of a point and of its conjugate on the scaled equation gives the automorphisms $(x,y)\mapsto(\lambda^2x,\lambda^3 y)$ on the special fibre with these $\lambda$, up to inversion. Take one of order $e$. It lifts to the displayed $C$, acts faithfully on $C[p]$ (a nonidentity automorphism minus the identity has degree at most four), and preserves the Weil pairing. Prime-to-$q$ torsion is étale, so agreement of marked torsion on the special fibre gives agreement on the whole truncated ring.

Choose $g\in\mathrm{SL}_2(\mathbf F_p)$ of characteristic polynomial $t^2+t+1$ for $e=3$ or $t^2+1$ for $e=4$. The above matrices have the chosen polynomial. Their $\mathrm{GL}_2$ centralizers are split or nonsplit Cartans, whose determinants are onto. Consequently all are $\mathrm{SL}_2$-conjugate to $g$ and $U=Z_{\mathrm{SL}_2}(g)$ has order $p\pm1$. Use the label set
$$
 \mathcal L=\{u\in\mathrm{SL}_2(\mathbf F_p):ugu^{-1}\in\mathcal N\}.
$$
In the Cartan there are at most two elements with that polynomial. In the other coset there are at most $p+1$, since determinant one imposes $a^{p+1}=-1$. Thus $|\mathcal L|\le(p+3)|U|$. For **every** $\sigma\in G_{\mathbf Q}$ there are exactly $|U|$ labels satisfying
$$
 (\rho_{E,p}(\sigma)u)^{-1}\gamma_q(\rho_{E,p}(\sigma)u)=g .
 \tag{4}
$$
Indeed the conjugate of $\gamma_q$ by $\rho_{E,p}(\sigma)$ still lies in $\mathcal N$ and its determinant and characteristic polynomial are unchanged.

## 2. A weighted interpolation inequality

We include the proof to specify the height cost. Put $\zeta=e_p(\mathcal B)$, $k=\mathbf Q(\zeta)$ and $n=p(p^2-1)$. Mark an elliptic curve with a point of order four and a $p$-basis of pairing $\zeta$. The order-four marking gives Tate normal form
$$
 y^2+xy-by=x^3-bx^2,\quad P=(0,0),\quad
 \Delta=b^4(1+16b),\quad c_4=1+16b+16b^2 .
$$
Indeed translate $P$ to zero and its tangent to $y=0$. Then $a_4=a_6=0$, $a_3$ is a unit, and the third intersection $(-a_2,0)=2P$ gives $a_3=a_1a_2$. Scaling by $a_1$ gives the unique indicated equation. This argument works over a local good base of residue characteristic different from two with $P$ of exact order four on the special fibre, including over its truncated rings. The map $b\mapsto j=c_4^3/\Delta$ has degree six, so $6h(b)=h(j)+O(1)$.

Consider finite sets $Z_i$ of algebraic marked points, of $b$-heights at most $H_0$, and a finite set $\mathcal T$ of distinct algebraic marked points of $b$-heights at most $H_1$, with $H_0,H_1\ge\log p$. Work over a common number field $M$ containing all the data, using $n_v=[M_v:\mathbf Q_q]/[M:\mathbf Q]$ at finite places. For each $x\in\mathcal T$ and each of a finite selection of places $v$ over $q\nmid2p$, suppose the good marked curve agrees with some $z\in Z_{i(x,v)}$ modulo depth $d_{xv}>0$ after local extension. Use at most one such match per $(x,v)$ and suppose
$$
 \sum_v n_v d_{xv}\log q\le H_1 \quad(x\in\mathcal T).
$$
Given $a_i>0$ with $\sum_i|Z_i|a_i\le n/3$, we have
$$
 \sum_{x,v} n_v a_{i(x,v)} d_{xv}\log q
 \ll (|\mathcal T|+n)H_1+
 \frac{|\mathcal T|}{n}H_0\sum_i|Z_i|(a_i+a_i^2).
 \tag{5}
$$
All implied constants are absolute.

### 2.1. Independent functions and derivative heights

The cover over $\Delta\ne0$ classifying the bases is finite étale of degree $n$ and geometrically connected. Over the complex $j$-line away from $0,1728,\infty$, projective monodromy is $\mathrm{PSL}_2(\mathbf F_p)$ by uniformization and surjectivity of integral reduction. Pullback by $b\mapsto j$ gives a subgroup of index at most six (remove any additional branch values first). The action on cosets kills every elementary unipotent of order $p> 6$, and these generate. The linear image then has index at most two and the same argument gives the whole $\mathrm{SL}_2$. The generic field of degree $n$ over $k(b)$ is generated by the four affine coordinates of the basis. Choose $n$ monomials in them of degree at most $n$ giving a field basis. Indeed the variable-degree span increases strictly until stable under every generator. Multiplying by $1,b,\ldots,b^L$ gives $N=n(L+1)$ functions independent over $\overline{\mathbf Q}$ by geometric connectedness.

Write $\mathbf v_j$ for their row of Taylor coefficients of order $j$ in $b$, i.e. divided derivatives. At any smooth finite algebraic point $z$ of this cover,
$$
 h(1:\mathbf v_j(z))\ll (L+n+j)(h(b_z)+\log p).
 \tag{6}
$$
At the matching places these series have integral coefficients. We give details ensuring that no extra factor $n$ occurs in (6).

For a monomial $F$ of the list, let $G=\Delta^j\partial_j F$. Basis coordinates have no finite poles by the division polynomial for $x$ with constant leading coefficient $p$, and integrality of $y$ over the $x$-ring. At a finite ramification point of index $a$ differentiation lowers order by at most $a$ and $\Delta$ vanishes to at least that order. At infinity $b^{-2}x,b^{-3}y$ satisfy an integral equation and the same division polynomial argument applies. Differentiation in $b$ cannot increase pole order there. The characteristic polynomial of $G$ over $k(b)$ therefore has coefficients $c_i(b)$ of $t^{n-i}$ polynomial of degree $\le iD$, $D=L+3n+5j$. This follows by measuring each of the $i$ factors in a product of conjugates in the downstairs valuation.

For any finite place take the radius-one Gauss absolute value in $b$. The equation has good reduction since $|\Delta|=1$, including above two. On every sheet, each torsion coordinate continued over $b+s$ has coefficients of order $j$ bounded by $|p|^{-3-2j}$. To verify this, use a completed algebraic closure and an integral smooth parameter $t$ centered on the point. The local equation for multiplication by $p$ into the parameter at zero has integral coefficients, constant zero and linear $t$ coefficient of norm $|p|$ by the invariant differential. Substitute $s=p^2 S$, $t=p T$ and divide by $p^2$. The linear $T$ coefficient is now a unit and all coefficients are integral, so $T(S)$ is integral with constant zero. For points reducing away from the origin the affine coordinates are regular in this disk. For a nonzero torsion point reducing to the origin, take $t=z-z_0$ with $z=-x/y$ and $z_0$ its initial value. The formal group equation $[p]z=pz+O(z^2)$ gives $|z_0|\ge|p|$. Thus $(1+pT/z_0)^{-1}$ is integral, and the poles of $x,y$ have orders two and three in $z$. These arguments give the claimed coefficient bound. They also give integral expansions on every good disk with $|p|=1$, agreeing with the marked sections by étaleness.

Hence every coefficient of $c_i(b)$ has norm at most $|p|^{-i(3n+2j)}$ by the Gauss norm equality. At infinity in the archimedean sense, take disks of fixed positive radius covering the unit circle, avoiding the zeros of $\Delta$ and supporting holomorphic period bases. On a compact neighborhood of the circle the reduced lattice shapes stay in a compact set and every nonzero $p$-torsion point is at distance $\gg 1/p$ from the lattice. The Weierstrass parametrization bounds its affine coordinates by $O(p^3)$ uniformly. Cauchy's formula bounds $|G|$ on the circle by $V=(C p)^{C(L+n+j)}$ for an absolute $C$. A second use of Cauchy's formula bounds each coefficient of $c_i$ by $(n V)^i$.

Specialize at $b_z$. Each root is bounded by $\max_i|c_i(b_z)|^{1/i}$ at finite places and twice that maximum at infinity. The common bounds on $|G(z)|$ are therefore
$$
 |p|^{-3n-2j}\max(1,|b_z|)^D,\qquad
 2(1+D)n V\max(1,|b_z|)^D
$$
respectively, since $(1+iD)^{1/i}\le1+D$. Dividing by $\Delta^j$ and summing local logarithms of maxima with one now yields (6) using $h(\Delta(b_z))\le5h(b_z)+O(1)$.

### 2.2. Imposing and testing the vanishing orders

Impose order at least $m_i=\lfloor La_i\rfloor$ on $Z_i$, allowing overlaps. There are at most $nL/3$ equations. The solution space over $M$ has dimension $d\ge2N/3$. By expanding the maximal minors of independent rows and using (6), the projective height $h_V$ of its Plücker vector is bounded by
$$
 C H_0\sum_i |Z_i|m_i(L+n+m_i)+O(N\log N).
$$
There exists a nonzero section $F$ in the kernel with one coefficient scaled to one and coefficient vector $\mathbf c$ satisfying
$$
 h(1:\mathbf c)\le h_V/d+O_M(\log(2N)).
$$
For clarity, write a basis of the kernel as columns of a matrix with $d$ rows forming the identity. Integral vectors correspond to a sublattice of $\mathcal O_M^d$ whose local index is the largest local absolute maximal minor raised to the local degree, by diagonal form and the identity rows. At infinity the volume multiplier is the Euclidean norm of the minors by Cauchy–Binet, with complex embeddings counted twice. The logarithmic covolume is thus at most
$$
 [M:\mathbf Q]\big(h_V+\tfrac12\log\tbinom Nd\big)+O_M(d).
$$
Apply Minkowski to an inscribed cube in a ball in dimension $d[M:\mathbf Q]$, then normalize one nonzero coefficient. This proves the claim. We let $L$ tend to infinity **with the number field fixed**, so its discriminant and degree contribute nothing to the limit. In particular
$$
 \limsup_{L\to\infty} h(1:\mathbf c)/L
 \ll \frac{H_0}{n}\sum_i |Z_i|(a_i+a_i^2).
$$

For each $x$ write $r_x=\operatorname{ord}_x F$. The pole calculation gives $\sum_x r_x\le n(L+3n)$ by distinctness. At a match, the marked curves have congruent normal coordinates to the specified depth and lie on the same étale branch. Expanding at the target and using integrality of the binomial coefficients gives
$$
 |\partial_{r_x}F(x)|_v\le
 \max_l |c_l|_v\ q^{-d_{xv}(m_{i(x,v)}-r_x)_+}.
$$
The derivative is nonzero. At all other places use its scalar product expression, costing the row height (6) and $\log N$ at infinity after averaging. The product formula and the bound on total depth at $x$ give
$$
 \sum_v n_v m_{i(x,v)}d_{xv}\log q
 \le h(1:\mathbf c)+O((L+n+r_x)H_1+\log N)+r_x H_1 .
$$
Sum over $x$, divide by $L$ and pass to the limit to obtain (5).

## 3. Split auxiliary kernels

Choose a squarefree integer $M_0\le p^{1/3}$ from $s\asymp \log p/\log\log p$ primes $\ell\equiv1\bmod12$ in $[c_1\log p,2c_1\log p]$ for a small fixed $c_1>0$. Two coprime such choices are possible by the prime number theorem for a fixed arithmetic progression. Temporarily omit the primes dividing $M_0$ from $W_r$ and call the remaining sum $W$. Let $D_0=2^s=p^{o(1)}$. Every $m\mid M_0$ has $\psi(m)=\prod_{\ell\mid m}(\ell+1)\asymp m$ cyclic subgroups of order $m$ on any elliptic curve in characteristic zero, since $\sum_{\ell\mid M_0}1/\ell\ll1$. At least half of the divisors have $\omega(m)\ge s/2$. Take a subset $\mathcal S$ of these in one dyadic interval $[X,2X)$ with $S=|\mathcal S|\gg D_0/\log p$. Then $XS\le p$ for large $p$, and uniformly for $m\in\mathcal S$,
$$
 \prod_{\ell\mid m}\left(1+2/\sqrt{\ell}-1/\ell\right)
 \ge B_*=\exp\left(c_2\frac{\sqrt{\log p}}{\log\log p}\right)
 \tag{7}
$$
for some absolute $c_2>0$ by taking logarithms.

For each $m\in\mathcal S$ choose $D_m\in\mathrm{GL}_2(\mathbf F_p)$ commuting with $g$, of determinant $1/m$ modulo $p$. Fix one point of order four on $E$. Take as tests all quotients by cyclic subgroups of order $m$ with this point and the bases $\mathcal B uD_m$, $u\in\mathcal L$, transported by the quotient isogeny. The pairing is $\zeta$ since an isogeny raises it to the power of its degree. These tests are distinct. For isomorphic quotient curves the maps to a common curve belong to a rank-one Hom group because $E$ is non-CM. Each is primitive since a nontrivial multiple kills the whole torsion of some prime order. Thus they differ by sign and have the same kernel. On the resulting curve the order-four marking rules out $-1$ as an automorphism. We obtain
$$
 |\mathcal T|\ll p^2 XS .
$$

For every $f\mid M_0$, $f\le2X$, take on $C$ all bases of pairing $\zeta^{1/f}$ on which some order-$e$ automorphism has matrix $g$. Transport them by all cyclic quotients of degree $f$, allowing any point of order four on the quotient. This gives sets $Z_f$ of size $\ll pf$ since for each automorphism there are at most $|U|$ bases with that pairing. They are disjoint from the tests by complex multiplication. We can take $H_0\ll\log p$, $H_1\ll H+\log p$ by (3) and the height comparison on the $b$-line. Put
$$
 A_0=\frac{c_3p^2}{D_0\sqrt X},\qquad a_f=\frac{A_0}{\sqrt f}.
$$
For sufficiently small absolute $c_3>0$ and then large enough $p$, all $a_f\ge1$ and
$$
 \sum_f |Z_f|a_f\ll pD_0 A_0\sqrt X\le n/3,\qquad
 \sum_f |Z_f|(a_f+a_f^2)\ll pD_0 A_0^2\ll \frac{p^5}{D_0 X}.
 \tag{8}
$$
In the first inequality $c_3$ is taken small enough to absorb the absolute implied constant.

Fix $q$ counted in $W$ and the local embedding of §1. Choose a common finite Galois number field for all the torsion, markings and quotients in the construction. Each embedding into $\overline{\mathbf Q}_q$ is represented by a Galois conjugation $\sigma$ followed by the fixed embedding. For this $\sigma$, take all $|U|$ labels solving (4). For each such label and fixed $m$, the conjugated cyclic subgroups still run through **all** cyclic subgroups of order $m$. The marked $p$-basis on the source has matrix $g$ for the order-$e$ automorphism under the identification with $C$ to depth $w_r(q)/r$, by (4) and commutation of $D_m$ with $g$. The pairing there is $\sigma(\zeta)^{1/m}$.

Since $q\nmid 2pm$, all relevant torsion lifts uniquely on the CM side from the special fibre after extension. In particular each subgroup corresponds to a characteristic-zero subgroup of $C$. Quotients by finite étale subgroups commute with base change to the truncated ring. For each $\ell\mid m$ exactly two of the $\ell+1$ lines of $C[\ell]$ are stable under the chosen automorphism, by splitting and separability of its polynomial modulo $\ell$. Write $d$ for the product of the primes with stable line and $f=m/d$. There are
$$
 2^{\omega(d)}\prod_{\ell\mid f}(\ell-1)
$$
subgroups with this pattern. The part of order $d$ is the kernel of an endomorphism of $C$ of degree $d$. Indeed in the Euclidean ring $\mathbf Z[i]$ or $\mathbf Z[\zeta_3]$ the two conjugate prime factors of each $\ell$ have norm $\ell$ and kernel the two respective eigenlines. Multiply the chosen factors. This endomorphism commutes with the automorphism, identifying the first quotient with $C$ and preserving matrix $g$ for the transported basis, whose pairing is now $\sigma(\zeta)^{d/m}=\sigma(\zeta)^{1/f}$. The remaining quotient of degree $f$ with its marking is thus in $\sigma Z_f$. This proves a match for the conjugated test at depth $w_r(q)/r$.

At each test and place use the largest weight of a match at the prescribed depth. The maximum is independent of the representative of that place since all marked data are in the field and matching allows local extension. The total unweighted depth times $\log q$ with place weights is bounded for each test by $W/r\ll H+1$, so the chosen $H_1$ can absorb it. For every matching label the sum of available weights over the subgroups of order $m$ is at least
$$
 A_0\sum_{df=m}2^{\omega(d)}
       \prod_{\ell\mid f}\frac{\ell-1}{\sqrt\ell}
 = A_0\sqrt m \prod_{\ell\mid m}(1+2/\sqrt\ell-1/\ell).
$$
Averaging over embeddings gives precisely the place weights in (5). By (7) the left side of (5) is at least a constant times
$$
 p W S A_0\sqrt X\, B_* \gg p^3 W (S/D_0) B_* .
$$
By (8) and $XS\le p$ its right side is
$$
 \ll p^3 (H+\log p)+p^4(S/D_0)\log p.
$$
Consequently
$$
 W\ll B_*^{-1}\big((D_0/S)(H+\log p)+p\log p\big).
$$
Use (2), $D_0/S\ll\log p$ and decrease $c_2$ to absorb $\log p$. Summing for the two coprime choices of $M_0$ covers every prime in $W_r$. This proves (1).

## 4. The radical and its exact use

Since $\gcd(A,B)=\gcd(T,B)=1$, the positive valuations counted in $W_3,W_2$ are the corresponding valuations of $A,T$. Outside $6p$, a prime of exponent divisible by $r$ costs at most $1/r$ times its contribution to the log absolute value. Charge the remaining exponents fully and use $B=b^p$. This gives
$$
 \log\operatorname{rad}(1728ABT)
 \le \tfrac13\log|A|+\tfrac12\log|T|+\tfrac1p\log B
       +\tfrac23 W_3+\tfrac12 W_2+\log(6p)
 \le (5/6+o(1))H
$$
uniformly as $p\to\infty$, by (1), (2) and $|T|\le1729e^H$.

Use [the integer radical inequality with the included formal proof](R2119-integer-radical-inequalities-with-the-full-formal-proof-sources.md), part 1, at exponent $11/10$. The three nonzero terms of $A-T-1728B=0$ have common divisor dividing $1728$. Divide by this divisor and move terms according to sign, obtaining positive pairwise coprime $a+b=c$ with $\log c\ge H-\log1728$ and radical at most $\operatorname{rad}(1728ABT)$. The inequality gives
$$
 H-\log1728\le(11/12+o(1))H+O(1).
$$
This excludes $p\to\infty$ by (2).

**Conclusion.** There exists an absolute constant $C_0$ such that $\bar\rho_{E,p}$ is surjective for every non-CM $E/\mathbf Q$ and every prime $p>C_0$. Indeed failure would give a sequence with $p\to\infty$, and the preceding estimates hold along every such sequence. No integrality or restriction on the changing Cartan fields has been imposed. Only the last paragraph uses the integer radical theorem. $\square$

## References

* S. Le Fourn and P. Lemos, [*Residual Galois representations of elliptic curves with image contained in the normaliser of a non-split Cartan*](https://arxiv.org/abs/2002.02714), 2020, Theorem 1.1.
* S. Le Fourn, [*Surjectivity of Galois representations associated with quadratic Q-curves*](https://arxiv.org/abs/1212.4713), 2013 preprint version, Theorem 4.2 and its proof, pp. 20–21.
* G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, 1983, isogeny formula.
* J. H. Silverman, *The Arithmetic of Elliptic Curves*, second edition, 2009, Chapter III, Exercise 3.7 (division polynomials), Appendix C, §14 (Tate curves).
* H. Davenport, *Multiplicative Number Theory*, third edition, 2000, Chapters 19–20 (fixed arithmetic progressions).
