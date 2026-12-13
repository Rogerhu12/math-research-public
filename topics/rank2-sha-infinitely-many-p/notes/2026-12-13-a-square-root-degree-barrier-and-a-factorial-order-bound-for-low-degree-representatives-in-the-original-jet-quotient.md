# A square-root degree barrier and a factorial order bound for low-degree representatives in the original jet quotient

Let $R_S(t)=\sum r_nt^n$ be the [centered integral representative](2026-12-13-centered-integer-coordinates-for-the-original-jet-class-and-the-obstruction-from-the-three-two-torsion-poles.md) of $g=G/\sqrt{-3}$ on $A:y^2=x^3+225$. Put $P_H=\sum_{1\le n\le H}r_nt^n$ and $m=\deg P_H$ whenever $P_H\ne0$. Then
$$
          H\ll_S m^2\log(2m),\qquad
          m\gg_S\sqrt{H/\log(2H)}.                                   \tag{1}
$$
In particular successive positive indices $n_j$ with $r_{n_j}\ne0$ satisfy $n_{j+1}\ll_S n_j^2\log(2n_j)$. The proof uses exact algebraic traces of the polynomial on the three original two-torsion poles. It applies to any nonzero centered polynomial in $t^6$ with integer coefficients of log height $O(m)$ representing $g_H$ in the same quotient. The implied constant then also depends on the constant in this height bound.

There is a related arithmetic lower bound, uniform over **all** such polynomials whether or not they represent $g_H$. For $m\le H$, denote their actual order in $C_H$ by $o_H(P)$. With $\log^+x=\max(0,\log x)$,
$$
 \log o_H(P)\ \ge\
     \frac H2\log^+\!\frac{H}{m^2\log(2m)}-O_S(H).                  \tag{2}
$$
In particular a family of nonzero polynomials of degree at most $H^{1/2-\epsilon}$ and log coefficient height $O(m)$ has $\log o_H(P)\ge(\epsilon-o(1))H\log H$. Both bounds are about the actual classes in the ordinary-supported quotient. For the original source itself, (1) precludes using polynomials in this low-degree range as representatives.

## How many genuine first-kernel traces can vanish

Fix $P\in t^6\mathbf Z[t^6]$ of degree $m$. For every good split $p\notin S$ choose a generator $\pi$ of one of the two prime ideals, with $\pi\equiv1\bmod2$; reduction of $\mu_6$ onto $(\mathcal O_K/2)^\times$ permits this. Write
$$
               B_P(\pi)=\sum_{U\in A[\pi]}P(t(U)).
$$
The partial fractions of the preceding paper, on the fixed complex lattice $\Lambda=\Omega\mathcal O_K$, give constants depending only on $P$ with
$$
                 B_P(\pi)=c\,\pi\bar\pi+\sum_{k=1}^m c_k\pi^k,
                     \qquad c_m\ne0.                                  \tag{3}
$$
Indeed all poles are among the three nonzero points $T$ of $A[2]$, and $\pi T=T$ with this choice. An order-$k$ Weierstrass term contributes its fixed value there times $\pi^k$, and the constant contributes $c\,N\pi$. The leading term is nonzero by the absolutely convergent weight-$m$ lattice sum and the common nonzero pole coefficient at the three points. These arguments apply for every nonzero $P$ above, with $m\ge6$.

Consequently at most $3m$ selected generators can have $B_P(\pi)=0$, uniformly in all coefficients. If $c=0$ use the ordinary degree bound. Otherwise divide (3) by $c\pi$ to obtain $\bar\pi=h(\pi)$ for a complex polynomial of degree $m-1>1$. The bound $3\deg h-2$ for the number of zeros of $h(z)-\bar z$ is [Khavinson and Świątek, *On the number of zeros of certain harmonic polynomials*, Proc. Amer. Math. Soc. 131 (2003), 409–414](https://www.usf.edu/arts-sciences/departments/mathematics-statistics/people/faculty/dmitry-khavinson.aspx). This is the only harmonic-polynomial input. The elementary equation $\bar h(h(z))=z$, with $\bar h$ denoting coefficientwise conjugation, gives a weaker quadratic count without that theorem.

## Global height and the exact local constraint

Let $M=\max(1,\max_n|[t^n]P|)$. At every complex embedding all $U\in A[\pi]$ are at distance at least $c_0/\sqrt p$ from the three pole classes on $\mathbf C/\Lambda$. Indeed each difference of a kernel lift and a two-torsion representative, modulo the lattice, is a nonzero element of $\Omega(2\pi)^{-1}\mathcal O_K$. Since the poles of $t$ are simple, $|t(U)|\le C\sqrt p$ uniformly. The same bound applies after complex conjugation. Thus
$$
                 |B_P(\pi)|,\ |\overline{B_P(\pi)}|
                   \le p(m+1)M(C\sqrt p)^m.                           \tag{4}
$$
There is a fixed integer $D>0$, supported on the old places, such that $D^m B_P(\pi)\in\mathcal O_K$ outside finitely many study primes which can be discarded. At any good place of residue characteristic different from two, reduction of a point of order $p$ cannot be a nonzero two-torsion reduction, including when the residue characteristic is $p$. The parameter is regular at $O$. To make the uniformity also explicit at the finitely many remaining places, pass to a fixed local extension of good reduction (the curve has potential good reduction). Multiplying the fixed function $t$ by a fixed local denominator clears its vertical poles on the good model. The remaining horizontal poles specialize to points killed by two. For $p$ away from these finitely many residue characteristics, reduction of every nonzero $U$ of order $p$ has exact order $p$, so avoids them. This gives one common $D$ for the finite set. Each kernel is defined over $K$, so the trace is in $K$.

In particular, whenever $B_P(\pi)\ne0$, its absolute norm and (4) give
$$
  v_\pi B_P(\pi)\le m+O\!\left(1+
                      \frac{m+\log M+\log(m+1)}{\log p}\right).       \tag{5}
$$
If $P=P_H$, the full representative has zero unit mass at every retained ordinary mark, hence $\sum_{U\in A[\pi]}R_S(t(U))=0$ in the connected completion. Each nonzero $U$ in this kernel has $v_\pi t(U)=1/(p-1)$; this follows equivalently in the ordinary multiplicative formal coordinate. The integral tail of the representative starts strictly after $H$. Therefore
$$
                       v_\pi B_P(\pi)\ge(H+1)/(p-1).                  \tag{6}
$$
More generally, for an integral $P$ representing $g_H$, the difference $P-g_H$ can be lifted locally to the fourth difference of an integral series. Subtract this lift from $P-g$. The remainder is integral with zero terms through degree $H$; $g$ and the fourth difference both have zero unit mass. This gives the identical bound (6) by the same trace.

By the prime number theorem for $1\bmod3$, among the retained split primes up to $C_S m\log(2m)$ there are more than $3m$, on enlarging the fixed constant. At least one has nonzero trace. For $P_H$ we have $\log M\ll m$, even $O_\epsilon(m^\epsilon)$, by the digit bound. Equations (5) and (6) now give $H\ll_Sm^2\log(2m)$ and (1).

## A uniform lower bound for the order of a polynomial class

At a nonvanishing trace prime the zero-th unit moment of $P$ has valuation $b=v_\pi(B_P(\pi)/p)$, since $P(0)=0$. For an integral local series its moment is integral. The indicator-of-units Mahler test in the [factorial exponent comparison](2026-12-13-the-sharp-factorial-exponent-of-the-native-jet-quotient-and-actual-geometric-comparisons-with-two-vanishing-moments.md) gives
$$
           v_p(o_H(P))\ge H/(p-1)-b-1 .
$$
The valuation at one of the two markings suffices for the lower bound on the rational integer order. Assume $\log M\ll m$. By (5) we have $b\ll m$ uniformly on the nonexceptional primes. Take $y=C_S m\log(2m)$ and $z=H/m$. If $z>y$, sum over split $y<p\le z$, omitting the $\le3m$ zeros of (3). These omissions cost $O(H)$ in the main term, since $\log p/(p-1)\ll\log(2y)/y$ there. All $b+1$ terms cost $O(mz)=O(H)$ by the Chebyshev prime sum. The main term is
$$
 H\sum_{\substack{y<p\le z\\p\ {\rm split}}}\frac{\log p}{p-1}
                         =\tfrac12 H\log(z/y)+O_S(H).
$$
This proves (2), also when $z\le y$ by adjusting the harmless linear error. The estimates put genuine complex poles and finite-place divisibility on the same scale without assuming a lower bound for the original order $o_H(g)$.
