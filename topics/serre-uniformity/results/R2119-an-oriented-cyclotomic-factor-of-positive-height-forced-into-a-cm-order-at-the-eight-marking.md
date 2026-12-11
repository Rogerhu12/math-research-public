# An oriented cyclotomic factor of positive height forced into a CM order at the eight marking

Use [the two Pell sequences at eight](R2119-two-pell-sequences-and-eight-residue-classes-for-integral-invariants-with-a-nonsplit-marking-at-eight.md) with $K=D$ and $p>29339$. Let $n_0$ be the small signed representative of the allowed residue of $n$ in that table. In its row let $k=\mathbf Q(\sqrt{-d})$ be the field defined by the required nonsquare, with $d$ squarefree. Thus $p$ is inert in $k$. Put
$$
          \epsilon=1+\sqrt2,\quad \gamma=-\epsilon^2,\quad
          r=8d,\quad M=(n-n_0)/r .
$$

**Theorem.** The number $M$ is a nonzero integer. In $F=\mathbf Q(\zeta_r)$, which contains $k$ and $\mathbf Q(\sqrt2)$, form
$$
           \alpha=\mathrm N_{F/k}(\gamma^M-\zeta_r).
$$
Then $(\alpha)$ and $(\bar\alpha)$ are coprime and
$$
          \log\mathrm N_{k/\mathbf Q}\alpha
                            =\frac{d-1}{32d}H+O(1).                 \tag{1}
$$
Every prime $q$ of this norm satisfies $q\equiv1\bmod r$ and
$$
          v_q(J-J_0)\ge v_q(\mathrm N_{k/\mathbf Q}\alpha),
$$
where $J_0$ is the CM invariant obtained by replacing $n$ by $n_0$. Moreover there is a factorization into integers of $k$
$$
       \alpha=\xi\eta,\qquad
       \xi\in\mathbf Z+p\mathcal O_k,\qquad
       \log\mathrm N_{k/\mathbf Q}\eta\ll (H+\log p)/p .             \tag{2}
$$
The factors can be chosen so that every prime $q$ of $\mathrm N\xi$ has $4q=a_q^2+d p^2 b_q^2$ for integers $a_q,b_q$ with $b_q\ne0$. In particular all but $O((H+\log p)/p)$ of the logarithmic mass in (1) is on such primes, counted with multiplicity.

## 1. Two more residue tests

Set $L=156993135980040360$. In the order of the eight rows the respective $d$ are $43,3,3,163,3,11,19,67$. The values of $J_0$ are
$$
  -884736000,\ 0,\ 0,\ -262537412640768000,\
  -12288000,\ -32768,\ -884736,\ -147197952000 .
$$
These have CM by the maximal order of $k$ except at $-12288000$ where the conductor is three, see [the table of CM invariants, Table 5](https://mathstats.uncg.edu/sites/yasaki/publications/neg23paper.pdf#page=18). Thus $n\ne n_0$ by the non-CM hypothesis.

The number $r$ divides $L$ except at $67,163$. In these two rows write $n=n_0+L j$ and apply the same inert ordinary trace exclusion as in §3 of the two Pell sequences to $j\bmod d$. The new primes $q$ have $q-(2/q)$ dividing $Ld$, a period of the projective Pell coordinate since $\epsilon/\bar\epsilon=\gamma$ has norm one. Here is a complete additional verification appended to the code defining the function `fails` in that result.
```python
L=156993135980040360
for e,n0,d,qs in [
    (1,2,67,[1609,1741,2411,4019,4421,4423,4957,5897]),
    (0,3,163,[3259,5867,6521,11083,13367,13691,14669,18583,29339])]:
    S=list(range(d))
    for q in qs:
        assert all(q%a for a in range(2,isqrt(q)+1))
        N=q-(1 if q%8 in (1,7) else -1)
        assert L*d%N==0
        x,y=1-e,e
        R=[]
        for _ in range(N):
            R.append((3+2**(5-2*e)*y**3*(x-y))%q)
            x,y=(x+2*y)%q,(x+y)%q
        S=[j for j in S if not fails(q,R[(n0+L*j)%N])]
        print(len(S),end=' ')
    assert S==[0]
```
The counts are respectively $37,17,13,8,6,3,2,1$ and $82,39,24,13,7,4,3,2,1$. This proves $M\in\mathbf Z$.

## 2. Prime ideals and their full depth

The element $W=\gamma^M-\zeta_r$ is a unit at two and at $d$. At two the first term reduces to one and the second has order $d$. At $d$ the first has order dividing $d+1$ since $d\equiv3\bmod8$, whereas the second has order eight. If a prime over $q\nmid r$ divides $W$, then the reduction of $\gamma^M$ has order exactly $r$, and $r\mid q-(2/q)$. Since $8\mid r$, both possible residues $1,-1$ modulo $r$ have $(2/q)=1$. Consequently $q\equiv1\bmod r$, and $q$ splits completely in $F$. In particular $q\ne p$ since $p$ is inert in $k$.

There is exactly one prime ideal above each such $q$ dividing $W$. Fix one reduction $\zeta_r\mapsto t\in\mathbf F_q$. Every other reduction sends it to $t^a$ with $a$ a unit modulo $r$. The first term then reduces to $t$ or $t^{-1}$ according as the automorphism of exponent $a$ fixes or negates $\sqrt2$, since $\bar\gamma=\gamma^{-1}$. Thus $a=\pm1\bmod r$ is necessary. Both of these fix $\sqrt2$ and only $a=1$ works. This proves the coprimality assertion, and the norm multiplicity equals the order of $W$ at the unique prime.

The Pell ratio $y/\bar y$, $y=A+B\sqrt2$, equals $(-1)^e\gamma^n$. At that prime, modulo the full power dividing $W$, the ratio is unchanged on replacing $n$ by $n_0$ since $\gamma^{rM}\equiv1$. Formula (1) of the two Pell sequences expresses $J$ as a Laurent polynomial in this ratio with coefficients integral away from two. Indeed $B^3(A-B)/(A^2-2B^2)^2$ is homogeneous of degree zero with denominator $(y\bar y)^2$. This proves the contact inequality. For (1), in half of the $4(d-1)$ embeddings of $F$ the first term of $W$ has absolute value $\epsilon^{2|M|}$ and in the rest it has the reciprocal size. Thus $\log|\mathrm N_{F/\mathbf Q}W|=4(d-1)|M|\log\epsilon+O(1)$. The Pell height formula gives (1).

## 3. The CM test on this oriented factor

Each $q$ in §2 is split in $k$. It is larger than every prime factor of $J_0-1728$ and, for $J_0\ne0$, of $J_0$, by direct factorization of the listed values and $q\ge8d+1$. Also $[J_0-1728]=[-d]$. Thus $q$ splits in the actual $K=D$ by the contact inequality. Every degree-one Frobenius lift on $E[p]$ belongs to the marked Cartan.

On a good geometric model at $q$, the reduction of $E$ is ordinary of CM field $k$. Indeed a split quadratic algebra at $q$ cannot embed in the local division algebra for supersingular reduction. A degree-one Frobenius lift acts on the special prime-to-$q$ torsion by an endomorphism $\pi$ of degree $q$ in $k$, allowing the automorphism arising from the choice of good model. For clarity one can take a residual model defined over $\mathbf F_q$ since its invariant is rational over that field. The descent action on it is its usual $q$-power map followed by a geometric automorphism, which accounts also for the case $J_0=0$. In particular $\pi$ is integral in $k$ and generates one of the primes over $q$.

Call $q$ represented if some generator of a prime over $q$ lies in $\mathbf Z+p\mathcal O_k$. For an unrepresented $q$ the action of $\pi$ on $p$-torsion cannot be scalar. Indeed a scalar action would make $\pi-a$ divisible by $[p]$ in the endomorphism ring for an integer $a$, by factoring through its killed kernel. Its centralizer modulo $p$ is therefore the marked nonsplit Cartan algebra. The geometric CM direction $\sqrt{-m}$, with $m=d$ except $m=27$ at $J_0=-12288000$, commutes with $\pi$, so belongs to this algebra on $p$-torsion. It is one of the two marked trace-zero square roots of $-m$ since $p$ is inert in $k$.

This direction lifts to normalized depth at least $v_q(J-J_0)/3$. For $J_0\ne0$ the two good models with coefficients $-3j/(j-1728),-2j/(j-1728)$ agree to depth $v_q(J-J_0)$, and one transports the CM endomorphism, allowing an extension for the isomorphisms and good models. For $J_0=0$ take an integral short equation of unit discriminant after good reduction. Its linear coefficient has valuation $v_q(J)/3$ and its constant coefficient is a unit, so to that depth it is the curve with the linear term removed. The order-three automorphism on this latter equation realizes the lift of the direction of square $-3$. In both cases the marked action extends through the thickening because the $p$-torsion is étale.

The [rectangular torsion determinant, equation (1)](R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction.md) now gives
$$
             \sum_{q\ {\rm unrepresented},\,q\mid\mathrm N\alpha}
                   v_q(\mathrm N\alpha)\log q
                              \ll (H+\log p)/p .
$$
Here $m\le163\le p^2/2^{16}$, and the orbit of the marked direction is contained in the two signs. One can negate the local lift to use either sign. Finally for every represented $q$ choose a generator in the order, conjugating it if necessary to match the prime in $\alpha$. The product of these generators with their full multiplicities is $\xi$ in (2), and $\alpha/\xi$ is integral. The norm identity for each generator gives the stated binary quadratic form with nonzero $b_q$.
