# The complementary first brackets and an explicit odd period criterion

Let $p>37$, $K=\overline{\mathbf F}_p$, $n=p-3$, $N=p+1$. Write $S_j$ for the level-one cusp space over $K$ and put
$$
  G_j=-B_j/(2j)+\sum_{m\ge1}\sigma_{j-1}(m)q^m,\qquad
  C_r=r G_r\Theta G_{N-r}-(N-r)G_{N-r}\Theta G_r,\quad
                      \Theta=q\,d/dq .
$$
Here $B_j$ is a Bernoulli number. For the main assertion we take only even $4\le r\le p-3$. Use the homogeneous period polynomial space $W_n$ of weight $p-1$, with right action by substitution,
$$
  S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
  T=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad U=TS,\qquad
  W_n=\ker(1+S)\cap\ker(1+U+U^2).
$$
Write $W_n^-$ for its odd part in $X$ and $W_n^{+,0}$ for the even part modulo the boundary $K(X^n-Y^n)$, represented by polynomials with the two end coefficients removed. All Hecke actions use the usual level-one period normalization. In particular an eigenform and its periods have the same $T_m$ eigenvalues.

**Theorem (proved).** The following three conditions are equivalent.

1. The $C_r$ span $S_{p+3}$.
2. The following single vector generates $W_n^{+,0}$ under the prime-to-$p$ Hecke algebra.
$$
       b=\frac12\sum_{\substack{2\le j\le n-2\\ j\ {\rm even}}}
                      (B_{p-1-j}-B_{j+2}) X^jY^{n-j}.             \tag{1}
$$
3. Every nonzero simultaneous prime-to-$p$ Hecke eigenvector
$P=\sum_{i\ {\rm odd}} c_i X^iY^{n-i}\in W_n^-$ satisfies
$$
                L(P):=\sum_{i\ {\rm odd}}\frac{c_i}{(i+1)(i+2)}
                           \ne0 .                                \tag{2}
$$

There is a system-by-system version. Use the perfect supersingular pairing of [the complementary bracket theorem](R2119-complementary-rankin-brackets-detected-by-first-lift-cm-traces.md) on $S_{p-1}\times S_{p+3}$. A nonzero normalized eigenform $f\in S_{p-1}$ pairs to zero against every $C_r$ if and only if there is a nonzero $P\in W_n^-$ with the system of $f$ for which $L(P)=0$. No semisimplicity modulo $p$ is required. In particular these are necessary conditions for the vanishing of all the first-direction inert CM traces of a nonzero eigenform. This criterion does not assert that (2) always holds.

## 1. Integral descent of the even periods

We use Y. Choie, Y. K. Park and D. Zagier, [*Periods of modular forms on $\Gamma_0(N)$ and products of Jacobi theta functions* (2017), §4, (31)–(32)](https://people.mpim-bonn.mpg.de/zagier/files/tex/CPZ/PERIODS.pdf#page=13), at level one. Their first bracket uses the opposite sign from $C_r$. In the two exceptional positions $r=2,p-1$, use the modified bracket with our sign
$$
    C_2=2G_2\Theta G_{p-1}-(p-1)G_{p-1}\Theta G_2+
                   \frac{\Theta^2 G_{p-1}}{2p},\qquad C_{p-1}=-C_2.
$$
These are cuspidal and $p$-integral. Indeed $pG_{p-1}\equiv-1/2$ and $\Theta^2G_{p-1}\equiv\Theta G_2$ modulo $p$, the latter by $m^2\sigma_{p-2}(m)\equiv m\sigma_1(m)$, also for multiples of $p$. This cancels the possible pole in the two last terms.

In characteristic zero the coefficient-valued polynomial
$$
            \sum_{\substack{2\le r\le p-1\\r\ {\rm even}}}
                  \frac{\binom{N}{r}}p C_r X^rY^{N-r}             \tag{3}
$$
is an even period polynomial modulo boundary, with identical Hecke actions on the polynomial and on the cusp form coordinates. Indeed pair the cusp form coordinates against any normalized eigenform $g$ of weight $p+3$. Formula (32) gives, up to a factor independent of $r$, $\binom Nr r_r(g)$, where $r_r(g)$ is the $r$th ordinary period. These are the even period coefficients, up to one common sign or interchange of the two variables. The two missing terms give a boundary by the order-two relation. Hecke acts by the same eigenvalue on the period class, proving both assertions by an eigenbasis. The boundary is Hecke stable since it is the space of period coboundaries. Every displayed coefficient in (3) is $p$-integral since $p\mid\binom Nr$ for $2\le r\le p-1$. This argument requires no integrality assertion on individual analytic periods.

On homogeneous polynomials of degree $N$ modulo $p$ put
$$
                    D P=Y^{-2}\partial_X^2 P .
$$
It is polynomial of degree $n$ since the coefficients of the second derivative at $X^{N-2},X^{N-3}Y$ vanish. The Euler relation gives
$$
    \operatorname{Hess}(P)= D P
             \begin{pmatrix}Y^2&-XY\\-XY&X^2\end{pmatrix}.
$$
Thus $D(P|g)=(\det g)^2(DP)|g$. This holds for all two-by-two matrices, by the chain rule. In particular it holds for the integral determinant-$m$ representatives in the period Hecke action. That action is a sum of substitutions on unimodular edges, independent of the degree, as in [the disjoint Hecke support theorem](R2119-disjoint-hecke-support-of-the-shallow-symbol-and-the-supersingular-module.md), §2. The boundary in degree $N$ is killed by $D$. Since
$$
          r(r-1)\binom{p+1}{r}/p=(p+1)\binom{p-1}{r-2}
                                      \equiv 1\pmod p
$$
for even $r$, applying $D$ and then removing the degree-$n$ boundary gives
$$
    \mathcal P=\sum_{\substack{4\le r\le p-3\\ r\ {\rm even}}}
                   C_r X^{r-2}Y^{p-1-r}\in W_n^{+,0}\otimes S_{p+3},
   \qquad
         T_m^{\rm forms}\mathcal P=m^2 T_m^{\rm periods}\mathcal P
                                  \quad (p\nmid m).                \tag{4}
$$
In particular $[q]\mathcal P=b$, so $b$ in (1) is indeed a period class, and $[q^m]\mathcal P=m^2T_m b$ for $p\nmid m$.

## 2. The pairing and a Bernoulli calculation

Use the symmetric $\mathrm{SL}_2$-invariant form on degree $n$ given by
$$
    \langle A,B\rangle=\sum_i\frac{(-1)^i a_i b_{n-i}}{\binom ni},
   \quad A=\sum a_i X^iY^{n-i},\quad B=\sum b_i X^iY^{n-i}.
$$
The Haberland pairing $\{A,B\}=\langle A|(T-T^{-1}),B\rangle$ induces a perfect pairing of $W_n^{+,0}$ with $W_n^-$ with self-adjoint Hecke action. Here are details at $p$. All denominators are units. On the period space the pairing equals $\langle A|(U^2-U),B\rangle$ by $T=US$, and it pairs only opposite parities. Its radical is the boundary. In fact, if $A$ is in the radical then
$$
                 A|(U^2-U)=R+Q,\qquad R|S=R,\quad Q|U=Q
$$
since the orthogonal to $W_n$ in the full polynomial space is the sum of the two invariant spaces. Hence $R|(U-1)=-3A|U^2$. Put $v=(A-R/3)/2$. Then $v|U=v|S$ and $A=v|(1-S)$. A $T$-invariant of degree $n<p$ is a multiple of $Y^n$. Conversely if $v|T=v$ then $A=v|(1-S)$ has $A|(U^2-U)$ in the sum of the invariant spaces by the same equations in reverse. Thus the radical has precisely the asserted description.

For Hecke adjointness one can use V. Paşol and A. A. Popa, [*Modular forms and period polynomials* (2012)](https://arxiv.org/abs/1202.5802), or the classical Haberland formula and Hecke equivariance of the period map in characteristic zero. Reduction is valid on the full period space. Indeed the dimensions of the $S$- and $U$-invariants do not change because their orders are invertible. Their intersection is zero in both characteristics, by invariance under $T$ and $S$ and $0<n<p$. Hence the dimension of the period space is unchanged by orthogonality, giving surjectivity of reduction of the saturated integral solution space. The pairings and the determinant-$m$ substitution operators are integral. The two sign dimensions modulo boundary are consequently both $\dim S_{p-1}=\dim S_{p+3}$ by the classical period isomorphism and the level-one dimension formula.

We compute the functional of $b$ exactly. Set
$$
             b_0=\sum_{\substack{2\le j\le n\\j\ {\rm even}}}
                         B_{p-1-j}X^jY^{n-j}.
$$
Then $b=(b_0-b_0|S)/2$ modulo boundary. For $P\in W_n^-$, one has $P|(T-T^{-1})S=-P|(T-T^{-1})$ by the two period relations. It follows that
$$
                       \{b,P\}=\langle b_0|(T-T^{-1}),P\rangle .
$$
The coefficient at $X^iY^{n-i}$ for odd $i$ of the first entry on the right is
$$
 \begin{aligned}
  2\sum_{j\ {\rm even},\ j>i}\binom ji B_{p-1-j}
      &=-2\sum_{\substack{2\le k\le p-1-i\\k\ {\rm even}}}
                          \binom{p-1-i}k B_k\\
      &=2-(p-1-i)=i+3 \qquad\text{in }K.
 \end{aligned}
$$
Indeed $\binom{p-1-k}i\equiv-\binom{p-1-i}k$ for odd $i$ and even $k$. The integer $p-1-i$ is odd and at least three, so applying the Bernoulli polynomial identity at one gives the last sum. As $\binom ni\equiv(-1)^i(i+1)(i+2)/2$ and $c_i=c_{n-i}$, averaging $i$ with $n-i$ proves
$$
                              \{b,P\}=3L(P).                       \tag{5}
$$

## 3. The criterion on a single system

The expansion coefficients with $m$ prime to $p$ separate $S_{p+3}$. Indeed a form killed by $\Theta$ vanishes at the supersingular points by the Hasse derivative test, since $p+3$ is prime to $p$. Dividing by the Hasse invariant gives a cusp form of weight four, hence zero. Thus by (4) the row space on period coordinates is the good Hecke span of $b$. Its dimension equals that of the span of the brackets. By (5) its annihilator on the odd space is precisely the largest Hecke submodule in $\ker L$. Any nonzero such submodule contains a simultaneous eigenvector. This proves the three equivalences.

More explicitly the map
$$
         W_n^-\longrightarrow S_{p+3},\qquad
                 P\longmapsto \{\mathcal P,P\}
$$
has image the span of the brackets by the perfect pairing. It intertwines $T_m$ on the right with $m^2T_m$ on the left by (4). Under the supersingular pairing on $S_{p-1}\times S_{p+3}$ the adjoint on the second space of $T_m$ on the first is $m^{-2}T_m$. Indeed reversing an isogeny in the normalized frames contributes $m^2$ from $\beta^{-2}$ and $m^{-(p+3)}$ from the reversed weight, whose product is $m^{-2}$ in $K$. Finally $W_n^-$ and $S_{p-1}$ have the same composition multiplicities for the good Hecke algebra, by reducing the characteristic-zero period isomorphism on two full Hecke-stable lattices. For instance the characteristic polynomials of any finite linear combination of Hecke operators agree by this isomorphism, and a linear combination over $K$ separating the finitely many joint systems gives their multiplicities.

Consequently in each system the dimension of the kernel on $W_n^-$ is the dimension of the supersingular annihilator on $S_{p-1}$. Every nonzero such annihilator in that system contains the unique normalized eigenvector. For this uniqueness the prime-to-$p$ coefficients suffice by the same theta test in weight $p-1$, where a cusp multiple of the Hasse invariant must be zero. The annihilator is nonzero precisely when a nonzero odd eigenvector belongs to $\ker L$, proving the system-by-system claim.

One can also read (2) in weight $p+3$. The map $D$ above is an isomorphism $W_N^-\to W_n^-$ with the determinant-square factor. Its odd kernel would be a multiple of $X^pY+XY^p$ by the $S$ relation, which is impossible since an odd period polynomial vanishes at $(1,1)$. Reduction of the odd integral period lattice in degree $N$ already gives $\dim S_{p+3}$ independent solutions, by saturation, so injectivity yields surjectivity. If $D\widetilde P=P$ then the two outer odd coefficients of $\widetilde P$ equal $-L(P)/2$ by that same value at $(1,1)$. This identifies the endpoint period involved without normalizing any analytic period modulo $p$.
