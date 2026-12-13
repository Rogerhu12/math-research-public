# Arbitrarily short Eisenstein coefficients for every digit of the original tame row using finitely many genuine tensor controls

Let $\mathcal O=\mathbf Z[\zeta_3]$ and let $\pi$ be a generator of a split prime of norm $p$, with the original CM marking. Given $\epsilon>0$ there is an integer $s=s(\epsilon)$ such that for all but a density-zero set of marked split primes,
$$
 \mathcal O/\pi\mathcal O
    =\left\{\sum_{j=0}^s c_j\bar\pi^j\bmod\pi:
                      c_j\in\mathcal O,\ |c_j|\ll_\epsilon p^\epsilon\right\}. \tag{1}
$$
The exceptional set in each norm interval $[X,2X]$ has size $O_\epsilon(X^{3/4})$ with a sufficiently large fixed $s$. The same prime set and coefficient bound work for *every* digit of every depth. In particular for every $m\ge1$ and every marked Teichmüller coefficient there are simultaneous representatives
$$
 \omega(a)\equiv
 \sum_{i=0}^{m-1}\sum_{j=0}^{s} c_{aij}\pi^i\bar\pi^j\bmod\pi^m,\qquad
              |c_{aij}|\ll_\epsilon p^\epsilon.                         \tag{2}
$$
On the fixed ray of [three actual columns](2026-12-13-exact-eisenstein-lengths-for-the-original-first-derivative-with-simultaneous-short-teichmuller-lifts-on-a-positive-density-ray.md), every summand in (2) times $U_a$ is a coefficient times an entry of a tensor of copies of the **same actual row**, padded by $U_1=1$, with controls $U_2=\pi,U_3=\bar\pi$. The summed reading retains the original *single* marked valuation to precision $m$, including all its externally integral coefficients after the same fixed clearing. Only the first row has the marked angle in the comparison; the additional rows supply specified entries. There is no claim that the absolute value of the evaluated polynomial in (2) is $O(p^\epsilon)$. One needs increasing $s$ as $\epsilon\downarrow0$, since a fixed $s$ gives at most $O_s((1+R)^{2(s+1)})$ residues from coefficients bounded by $R$.

## An obstruction in the dual lattice

It suffices to treat $0<\epsilon<1/4$. Write $t=\pi+\bar\pi\in\mathbf Z$. Modulo $\pi$ one can replace $\bar\pi$ by $t$. The kernel of evaluation at $t$ on $\mathcal O^{s+1}$ modulo $\pi$ is a lattice $\mathcal L$ of index $p$. With the real dot product on each complex coordinate, $\mathcal O^\vee=\delta\mathcal O$ for a fixed nonzero complex scalar $\delta$. The dual lattice consists, modulo $(\mathcal O^\vee)^{s+1}$, of the $p$ vectors
$$
                 \frac{\delta y}{\bar\pi}(1,t,\ldots,t^s),
                         \qquad y\bmod\bar\pi.
$$
Indeed the first component gives the dual of $\pi\mathcal O$ modulo $\mathcal O^\vee$ and all other components are forced by the evaluation map. If $\mathcal L^\vee$ has a nonzero vector of length $\le p^{-\epsilon}$, it cannot lie in the original fixed dual lattice for large $p$. Clearing $\delta/\bar\pi$ gives nonzero $b_0,\ldots,b_s\in\mathcal O$ with
$$
 b_j\equiv y t^j\bmod\bar\pi,\qquad |b_j|\le B=Cp^{1/2-\epsilon}.     \tag{3}
$$
The residue of $t$ is nonzero since $\pi,\bar\pi$ are coprime.

Choose a fixed integer $k>1/(2\epsilon)$. In the matrix with rows indexed by $i=0,\ldots,k-1$ and columns $j=0,\ldots,s-k+1$, with entries $b_{i+j}$, all $k$-rowed minors are multiples of $\bar\pi^{\,k-1}$. Subtract suitable multiples of one column from the others using the nonzero rank-one reduction. Their absolute values are at most $k!B^k<p^{(k-1)/2}$ for large $p$. They therefore vanish as Eisenstein integers.

A nonzero relation between the $k$ rows gives a recurrence on the whole internal segment, after dropping zero coefficients at both ends. Its order is between one and $k-1$, since no $b_j$ is zero. The two end coefficients are nonzero, so this segment extends to a two-sided recurrent sequence over $K$, agreeing with at least $s-k+2$ consecutive prescribed entries. Take the minimal recurrence of this extended sequence, of order $r\le k-1$. Its constant coefficient is nonzero by invertibility of shift on the original recurrence space. Every consecutive $r$-rowed square Hankel matrix for this sequence is nonsingular. A dependence between its columns would give a nonzero polynomial of degree $<r$ in the shift producing $r$ consecutive zeros. That sequence obeys the same reversible recurrence and would vanish everywhere, contrary to minimality.

## A long bounded segment forces a small polynomial

Start at the first index $a$ of the internal agreeing segment and take $H_0=(b_{a+i+j})_{0\le i,j<r}$. Another such matrix $H_M$ may start $M\ge s-4k$ indices later while staying inside the agreeing segment, for $s>8k$. If $T$ is the companion acting on columns of $r$ consecutive terms, then
$$
                            T^M=H_M H_0^{-1}.                            \tag{4}
$$
The entries of $H_M\operatorname{adj}H_0$ and $\det H_0\ne0$ are algebraic integers of $K$ with absolute values at most $C_k B^r$ in both embeddings. If $\alpha$ is a characteristic root of $T$, the polynomial
$$
 \det\big((\det H_0)V I-H_M\operatorname{adj}H_0\big)
$$
vanishes at $\alpha^M$ and has nonzero leading coefficient. Taking its conjugate product gives a nonzero integer polynomial of bounded degree and coefficients $O_k(\max(2,B)^{O_k(1)})$. The elementary Mahler-measure bound for a root, followed by $h(\alpha^M)=M h(\alpha)$ for the absolute logarithmic height, yields
$$
                      h(\alpha)\le C_k\log p/(s-4k).                    \tag{5}
$$
Clearing the monic minimal recurrence to a primitive polynomial $P\in\mathcal O[V]$ gives $P(t)=0\bmod\bar\pi$ by (3) and any of the recurrence identities inside the agreeing segment. Its degree is at most $k-1$. Its coefficients in both embeddings satisfy
$$
                         |P_i|\le p^{C'_k/(s-4k)}                       \tag{6}
$$
for all sufficiently large $p$. Here are details concerning denominators in this last step. Each root has bounded absolute degree and (5), so its primitive minimal polynomial over $\mathbf Q$ has coefficients bounded by $p^{C''_k/(s-4k)}$, by the definition of height and expansion of the product over conjugates. Multiply these integer polynomials, counting the root multiplicities of the recurrence. The result has degree bounded in $k$, the same form of coefficient bound, and is divisible by $P$ over $\mathcal O[V]$ by the primitive Gauss lemma. The primitive divisor has bounded coefficients as asserted: its nonzero leading coefficient divides the leading coefficient of the product in $\mathcal O$, and each nonzero Eisenstein integer has absolute value at least one. All roots have bounded archimedean size by (5) and bounded degree. These observations applied to the elementary symmetric functions give (6).

## Counting marked primes

For $p\in[X,2X]$ choose $s$ so large relative to $k$ that the exponent in (6), with $X$ replacing $p$, is at most $\eta=1/(16k)$ for large $X$. There are $O_k(X^{2k\eta})$ possible nonzero primitive $P$, since the coefficient lattice is planar. For each integer $|t|\le 2\sqrt{2X}$ with $P(t)\ne0$, the integer $|N_{K/\mathbf Q}P(t)|$ is nonzero and bounded by $X^{O_k(1)}$. At most $O_k(1)$ of its prime divisors lie in $[X,2X]$, and each such rational prime has at most twelve Eisenstein generators. This counts $O_k(X^{1/2+2k\eta})$ generators. If $P(t)=0$ exactly, the leading coefficient has modulus at least one, so the root bound gives $|t|\le1+O_k(X^\eta)$. The number of all generators in the disk of radius $\sqrt{2X}$ with trace this small is $O_k(X^{1/2}(1+X^\eta))$ by lattice strips, independently of $P$. Both bounds are $O_\epsilon(X^{3/4})$. This proves that (3) can occur only in the stated exceptional set.

For the other primes the first minimum of $\mathcal L^\vee$ exceeds $p^{-\epsilon}$. The fixed-dimensional successive minima transference inequality gives $\lambda_{2s+2}(\mathcal L)\ll_s p^\epsilon$. Equivalently one can apply Minkowski's second theorem to both lattices and use $\lambda_i(\mathcal L)\lambda_{2s+3-i}(\mathcal L^\vee)\ge1$: intersecting the two independent spans cannot be entirely orthogonal, and a nonzero dual pairing is an integer. Since their covolumes are reciprocal, the product of the two sets of minima is bounded in the fixed dimension, giving the stated upper estimate. A fundamental parallelepiped of independent vectors then bounds the covering radius by $O_s(p^\epsilon)$. Every evaluation fiber is a lattice translate, which proves (1).

Starting with any target in $\mathcal O/\pi^m$, use (1) on its first digit, subtract that actual polynomial, divide by $\pi$, and iterate. This proves (2) at arbitrary depth with the very same coefficient bound. The known formula for the original row reads $\sum_a\omega(a)U_a$; substituting (2) preserves its residue locally, since the fixed old denominators are $\pi$-units. In the actual tensor with one initial index $a$, $i$ entries at index $2$, $j$ entries at index $3$, and all unused entries at $1$, the product equals $U_a\pi^i\bar\pi^j$. Only the original factor requires the fixed clearing $b$, since every auxiliary entry is already in $\mathcal O$. Thus the single original reading is retained with at most $(s+1)m$ tensor entries per original coefficient, and every coefficient in this expanded integral expression has the simultaneous bound claimed in (2). As before, this exact precision does not force the fourth digit on infinitely many primes.
