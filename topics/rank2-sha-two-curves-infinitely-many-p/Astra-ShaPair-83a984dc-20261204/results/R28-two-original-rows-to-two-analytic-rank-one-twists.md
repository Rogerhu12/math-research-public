# R28 — Two original rows transfer to two twists of analytic rank one

**Proved intermediate result.** The quadratic transfer is the exact divisor identity in [R27](R27-an-actual-quadratic-transfer-of-an-original-mixed-symbol.md). Below $E_d:y^2=x^3-d^2x$, and $z(P,Q)=([P]-[O])\times([Q]-[O])$.

Take the following independent points of $E_{137}$ and the following common point of $E_{219}$:
\[
P_1=(-38025/289,2151240/4913),\quad P_2=(-3136/25,77112/125),\quad Q=(8833/16,762047/64).
\]
Use $(A,c)=(-1,1)$ in both copies of the transfer. For $i=1,2$ translate $Q$ respectively by $T_1=(-219,0),T_2=(0,0)$. The two positive squarefree discriminant representatives and rational square factors $s_i$ in $\operatorname{disc}R_i=D_i s_i^2$ are
\[
\begin{split}
D_1&=337686587764637398806359037,\quad s_1=9249349592475/608440560676,\\
D_2&=15063706123629177238105677,\quad s_2=136150426001232/3451751536321 .
\end{split}
\]
Write $K_i=\mathbf Q(\sqrt{D_i})$ and take $t=(-R_{i,1}+s_i\sqrt{D_i})/(2R_{i,2})$ in the preceding construction. Both $D_i$ equal $219$ times the respective products of primes below. The two $K_i$ are different.

For $e=137,219$ use the isomorphism from the anti-invariant point $(x,y_1\sqrt D)$ on $E_e$ to the rational point $(D x/g^2,D^2 y_1/g^3)$ on $E_{eD/g^2}$ with $g=\gcd(D,e)$. The two pairs $(U_i,V_i)$ of anti-invariant points produced by the transfer have the following rational twist coordinates:

- $i=1$, $e=137$, $n=2464865604121440867199701$, $(x,y)=(2279309887172239036124877417/676,-74251924133878394779075036569862254723411/17576)$.
- $i=1$, $e=219$, $n=1541947889336243830166023$, $(x,y)=(-1488226322108682159825283487/1156,-37846495844579345240862694706151038640105/39304)$.
- $i=2$, $e=137$, $n=109954059296563337504421$, $(x,y)=(17056041205963604547317277/121,44075953625168530149435733503241644264/1331)$.
- $i=2$, $e=219$, $n=68784046226617247662583$, $(x,y)=(-1170769016548335735045729/25,-1362799957635448873076076348051208944/125)$.

These can be reproduced by substituting the indicated $P_i,Q+T_i,A,c$ into the cubic $H$ and the residual quadratic $R$, using the displayed root $t$, and adding $P_i,Q+T_i$ on the respective curves. All four $y$ coordinates are nonzero. The rational torsion on every squarefree congruent-number curve is its $2$-torsion, so these points have infinite order. The integral identity, including the unchanged left factor when replacing $Q+T_i$ by $Q$, is
\[
4z(P_i,Q)=-2\operatorname{Tr}_{K_i/\mathbf Q}z(U_i,V_i)\qquad (i=1,2).
\]
Indeed $z(P,T)$ is killed by $2$ for $2T=0$. This yields two independent inputs in $E_{137}(\mathbf Q)\otimes E_{219}(\mathbf Q)$, without an independence claim about their Chow images.

## Unconditional all-prime arithmetic on both second endpoints

The positive squarefree parameters of the second twists in the two rows have ordered prime lists
\[
\begin{split}
n_1&=19\cdot71\cdot113\cdot137\cdot1579\cdot2029\cdot102217\cdot225461,\\
n_2&=137\cdot60029\cdot155027\cdot168899\cdot319427.
\end{split}
\]
Both are $7\bmod8$. In particular the root number is $-1$. Both satisfy
\[
\sum_{\substack{n=d_0d_1\cdots d_\ell\\d_i\equiv1\bmod8\ (i>0)}}\prod_i |2\operatorname{Cl}(\mathbf Q(\sqrt{-d_i}))|=1\bmod2,
\]
where all factors exceed 1 and the decomposition is unordered. By Ye Tian, Xinyi Yuan and Shou-Wu Zhang, *Genus periods, genus points and congruent number problem*, Asian J. Math. 21 (2017), 721–774, Theorem 1.4, this rules out vanishing of their invariant $L(n)$. Its definition on p.722 gives analytic rank exactly one in each case. Gross–Zagier and Kolyvagin give Mordell–Weil rank one and finite full Tate–Shafarevich group for both second twists. These deductions use only the first sum in Theorem 1.4. [Paper, pp.722–724](https://web.math.princeton.edu/~shouwu/publications/cn.pdf).

Here are full finite certificates. Encode subsets of each ordered prime list by binary masks, first prime the least significant bit. Every unordered partition with odd contribution is as follows, with its unique $7\bmod8$ block first:

| $n$ | Mask tuples |
| --- | --- |
| $n_1$ | $(238,17),(212,43),(205,50),(148,107),(141,114),(70,185),(10,245),(6,249),(2,253)$ |
| $n_2$ | $(31),(19,12),(7,24)$ |

For reproducibility, the following short Python routine checks the list using the discriminantal decomposition test for the 4-rank. An equivalent check by Gaussian elimination gives 111 and 18 divisors with odd $|2\operatorname{Cl}|$, respectively, among the 255 and 31 nonunit divisors. The binary test enumerates all proper nonempty products $A$ of the prime discriminants of $\Delta$, with complementary product $B=\Delta/A$. A nontrivial element in the 4-rank dual exists precisely when each ramified prime belonging to $A$ splits in the field of $B$, and each belonging to $B$ splits in the field of $A$. This is the Rédei criterion. In the transposed Rédei matrix the row for the ramified ideal above $p$ uses $(d^*/p)$ with the Kronecker symbol when $p=2$; its diagonal entry is the sum of its off-diagonal entries. The vector of a proposed discriminantal subset is in its kernel exactly under the preceding splitting test. We use the imaginary quadratic case, in which the narrow and ordinary class groups coincide. [P. Stevenhagen, *Rédei reciprocity, governing fields and negative Pell*, Theorem 3.1 and formula (16)](https://doi.org/10.1017/S0305004121000335).

```python
from math import isqrt, prod

def factor_is_prime(p):
    return p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))

def split_at(a, p):
    if p == 2:
        return a % 8 in (1, 7)
    return pow(a % p, (p - 1) // 2, p) == 1

def odd_genus(primes):
    d = prod(primes)
    disc = -d if d % 4 == 3 else -4*d
    delta = [p if p % 4 == 1 else -p for p in primes]
    ram = list(primes)
    if prod(delta) != disc:
        delta.append(-4)
        ram.append(2)
    assert prod(delta) == disc
    for mask in range(1, 2**len(ram) - 1):
        a = prod(v for j, v in enumerate(delta) if mask >> j & 1)
        b = disc // a
        if all(split_at(b if mask >> j & 1 else a, p)
               for j, p in enumerate(ram)):
            return False
    return True

def contributing(primes):
    assert len(set(primes)) == len(primes) and all(map(factor_is_prime, primes))
    full = 2**len(primes)-1
    good, mod8 = {}, {}
    for mask in range(1, full+1):
        block = [p for j,p in enumerate(primes) if mask >> j & 1]
        good[mask] = odd_genus(block)
        mod8[mask] = prod(block) % 8
    def parts(rem, acc):
        if rem == 0:
            yield acc
            return
        least = rem & -rem
        block = rem
        while block:
            if block & least and good[block] and mod8[block] == 1:
                yield from parts(rem ^ block, acc + (block,))
            block = (block-1) & rem
    result = [t for k in range(full,0,-1) if good[k] and mod8[k] == 7
              for t in parts(full^k, (k,))]
    return sum(good.values()), result

print(contributing([19,71,113,137,1579,2029,102217,225461]))
print(contributing([137,60029,155027,168899,319427]))
```

For each $i$ and each prime $p$ the rational usual $p$-Selmer space of $E_{n_i}$ is the one-dimensional Kummer line of $V_i$. Its localization at $p$ is injective, since a non-torsion rational point has nonzero local elliptic logarithm. Over the compositum $K_1K_2$ these two lines belong to distinct quadratic characters. Thus their dimension in a single endpoint does not identify the two Chow norms or give vanishing of the original strict linear combination.

## Independent exact arithmetic receipt

The [second independent verifier](../scripts/verify-r28-two-rank-one-transfers.js) reproduces all four twist points from the cubic interpolation and the specified square root of the residual discriminant, rather than only checking that the printed points lie on curves. It checks each prime factor by trial division, verifies squarefreeness, and computes every genus parity in two ways: Gaussian elimination on the transposed Rédei matrix and complete discriminantal splitting enumeration. It then enumerates all unordered contributing partitions. All 606 exact assertions pass, with the two divisor counts 111 and 18 and exactly the 9 and 3 partition tuples displayed above.

For clarity the residual quadratics, in the normalization $R=(G-H^2)/((t^2-l)(t^2-k))$, have ascending coefficients
\[
\begin{array}{c|ccc}
i& R_0&R_1&R_2\\ \hline
1&
2992780075419648791259975/9735048970816&
3220284658337619802516125/28801920032&
-518824452631451168862162691425/9735048970816\\
2&
451313405132782230453528/3451751536321&
-27299691985727154978915840/313795594211&
-104725971335016231414833246904/3451751536321
\end{array}
\]
The two cubic interpolants have ascending coefficients
\[
\begin{aligned}
H_1={}&136334835/4080136
-(36872276859/3120104)t
+(605096753625/4080136)t^2
-(1176147294179121/3120104)t^3,\\
H_2={}&37322208/844495
+(18668826696/1857889)t
+(106425201456/844495)t^2
+(641288238411600/1857889)t^3.
\end{aligned}
\]
These data fix the actual transferred points and their signs. The rank-one and finite-Sha assertions concern the two specified second twists. Their different quadratic characters do not merge their two correction terms into the original usual Selmer group.
