# R3466 — The whole original second symbol on square-root-sized cusps and a short-relation integral matrix with its exact two nontrivial Smith factors

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-whole-original-second-symbol-on-square-root-sized-cusps-and-a-short-relation-integral-matrix-with-its-exact-two-nontrivial-smith-factors.md)。以下保留全部证明正文。

# The whole original second symbol on square-root-sized cusps and a short-relation integral matrix with its exact two nontrivial Smith factors

Use the integrally normalized even modular symbol $F$ of the rank-two curve $E:y^2=x^3+225$. Write $\Phi\{s,t\}=F(t)-F(s)$ for its invariant symbol on degree-zero cusp divisors at level $N=24300$. For a good auxiliary prime $q$ write $f_a=F(a/q)$, $1\le a<q$, and fix a generator of $\mathbf F_q^\times$. Its index character modulo an odd divisor $n$ of $q-1$ is denoted by $l$. Take $n$ prime to the fixed exceptional set for the [original comparison](../notes/2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md) throughout the Smith assertion. Formula (6) displays the linear correction without this restriction. The original integer is $H_q=\sum_a f_a\binom{[\operatorname{ind}(a)]_{q-1}}2$. Its value modulo $n$ does not depend on the representatives of the indices. The group-ring augmentation and the linear term vanish modulo $n$ in the original rank-two symbol. One may also keep the actual linear term in the formulas below without making this simplification.

Set $B=\lceil\sqrt q\rceil$, $\mathcal P=\{\ell\le B:\ell\text{ rational prime}\}$, $r=|\mathcal P|$ and $V=\mathbf Z^{\mathcal P}$. Put $\nu(h)=(v_\ell(h))_{\ell\in\mathcal P}$ for a nonzero rational with numerator and denominator supported on these primes. There are vectors $z_a$ with $\|z_a\|_1=O(\log q)$ and weights $f_a$, each weight readable from two true modular-symbol paths of denominator at most $B$ on a fixed finite list of translates. The matrix
$$
                              M_q=\sum_{a=1}^{q-1} f_a z_a z_a^t        \tag{1}
$$
uses all original labels. The columns themselves and $M_q$ may be chosen independently of any study prime and of $n$. Let $K_n$ be the kernel of the natural map from $V$ onto the order-$n$ quotient of $\mathbf F_q^\times$ sending the basis vector of $\ell$ to the class of $\ell$. Take an integral basis matrix $A$ of $K_n$. Then the symmetric integral matrix
$$
        \mathcal B_{q,n}=\begin{pmatrix} M_q&A\\ A^t&0\end{pmatrix}
             \quad\text{has}\quad |\det\mathcal B_{q,n}|=n^2.        \tag{2}
$$
Apart from $2r-2$ unit factors, its two Smith factors are exactly
$$
                         d=\gcd(n,2H_q),\qquad n^2/d.                 \tag{3}
$$
In particular for each $p\mid n$ its residual rank is $2r-2$ precisely when the native second coefficient vanishes modulo $p$, and is $2r-1$ otherwise. Taking $n$ to be the entire retained odd part of $q-1$ gives these tests on one matrix simultaneously; $v_p(d)$ also retains every digit through $v_p(n)$. The full determinant has logarithmic height $2\log n$ even as $r$ grows.

## All labels through two short cusp paths

Let $G_0=\mathbf F_q^\times/\{\pm1\}$. For each class of $a$ choose $1\le v\le B$ and $0<|k|\le B$ with $a v\equiv-k\bmod q$. To see existence put the $B+1$ residues $j a$, $0\le j\le B$, into $B$ equal intervals of the cyclic representatives from zero to $q$. Two lie in one interval, giving a nonzero difference of size below $q/B+1$ and a denominator between one and $B$. Divide by the positive common factor of $v,k$. Changing $a$ to $-a$ changes the sign of $k$ if desired. Choose $z_a=\nu(|k|/v)$ constant on the sign pair. For $[1]$ take $z_1=0$, and for each small prime $\ell$ take $z_{[\ell]}$ equal to its basis vector, using $v=1$ and $|k|=\ell$. These overrides are compatible for all sufficiently large $q$. The vector maps to the residue of $a$ up to sign, so $V$ maps onto $G_0$. Both $\ell^1$ norms of the numerator and denominator valuation vectors are at most $\log B/\log 2$.

For any physical representative $a$, put $u=(a v+k)/q$ with the sign of $k$ chosen for that representative. Then $u,v$ are coprime, so choose
$$
      \gamma=\begin{pmatrix}u&u'\\v&v'\end{pmatrix}\in\mathrm{SL}_2(\mathbf Z),
       \qquad A_0=v'a-u'q=(q-v'k)/v .
$$
One has $\gamma^{-1}(a,q)^t=(A_0,k)^t$, hence the exact real or integral path equality
$$
        f_a=F(u/v)+\Phi\,\gamma\{\infty,A_0/k\}.                     \tag{4}
$$
The second symbol depends only on the left $\Gamma_0(N)$ coset of $\gamma$, from a fixed finite list. Its rational argument has denominator $|k|$ and is primitive because the integral unimodular matrix preserves primitive columns. Changes of representatives of $A_0$ by a multiple of the fixed cusp width times $k$ preserve this translated symbol: the corresponding conjugate of a translation by $N$ lies in $\Gamma(N)$ and its cuspidal period is zero. Equivalently retain the exact numerator in (4). When $N\mid v$, (4) simplifies to
$$
 f_a=F\left(\frac{kq^{-1}\bmod v}{v}\right)
            +F(A_0/k)-F(\infty),\qquad A_0\equiv qv^{-1}\bmod |k|.   \tag{5}
$$
The assertions for denominator one are interpreted directly as integral cusps. Formula (4), which also covers the other level cosets, is used for the full sum.

Put $t=(l(\ell))_{\ell\in\mathcal P}$ with values modulo $n$. Since $n$ is odd, $l(-1)=0$, and $l(a)=z_a^t t$. Direct substitution at every label gives
$$
      2H_q\equiv t^t M_q t-
                        t^t\sum_a f_a z_a\pmod n.                    \tag{6}
$$
The subtracted term is exactly the linear angular coefficient. It is zero for the original symbol at the retained modulus by the cited full comparison. Also $\sum f_a=0$ comes from the original vanishing central value. The entries of (1) have absolute sum $O_E(q\log^3(2q))$, by the continued-fraction bound $|f_a|\ll_E\log(2q)$ and the valuation-vector norm bound.

## Generators for the actual relation lattice

Choose the short vectors once for classes of $G_0$. The kernel of $V\to G_0$ is generated by the actual multiplication relations
$$
             z_b+e_\ell-z_{b[\ell]},\qquad b\in G_0,\quad\ell\in\mathcal P. \tag{7}
$$
In the quotient by these relations one may follow any word in the primes and their inverses from $[1]$, using the relation at $b[\ell]^{-1}$ for an inverse step. This identifies the image of each word with $z_b$ for its class $b$. Conversely every stated relation vanishes in $G_0$. For the quotient of order $n$ further impose the $z_b$ for elements $b$ in its kernel. Each of the resulting relation vectors has $\ell^1$ norm $O(\log q)$ and the quotient is cyclic of order exactly $n$, without computing any discrete logarithm. For example membership of $b$ in the last kernel is detected by raising a lift to $(q-1)/n$ modulo $q$.

One may even choose a basis for $K_n$ with Euclidean norms $O(r\log q)$. Take independent short generators $v_1,\ldots,v_r$ and the saturated chain inside $K_n$ cut out by their successive real spans. At step $i$ choose a generator of the new rank-one quotient; its length orthogonal to the preceding span is at most $\|v_i\|_2$. Subtract integer multiples of $v_1,\ldots,v_{i-1}$ to reduce its parallel component into their half-parallelepiped, of radius at most $\tfrac12\sum_{j<i}\|v_j\|_2$. This leaves its quotient class unchanged and gives the claimed basis bound. In any integral basis $|\det A|=[V:K_n]=n$.

## Smith factors and the size of the remaining test

The Smith form of $A$ is $J=\operatorname{diag}(1,\ldots,1,n)$. Choose unimodular matrices $P,Q$ with $PAQ=J$ and act by the diagonal block change $P,Q^t$ on (2) and its transpose on the right. This replaces $M_q$ by $M'=P M_q P^t$. The last row of $P$ modulo $n$ is a generator of the cyclic dual of $V/K_n$. It therefore equals a unit times the index vector $t^t$. Thus the bottom-right entry $c$ of $M'$ satisfies $c\equiv u^2(2H_q)\bmod n$ for a unit $u$. For each of the first $r-1$ position pairs the block with off-diagonal ones and bottom-right zero is unimodular. More explicitly, collecting these positions gives the block $\bigl(\begin{smallmatrix}M'_0&I\\I&0\end{smallmatrix}\bigr)$ with inverse $\bigl(\begin{smallmatrix}0&I\\I&-M'_0\end{smallmatrix}\bigr)$. Its only coupling to the final pair occurs through the top half, and the top-left block of this inverse is zero. Integral elimination hence leaves exactly $\bigl(\begin{smallmatrix}c&n\\ n&0\end{smallmatrix}\bigr)$. This proves (2) and (3).

There is also a fixed expression for every next-to-full minor, up to sign. If $A^\#=\operatorname{adj}(A)$, the four blocks of the adjugate of (2), up to a common sign coming from the determinant, are
$$
              \begin{pmatrix}
                 0& n(A^\#)^t\\
                 n A^\#&- A^\# M_q(A^\#)^t
                \end{pmatrix}.                                       \tag{8}
$$
Here change the sign of a basis vector if necessary to have $\det A=n$. The identity follows by inverting the block matrix over $\mathbf Q$ and multiplying by its signed determinant. Its next-to-full determinantal divisor is $d$. In particular an independent upper bound for a *nonzero* next-to-full minor of (2), given by an entry of (8), sharper than the retained bad-prime product would give a genuine arithmetic exclusion. The small full determinant in (2) alone is compatible with the last two Smith factors both being $n$. The passing of the [fixed small full sample minor](../notes/2026-12-14-one-fixed-full-rational-modular-symbol-minor-occurs-with-every-prescribed-angular-pattern-at-split-primes-of-every-auxiliary-galois-field.md) to these next-to-full minors is a separate problem. This construction supplies the bad-specific rank identity on the complete original sum but no infinitude of finite usual primary groups on its own.
