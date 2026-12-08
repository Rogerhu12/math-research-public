# R2118 supplement: effective same-class primes and all original Cartan depths

**Status: proved.** All constants in this page are absolute and effectively computable unless an epsilon is displayed. The imaginary quadratic field is allowed to vary.

Let $K$ have ordinary class number $h_K>1$ and absolute discriminant $D$, and put $H=\log(2D)$. There are two distinct rational primes $q,r\ge5$, split in $K$, with prime ideals in the same nonprincipal ordinary class, such that
$$
                     q,r\ll D H^6.                                      \tag{A}
$$
The class is not prescribed in (A). When $1<h_K<H^3$ and $D$ exceeds an effective absolute constant, every prescribed nonprincipal class contains prime ideals over
$$
             \gg \frac{D^{1/2}H^6}{(\log(2H))^2}                         \tag{B}
$$
distinct rational split primes of size at most $D H^6$.

Here is the consequence for the original exceptional representation. Fix $E/\mathbf Q$ and $K$. Let $p>37$ run over its actual nonsplit-Cartan-normalizer exceptional primes with quadratic quotient $K$. Write $h_p$ for the actual maximal depth, put
$$
 P_K=\prod_p p^{h_p},\qquad
 d_E=\gcd_{\{l:v_l(j(E))<0\}}(-v_l(j(E))),\qquad
 k_p=\max\{h_p,\min(2h_p,v_p(d_E))\},                                    \tag{C}
$$
where $d_E=0$ and $v_p(d_E)=+\infty$ when $j(E)$ is integral. Then
$$
 \prod_p p^{k_p}\ll D^{24}H^{144},\qquad
 p^{k_p}\ll (D H^6)^{\,2\varphi(\gcd(12,p+1))}.                           \tag{D}
$$
A more precise version partitions the actual primes by an exact order $m\mid12$, as constructed in the proof, and gives
$$
                   \prod_{\{p:m_p=m\}}p^{k_p}
                   \ll (D H^6)^{2\varphi(m)}.                            \tag{E}
$$
In particular $P_K\ll D^{24}H^{144}$. If every pole order is divisible by $P_K^2$, including the integral-$j$ case, then
$$
                         P_K\ll D^{12}H^{72}.                            \tag{F}
$$
One may replace the logarithmic factors in (D) by any positive power of $D$, with effective constants. Neither the discriminant nor the curve is bounded in advance.

The proof of (A) is elementary after the class-number formula and the usual effective rational-prime Mertens estimates. It uses no zero-free region or possible exceptional real zero. The representation-theoretic input is precisely the already proved [full-depth theorem](R2118-full-depth-inertia-and-principal-ideals.md) and [doubled-character theorem](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md). We give the entire lattice argument and the simultaneous nonzero integer, including the repeated-root issue.

## 1. Counting ordinary classes by their minima

Write $h=h_K$, $w=\#\mathcal O_K^\times$ and
$$
 L=L(1,\chi_K)=\frac{2\pi h}{w\sqrt D}.
$$
The constants implicit below are absolute. The elementary estimate $L\ll H$ gives
$h\ll\sqrt D H$.

For an ordinary class $C$, let $n_C$ be the smallest norm of an integral ideal in $C$, and let $A_C(Y)$ count its nonzero integral ideals of norm at most $Y$. For every $Y>0$,
$$
 A_C(Y)=\frac{2\pi Y}{w\sqrt D}
             +O\left(1+\sqrt{\frac{Y}{n_C}}\right).                       \tag{1}
$$
To check uniformity, choose an integral ideal $\mathfrak b$ in $C^{-1}$. The ideals counted are $(\alpha)\mathfrak b^{-1}$, with $0\ne\alpha\in\mathfrak b$ and
$|\alpha|\le R=(Y N\mathfrak b)^{1/2}$, counted modulo units. The lattice $\mathfrak b\subset\mathbf C$ has covolume
$\Delta=(\sqrt D/2)N\mathfrak b$, and its shortest nonzero vector has length
$\lambda=(n_C N\mathfrak b)^{1/2}$.

Take a reduced lattice basis whose first vector is shortest. The parallel lattice lines have spacing $b=\Delta/\lambda\ge(\sqrt3/2)\lambda$. Summing the disk chords on those lines differs from the area divided by $\Delta$ by $O(1+R/\lambda)$: on each line the integer count has error $O(1)$, their number is $O(1+R/b)$, and the upper and lower chord sums differ by $O(R)$ before division by $\lambda$. This proves (1), also when $R<\lambda$.

Minkowski gives $n_C\ll\sqrt D$. The number of classes with $n_C\le T$ is at most the number of integral ideals of norm at most $T$, and that is at most
$\sum_{n\le T}\tau(n)\ll T\log(2T)$. Thus, if the minima are ordered increasingly, $n_j\gg j/H$, and
$$
 \sum_Cn_C^{-1/2}\ll\sqrt{hH}.
$$
Summing (1) gives
$$
 A(Y):=\sum_CA_C(Y)
       =LY+O\left(h+\sqrt{YhH}\right),\qquad
 A(Y)\ll Y\log(2Y)\quad(Y\ge1).                                          \tag{2}
$$
The second estimate is the elementary divisor bound and will be used separately.

We will also need a primitive version. Call an integral ideal primitive if it is not divisible by the principal ideal $(n)$ for any integer $n>1$. In any specified class,
$$
       \#\{\mathfrak a\text{ primitive}:N\mathfrak a\le Y\}
                     \ll 1+\frac{Y}{\sqrt D}.                            \tag{3}
$$
Indeed, in the preceding disk the coefficients of $\alpha$ relative to a lattice basis must be relatively prime. On the line through the shortest vector, only its two primitive multiples occur. If $R<b$ there are no other lines. Otherwise the other lines contain at most
$$
 O\left(\frac Rb\left(1+\frac R\lambda\right)\right)
                  =O\left(\frac{R^2}{b\lambda}\right)
                  =O\left(\frac Y{\sqrt D}\right)
$$
points, since $b\gg\lambda$. This also proves (3) without any restriction on the shape of the ideal lattice. Split and ramified prime ideals are primitive; inert prime ideals $(l)$ are not.

## 2. Large class number: an effective Chebyshev argument

Assume $h\ge H^3$, set $X=D H^6$ and $y=hH$, and take $D$ sufficiently large by an effective absolute constant. We show that the absence of the pair in (A) is impossible.

Summation by parts in (2) gives
$$
 \sum_{N\mathfrak a\le X}\log N\mathfrak a
 =LX\log X+O\left(LX+(h+\sqrt{XhH})\log(2X)\right)
 =LX\log X+O(LX).                                                       \tag{4}
$$
Unique factorization of integral ideals writes the left side exactly as
$$
       \sum_{(N\mathfrak l)^j\le X}
             (\log N\mathfrak l)A\left(\frac{X}{(N\mathfrak l)^j}\right), \tag{5}
$$
where $\mathfrak l$ is prime and $j\ge1$. This is an additive identity; no products of prime sums are being compared.

The terms with $(N\mathfrak l)^j\le y$ have total at most
$$
              LX(2\log y+O(1))
                +O\left((hy+\sqrt{XhyH})\log(2y)\right).                 \tag{6}
$$
For the main term, the rational-prime estimate
$\sum_{l^a\le y}(\log l)/l^a=\log y+O(1)$ bounds the quadratic-field sum by twice this expression. For the error, there are at most two prime ideals of each possible norm, and summing the square-root errors uses
$\sum_{n\le y}n^{-1/2}\log(2n)\ll\sqrt y\log(2y)$.
The error in (6) is $O(LX)$: after division by $LX$ it is bounded by
$$
 O\left(\frac{h}{\sqrt D H^4}+\frac1H\right)=O(1).                        \tag{7}
$$

Next include all terms with rational norm a prime power $l^a>y$, $a\ge2$. This includes the first power of an inert prime ideal. Their main term is
$$
             O\left(LX\frac{\log(2y)}{\sqrt y}\right)=O(LX).
$$
For completeness, sum the geometric tail for $l\le\sqrt y$ starting at the first allowed power, and use
$\sum_{l>\sqrt y}(\log l)/l^2\ll\log(2y)/\sqrt y$ for the rest.
The two errors from (2) are bounded by
$$
 O\left(h\sqrt X\log^2(2X)
           +\sqrt{XhH}\log^2(2X)\right)=O(LX).                           \tag{8}
$$
One can use the crude counts over all integers for this estimate; no prime-number theorem in $K$ is needed.

The remaining ramified prime ideals of norm $>y$ contribute at most
$$
 O\left(H\left(\frac{LX}{y}+h+\sqrt{\frac{XhH}{y}}\right)\right)=O(LX),   \tag{9}
$$
since the sum of the logarithms of their distinct rational primes is at most $\log D$.

A principal split prime ideal has a nonreal generator $\alpha$. Its imaginary coordinate has absolute value at least $\sqrt D/2$. Consequently no such ideal has norm $<D/4$. Counting the real and imaginary coordinates of generators gives
$$
 \#\{\text{rational principal split }l\le T\}\ll T/\sqrt D
       \quad(T\ge D/4).
$$
In particular their reciprocal sum up to $X$ is $O(\log(2X)/\sqrt D)$. Using the second estimate in (2), their whole contribution to (5) is at most
$$
        O\left(\frac{X\log^3(2X)}{\sqrt D}\right)=O(LX),                  \tag{10}
$$
where the last step uses $h\ge H^3$.

If there are no two distinct rational split primes at least $5$ with prime ideals in the same nonprincipal class, there are at most $h-1$ such rational primes up to $X$: choose one of the two ideal classes for each prime, which must be distinct across different rational primes. The primes $2,3$ are already in (6) once $D$ is large. The remaining nonprincipal split terms of norm $>y$, including both orientations, are therefore at most
$$
 O\left(hH\left(\frac{LX}{y}+h+\sqrt{\frac{XhH}{y}}\right)\right)=O(LX).  \tag{11}
$$
Indeed the three ratios to $LX$ are
$O(1)$, $O(h/(\sqrt D H^5))$ and $O(H^{-2})$.

Combining (4)--(11) yields $\log X-2\log y=O(1)$. But $h\ll\sqrt D H$ implies
$$
              \log X-2\log y\ge2\log H-O(1),                            \tag{12}
$$
a contradiction once $D$ exceeds an effective absolute constant. This proves (A) in the large-class-number case.

## 3. Small class number: exact sieving in each specified class

Assume $1<h<H^3$, and retain $X=D H^6$. Put $z=H^8$. All inequalities in this section hold once $D$ exceeds another effective absolute constant.

### Few small split and ramified primes

There are at most three rational split primes $l\le z$. Otherwise select four such primes, choose one prime ideal above each, and let their exponents range independently from zero to
$$
             e_0=\left\lfloor\frac{\log D}{100\log z}\right\rfloor.
$$
Every resulting ideal has norm at most $D^{1/25}$. If two such ideals $\mathfrak a,\mathfrak b$ have the same ordinary class, then $\mathfrak a\overline{\mathfrak b}=(\alpha)$ with
$|\alpha|^2\le D^{2/25}<D/4$. The generator must be a rational integer. At each chosen split prime, equality of the valuations of an integer at the two conjugate primes then forces the two chosen exponents to agree. Thus all $(e_0+1)^4$ classes are distinct. This is incompatible with $h<H^3$, because $(H/\log(2H))^4/H^3$ tends to infinity effectively.

There are at most $\log_2 h$ ramified rational primes $l\le z$. If not, choose $s=\lfloor\log_2h\rfloor+1$ of them and use all zero-one exponent vectors. For two such products in the same class, the norm of $\mathfrak a\overline{\mathfrak b}$ is at most
$$
 z^{2s}=\exp(O((\log(2H))^2))<D/4.
$$
Its generator must again be an integer. Its valuation at every ramified prime ideal is even, so the two zero-one vectors agree. This would give $2^s>h$ distinct classes.

Let $\mathcal S$ consist of all split or ramified prime ideals whose rational prime is at most $z$, and let $\mathcal D$ be all squarefree products of members of $\mathcal S$. Then
$$
 \#\mathcal D\le64h,\qquad
       \sum_{\mathfrak d\in\mathcal D}(N\mathfrak d)^{-1/2}
             =\prod_{\mathfrak l\in\mathcal S}
                   (1+(N\mathfrak l)^{-1/2})\ll h^{1/4}.                 \tag{13}
$$
There are at most six split prime ideals. The finitely many ramified rational primes below $29$ cost an absolute factor. For each remaining ramified prime,
$1+l^{-1/2}\le2^{1/4}$, and their number is at most $\log_2h$. This proves (13).
Also
$$
 V=\prod_{\mathfrak l\in\mathcal S}(1-(N\mathfrak l)^{-1})
                         \gg(\log(2z))^{-2},                             \tag{14}
$$
by the rational-prime Mertens lower bound: each rational prime contributes no more than two factors $(1-1/l)$.

### Keeping the sieve in the divisor counts

Fix a nonprincipal ordinary class $C$, and set $M=2\pi X/(w\sqrt D)$. For any integral ideal $\mathfrak e$ relatively prime to $\mathcal S$, exact inclusion and exclusion, followed by (1) in the translated classes, gives
$$
 \begin{split}
 \#\{\mathfrak a\in C:N\mathfrak a\le X,\ \mathfrak e\mid\mathfrak a,\
                          (\mathfrak a,\mathcal S)=1\}
 &=\frac{MV}{N\mathfrak e}\\
 &\quad+O\left(h+\sqrt{\frac{X}{N\mathfrak e}}h^{1/4}\right).
 \end{split}                                                           \tag{15}
$$
There is no truncation error. To verify it, sum with signs over
$\mathfrak d\in\mathcal D$ the formula for
$A_{C[\mathfrak e\mathfrak d]^{-1}}(X/N(\mathfrak e\mathfrak d))$.
Use $n_{C[\mathfrak e\mathfrak d]^{-1}}\ge1$ and (13). Formula (1) remains valid if $X/N(\mathfrak e\mathfrak d)<1$; hence products larger than $X$ cause no difficulty.

Start with $\mathfrak e=1$. Remove the ideals divisible by an inert prime ideal $(l)$ of norm $l^2\le\sqrt X$, using (15) for each such $(l)$. The main term lost is at most
$$
       MV\sum_{l\ {\rm inert}}l^{-2}
                 \le MV\sum_{n\ge2}n^{-2}
                 =MV(\pi^2/6-1).
$$
The crucial factor $V$ is retained in every divisor count. The sum of the errors is at most
$$
 O\left(h(1+X^{1/4})
               +\sqrt X\,h^{1/4}(1+\log(2X))\right)=o(MV).               \tag{16}
$$
For example, the second term divided by $M$ is at most a constant times
$H^{-5/4}$, while $V\gg(\log(2H))^{-2}$; the first is
$D^{-1/4}$ times a fixed power of $H$. Thus a fixed positive fraction of $MV$ remains after removing all the inert prime divisors that could be small factors of a composite ideal.

It remains to remove split and ramified prime ideals of norm in $(z,\sqrt X]$.
By (3), their total number over all ordinary classes is
$$
       \ll h(1+\sqrt X/\sqrt D)\ll H^6.                                  \tag{17}
$$
Here we use only that these prime ideals are primitive. The number of ideals in $C$ divisible by any one of these primes is, by (1), at most
$O(M/z+1+\sqrt{X/z})$. Therefore their entire union costs
$$
 O\left(H^6\left(\frac Mz+1+\sqrt{\frac Xz}\right)\right)
                   =O(M/H)=o(MV).                                     \tag{18}
$$
This estimate does not assume the absence of a same-class pair.

Every remaining ideal has norm at most $X$ and has no prime ideal factor of norm at most $\sqrt X$. It is a prime ideal, since the unit ideal is outside the chosen nonprincipal class. It cannot be inert, since inert prime ideals are principal. Removing the ramified primes costs $O(\log D)$ ideals. Removing primes over $2,3$ costs a fixed number. Each rational prime accounts for at most two prime ideals. Equations (14)--(18) prove (B), and in particular (A), in the small-class-number case.

For the finite range of discriminants excluded by the effective inequalities, enumerate ordinary ideal classes and rational split primes until two distinct primes occur in a nonprincipal class, avoiding $2,3$. The prime-ideal theorem in an ordinary ideal class guarantees that this terminating computation succeeds for each field. Taking the maximum of the finitely many resulting ratios supplies an effectively computable absolute constant in (A). The proof has not used an ineffective discriminant threshold.

## 4. The same principal relation on every actual level

Choose $q,r$ as in (A), orient their prime ideals so
$[\mathfrak q]=[\mathfrak r]\ne1$, and write
$$
           \mathfrak q\overline{\mathfrak r}=(\alpha),\qquad
           N:=\alpha\bar\alpha=qr\ll(DH^6)^2.                            \tag{19}
$$
Both auxiliary primes differ from every original $p$, since the latter are inert in $K$. At $\overline{\mathfrak r}$ use the Frobenius for that very orientation.

The previously proved local and global theorems have the following exact consequences at depth $k_p$.

* On $G_K$, the actual original matrices give a multiplicative character
  $a:G_K\to(\mathcal O_{K,p}/p^{2h_p})^\times$. Its trace and norm agree with the original matrix trace and determinant modulo $p^{2h_p}$.
* Reducing to depth $k_p$, the character $a^{12}$ is unramified at every prime away from $p$. At a pole this uses precisely
  $k_p\le v_p(-v_lj)$; at depth $h_p$ it also follows directly from the original Cartan condition. At the other places it is the unramified assertion in the full-depth theorem.
* Its $p$-inertia is the appropriate Lubin--Tate character to the twelfth power, so its ordinary principal-ideal value is
  $a^{12}((\alpha))=\alpha^{12}\pmod{p^{k_p}}$, after a single choice of the two embeddings of $K$.

The first statement does not assert that the original representation itself lies in a Cartan at depth $2h_p$. Its off-diagonal extension may remain nonzero.

### If an auxiliary prime is a pole

At a split prime $l\in\{q,r\}$ with potentially multiplicative reduction, the original local representation is in the Cartan at depth $h_p$ and preserves the primitive Tate line. An element of a quadratic unramified Cartan preserving a primitive line is scalar: identify the module with its quadratic algebra, and the primitive vector is a unit in that algebra. The Tate Frobenius has diagonal entries $\pm l,\pm1$ with the same sign. It follows that
$$
                p^{h_p}\mid l-1\quad\hbox{for every original }p.
$$
Thus
$$
                \prod_p p^{k_p}\le P_K^2\le(l-1)^2\ll(DH^6)^2.           \tag{20}
$$
This is already stronger than (D), and also supplies (E) for every subcollection because $\varphi(m)\ge1$.

### If both auxiliary primes are potentially good

Fix at each of $q,r$ one totally ramified extension with good reduction and residue field equal to the original prime field. These choices depend on the curve and the two auxiliary primes, and are made once for all the original torsion primes. One way to see their existence is to quotient the local Galois group by the kernel of its finite inertia action; the closed procyclic subgroup generated by a Frobenius lift maps isomorphically onto the unramified quotient and meets finite inertia trivially. Its preimage is an open subgroup corresponding to a totally ramified good-reduction extension.

Choose its Frobenius. Write its integral Weil polynomial as
$$
             T^2-t_lT+l,\qquad\{\pi_l,\bar\pi_l\}
                       \quad(l=q,r),                                  \tag{21}
$$
where $|\pi_l|=|\bar\pi_l|=\sqrt l$. At every original $p$, the character values $a_q,a_r$ at these same Frobenius elements have trace $t_q,t_r$ and norm $q,r$ modulo $p^{k_p}$. The unramified character $a^{12}$ can be evaluated on these lifts. Equation (19) and the principal relation show that
$$
        \eta_p=\alpha/(a_q a_r),\qquad
        \eta_p^{12}=1,\qquad \eta_p\bar\eta_p=1
                          \quad\bmod p^{k_p}.                           \tag{22}
$$
Since $p>37$, these roots of unity are the unique lifts of their residue-field roots. Their exact orders $m_p$ divide
$g_p=\gcd(12,p+1)$. This is the partition used in (E).

## 5. A nonzero integer for every exact-order group

For each divisor $m$ of $12$, make all four formal choices
$z=\pi_q^\star\pi_r^\star$, where each star chooses either root in (21), and let $\zeta$ range through the primitive $m$th roots of unity. Put
$$
 B_m=\prod_{(z,\zeta)/\mathrm{conj}}
       \left(\zeta z+\zeta^{-1}\bar z-\alpha-\bar\alpha\right).           \tag{23}
$$
Here the indexing set is the set of formal choices modulo
$(z,\zeta)\mapsto(\bar z,\zeta^{-1})$. It has $2\varphi(m)$ elements, even if different formal choices have the same numerical value.

We check integrality without extracting a square root of a product. For $m=1,2$, take the two representatives
$z=\pi_q\pi_r,\pi_q\bar\pi_r$; the two factors are permuted by interchanging either root pair. For $m>2$, select one representative of each inverse pair of primitive roots $\zeta$ and take all four choices of $z$ for each representative. Replacing a representative by its inverse only permutes the factors. The resulting polynomial is separately symmetric in each formal root pair and invariant under every cyclotomic conjugation. Its coefficients are algebraic integers fixed by all these conjugations. It is therefore a polynomial with integer coefficients in the two traces, the two norms and $\alpha+\bar\alpha$. In particular $B_m\in\mathbf Z$. This argument is valid as a polynomial identity before inserting the actual roots.

No factor in (23) is zero. If one vanished, $\zeta z$ and $\alpha$ would have the same norm $qr$ and the same trace, so
$$
                           \zeta z=\alpha\ \text{or}\ \bar\alpha.        \tag{24}
$$
Let $F=\mathbf Q(\pi_r)$, an imaginary quadratic field. It differs from $K$: if $F=K$, the algebraic integer $\pi_r$ of norm $r$ would make one of the prime ideals over $r$ principal in $K$, contrary to their chosen class.

If $r$ ramifies in $F$, the normalized $r$-valuation of $\pi_r$ and of $\bar\pi_r$ is $1/2$. The root of unity and the $q$-Weil factor are $r$-units. This contradicts (24), because $\alpha,\bar\alpha$ have integral valuations at every prime of $K$ above the split rational prime $r$.

If $r$ splits in $F$, its valuations on $\pi_r$ are $0$ and $1$. Since $F\ne K$ and both fields are quadratic, both embeddings of $F$ over a fixed embedding of $K$ extend to their compositum. Above a fixed prime of $K$ over $r$, both valuations of the $F$-factor occur. The other factors are units, whereas the valuation of the fixed right side of (24) is fixed. Again this is impossible. An inert $r$ in $F$ is excluded by the existence of an algebraic integer of norm $r$. Thus
$$
                    1\le |B_m|\le(4\sqrt{qr})^{2\varphi(m)}.             \tag{25}
$$

Now fix an original $p$ with $m_p=m$. Evaluate the separately symmetric polynomial identity just proved in
$\mathcal O_{K,p}/p^{k_p}$, using the pairs
$(a_q,\bar a_q)$ and $(a_r,\bar a_r)$ and the exact-order root $\eta_p$.
Equation (22) makes the corresponding factor zero. The other choices merely form the product in (23). Therefore
$$
                              p^{k_p}\mid B_m.                          \tag{26}
$$
There is no claim that either finite-ring root must lift to a characteristic-zero Weil root with the same congruence. Such a claim could fail at a repeated root. Instead, the symmetric polynomial is evaluated directly, so repeated Weil roots modulo $p$ do not cause any loss of depth.

Every prime assigned to $m$ divides this same nonzero integer to its full depth, giving
$$
 \prod_{\{p:m_p=m\}}p^{k_p}\le |B_m|
              \le(4\sqrt{qr})^{2\varphi(m)}
              \ll(DH^6)^{2\varphi(m)}.
$$
This proves (E). Summing $\varphi(m)$ over $m\mid12$ gives $12$, hence (D). For an individual $p$, $m_p\mid g_p$ and $\varphi(m_p)\le\varphi(g_p)$ give the stated individual bound. These arguments hold for every finite selection of actual primes and depths, so the same finite bounds also rule out an infinite selection or unbounded depths. Finally (C) immediately gives (F).

## 6. What is consumed, and what remains

This supplies an effective bound depending only on the *actual* quadratic quotient's discriminant for the product of all its original depths, including the additional depth allowed by the actual gcd of pole orders. It replaces the former large discriminant powers and removes the ineffective step from the earlier near-linear auxiliary-prime proposal. A single nonzero integer per exact order controls the whole group; constants have not been multiplied separately for each original $p$.

There is a source correction. The former two-prime and near-linear notes attempted to use the exceptional-zero reciprocal-sum estimate from Zaman, arXiv:1506.01635v1, Lemma 4.2. The comparison of the two prime sums in its displayed (4.10) was not justified in our audit because products can have more than one representation. This page does not use that step or assert that the lemma itself is false. In particular the old claim about an abundance of primes in *each specified class* throughout the larger proposed exceptional-zero range is not consumed. The specified-class assertion proved here is exactly (B), with $h_K<H^3$; the all-field assertion is the existence assertion (A).

The class-number formula, Minkowski's ideal bound, rational-prime Mertens estimates, unique factorization of ideals, the elementary disk counts above and the prime-ideal theorem for the finite remaining range are sufficient for (A). The local finite-flat and principal-ideal identities are fully proved in the two linked formal R2118 pages. The simultaneous polynomial argument (23)--(26) is included here in full.

The discriminant $D$ can still tend to infinity with the original curve and prime. All ordinary class rows and actual pole conditions can be compatible. Thus these inequalities do not prove an absolute bound for Serre uniformity and do not construct an exceptional counterfamily. The varying-$K$ and class-number-one remaining inputs stay open.
