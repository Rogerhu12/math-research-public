# Two level-four moment forms and a finite test for all ordinary CM traces

Keep $p>37$, $f\in S_{p-1}$ of level one, $R=f/H$, $R(0)=R(1728)=0$, and the traces and coefficient field of [the marked parity theorem](R2119-recover-all-ordinary-cm-traces-by-level-two-markings.md). For every even $k\ge4$ and $\epsilon=0,1$ put
$$
      Z_{k,\epsilon}=\sum_{m\ge1}
           \left(\sum_{\substack{s^2<4pm,\ p\nmid s\\s\equiv\epsilon\bmod 2}}
                    s^{k-2}t_{4pm-s^2}(R)\right)q^m .
$$

**Theorem (proved).** One has
$$
                    Z_{k,\epsilon}\in S_k(\Gamma_0(4);K).
$$
The sum over the two parities belongs to level one. In particular all the split traces vanish if and only if the primitive split traces vanish for
$$
                                D<2p(p+1).                            \tag{1}
$$
No prior assumption on inert traces is needed here. This test concerns ordinary reduction of the meromorphic function $R$, whose poles on the supersingular locus are allowed.

## 1. The trace series of a linear operator

For the cusp space $S$ of weight $k$ on $\Gamma_0(N)$ with $N=1,2,4$ and any linear endomorphism $C$ of $S$, one has
$$
                    \sum_{m\ge1}\operatorname{Tr}(C T_m)q^m\in S ,    \tag{2}
$$
using all Hecke operators, including the usual $U$ at a level prime. Indeed the pairing between $S$ and the image algebra of the $T_m$ by taking the first coefficient of $Tg$ is perfect. The operators span by the Hecke relations and are commutative, with $[q]T_mg=[q^m]g$. Thus they separate the forms. An operator pairing to zero against every form kills every coefficient by commutativity, hence is zero. This proves (2) without semisimplicity.

For reference, write $m=np^{a-1}$ with $p\nmid n$, $a\ge1$. Modulo $p$ one has $T_{p^{a-1}}=U_p^{a-1}$ on all three spaces by the coefficient formula at $p$, since $k>1$. Thus in (2) with $C=\mathcal U_{p,f}$, cycling this factor to the left replaces $C$ by $\mathcal U_{p^a,f}$. At level one this gives
$$
          -\tfrac12 (Z_{k,0}+Z_{k,1})\in S_k(\mathrm{SL}_2(\mathbf Z);K)
$$
by [the unmarked mixed trace theorem](R2119-tame-hecke-insertions-in-the-ordinary-cm-moment-trace.md). We will realize $-3 Z_{k,1}$ by using the odd coefficients of a series (2) at level four and the even coefficients of a series (2) at level two.

## 2. Conventions and odd indices

Identify the full marked space $S_k(2)$ for $\Gamma(2)$ with $S_k(\Gamma_0(4))$ by sending $g(\tau)$ to $g(2\tau)$. Indeed conjugating $\Gamma_0(4)$ by $\operatorname{diag}(2,1)$ gives exactly $\Gamma(2)$, including its cusp widths after the change of variable. The map uses the width-two expansion as an integral-index expansion. This identification also holds over $K$: one may use the quotient by the marked subgroup of order two of a cyclic order-four marking, taking the ordered lines on the quotient to be the image of the four-mark and the image of the original two-torsion. Conversely one quotients by the second line and takes the preimage of the first line under the dual isogeny. The two procedures are inverse on the marked moduli, and the differential scaling is a fixed unit. Choose the labeling and normalize that unit to give the width-two rule at infinity.

For odd $n$ prime to $p$, the level-four operator $T_n$ in this picture sends the source basis to its actual image under each quotient of degree $n$, with the same $1/n$ normalization as in (1) of the marked parity theorem. This follows because the constructions with order two commute with the quotients of odd degree. Thus for such $n$ we have $B_{n,1}=T_n D$ with $D$ the sum of the two relabelings given by the three-cycles of $\mathrm{GL}_2(\mathbf F_2)$: precisely the two invertible binary matrices of trace one. They commute with the odd $T_n$.

The operator $\mathcal U_{p,f}$ on the marked space commutes with relabeling. In fact the Cartier construction of the marked parity theorem is intrinsic: replacing the auxiliary weight-two section $L$ by another defined over $\mathbf F_p$ changes the input by a $p$th power extracted on output and canceled by the new prefactor. The same argument shows compatibility with pullback from level two, or one can use the width-two expansion at corresponding cusps, since multiplying expansion indices by two commutes with $U_p$.

For $m$ odd, (2) with $N=4$ and $C=D\mathcal U_{p,f}$ thus gives coefficient
$$
    \operatorname{Tr}_{S_k(2)}(\mathcal U_{p^a,f}B_{n,1})
                          =-3[q^m] Z_{k,1}.                          \tag{3}
$$

## 3. Even indices

For each nonzero binary vector $v$ let $\pi_v$ forget the full marking except for the line of $v$. Use pullback $\pi_v^*$ from $\Gamma_0(2)$ and the unnormalized sum $\pi_{v,*}$ over all bases giving that line. For $n$ even and prime to $p$,
$$
                       B_{n,1}=\sum_{v\ne0}
                               \pi_v^* T_n^{(2)} \pi_{v,*},           \tag{4}
$$
where $T_n^{(2)}$ denotes the level-$\Gamma_0(2)$ operator, with the ordinary $U_2$ convention. Indeed the latter sums with factor $1/n$ over order-$n$ subgroups disjoint from the marked line, taking the image of the line on the quotient. This is the usual prime-to-level rule on the odd part. At two the two disjoint kernels give the quotient expansions at the two square roots of the Tate parameter, averaged with factor $1/2$ at the cusp with multiplicative marking. Iteration counts each disjoint two-power kernel once: the kernel is cyclic since it avoids the line, hence has a unique chain, and the disjointness condition is preserved at each step and conversely.

For fixed source and target bases the binary matrix in (1) of the marked parity theorem has rank at most one when $n$ is even. It has trace one exactly when there is a nonzero vector mapped to itself, then necessarily unique. This vector gives exactly the matching of lines in (4). Since $\pi_{v,*}\pi_v^*=2$ and the extracting operator commutes with pullback, cyclicity of trace between the two spaces gives
$$
 -3[q^m]Z_{k,1}=
    \operatorname{Tr}_{S_k(2)}(\mathcal U_{p^a,f}B_{n,1})
     =6\operatorname{Tr}_{S_k(\Gamma_0(2))}
                                  (\mathcal U_{p,f} T_m^{(2)})
$$
for even $m$. The operator on the smaller space is well defined by the same compatibility, or by invariance under the stabilizer of the chosen line.

Both even and odd extraction preserve level four: the involution $q\mapsto-q$ corresponds to translation by one before the width-two substitution, a relabeling on $\Gamma(2)$. Combining the projections of (2) in (3) and in the even identity proves the modularity of $Z_{k,1}$ and hence also $Z_{k,0}$.

## 4. The finite bound

If the primitive traces through (1) vanish, triangular summation over square divisors kills all split traces there. For $k=4,6,\ldots,p+1$ the coefficients at $m\le k/2$ of both forms are therefore zero, since $s\ne0$ and $4pm-s^2<2p(p+1)$. The order at infinity of a nonzero level-four cusp form in weight $k$ is at most $k/2$ by index six, also immediate from the polynomial basis of the marked parity theorem. Both forms must vanish in each tested weight. The inversion of moments in §3 of the marked parity theorem now gives every split trace. Conversely vanishing of all split traces includes the primitive assertion by triangular inversion.
