# R4436 — Polynomial-size simultaneous Fermat determinants with all original poles removed and one integral identity matrix at a common split place

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-polynomial-size-simultaneous-fermat-determinants-with-all-original-poles-removed-and-one-integral-identity-matrix-at-a-common-split-place.md)。以下保留全部证明正文。

# Polynomial-size simultaneous Fermat determinants with all original poles removed and one integral identity matrix at a common split place

Fix $q=19$ or $37$, $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, and the [genuine norm-one products $W_q$](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md). In [the original determinantal test](../notes/2026-12-14-a-fixed-full-rank-matrix-of-original-fermat-norm-one-products-with-four-native-divisibility-digits-per-inert-row-factor.md) take a prime row $i$ and a column $m$ prime to $3q$, $m\equiv1\bmod3$. Write
$$
 R_i(m)=W_q(i^2m)/W_q(m),\qquad H_i(m)=2-R_i(m)-R_i(m)^{-1}.
$$
For every sufficiently large matrix size $k$, put $Y=k^3$. There are $k$ distinct inert primes $i_1<\cdots<i_k$ in $[Y,11Y/10]$, $k$ distinct actual columns $m_j$, and a single split prime $\ell\in[Y^{15},2Y^{15}]$. All input norms $q i_r^2m_j$ are $O_q(k^{45})$. For these choices put
$$
 t=6\ell^2,\qquad M=t(t+1),\qquad
             T_{rj}=\frac{M H_{i_r}(m_j)}{1+M H_{i_r}(m_j)} .
$$
The following statements hold simultaneously.

* All entries of $T$ are rational in $[0,1)$, integral at $\ell$, with $T=I_k\bmod\ell$. Every principal submatrix has an $\ell$-unit determinant. In the original matrix $H$ the exact $\ell$-elementary valuations of each principal submatrix indexed by $S$ are the numbers $-e_j$, $j\in S$, in increasing order, with explicit $e_j\ge288$ below.
* The reduced denominator of each new entry is coprime to the reduced denominator of the corresponding original entry. Every prime dividing a new denominator splits in $K$. Both statements apply to this same choice of $M$ on the entire original array, even outside the constructed square.
* If the entire usual primary of $F_q:x^3+y^3=q$ is infinite at a selected row prime $i_r$, the *whole* $r$th row of $T$ is divisible by $i_r^4$ in $\mathbf Z_{i_r}$. Thus if all selected rows are bad, the nonzero determinant satisfies
$$
 \log\operatorname{den}\det T
   \ \ge\ 4\sum_{r=1}^k\log i_r-\tfrac12 k\log k
   \ \ge\ \tfrac{23}{2}\,k\log k.                                      \tag{1}
$$

The [sharp mean height for a fixed preceding minor](../notes/2026-12-14-the-sharp-mean-denominator-exponent-of-the-original-fermat-norm-one-products-and-their-genuine-determinantal-columns.md) allows constants depending on all preceding rows and columns. Here the matrices at different dimensions may change. The bounds on their indices and their common witness hold with constants independent of the dimension.

## A supply of ordered inert primes with prescribed leading ternary differences

Take $d=\lfloor\log Y/\log6\rfloor$, $a=d+1$. There are $\gg Y/\log Y$ inert primes in the stated interval by the prime number theorem in a fixed progression. Write each as $3^d b+c$, $0\le c<3^d$. At each node of the tree of the first $d$ ternary digits, read least significant first, retain two of the three children uniformly at random. Each prime survives with probability $(2/3)^d$. Fix a tree retaining at least the mean number. Order the two children at each node so that the later digit minus the earlier one is $-1\bmod3$. The induced lexicographic order on the surviving residues has $2^d$ places. Write $s(c)$ for the resulting rank. There are $O(Y/3^d+2^d)=O(2^d)$ possibilities for $b-s(c)$. One such integer contains a pool of
$$
             h\gg \frac{Y(2/3)^d}{2^d\log Y}
                   \gg Y^{\log2/\log6}/\log Y
$$
primes. Within this pool, increasing real order means increasing $b$ and increasing $s(c)$. Each residue in the chain occurs at most once. For two members $i>j$, if $v=v_3(i-j)$, then $v<d$ and $(i-j)/3^v\equiv-1\bmod3$. Both members are $2\bmod3$. It follows that the first nonzero ternary unit of $i^2/j^2-1$ is $-1\bmod3$, since $(i+j)/j^2\equiv1\bmod3$. This order will remove every term strictly below the diagonal.

## Choosing one marked prime for the entire square

Put $L=Y^{15}$. Among rational split primes $\ell=N\pi$ in $[L,2L]$, require
$$
 \ell\equiv-3^a\bmod q,\qquad \xi(-\delta_+^a/\pi_+)\ne1,
$$
where $\xi$ is the original cubic character on the first split coordinate at $q$. The ray class prime ideal theorem in the fixed field $K$ gives $\gg_q L/\log L$ such primes. Indeed the two residues of a generator modulo $q$ can be prescribed with product $-3^a$, and $2(q-1)/3$ choices of the first residue satisfy the displayed cubic condition. The six global units do not change this condition. Counting a rational prime at most twice gives asymptotic lower density at least $1/(3(q-1))$ relative to rational primes. The possible classes as $a$ varies form a fixed finite list.

We may require $6\ell^2+1$ to be $36$th-power-free. A prime $s$ whose $36$th power divides this integer is at least five. There are at most two roots modulo $s^{36}$, by Hensel lifting. For $s\le L^{1/72}$ Brun–Titchmarsh bounds the total number of excluded primes in $[L,2L]$ by
$$
 \frac{8L}{\log L}\sum_{s\ge5}\frac1{\varphi(s^{36})}
$$
where the sum is over primes. Its constant is smaller than $10^{-18}$, even on summing $2s^{-36}$ over all integers $s\ge5$. For larger $s\ll L^{1/18}$, counting all integers in the two progressions costs $O(L\sum_{s>L^{1/72}}s^{-36}+L^{1/18})=o(L/\log L)$. The fixed ray lower bound therefore survives. See the classical [Montgomery–Vaughan Brun–Titchmarsh inequality](https://doi.org/10.1112/S0025579300004708).

For every odd pool prime $i$, require $-x/3^a$ to be a nonzero square modulo $i$ and count by $S(x)$ the number of requirements satisfied. For $x$ ranging over all integers in $[L,2L]$, the densities of the individual events are $(i-1)/(2i)$. For distinct $i,j$ the events are independent on complete periods modulo $ij$. In the given interval their frequencies differ from these exact periodic frequencies by $O(Y^2/L)$. Consequently the number of $x$ satisfying $S(x)<h/4$ is $O(L/h+Y^2)=o(L/\log L)$ by the second moment. This bound over all integers leaves marked primes after both preceding restrictions. Fix one of them as $\ell$. Since $\log2/\log6>1/3$, we may keep any $k$ of the successful pool members.

For each retained $i_j$ the group of units modulo $i_j^2$ is cyclic with order prime to three. Every unit that is a square modulo $i_j$ is a square modulo $i_j^2$, and is therefore a sixth power there. Choose a positive $u_j=O_q(Y^2)$ by CRT such that
$$
  3^a u_j^6\equiv-\ell\bmod i_j^2,\qquad
  u_j\equiv1\bmod 3q,\qquad q^2\nmid\ell+3^a u_j^6.
$$
The last condition can be obtained by varying the lift modulo $q^2$, since $6\cdot3^a u_j^5$ is a unit at $q$. Then
$$
                z_j=3^a u_j^6,\qquad m_j=(\ell+z_j)/(qi_j^2)
$$
give positive integers $m_j\equiv1\bmod3$ prime to $q$. Uniformly $z_j\ll_q Y^{13}=o(\ell/Y)$. Thus the ordering of the integers $m_j$ is strictly decreasing. Every used top norm is less than $2\ell$, since $(11/10)^2<2$.

## Exact valuations on the common split line

If $i_r<i_j$, then $q i_r^2m_j<\ell$, by the gap between successive integers and the bound on $z_j$. If $i_r>i_j$, then $\ell<q i_r^2m_j<2\ell$. A nonzero valuation above $\ell$ of the quaternion product would require the other coordinate to have norm
$$
       y=(i_r^2/i_j^2-1)\ell+(i_r^2/i_j^2)z_j .
$$
The first term has ternary valuation $v<d$ and leading unit $-1$, since $\ell\equiv1\bmod3$. The second is divisible by $3^a$. A positive Eisenstein norm, after division by its full power of three, is $1\bmod3$; this follows by removing the ramified factor $\delta$ and reducing the remaining norm at three. Thus $y$ cannot occur. The lower product $W_q(m_j)$ never has an $\ell$-valuation since $qm_j<\ell$.

On the diagonal the only ordered coordinate norms, up to reversal, are $\ell,z_j$. The old weight is $2\phi=2$ since $a\ge2$. For the fixed ray theta coefficient $b_\xi(B)=\sum_{N\mathfrak a=B}\xi(\mathfrak a_+)$, the exact absolute valuation at $(\pi)$ is
$$
                    e_j=288\,|b_\xi(u_j^6)|.                            \tag{2}
$$
Indeed all norm-$z_j$ generators are $\delta^a b$ with $Nb=u_j^6$. Their $\xi$-sum at first coordinate $\pi$ is $6\xi(-\delta_+^a/\pi_+)b_\xi(u_j^6)$. The coefficient $b_\xi(u_j^6)$ is rational: conjugating a generator gives $b_\xi(B)=\xi(B)\overline{b_\xi(B)}$ and here $\xi(B)=1$. Subtracting the inverse color and dividing by $\delta$ therefore gives signed magnitude $6|b_\xi(u_j^6)|$ by the choice of $\pi$. The six unit rotations of $\pi$, the conjugate choice above $\ell$, and the interchange of the two norms all have the same signed contribution after multiplying by the valuation of the norm-one base. For conjugation the two slopes multiply to $z_j/\ell=-1\bmod q$, a cube; interchange reverses both signs. The factor $2\phi=2$ gives (2). This repeats the orientation calculation for the fixed minor with the actual ramified exponent $a$. Also $b_\xi(u_j^6)\ne0$: at a split prime with nontrivial relative cubic value the Euler sum is a geometric sum of length $6v+1$, nonzero; on the other split primes it is $6v+1$ times a root of unity. Inert primes occur to even exponents, and $u_j$ is prime to $3q$. Thus $e_j\ge288$. We obtain $v_\ell H_{jj}=-e_j$ and $v_\ell H_{rj}\ge0$ for $r\ne j$. Multiplying column $j$ by $\ell^{e_j}$ gives an integral matrix diagonal and invertible on reduction; the same holds for each principal submatrix. This proves the asserted elementary valuations.

## Clearing the original denominators while preserving the Selmer test

For every split prime $s$, every valuation of $W_q(n)$ is a multiple of $36$. The two independent rotations of $a,b$ by $\mu_6$ act freely on the nonzero-coordinate pairs. Their norms and $3$-weight stay fixed. The old slope at $q$ changes by a sixth root of unity, a cube modulo both $19$ and $37$; this also holds in the lower chart. The norm-one base changes by a unit and its valuation stays fixed. The integer weights therefore contribute in multiples of $36$. The same follows for each $R_i(m)$, so any pole of $H_i(m)$ has order at least $36$. At every finite place $v_s M<36$ by construction. Hence at every original denominator prime the new entry is integral with residue one. At $\ell$ we have $v_\ell M=2$; all off-diagonal entries of $T$ thus reduce to zero, while the diagonal entries reduce to one.

At an inert prime $s$, $R_i(m)$ is an integral norm-one unit. If $s\mid M$, the new denominator is a unit. Otherwise $1+M(2-R-R^{-1})$ can vanish on reduction only at $R=(t+1)/t$ or $R=t/(t+1)$. Such a rational residue is norm one in $\mathbf F_{s^2}$ only when it is $1$ or $-1$. The first possibility is excluded by the difference one and the second requires $s\mid 2t+1$. But $2t+1=1+3(2\ell)^2$ has no inert prime divisor. The ramified prime three divides $M$. This proves the split support. More explicitly, if $H=A/B$ in lowest terms with $B>0$, the reduced new denominator is
$$
                   \frac{B+MA}{\gcd(B,M)} .
$$
Indeed $\gcd(B+MA,MA)=\gcd(B,M)$, and $v_sB>v_sM$ whenever $s\mid B$. This expression pinpoints the new split-prime contributions and the coprimality with $B$.

Finally $H=|1-R|^2\in[0,4]$ in the complex embedding. At each bad row prime the all-depth assertion for the original usual primary gives $v_{i_r}(H_{rj})\ge4$ for every column, even if $i_r\mid m_j$. Multiplication by the integer $M$ and division by $1+MH$ preserve this lower bound. Hadamard gives $|\det T|\le k^{k/2}$. Its nonvanishing at $\ell$ now proves (1). In particular a strict upper bound below (1) on the *new reduced determinant denominator* along an unbounded sequence would prove the infinitude in the question. The construction controls the sizes of all indices and eliminates every original entry pole. It leaves open the required upper bound on the split prime factors of the displayed $B+MA$ after taking a determinant.
