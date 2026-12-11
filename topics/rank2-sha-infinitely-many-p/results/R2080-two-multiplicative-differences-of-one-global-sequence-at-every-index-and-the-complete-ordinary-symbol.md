# R2080 — Two multiplicative differences of one global sequence at every index and the complete ordinary symbol

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md)。以下保留全部证明正文。

# Two multiplicative differences of one global sequence at every index and the complete ordinary symbol

Use $\lambda=\sqrt{-3}$, $K=\mathbf Q(\lambda)$, $\mathcal O=\mathcal O_K$, and $A,B,C$ with coefficients $225,2025,25$. Put $M=720$. We work on the fixed ray of split primes
$$
                    p=\pi\bar\pi,\qquad \pi\equiv1\bmod M .
$$
Use the chosen prime $(\pi)$ in the direction products and the opposite embedding for the unit root $u_B$ of $B$, as in [the repeated shell](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md). In particular $Z_{p^r}$ is its unstarred integer-table product modulo $p^r$. Use one common integer clearing factor throughout, enlarged once if necessary. Such an enlargement scales the logarithmic reading by the same fixed integer.

We construct one sequence $Q_n\in K^\times$ of norm one, defined without any study prime, from the **full** shell $N(a)+N(b)=n$. Put $Q_x=1$ for nonintegral indices. Define $a^*(m)=a_m(B)$ for $m\equiv1\bmod M$ and zero otherwise, with $a_m(B)$ the normalized newform coefficient. For **every** $r\ge1,\ m\ge1,\ p\nmid m$ we prove
$$
  \boxed{\displaystyle
       \left(\frac{Q_{p^r m} Q_{p^{r-2}m}}
                         {Q_{p^{r-1}m}^{\,2}}\right)^2
                         \equiv Z_{p^r}^{\,12a^*(m)}
                                       \pmod{\pi^r}.}             \tag{1}
$$
Every $Q_n$ is already a unit at **both** primes over every $p$ on this ray. In particular (1) needs neither an index-dependent clearing factor nor the removal of terms divisible by the study prime. The exponent recovers all the other indices, including those with inert prime factors.

Let $\mu$ be the Möbius function, $*$ Dirichlet convolution, and form the second multiplicative Möbius transform
$$
          G_n=\prod_{d\mid n} Q_{n/d}^{\,2(\mu*\mu)(d)} .
$$
Then
$$
           G_{p^r m}\equiv
                Z_{p^r}^{\,12(\mu*\mu*a^*)(m)}\pmod{\pi^r}.      \tag{2}
$$
Consequently if only finitely many $p$ have finite usual $p$-primary for $A/\mathbf Q$, then the following simultaneous conditions hold.

* For every sufficiently large prime $p$ on the ray, $G_n^{p-1}\equiv1\bmod p^r\mathcal O$ at **every** $n$ with $p^r\Vert n,\ r\ge1$. Here and below congruences of fractional numbers are in the localizations at the primes of the indicated modulus.
* There is a positive-density set of primes on the ray for which the **same exponent $60$** replaces $p-1$, at all $n$ simultaneously. In particular $G_n^{60}\equiv1\bmod n\mathcal O$ for every $n$ supported on this set.

We retain the exact coefficient before these consequences in order to distinguish a failure of divisibility at a new prime from an additional index at a previously tested prime.

## 1. One finite table for the global sequence

Write $\mathscr R=\mathcal O+j\mathcal O$ for the maximal order represented by the matrices
$$
                 D(a,b)=\begin{pmatrix}a&-\bar b\\ b&\bar a\end{pmatrix}
$$
of reduced norm $N(a)+N(b)$, with $j^2=-1$. Use $S=S_A\boxtimes S_C$, the degree-$(360,360)$ product in [the single integer table](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md). For a quaternion matrix $D$ of norm $1\bmod M$ put
$$
         F(D)=\big(W(\bar D)S\big)(0),\qquad
         w(a,b)=d\,{\rm Tr}_{K/\mathbf Q}(\lambda F(D(a,b))),
                                                                    \tag{3}
$$
where the bar on a matrix acts entry by entry. Use $W$ of [the uniform Brandt action, (19)–(23)](../notes/2026-12-08-one-ordinary-brandt-table-at-every-study-prime-and-the-complete-good-hecke-identities-of-the-original-theta-sections.md), and put both values zero outside this support. Here $d$ clears the table. The bar is required because the unitary argument $U$ in the repeated shell acts by $W(\bar U)$. The norm-one image at the old primes is exactly the group of residues of norm $1\bmod M$. At two and five use the split matrix model and correct the determinant of any lift by a diagonal unit congruent to one. At three correct the norm by a scalar unit congruent to one, since the square map is invertible on its principal units.

To see the relation with the repeated shell, represent any such residue by a norm-one quaternion over $\mathbf Z[1/q]$ for one split prime $q$ on the ray, by the strong approximation in the uniform Brandt action. Clearing its denominator by the smallest $q^k$ gives a primitive matrix of norm $q^{2k}$, with unchanged residue. For $k>0$ divide by the chosen primary denominator of norm $q^{2k}$, also congruent to one. The resulting unitary operator on old sections is the one in (3) by (19) and the congruence action. Also $\alpha_{B,q}/\pi_q=1$ by the old conductor. Its value is therefore precisely the graph reading of that shell, using either coordinate as first coordinate if necessary. The calculation of (3)–(4) in the squarefree shell and its coprime-power field argument, with the repeated-prime extension, apply to either graph. At $k=0$ the unit matrix orbit has center zero. This proves $F(D)\in K$ and identifies the $w$'s at every primitive unit slope with the weights of that product.

The function is invariant under the twelve right units. Swapping the coordinates of the image line changes the graph reading to its conjugate. This follows directly by the two-slot Fourier inversion of (7) in the repeated shell: for a graph $(x,ux)$, including a nonunit $u$, the orthogonal graph is $(-uy,y)$, and evenness removes the sign. The two axis readings are zero since $S_A(0)=0$ and its full ray mass is zero. The image of $D(b,a)$ is the swapped line, while that of $D(\bar a,\bar b)$ is the swapped line up to one sign. Indeed the latter matrix is conjugated from $D(a,b)$ by the matrix of $j$. Thus, on the entire old table,
$$
                  w(b,a)=-w(a,b),\qquad
                  w(\bar a,\bar b)=-w(a,b).                     \tag{4}
$$
Define
$$
        Q_n=\prod_{\substack{N(a)+N(b)=n\\ab\ne0}} b^{w(a,b)},
         \qquad Q_n^2=\prod_{\substack{N(a)+N(b)=n\\ab\ne0}}
                                                     (b/a)^{w(a,b)} .
$$
Equation (4) proves the second identity and $Q_n\bar Q_n=1$.

For each $i\ge1$, the contribution to $v_\pi Q_n$ from $\pi^i\mid b$ is
$$
                \sum_{\substack{N(a)+p^iN(c)=n\\ac\ne0}}w(a,c)
                  =0 .
$$
The equality uses $\pi\equiv1\bmod M$ before conjugating both variables in (4). The same applies at $\bar\pi$. Thus these are units for every index, including when the integral coordinates in the defining products individually have arbitrarily high valuations.

## 2. The complete unmarked Hecke sum on the required residue

For a matrix $D_0$ of norm $1\bmod M$ and any $m$ we claim
$$
          \sum_{\substack{N D=m\\/\mathscr R^\times}}F(D_0D)
                                         = a^*(m)F(D_0).          \tag{5}
$$
The quotient is by right units. We give the argument because the uniform Brandt result identifies a finite list of possible CM twists on general Hecke translates, and the particular scalar in (5) needs to be checked.

Write $\mathcal W(U)=W(\bar U)$, with the normalized product convention of the squarefree shell. We first record the contribution of a scalar $z\in(\mathcal O/M)^\times$ of norm one with $z\equiv1\bmod3$. With $\varepsilon_B(a)=\psi_B((a))/a$ for primary $a$ prime to $30$, one has
$$
                \mathcal W(zI)S=\varepsilon_B(z)^{-1}S.         \tag{6}
$$
The scalar operator here is the old action of a unitary lift, as follows. Choose a primary generator $\rho$ of a split prime outside any prescribed finite support with $z\equiv\bar\rho/\rho\bmod M$. Locally one can take $1+\bar z$ if a unit. More generally a solution is $u+\bar z\,\bar u$, which satisfies $\bar\rho=z\rho$ in the residue ring. At the inert primes choose $u$ in the quadratic residue field with this expression nonzero, possible since conjugation is not scalar there. At three $1+\bar z$ is a unit and multiplying by a rational unit makes it primary modulo three. Use the Chinese remainder theorem and the ray class prime theorem over $K$ to obtain the indicated prime generator. Then $\mathcal W((\bar\rho/\rho)I)$ is the product of the two one-slot actions with the scalar normalization $\rho^{-1}$ per slot.

In each slot $D=A,C$ that action carries $S_D$ to $\varepsilon_D(\rho)S_D$. Here is a verification on entire sections. Denote $z_0=\bar\rho/\rho$, $l=N\rho$. For an auxiliary split prime $q\ne l$, use displacements $w$ on the $\pi_q$-ray with lifts divisible by $l$, and lifts of the $l$-labels divisible by $q$ to the required depth. Evaluating the one-slot operator at $w$, in the reduced Gaussian frame, is $1/\rho$ times the sum of the reduced values at $z_0 w+v$ over the $\rho$-ray. The lifts kill the alternating cross phase. In (5) of the squarefree shell the rescaling on the retained ray is $\rho/\bar\rho$ in this convention. Indeed removing the rational torus element with first component $\rho/\bar\rho$ acts by its inverse on the retained Weyl vector, and the displacement is the conjugate coordinate of that vector by Section 1 of [the split chart](../notes/2026-12-11-a-single-split-ray-logarithm-with-its-exact-sign-at-every-auxiliary-depth.md). Equivalently the retained translation has weight inverse under the torus in (3) of the split chart. Thus the rescaling takes $z_0w$ back to $w$, and the full sum gives $\psi_D((\rho))$ times the original value. Infinitely many such torsion evaluations determine the sections, as a nonzero section has only finitely many zeros. The product eigenvalue is $\varepsilon_B(\rho)^2=\varepsilon_B(z)^{-1}$, proving (6). The old value for this scalar is independent of the lift by the finite Heisenberg action and the three-adic normalization (19), also for its products with the other integral operators as in Section 1 of the squarefree shell.

For a split prime $l=\rho\bar\rho$ away from $30$, write $e(S')=S'(0)$. For any old product-space section $S'$, and $k\ge1$, the unaveraged spherical sum is
$$
 \sum_{N D=l^k\,/\,\mathscr R^\times}
                  e(\mathcal W(D/\rho^k)S')
   =\sum_{i=0}^k \bar\rho^{\,k-i}\rho^i
                     e(\mathcal W((\bar\rho/\rho)^i I)S').        \tag{7}
$$
For this formula work directly with the normalized translation operator, including imprimitive matrices. The same composition proof at a repeated prime holds by the local lattice chain, since the inverse of $D/\rho^k$ is still integral at $\rho$. The integral right ideals of norm $l^k$ correspond to the index-$l^k$ sublattices of the two-dimensional local lattice at $\rho$. A displacement of exact order $l^j$ in $E_1[\rho^k]^2$ occurs in $1+l+\cdots+l^{k-j}$ of their translation sums. Indeed its column representative modulo $\rho^k$ has content valuation $k-j$. Take it to $(\rho^{k-j},0)$ by a basis change. A lattice with triangular basis $(\rho^u,0),(c,\rho^{k-u})$ contains it exactly for $u\le k-j$, giving $l^u$ choices of $c\bmod\rho^u$. For zero, take $j=0$. Lifts of the displacement can be taken in $(\bar\rho/\rho)^k\Lambda^2$ with $\Lambda$ the period lattice, so every occurrence uses the same translation. At a lower level $i$ the lifts there and here agree up to a period with integral alternating phase, since $\Lambda\cap(\bar\rho/\rho)^k\Lambda=\bar\rho^k\Lambda$ and one may choose a common lift by the two local congruences. Specifically a point of order dividing $\rho^i$ has a lift in $(\bar\rho/\rho)^i\Lambda$ divisible by the additional $\bar\rho^{k-i}$, leaving its residue unchanged at $\rho$. The count thus equals a sum of the full square displacements at levels $0\le i\le k$ with multipliers $l^{k-i}/\rho^k$. Each full square sum is normalized by $\rho^{-2i}$ in the corresponding scalar operator. This proves (7).

We now prove (5). If $m\not\equiv1\bmod M$ both sides vanish by the support. Otherwise let $H_{l^k}$ be the sum on the right by integral ideals of that norm. The operators at different primes commute and give the product for $H_m$ by unique local assembly of ideals. At a single good prime,
$$
              T_l H_{l^k}
                =H_{l^{k+1}}+l\langle l\rangle H_{l^{k-1}},
                   \qquad k\ge1,
$$
where $\langle l\rangle$ translates by the central integer $l$. This is the count of first neighbors containing a given lattice, one for a primitive lattice and $l+1$ if it is contained in the scalar sublattice $l\mathbf Z_l^2$. The uniform Brandt action gives $T_lF=0$ at every inert $l$ on all old cosets, by (23) there at zero. Entrywise conjugation preserves the sum over norm-$l$ generators. Thus any odd inert valuation gives zero, agreeing with $a_m(B)$, and for the remaining indices the inert part of the action is
$$
                       (-1)^{\Omega(c)}c\langle c\rangle ,
$$
where $c^2$ is the inert part of $m$ and $\Omega(c)$ counts primes with multiplicity.

Put $\alpha=\prod_{l\ {\rm split}}\rho_l^{k_l}$ for the split part, choosing primary generators. Let $c'=(-1)^{\Omega(c)}c$, so $c'\equiv1\bmod3$. The sign replacing $c$ by $c'$ in a central translate makes no difference by the right units. Now $c'\alpha\bmod M$ has norm one. For a product $D$ of the split matrices, use the unitary argument of old residue $D_0$, followed by the split factors $D/\alpha$ and the central old scalar $c'\alpha$. This gives precisely $F(D_0 c'D)$ by the old congruence law. Representatives of $D_0$ and the scalar can be chosen at distinct split primes away from the support. Consequently the chain of translation operators is the one in (7) applied in reverse order of the matrix factors. The scalar factors commute and can all be evaluated on $S$. The same law applies with the scalar representatives $\bar\rho_l/\rho_l$ from (7) by using fresh, coprime representatives of those residues in (6).

The scalar $c'\alpha$ contributes $\varepsilon_B(\alpha)^{-1}$, since $\psi_B((c'))=c'$ by the inert Euler factors. For the choices $0\le i_l\le k_l$ in (7), put $\beta=\prod_l\rho_l^{i_l}$. Their combined coefficient, including the scalar characters in (6), is
$$
       \frac{\bar\alpha}{\bar\beta}\beta\,
                      \varepsilon_B(\alpha)^{-1}\varepsilon_B(\beta)^2
                 =\overline{\psi_B((\alpha\bar\beta/\beta))}.
$$
The arguments on the right generate exactly the ideals of norm the split part of $m$. Summation gives its real $B$-coefficient. Multiplication by the inert coefficient $c'$ proves (5), with no restriction on splitting in a larger old ray field. Taking the trace in (3) gives the same identity for $w$.

## 3. The two differences at a prescribed prime

Fix $r\ge1,\ p\nmid m$, and put $n=p^r m$. For each $j\bmod\pi^r$ a unit, let $D_j$ be one of the twelve generators of the corresponding image ideal of norm $p^r$. The matrices $D(a,b)$ of norm $n$ with this line at $p$ are exactly $D_jD'$ for every matrix $D'$ of norm $m$, including all its unit multiples. This follows by division in the right ideal and invertibility of $D'$ at $p$. Equivalently, we require that the column lattice modulo $\pi^r$ have that image, which at determinant valuation $r$ is the primitive lattice for the indicated line. It follows from (5) and the twelve units that
$$
   \prod_{D(a,b)\ {\rm with\ unit\ line}}
                  j(a,b)^{w(a,b)}
                               = Z_{p^r}^{12a^*(m)}\bmod\pi^r . \tag{8}
$$
Here $j(a,b)$ is the slope of the image, possibly read in the second column.

To express the left side in one fixed sequence, write
$$
       a=\pi^h\bar\pi^{i-h}A_1,\qquad
       b=\pi^j\bar\pi^{l-j}B_1,
       \quad 0\le h\le i,\quad0\le j\le l
$$
with $A_1,B_1$ nonzero and prime to both primes over $p$. Thus
$p^iN(A_1)+p^lN(B_1)=p^r m$. In the rest of this counting argument $j$ denotes an exponent. The weight is independent of $i,l,h,j$ because both prime generators are one on the old level. Fix $i,l$ and run over all pairs $A_1,B_1$ with this norm equation. The total weight is zero by simultaneous conjugation. Define
$$
                    P_{i,l}
                        =\prod_{A_1,B_1}(B_1/A_1)^{w(A_1,B_1)} .
$$
This is a unit at both primes and has norm one, also by conjugation. In $Q_n^2$ the fixed $i,l$ contribute $P_{i,l}^{(i+1)(l+1)}$, since every power of $\pi,\bar\pi$ cancels already in each fixed $h,j$ by zero mass.

The pairs $i,l$ with minimum zero have $i=l=0$ since $p\mid n$. In the other pairs, subtracting one from both indices gives exactly the corresponding pair for $n/p$, on the very same $A_1,B_1$. The analogous statement holds for subtracting two when both indices allow this: divisibility of the norm then forces $r\ge2$. Hence the exponent in the squared second difference on the left of (1) is one for $i=l=0$, and otherwise
$$
                  (i+1)(l+1)-2il+(i-1)(l-1)=2 .
$$
Here the last summand is zero if either index is one, including every such pair at $r=1$.

These are precisely the contributions of (8). For $i=l=0$ the first column reads $B_1/A_1$. For $i,l\ge1$ a primitive column with both coordinates units can occur in just two ways. The first column requires $h=j=0$, giving
$\bar\pi^{l-i} B_1/A_1$. The second requires $h=i,\ j=l$, giving
$-\bar\pi^{i-l}\bar A_1/\bar B_1$.
Each of the two products equals $P_{i,l}$ by zero mass and norm one. A primitive matrix with a unit line must have such a column, since otherwise its whole reduction would be zero or the line would be an axis. This accounts also for all imprimitive terms removed by the second difference. We have proved (1) at every $r$. Since $\mu*\mu$ has coefficients $1,-2,1$ at the first three powers of $p$ starting at one and zero thereafter, applying (1) at every divisor of $m$ proves (2).

## 4. A fixed exponent on a positive-density family

Suppose that the set of finite usual primaries is finite. By (1) of the repeated shell, for every sufficiently large split study prime $p$ the group orders of $Z_{p^r}$ are prime to $p$ at every $r$. This gives the first consequence by (2) and norm one. In particular the reduction of $Z_{p^r}$ to $\mathbf F_p^\times$ preserves its order. By (6) of the repeated shell this reduction is a power of $Z_p$.

For the stronger assertion choose a fixed finite set $S_0$ containing $2,3,5$, all primes with finite usual primary, and the exclusions in [the unrestricted linear test](../notes/2026-12-11-a-single-linear-elliptic-ray-test-with-no-auxiliary-exclusion-at-either-cm-type.md) and [the single integer table](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md). We require, in addition to the ray,
$$
 \begin{array}{ll}
     v_l(p-1)=v_l(M)&(l=2,3,5),\\
     l\nmid p-1 &(l\in S_0,\ l>5),\\
     l^2\nmid p-1 &(l\notin S_0).
 \end{array}                                                       \tag{9}
$$
The first two requirements are realized by a fixed nonempty old ray condition. Indeed take $\pi\equiv1+M\zeta\bmod 30M$ with $\zeta$ a primitive cube root of unity. Its norm minus one is exactly divisible by the indicated powers since ${\rm Tr}(\zeta)=-1$. At the additional old primes take $\pi\equiv2$, giving norm four. Use also the conjugate ray if counting rational primes. For any finite list of the new primes $l$, the last requirement in (9) multiplies this positive density by $\prod_l(1-1/(l(l-1)))$, by the ray class theorem or Chebotarev. Indeed the cyclotomic extensions for $l^2$ have full inertia at $l$ over $K$ and the other fixed fields are unramified there.

The products are bounded below by a positive constant. To pass to the infinite list, for $Y<l\le X^{1/4}$ the number of primes $p\le X$ with $l^2\mid p-1$ is at most $4X/(\varphi(l^2)\log X)$ by [Montgomery–Vaughan, The large sieve, Theorem 2](https://doi.org/10.1112/S0025579300004708). For larger $l\le\sqrt X$ counting integers gives a total $O(X^{3/4}+\sqrt X)$. Thus the upper relative density of the omitted tail tends to zero as $Y$ grows, proving positive natural density in (9).

For $l\notin S_0$ dividing $p-1$, we have $v_l(p-1)=1$ and $c(l)=0$. Formula (1) of the unrestricted linear test with auxiliary $p$ gives $J_p=0\bmod l$, including all anomalies. Formula (6) of the single table therefore kills the $l$-part of $Z_p$ itself, without its star exponent. Enlarging the clearing factor preserves this. It follows that $Z_p^{720}=1$, hence $Z_{p^r}^{720}=1$ at every depth. Equation (2) gives $G_n^{60}\equiv1\bmod\pi^r$ since $12\cdot60=720$, and the other prime over $p$ follows by norm one. This proves the two stated consequences.

The quantities $Q_n,G_n$ use a single fixed global table and no auxiliary labels. Formula (2) also shows that variation of the cofactor $m$ alone in the same projection gives multiples of one symbol. To force the target it remains to contradict the simultaneous congruences for this particular global sequence.
