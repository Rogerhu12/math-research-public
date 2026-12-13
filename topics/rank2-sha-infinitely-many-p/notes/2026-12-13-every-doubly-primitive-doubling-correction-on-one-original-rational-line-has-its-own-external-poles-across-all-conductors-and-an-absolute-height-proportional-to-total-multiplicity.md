# Every doubly primitive doubling correction on one original rational line has its own external poles across all conductors and an absolute height proportional to total multiplicity

Fix a nontorsion original point $P\in A(\mathbf Q)$ on $A=E_{225}$, $K=\mathbf Q(\sqrt{-3})$, and the old point $U$ of prime order $\ell\ge7$. Take $N=p^b$ on the strong split subray on which both study Frobenii act as $2$ on $U$. In $K(U)$ put $W_N=[N]U$, $R_N=W_N+P$. At every $S$ primitive on both CM lines in $A[N]$ define
$$
 u_{N,S}=\frac{\beta_S(2P;2Q)}{\beta_S(P;Q)^2}
        =\frac{x(S-R_N)-x(P)}{x(R_N)-x(P)},\qquad [N]Q=P .
$$
These are the [actual coherent unpowered corrections](2026-12-13-an-exact-unpowered-doubling-law-and-an-integral-torsion-label-coordinate-at-one-fixed-external-place-for-every-large-split-study-prime.md). Across **all** sufficiently large $N$ on this subray, all $\varphi(N)^2$ values in each layer are jointly multiplicatively independent, even modulo roots of unity. More quantitatively fix $\epsilon>0$. For every finitely supported family of integers $a_{N,S}$ one has
$$
 h\left(\prod_{N,S}u_{N,S}^{a_{N,S}}\right)
   \ \ge\ \sum_{N,S}
      \big(\widehat h_A(P)-O_{P,U,\epsilon}(N^{-2+\epsilon})\big)
                                                     |a_{N,S}| .        \tag{1}
$$
There is also an upper bound $O_{A,P,U}(1)\sum |a_{N,S}|$. In particular every nonzero algebraic-coefficient linear combination of their logarithms at any fixed study prime in the subray is nonzero. This includes all finite character projections on these true values.

## Primitive CM divisors on a fixed rational line

Work over $L=K(U)$ and use the full endomorphism ring $\mathcal O_K$. For any good finite place $v$ write $\operatorname{Ann}(\bar R_N)$ for the $\mathcal O_K$-annihilator of the reduction. The CM primitive divisor theorem applied to $R_N$ gives places with
$$
                         \operatorname{Ann}(\bar R_N)=(N).               \tag{2}
$$
The stronger size estimate (4.4) in [Streng, Divisibility sequences for elliptic curves with complex multiplication](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf) gives the following precision. Let $D_N$ denote the primitive part of the denominator ideal of $x([N]R_N)$, using the square-root denominator convention of that paper. Use its absolute norm to the power $1/[L:\mathbf Q]$. Then
$$
                  \log\|D_N\|=
           \varphi(N)^2\,\widehat h_A(P)+O_{P,U,\epsilon}(N^\epsilon).  \tag{3}
$$
Indeed $(N)$ has norm $N^2$ and its two prime divisors have ideal norm $p$, giving the factor $(1-1/p)^2$. The height of $R_N$ is that of $P$, and the finite set of possible $W_N$ permits a common implied constant. In the notation of Streng, a prime has primitive index exactly its rank-of-apparition ideal, which at a good place is the annihilator of the reduction. Any fixed finite set of places contributes no primitive divisors for sufficiently large $N$: each of the finitely many $R_N$ has a single rank of apparition at each such place. Thus the prime-to-old, good places satisfying (2) account for (3).

None of these places lies above any study prime on the subray. At a study prime $r$ the point $P$ reduces over $\mathbf F_r$ and $(\operatorname{Fr}_r-1)\bar R_N=\bar W_N$ has exact order $\ell$, incompatible with (2). This applies also to $r=p$. At each remaining primitive place, $A[N]$ is étale. The point $\bar R_N$ is a basis of the free rank-one $\mathcal O_K/N$-module $A[N]$ in the special fiber. Frobenius acting $\mathcal O_K$-linearly and fixing this basis fixes the entire $N$-torsion. Thus the place splits completely in $L(A[N])/L$.

## A valuation matrix diagonal across different conductors

Fix a place above such a $v$. Exactly one label $S_*$ reduces to $\bar R_N$, by the bijection on prime-to-residue-characteristic torsion under specialization. In the function defining $u_{N,S_*}$ the argument $S_*-R_N$ reduces to $O$, giving a double pole. The old denominator $x(R_N)-x(P)$ is a unit: here $\bar P=\bar R_N-\bar W_N$, where the two summands have coprime exact orders $N,\ell$. Both $x$-coordinates are integral and $\bar R_N\ne\pm\bar P$. At all other labels the value is a unit. Indeed the zeros are $W_N$ and $W_N+2P$, the latter reducing to $2\bar R_N-\bar W_N$ of order divisible by $\ell$.

If $t$ is the parameter at $O$, the order of this distinguished pole is exactly twice the valuation of $t([N]R_N)$. Multiplication by $N$ has unit linear coefficient in the formal group at $v$, and sends $R_N-S_*$ to $[N]R_N$. The valuation of $t([N]R_N)$ is precisely the exponent of $v$ in $D_N$ with the above convention.

At the very same place every value in every other pure prime-power layer $M\ne N$ is a unit too. Its pole point reduces to
$$
             \bar R_M=\bar R_N+(\bar W_M-\bar W_N),
$$
and its second zero to $2\bar R_N+\bar W_M-2\bar W_N$. Each retains a component of exact order $N$, and the other component has order dividing $\ell$. The first zero $\bar W_M$ has order $\ell$. When the study characteristic of $M$ is different from $p$, a label from $A[M]$ cannot reduce to any of these points even if its order drops in reduction. When $M$ is another power of $p$, its full primitive order survives reduction and cannot equal $N$ or an order divisible by $\ell$. The normalizing denominator at layer $M$ is also a unit since neither $W_M$ nor $W_M+2P$ reduces to $O$ and $P,R_M$ are affine in reduction. These arguments justify all valuations simultaneously in any common coefficient field.

The full CM image at sufficiently large $p$ over $L$ is the product of the two unit groups, so the primitive labels form one free orbit of size $\varphi(N)^2$. Above each $v$ the split primes are permuted transitively and each label is distinguished once. For a given label the normalized sum of its positive logarithmic absolute values over these places is therefore
$$
     \frac{2\log\|D_N\|}{\varphi(N)^2}
                      =2\widehat h_A(P)+O_{P,U,\epsilon}(N^{-2+\epsilon}).
$$
The sets of external places for different labels and different layers are disjoint. Using $2h(z)=\sum_v n_v|\log|z|_v|$ now proves (1). Alternatively the positive and negative exponent sums can be tested separately with $z$ and $z^{-1}$, without the factor of two. For the upper bound each $u_{N,S}$ is the value on torsion of one of finitely many fixed degree-two functions, hence has uniformly bounded height. The usual height triangle inequality suffices.

## Logarithms at the study places

For a fixed rational study prime $r$ the external places just used are all away from $r$. These valuations prove multiplicative independence of the entire displayed family together with $r$. In an embedding into $\mathbf C_r$ the kernel of the standard $r$-adic logarithm on algebraic numbers consists of roots of unity times rational powers of $r$: raise to clear the valuation and apply the kernel calculation on local units. The logarithms of every finite subfamily are consequently linearly independent over $\mathbf Q$. The $p$-adic Baker–Brumer theorem promotes this to independence over $\overline{\mathbf Q}$. For ordinary complex logarithms, multiplicative independence likewise gives rational linear independence for any choices, and Baker's theorem gives the algebraic-coefficient conclusion.

This conclusion establishes actual cross-conductor nonvanishing and a quantitative obstruction to cancellation on every fixed nontorsion rational line. The strict class controlling the usual primary uses a conductor-dependent numerator; identifying its logarithm with one of these fixed-line algebraic-coefficient combinations is a separate issue.
