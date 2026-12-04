# R13 — A fixed sifted family and bounded fractional moments forced by failure

**Status: proved intermediate result.** The original complete product is the quantity $\mathcal B_Q$ of [R3](R3-the-four-colours-and-original-219-brandt-product.md), with its actual dyadic colours and all $Q+1$ neighbours. Fix once and for all the family $\mathscr Q$ below; it does not depend on an unknown set of successful study primes. If the infinitude assertion in the topic fails, then for every $0<\alpha<1$,
$$
 \sup_{X\ge X_0}
 \frac{1}{\#\mathscr Q(X)}
 \sum_{Q\in\mathscr Q(X)}
       \operatorname{ord}_{\mathbf F_Q^\times}(\mathcal B_Q)^\alpha
 <\infty,\qquad \mathscr Q(X)=\{Q\in\mathscr Q:Q\le X\}.
 \tag{1}
$$
The constants in (1) may depend on the hypothetical finite set of successful study primes. The same conclusion holds for the residue of the rational CM norm in R7 and, up to a factor two, for the directional rational lifts in R9 and R12. Those rational numbers need not agree in characteristic zero.

Thus unbounded average logarithmic order, or any unbounded fractional moment of orders in (1), would prove the main infinitude assertion. No such lower bound is proved here. In particular the denominator and height lower bounds of R12 do not supply it.

## 1. One predetermined family

Let $S_0$ be a fixed finite set containing $2,3,73,137$, all fixed study-prime exceptions in the original R31/R17 comparison used in R3, and the prime divisors of any fixed exponents needed for comparisons to R7. Choose a fixed $a\ge3$, and set $B=3\cdot2^a$. Define $\mathscr Q$ to consist of the sufficiently large primes
$$
 Q=1+B n,\qquad n=x^2+y^2,\quad (x,y)=1,
 \tag{2}
$$
where $n$ is squarefree outside $\{2,3\}$, with
$$
 Q\equiv241\pmod{73\cdot137},\qquad
 Q\equiv-1\pmod{\ell}\quad
       (\ell\in S_0\setminus\{2,3,73,137\}).
 \tag{3}
$$
Inert rational primes cannot divide a primitive sum of two squares. Also its 2-adic valuation is at most one. Consequently
$$
 Q-1=C_Q M_Q,\quad C_Q\in\{B,2B\},\qquad
 M_Q\ \text{odd and squarefree},\quad
 \ell\mid M_Q\Longrightarrow \ell\equiv1\pmod4,\ \ell\notin S_0.
 \tag{4}
$$
The prime 3 does not divide $n$, and (3) excludes all the other primes in $S_0$ from $n$.

The squarefree shifted-prime theorem used in the earlier [R26](../../Astra-ShaPair-83a984dc-20261204/results/R26-sifted-gaussian-auxiliaries-and-simultaneous-integral-third-differences.md) applies with $A=1$, this $B$, discriminant $-4$, and modulus $\prod_{\ell\in S_0\setminus\{2,3\}}\ell$. Namely, Proposition 3.8 of Fuchs–Hsu–Rickards–Schindler–Stange counts their $S_{\rm sq}$, which is squarefree outside exactly $\{2,3\}$ and primitively represented by the genus. The genus of $x^2+y^2$ has one proper class. Their assumptions are satisfied: $(A,B)=1$, the modulus is prime to $2(-4)B$, and both $Q$ and $Q-1$ are units at every prime of that modulus. At 73 and 137 this follows from $241\equiv22,104$, respectively; at the other primes it follows from the residue $-1$. The parity assumption is $2\mid AB$. Hence
$$
                  \#\mathscr Q(X)\gg_{S_0,B} X/(\log X)^{3/2}.
 \tag{5}
$$
This is the stated squarefree counting theorem, not merely an estimate for unrestricted shifted primes.

Every member has $Q\equiv1\bmod24$. The quadratic signs of 241 at 73 and 137 are both negative, so (3) gives the original split $k_3$, nonsplit $k_{219}$ and $k_{137}$ conditions. For example $(73/241)=(22/73)=-1$ and $(137/241)=(104/137)=-1$, by quadratic reciprocity. Discard the fixed finite auxiliary exceptions. Thus the actual product in R3 is defined throughout this single predetermined family.

## 2. Exactly the exceptional study factors

Write the primary Gaussian generator as $\lambda=a_Q+i b_Q$, with $a_Q$ odd, $b_Q$ even, and $a_Q^2+b_Q^2=Q$. The signs of its coordinates do not matter below. Define
$$
                       E_Q=(M_Q,|b_Q|).
 \tag{6}
$$
For a split study prime $p\mid M_Q$, the two reductions of $\lambda$ are $z,z^{-1}$, since its norm is $Q\equiv1\bmod p$. Because $2i$ is invertible,
$$
               z=\pm1\quad\Longleftrightarrow\quad p\mid b_Q.
 \tag{7}
$$
Indeed the forward direction gives both reductions equal, and the reverse gives $a_Q^2=1\bmod p$. Therefore every $p\mid M_Q/E_Q$ belongs to the actual generic R31 family. Nonzero $\operatorname{ind}_Q\mathcal B_Q$ then implies the usual-primary success stated in R3 and its original R17 control comparison.

Suppose the main infinitude assertion fails. Let $P_{\rm suc}$ be the resulting finite set of successful split study primes outside $S_0$, and put $H_0=\prod_{p\in P_{\rm suc}}p$, with the empty product equal to one. For any $p\mid M_Q/E_Q$ not in $P_{\rm suc}$, the original comparison forces $\mathcal B_Q$ to be a $p$th power. Since $v_p(Q-1)=1$ by (4), its multiplicative order has no factor $p$. We obtain the exact divisibility
$$
       \operatorname{ord}(\mathcal B_Q)\mid C_Q H_0 E_Q.
 \tag{8}
$$
This argument does not require excluding the unknown successful primes when choosing $\mathscr Q$. A fixed finite budget $H_0$ pays for them.

## 3. A uniform elementary sieve estimate for $e\mid E_Q$

For fixed $A>0$, uniformly over odd squarefree $e\le(\log X)^A$ supported on primes $1\bmod4$, put
$$
       w(e)=\prod_{\ell\mid e}(1-1/\ell)^{-2}.
$$
We prove
$$
 \#\{Q\in\mathscr Q(X):Q>X^{1/32},\ e\mid E_Q\}
 \ll 2^{\omega(e)}
 \left(
 \frac{Xw(e)}{e^2(\log X)^{3/2}}
       +\frac{X^{11/16}}{e}+X^{1/4}
 \right).
 \tag{9}
$$
The constant is absolute once $B$ is fixed, and the sufficiently large lower threshold for $X$ may depend on $A$.

We count the Gaussian coordinates $a=|a_Q|,b=|b_Q|$ in the larger box $1\le a,b\le\sqrt X$. If $e\mid E_Q$, then $b=0\bmod e$ and $a^2=1\bmod e$. There are $2^{\omega(e)}$ possible residues $a_0\bmod e$. Fix one. In coordinates on this residue lattice we have a rectangular integer box of side lengths $O(\sqrt X/e+1)$, with cardinality $N\ll X/e^2$ for the indicated polylogarithmic $e$.

For a prime $r\ge5$ not dividing $eB$, sieve out
$$
 a^2+b^2=0\bmod r \quad(r\equiv1\bmod4),\qquad
 a^2+b^2=1\bmod r \quad(r\equiv3\bmod4).
$$
A prime $Q>X^{1/32}$ avoids the first condition for $r<X^{1/32}$; (2) avoids the second, since an inert $r\nmid B$ cannot divide $Q-1$. The respective numbers of forbidden pairs modulo $r$ are $2r-1$ and $r+1$. In the split case factor the form into two distinct lines. In the inert case the norm map from $\mathbf F_{r^2}^\times$ has kernel of size $r+1$. Set
$$
 g(r)=\begin{cases}(2r-1)/r^2&r\equiv1\bmod4,\\
                  (r+1)/r^2&r\equiv3\bmod4.\end{cases}
$$
Extend $g$ multiplicatively over the allowed squarefree $d$. By CRT, the number $A_d$ of box points in all the forbidden sets at $r\mid d$ satisfies
$$
 A_d=Ng(d)+R_d,\qquad
 |R_d|\ll 2^{\omega(d)}(\sqrt X/e+d).
 \tag{10}
$$
Indeed each of at most $2^{\omega(d)}d$ residue pairs occurs $N/d^2+O((\sqrt X/e)/d+1)$ times.

Here is the required upper sieve, including its weights. Put $Z=X^{1/32}$, $h(r)=g(r)/(1-g(r))$, and
$$
 G_e(Z)=\sum_{\substack{d<Z\\d\ {\rm squarefree}\$d,eB)=1}}
                  h(d),
$$
where all prime factors are at least five. For squarefree $d<Z$ define
$$
 \lambda_d=\frac{\mu(d)}{G_e(Z)}
       \prod_{r\mid d}(1-g(r))^{-1}
       \sum_{\substack{s<Z/d\$s,deB)=1\\s\ {\rm squarefree}}}h(s).
 \tag{11}
$$
All these sums have the same allowed prime set. Then $\lambda_1=1$, and
$$
              \sum_{d,f<Z}\lambda_d\lambda_f g([d,f])
                            =G_e(Z)^{-1}.
 \tag{12}
$$
To verify (12), set $y_r=\sum_{r\mid d}g(d)\lambda_d$. Möbius inversion gives $y_r=\mu(r)h(r)/G_e(Z)$. Also
$g([d,f])=g(d)g(f)\sum_{r\mid(d,f)}h(r)^{-1}$.
Thus the left side is $\sum_r y_r^2/h(r)=1/G_e(Z)$.

We have $|\lambda_d|\le\prod_{r\mid d}(1-g(r))^{-1}\le d$. A sifted point has $\sum_{d\mid{\rm its\ forbidden\ primes}}\lambda_d=1$; every point gives a nonnegative square. Expanding that square, using (10) and (12), bounds the sifted count by
$$
 N/G_e(Z)+O(Z^6\sqrt X/e+Z^8).
 \tag{13}
$$
For this error estimate it suffices that $[d,f]\le Z^2$, $2^{\omega([d,f])}\le[d,f]$, and
$\sum_{d,f<Z}|\lambda_d\lambda_f|\ll Z^4$. These deliberately coarse estimates give the powers in (9).

For clarity the lower bound for $G_e$ needs no sieve theorem. The standard Mertens theorem in the two reduced residue classes modulo four, and partial summation for its logarithmically weighted version, give
$$
 \prod_{\substack{5\le r<Y\\r\nmid B}}(1-g(r))^{-1}
           \asymp_B(\log Y)^{3/2},\qquad
 \sum_{r<Y}g(r)\log r\ll\log Y.
 \tag{14}
$$
The exponent is one from the split primes and one-half from the inert primes; the $O(r^{-2})$ terms converge. Choose a sufficiently small absolute $\delta>0$, and put $Y=Z^\delta$. Give squarefree products of allowed primes below $Y$ probability proportional to $h(d)$. Their mean $\log d$ is
$\sum g(r)\log r\le\frac12\log Z$. Markov's inequality shows that at least half their total weight is on $d<Z$. Removing the primes dividing $e$ reduces the Euler product by at most $w(e)$, because those primes are all split and $1-g(r)=(1-1/r)^2$. Therefore
$$
                         G_e(Z)\gg_B(\log Z)^{3/2}/w(e).
 \tag{15}
$$
Together (13)–(15), and the $2^{\omega(e)}$ choices of $a_0$, prove (9).

## 4. Fractional moments of the exceptional factor

For every $0<\alpha<1$ we claim, unconditionally,
$$
                  \sum_{Q\in\mathscr Q(X)} E_Q^\alpha
                       \ll_{\alpha,S_0,B} X/(\log X)^{3/2}.
 \tag{16}
$$
Use $E_Q^\alpha\le\sum_{e\mid E_Q}e^\alpha$, and split at
$Y=(\log X)^A$, where $A(1-\alpha)>2$. On $e\le Y$, apply (9). The main-term series
$$
 \sum_{\substack{e\ge1\\e\ {\rm squarefree}}}
       \frac{2^{\omega(e)}w(e)}{e^{2-\alpha}}
$$
converges, as its Euler product is dominated by
$\prod_r(1+2(1-1/r)^{-2}r^{\alpha-2})$.
The two uniform errors in (9), summed with $e^\alpha$, are
$O_{\alpha,A}(X^{11/16}Y^\alpha\log(2Y)+
X^{1/4}Y^{1+\alpha}\log(2Y))$, hence negligible. The omitted $Q\le X^{1/32}$ contribute at most
$O(X^{(1+\alpha/2)/32})$, since $E_Q\le|b_Q|\le\sqrt Q$.

For $Y<e\le\sqrt X$, no sieve is needed. Counting the same residue lattice gives
$$
 \#\{Q\le X:e\mid E_Q\}
        \ll2^{\omega(e)}(X/e^2+\sqrt X/e).
$$
The elementary bound $\sum_{e\le t}2^{\omega(e)}\le
\sum_{e\le t}d(e)\ll t\log(2t)$, and partial summation, give the weighted tail
$$
 \ll_\alpha X Y^{\alpha-1}\log(2Y)
                 +X^{(1+\alpha)/2}\log(2X)
       =o_\alpha(X/(\log X)^{3/2}).
$$
This proves (16).

Combining (5), (8), and (16) proves (1). It also makes the distributions of the orders tight on this fixed family: Markov gives a tail $O_\alpha(H^{-\alpha})$ at order $H$, under the failure hypothesis. Their average logarithmic order is bounded by $\log t\le t^\alpha/\alpha$. In R7 the norm residue is a fixed power of $\mathcal B_Q$, so its order divides that of $\mathcal B_Q$. In R9/R12 the possible sign multiplies the order by at most two. These are statements about the actual finite-field orders; growth of numerator or denominator in any rational lift does not contradict them.

## Sources and remaining task

The lower counting input is E. Fuchs, C. Hsu, J. Rickards, D. Schindler and K. Stange, *Primes represented by shifted quadratic forms: on primitivity and congruence classes*, Acta Arith. 222 (2026), 371–391, §3.1 and Proposition 3.8; [author's text](https://www.math.ucdavis.edu/~efuchs/PrimitiveShiftedPrimes.pdf), [DOI](https://doi.org/10.4064/aa250502-24-10). The original generic auxiliary/ordinary-primary implication is the already registered R31 and its R17 usual-control supplement, referenced in R3. The upper sieve and every passage from that implication to (1) were proved above.

For this moment approach, a lower bound for the orders of the whole original product on $\mathscr Q$ remains to be proved. The prime-denominator results use other actual subfamilies of the original ray, and their intersection with this sifted family has not been established. Even an intersection would still require control of the complete multiplicative residue, rather than a nonzero summand of its discrete logarithm.
