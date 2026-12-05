# R1. A sparse common dilation pool preserving both original integral coverage and the long-window scalar denominator

**Proved intermediate result.** This is a thinning of the actual prime ray in 93e06dda R32 and R37, not a new model of the original Robert functions. In particular the size of the common pool drops from order $(\log X)^C/\log\log X$ to order $\log X/\log\log X$, while the pool simultaneously retains many individually valid ordinary generators and the leading scalar denominator estimate. It does not identify the global native minor denominator or prove the original Sha target.

## Assertion

Fix the original marking multiple $N$, $a>0$, $0<\varepsilon<1$ and $C>18$. Put $L=\log X$, $y=L^C$, $J=\lfloor X^a\rfloor$, and let
$$
 B=\{b\text{ rational prime}: y/2\le b\le y,\ b\equiv1\bmod N\}.
$$
There are constants $K,c,c'>0$ (depending on the fixed parameters) such that for every sufficiently large $X$ a single subset $A\subset B$ of size
$$
 m=\lceil K L/\log L\rceil
$$
has the following properties.

1. In every dyadic block $[U,2U]$ inside the study range $[X^\varepsilon,2X]$, except for $O(U/L^2)$ rational primes, at least
$$
 c m\,\frac{\varphi(p-1)}{p-1}
$$
different members of $A$ individually topologically generate $\mathbb Z_p^\times$. The assertion applies in particular to the original ordinary primes. The implicit constant is uniform across these blocks. End subblocks of the study range can be covered by the same dyadic estimate.
2. Define $g_s(A)=\gcd_{b\in A}(b^s-1)$ for $1\le s\le J$, and $G_A(J)=\operatorname{lcm}_{s\le J}g_s(A)$. Then
$$
 \log G_A(J)=\vartheta(J)+O\!\left(J\exp(-c' L/\log L)\right),\qquad
 \vartheta(J)=\sum_{q\le J,\ q\ {\rm prime}}\log q.                 \tag{1}
$$
Consequently the same scalar $r$th-power lcm has log asymptotic $rJ$ for every fixed $r$. If the even variable is $\xi=z^2$, the exponent cutoff is $2J$ for the $\xi$-jet through order $J$; one applies the theorem with that cutoff (the proof works unchanged for $J\asymp X^a$).

The same pool works for both original rows $d=137,219$. For each ordinary prime $p$ counted in part 1, at least the displayed number of the actual divided towers are individually integral through layer two, and through layer four on a row whose usual primary group is infinite, by R32. In particular no CRT modification of a dilation or of the old marking is used.

## Uniform character and wild estimates on the full ray

Write $k=|B|\sim y/(2\varphi(N)\log y)$ by the PNT in the fixed ray. We recall the high moment from R32 and give the parameters needed here. For any fixed power band $X^{u_0}\le U\le X^{u_1}$ with $u_0>0$, put $h=\lfloor2\log U/\log y\rfloor$. For a nonprincipal character $\chi\bmod q$ let $S_\chi=\sum_{b\in B}\chi(b)$. Then
$$
 \sum_{U\le q\le2U,\ q\ {\rm prime}}\sum_{\chi\ne1}|S_\chi|^{2h}
 \ll U^2 h!k^h.                                                   \tag{2}
$$
Indeed write $S_\chi^h=\sum_{n\le U^2}a_n\chi(n)$ using ordered products of $h$ primes with repetitions. Unique factorization gives $\sum_n a_n=k^h$ and $0\le a_n\le h!$. For prime $q$, the Gauss-sum formula for the nonprincipal characters and multiplicative orthogonality bound the sum over those characters by the sum over $1\le j<q$ of the squared additive Fourier sums $\sum_n a_n e^{2\pi ijn/q}$ (the factor $(q-1)/q$ is at most one). The additive large sieve for fractions of denominator at most $2U$ gives (2), since $\sum a_n^2\le h!k^h$. This is the same standard large sieve input used in R32; see F. Pappalardi, *On minimal sets of generators for primitive roots*, Canadian Mathematical Bulletin 38 (1995), 465–468, Lemma 2 (https://doi.org/10.4153/CMB-1995-068-4).

For fixed $v\ge0$ call $q$ character-good at threshold $v$ if all its nonprincipal characters have $|S_\chi|\le kL^{-v}$. By (2), the number of other primes in a block is
$$
 \ll U^2 h!k^{-h}L^{2vh}
   = U^{(2+4v)/C+o(1)},                                          \tag{3}
$$
where the equality denotes an upper bound and the $o(1)$ is uniform in the fixed power band. Indeed $\log(k/h)=(C-1)\log L+O(1)$, so this follows already from $h!\le h^h$. For any subgroup $H\subset\mathbb F_q^\times$ of index $d$, character orthogonality now gives
$$
 \frac{\#(B\bmod q\ \cap H)}{k}\le \frac1d+L^{-v}.                 \tag{4}
$$
In (4) the numerator counts bases in $B$ whose residues lie in $H$; no multiplicities are lost since $q>y$ here. The indicator is the average of the $d$ characters of the quotient and (4) follows by the triangle inequality.

For study $p\in[X^\varepsilon,2X]$, use $v=4$. Except for $O(U/L^2)$ primes in each block, $2^{\omega(p-1)}\le L^3$ by $\sum_{n\le2U}\tau(n)\ll U\log U$; (3) with $18/C<1$ contributes $o(U/L^2)$ more. The cyclic primitive-root indicator (the Möbius expansion over characters of each exact order) then gives
$$
 \#\{b\in B:\operatorname{ord}_p(b)=p-1\}
  = k\,\frac{\varphi(p-1)}{p-1}(1+O(L^{-1})).                    \tag{5}
$$
For completeness, the error inside the bracket comes from at most $2^{\omega(p-1)}-1$ nonzero squarefree-order terms, each bounded by $kL^{-4}$ after averaging over the $\varphi(d)$ characters of order $d$. The elementary lower bound $\varphi(n)/n\gg1/\log\log X$ for $2\le n\le2X$ follows from the Mertens product over primes up to $L$ and from $\sum_{q\mid n,\ q>L}1/q\le\log n/(L\log L)$.

For every study $p$, not only character-good ones, let $k_W(p)$ count $b\in B$ with $b^{p-1}\equiv1\bmod p^2$. With $h_p=\lfloor2\log p/\log y\rfloor$, the products of $h_p$ distinct such bases are distinct positive integers at most $p^2$, hence distinct modulo $p^2$. They lie in the Teichmüller subgroup of order $p-1$; thus $\binom{k_W(p)}{h_p}\le p-1$ if $k_W(p)\ge h_p$. Using $\binom{n}{h}\ge(n/h)^h$ and also allowing $k_W(p)<h_p$,
$$
 k_W(p)\le L^{1+C/2+o(1)},\qquad
 k_W(p)/k\le L^{1-C/2+o(1)}.
$$
This is uniform on the study range and is $o(1/\log L)$. An element primitive modulo $p$ whose $(p-1)$st power is not $1\bmod p^2$ generates $\mathbb Z_p^\times$: the latter power has logarithm of valuation exactly one, and the tame quotient is already generated. Subtracting the wild exceptions from (5) proves that for each of the good study primes the fraction $\theta_p$ of individually full generators in $B$ satisfies
$$
 \theta_p\ge \tfrac12\frac{\varphi(p-1)}{p-1}
           \gg (\log L)^{-1}.                                    \tag{6}
$$

## Random thinning, with simultaneous ordinary coverage

Take $m$ independent uniform draws from $B$, for the moment with repetitions. The probability of any repeated base is at most $m(m-1)/(2k)=o(1)$. For a good study prime let $Z_p$ be its number of full-generator draws. From independence, $\mathbb E(2^{-Z_p})=(1-\theta_p/2)^m$. Markov's inequality gives
$$
 {\mathbb P}(Z_p<\theta_p m/2)
 \le 2^{\theta_p m/2}(1-\theta_p/2)^m
 \le \exp(-(1-\log2)\theta_p m/2)
 \le \exp(-c_1 m/\log L).                                        \tag{7}
$$
In a block the expected number of good study primes with this failure is at most $2U\exp(-c_1m/\log L)$. Another Markov inequality bounds their actual count by $U\exp(-c_1m/(2\log L))$ outside a sampling event of probability at most $2\exp(-c_1m/(2\log L))$. A union over the $O(\log X)$ dyadic blocks meeting the study range still has probability $o(1)$. The resulting count is $o(U/L^2)$ uniformly. Together with the prior exceptions from (3),(5), and absence of duplicates, this proves part 1 with probability $1-o(1)$.

## The same sample eliminates all excessively large common prime powers

This step is needed independently of the study-prime coverage. Let $Q=q^e>J^{3/2}$ be a prime power and $1\le s\le J$. The possible relevant pairs $(Q,s)$ are finite: they must have $Q\mid b^s-1$ for some $b\in B$. Counting every prime-power divisor by its valuation, their total number is
$$
 \le \sum_{b\in B}\sum_{s\le J}\log_2(b^s-1)
   =O(kJ^2\log y)=X^{2a+o(1)}.                                   \tag{8}
$$
Let $l$ be the number of bases $b\in B$ with $b^s=1\bmod Q$, and put $h_0=\lfloor(3/2)\log J/\log y\rfloor$. Products of $h_0$ distinct such bases inject modulo $Q$ since they are at most $J^{3/2}<Q$. The $s$-torsion subgroup of units modulo $Q$ has size at most $2s\le2J$ (cyclic for odd $q$; the dyadic unit group is a product of at most a group of order two and a cyclic group). Hence $\binom l{h_0}\le2J$ for $l\ge h_0$. As above this gives, uniformly including $l<h_0$,
$$
 l\le h_0(2J)^{1/h_0}\le L^{1+2C/3+o(1)},\qquad
 l/k\le L^{1-C/3+o(1)}.
$$
The probability all $m$ draws satisfy this pair is therefore $X^{-K(C/3-1)+o(1)}$. Choose $K$ so large that the union bound in (8) is $o(1)$. With probability $1-o(1)$ no pair of this type survives, that is,
$$
 q^{v_q(G_A(J))}\le J^{3/2}\quad\text{whenever }q\mid G_A(J).
                                                                    \tag{9}
$$
This includes the dyadic prime and all valuation layers: for a prime power dividing an lcm, some single gcd in its defining list already contains that power. No assumption of squarefreeness is used.

## The remaining large-prime tail of the same scalar denominator

Use character-good threshold $v=1$ for $J<q\le J^{3/2}$. From (3) and a dyadic sum the number of exceptional primes in this entire range is at most $J^{9/C+o(1)}$. This is a fixed power saving since $C>18$. Their contribution after (9) is at most this number times $(3/2)\log J$.

A good prime $q>J+1$ dividing $G_A(J)$ must have all sampled residues lying in a subgroup of order at most $J$, since all satisfy $b^s=1$ for some $s\le J$. Split the remaining good primes into two ranges:

* For $q>J\sqrt L$ every such subgroup has fraction in $B$ at most $J/(q-1)+L^{-1}\le3/\sqrt L$ by (4). There are at most $q-1$ subgroups of a cyclic group of order $q-1$. Over the whole range $q\le J^{3/2}$ the number of pairs of primes and subgroups is $O(J^3)$, so the probability any survives is
$$
 O(J^3)(3/\sqrt L)^m=X^{3a-K/2+o(1)}=o(1)
$$
after enlarging $K$.
* For $J+1<q\le J\sqrt L$ it suffices to use maximal proper subgroups. There are at most $\log_2 q$ of them, and (4) bounds each fraction by $1/2+L^{-1}<3/4$. The expected number of these primes where all draws lie in a proper subgroup is at most $O(J L^{3/2})(3/4)^m$. Thus with probability $1-o(1)$ their number is at most $J\exp(-c_2m)$ for a fixed $c_2>0$, by Markov. Each contributes at most $(3/2)\log J$ using (9).

The possible prime $q=J+1$ contributes at most $(3/2)\log J$. Below $J+1$ the excess above the first power can occur only if $q\le J^{3/4}$ by (9); the total excess is $O(J^{3/4}\log J)$. Thus outside events whose total probability tends to zero we get
$$
 \log G_A(J)\le\vartheta(J)+
 O\!\left(J^{9/C+o(1)}\log J+J^{3/4}\log J+
          J e^{-c_2 m}\log J\right).
$$
Conversely every prime $q\le J$ outside $A$ divides $g_{q-1}(A)$ by Fermat's theorem. The total missing first-prime weight is at most $m\log y=O(L)$. These bounds give (1) with a smaller fixed $c'>0$. For $r$th powers the gcd and lcm valuations simply multiply by $r$.

All the sampling events used in the proof have probability $1-o(1)$, including no repeated bases. Therefore their intersection is nonempty for every sufficiently large $X$. Fix any subset in that intersection. This is a finite combinatorial existence argument, not a density heuristic or a claim about independent primes; the only random variables are independent draws from the known finite ray.

## Original arithmetic use, and exact limitation

R32 (commit 46fab499cfa58a69cb87482e519ea0d18d93b64f) proves local integral inversion of the actual full Robert germ $f_d$ at any individually generating $b$, with the old Coleman norm and original ordinary local conditions. Hence every counted base gives its very own centered characteristic-zero functions
$$
 Y_{j,b,d}(z)=\sum_{k\ge j}\binom{k-1}{j-1} f_d(z/b^k),
 \quad [z^n]Y_{j,b,d}=[z^n]f_d/(b^n-1)^j
$$
in the integral native disk up to the stated layer. There is no replacement by a different weight or auxiliary curve. Part 1 moreover supplies a positive weighted aggregate of actual integral columns: R32's Brun–Titchmarsh argument gives $\varphi(p-1)/(p-1)\gg1$ on a positive fraction of the split primes in each dyadic block, even after the $O(U/L^2)$ omissions. Summing their contributions over the blocks in $[X^\varepsilon,X]$ gives
$$
 \sum_{\substack{X^\varepsilon\le p\le X\\p\equiv1\bmod4}}
       \#\{b\in A:\overline{\langle b\rangle}=\mathbb Z_p^\times\}
              \frac{\log p}{p}\gg m\log X .
$$
Fixed exceptional primes of the original curves do not affect this. It is important that at a given $p$ only the generating bases have been shown individually integral: the assertion is not simultaneous integrality of every column. The scalar lcm estimate is the genuine one from R37 (f5766f929f065ab0c5d39383efa3c3264ff34bba) for a much smaller pool; it does not establish an upper bound for the Smith index of a native shifted minor or produce global coefficients realizing all local decompositions simultaneously. Nor does this prove a nonzero original $c_p$ residue or original $C_q$ at infinitely many study primes. Both completion standards remain open.
