# Two simultaneous unit tests and a power saving for integral nonsplit markings at eight

Use the assumptions and the notation $E,J,p,D,K,e,n,H,\epsilon$ in [the two Pell sequences at eight](R2119-two-pell-sequences-and-eight-residue-classes-for-integral-invariants-with-a-nonsplit-marking-at-eight.md), allowing $K\ne D$. Let $w$ be the positive squarefree integer of class $[D][K]$. Put
$$
          u=\begin{cases}1&p\equiv1\bmod4,\\
                          w&p\equiv3\bmod4,\end{cases}
          \qquad R_b=R(\mathbf Q(\sqrt b)).
$$
Here $R$ is the ordinary regulator. Assume $p\nmid u$. For $p\equiv1\bmod4$ impose no restriction on $w$ in the height and uniqueness assertions.

**Theorem.** Write $T=p-1/p$, $L=4|4n-1|\log\epsilon+2\log2$. For $H\ge C p\log p$ with $C$ sufficiently large absolute we have simultaneous tests with positive integers $m_r$,
$$
 \begin{aligned}
  m_8 R_{2up}&=6TL+O(p^2 e^{-H/(8p)}),\\
  m_4 R_{up}&=3TL+O(p^2 e^{-H/(4p)}) && (p\equiv3\bmod4),\\
  m_1 R_p&=TL-12\log p+O(p^2 e^{-H/p}) && (p\equiv1\bmod4).
 \end{aligned}                                                     \tag{1}
$$
In particular
$$
   H\ll p R_{2up}\log(2pu)\ll p^{3/2}\sqrt u\log^2(2pu).             \tag{2}
$$
For $p\equiv3\bmod4$ one may replace $R_{2up}$ by $\min(R_{up},R_{2up})$.

For any fixed $p$ and fixed odd part of $u$, among all $u\le p^{10}$ and $H\ge Cp\log p$ there is at most one $n$, thus at most two invariants. For $p\equiv1\bmod4$ this includes the entire marked family in this height range. For $p\equiv3\bmod4$ and $w\in\{1,2\}$ such an invariant cannot coexist with any invariant in [the seven Pell neighborhoods](R2119-seven-residue-classes-from-the-primes-where-the-three-quadratic-ramification-sets-differ.md) of height at least $Cp\log p$ at the same $p$.

Finally, for $P$ sufficiently large the number of distinct exceptional pairs $(J,p)$ in this family with
$$
                  P\le p<2P,\qquad w\le p^{1/25}
$$
is $O(P^{99/100}(\log P)^4)$.

## 1. The primitive character at eight

The lines at $p,4p$ in (1) are the computations of [the two regulator tests, §§1–2](R2119-two-regulator-tests-and-uniqueness-at-large-pell-height-for-primes-one-modulo-four.md) before inserting any specific sign data. At $4p$ the class for $p\equiv3\bmod4$ is $[p][D][K]=[up]$. The height expansion $H=L+O(e^{-H/8})$ here makes an error absorbed by (1).

Use $N=8p$ and the same cyclic subgroup product $V_N$, with weights on primitive vectors given by the Legendre symbol of the Cartan norm at $p$ and the character $\chi$ of the Cartan norm at eight of conductor eight and discriminant
$$
            8\quad(p\equiv1\bmod4),\qquad
           -8\quad(p\equiv3\bmod4).
$$
Both factors are constant on generators of a cyclic subgroup since scalars multiply norms by squares. Quadratic conjugation at eight has determinant $-1$ and induces a transposition at two. Thus for $p\equiv1\bmod4$ only the determinant characters intervene and their product has class $[2p]$. For $p\equiv3\bmod4$ the determinant characters give $[-2][-p]=[2p]$ and the two additional signs give $[D][K]$. The unit $V_N$ therefore belongs to $\mathbf Q(\sqrt{2up})$ and has conjugate its inverse. This uses exactly the integrality and equivariance argument of the cited proof, with $\Phi_{8p}(1)=1$.

In any period frame let $Q(X,Y)$ be the local norm at eight. For fixed $X$ the sum over $Y$ of the local weights, with nonprimitive vectors omitted, is
$$
            \chi(Q(0,1))\big(8\,1_{8\mid X}-4\,1_{4\mid X}\big).
$$
Indeed divide the frame by the unit representing the second basis vector in the quadratic algebra. The first vector now has the form $a+bR$ with $b$ odd and $R^2+R+1=0$, so changing $Y$ to $Y+aX$ and $X$ to $bX$ reduces the sum to the form $X^2-XY+Y^2$. For $X$ odd pair $Y$ with $Y+4$, whose value differs by four modulo eight. For $X\equiv2\bmod4$ only odd $Y$ occur and the shift by two changes the value by four. For $X\equiv0,4\bmod8$ the values for odd $Y$ are $1,5$ respectively. Both characters negate under adding four on odd inputs.

The Bernoulli summation in [the mixed-unit bound, §2](R2119-a-polynomial-upper-bound-for-all-seven-original-pell-neighbourhoods-by-mixed-siegel-units.md) thus gives absolute $q$-order $(8^2-4^2)(p^2-1)$ for $V_N^N$ and absolute leading coefficient one. Dividing by $8p$ gives the first line of (1) with the same product error estimate.

## 2. Height and uniqueness

Multiply the first line by $p$. Its linear form in $R_{2up},\log\epsilon,\log 2$ is nonzero since a nontrivial power of two cannot be an algebraic unit. The arguments have heights $R_{2up}/2,O(1),O(1)$ in degree at most four. Their integer coefficients are $O(p^2(1+H))$ since all real quadratic regulators are bounded below absolutely. The [Baker–Wüstholz inequality](https://doi.org/10.1515/crll.1993.442.19) yields
$$
                 H\ll p R_{2up}\log(p(2+H)).
$$
Since $R_{2up}\ll\sqrt{up}\log(2up)$ by the quadratic class number formula this first bounds $H$ by a fixed power of $pu$, giving (2). Smaller $H$ satisfy the same bound. The $4p$ line works identically.

For two candidates at fixed $p$ with the same odd part of $u$, take the first line for both when $u$ is the same. If the two values differ by a factor two, take the first line for the smaller and the second for the larger. The regulators are identical. Eliminating them and multiplying by $p$ gives a linear form in $\log\epsilon,\log 2$ of size at most $p^{O(1)}\exp(-\min(H_1,H_2)/(8p))$, with integer coefficients bounded by a fixed power of $p$ by (2) and $u\le p^{10}$. If nonzero its size is at least $p^{-O(1)}$ by the same inequality. Thus for the indicated range with $C$ sufficiently large it vanishes. Comparing the two coefficients separately gives $|4n_1-1|=|4n_2-1|$, so $n_1=n_2$.

For the comparison with the seven neighborhoods at $p\equiv3\bmod4$ and $w=1,2$, both $R_p$ and $R_{2p}$ occur in the present first two lines. One of them occurs in the $4p$ line in [the two regulator tests, equation (2)](R2119-two-regulator-tests-and-uniqueness-at-large-pell-height-for-primes-one-modulo-four.md). Elimination now leaves a nonzero coefficient of $\log 2$ together with logarithms of fixed quadratic units. This cannot vanish. The same lower bound for a fixed finite set of arguments gives the asserted incompatibility.

## 3. Counting

Set $W=(2P)^{1/25}$. By (2) there is an absolute choice of
$$
          M=C_0 P^{3/2} W^{1/2}(\log P)^2,\qquad |n|\le M .
$$
Fix $w\le W$, $e$ and the parity of $n$. Write $n=2j+r$ with $r=0,1$, $y=A+B\sqrt2=(\sqrt2)^e\epsilon^r(\epsilon^2)^j$, $b=(-1)^{e+r}2^e$. Thus $\bar y=b/y$. The sign test uses
$$
 \begin{aligned}
    z&=A/B=\sqrt2\,(y^2+b)/(y^2-b),\\
    P_4(z)&=3z^4+8z^3-12z^2-16z+44,\\
    (a+2)^2+2&=(3z^2-4z+2)^2 P_4(z)/(z^2-2)^4 .
 \end{aligned}
$$
The identity follows by substitution of (3) of the eight-marking calculation. Thus $[K]=[-wP_4(z)]$. The discriminant of $P_4$ is $2^{23}$, and $P_4(\pm\sqrt2)=32$.

Apply [the fixed Pell sieve, §§1–3](R2119-a-power-saving-for-the-number-of-exceptional-primes-in-the-seven-pell-neighbourhoods.md) with $Z=M^{5/8}<P$, splitting field $\mathbf Q(\sqrt2)$ and fixed norm-one unit $\epsilon^2$. The prime selection of §1 uses only the unit and the splitting condition. We obtain a common $c\le Z^{2/5}$ and $\gg Z/(c\log^2 Z)$ distinct $\ell>Z^{3/5}$ prime with $q=1+c\ell\le Z$ prime split in this field and $(\epsilon^2)^c$ of order $\ell$ modulo $q$. In particular $q>W$.

For each fixed residue of $j$ modulo $c$, varying its quotient modulo $\ell$ makes $y$ traverse a coset parametrized by $\alpha t^c$ for $t\in\mathbf F_q^\times$, each value occurring $c$ times. Here $\alpha$ is the nonzero initial value in either chosen split embedding. The quadratic character of $-wP_4(z)$ on the coset has sum $O(\sqrt q)$ uniformly. Indeed put $U=\alpha^2 t^{2c}$ and clear the denominator by multiplying by $(U-b)^4$. The resulting polynomial of degree $8c$ is squarefree with nonzero constant term, since the four simple roots of $P_4$ avoid the two branch values $\pm\sqrt2$ and $q\nmid 2bc$. Apply the Weil bound and divide by $c$, omitting the at most two coset elements with $y^2=b$. The rational map from $y$ to $J$ has degree $32$, so the same supersingular count and trace argument as in §2 of that sieve excludes at least one fourth of the residues modulo $\ell$. The bounded number of poles, zeros of $P_4$, and elliptic residues can simply be omitted from the exclusion.

The additive sieve of §3 gives $O(M^{5/8}\log^2 M)$ indices per choice of data. For each index $J,K$ are fixed, and the graph-isogeny argument of §4 there gives $O(1)$ possible primes since $H\ll P^4$. Summing over the data gives
$$
    \ll W M^{5/8}\log^2 M
        \ll P^{99/100}(\log P)^{13/4},
$$
as claimed.
