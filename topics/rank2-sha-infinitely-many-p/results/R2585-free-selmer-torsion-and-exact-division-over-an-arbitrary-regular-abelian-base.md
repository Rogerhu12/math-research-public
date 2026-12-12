# R2585 — Free Selmer torsion and exact division over an arbitrary regular abelian base

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-free-selmer-torsion-and-exact-division-over-an-arbitrary-regular-abelian-base.md)。以下保留全部证明正文。

# Free Selmer torsion and exact division over an arbitrary regular abelian base

Take $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, a sufficiently large study prime $r$, and put $s=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$. Let $F/K$ be any abelian $r$-extension of group $G$ and exponent $r^m$, ramified only above good split primes $q$ with $6r\mid q-1$ and $r\nmid\#E(\mathbf F_q)$. In particular there is no bound on the number of generators of $G$, and conjugation need not preserve $F$. For the trivial group use $m=0$.

Take an independent cyclic ring class field $D_l/K$ of degree $r^l$ at one fresh regular prime with invertible first obstruction. Such a prime exists for every prescribed $l$ by [the optimal prime theorem](../notes/2026-12-12-all-tame-depths-on-one-optimal-prime-and-a-canonical-free-summand-measuring-the-original-selmer-corank.md). Put $F_i=F D_i$ with $[D_i:K]=r^i$ for $0\le i\le l$. We use only finite extensions, choosing the extra prime after $l$.

**Theorem.** Suppose $b\ge m$ and
$$
                    (r-2)r^{b-m}\ge s .                           \tag{1}
$$
One can use $b=m$ at a relative density-one set of study primes of either type by [the half bound](../notes/2026-12-12-a-density-one-half-bound-with-a-square-root-gap-or-an-integral-sparse-excess-for-the-original-selmer-dimension.md), and $b=m+\lceil\log_r s\rceil$ always works. For every $j\ge1$ with $b+j\le l$, write $S_i=\operatorname{Sel}_{r^\infty}(E/F_i)$, $A_i=\Sha(E/F_i)[r^\infty]$, $C_i=A_i/(A_i)_{\rm div}$. Then
$$
 \ker(\operatorname{cor}:S_{b+j}\longrightarrow S_b)
        =S_{b+j}[r^j]\simeq ((\mathbf Z/r^j)[G])^{2s}             \tag{2}
$$
as $G$-modules. The completed point lattices do not grow. For $S,A,C$ restriction is injective with image the $r^j$-multiples, corestriction is onto and restriction after corestriction acts as $r^j$. If $c$ is the corank of $S_b$ and $e_1,\ldots,e_t$ are the positive lengths of $C_b$, then
$$
      C_{b+j}\simeq\bigoplus_{i=1}^t\mathbf Z/r^{e_i+j}
               \oplus(\mathbf Z/r^j)^{2s|G|-c-t}.               \tag{3}
$$
In particular the cost in the extra depth for obtaining free torsion depends on the exponent of the base, independently of its order.

## A square presentation over the base

Use one compact CM component with unramified ring $O$ and the square presentation of [general ray division](../notes/2026-12-12-exact-full-primary-division-on-general-ray-extensions-using-one-short-sided-character.md). The base and extra field are disjoint by ramification, since the extra factor is totally ramified at its conductor. Put $R=O[G]$, with maximal ideal $\mathfrak m$. Write $1+Y$ for a generator of the extra factor, $\omega_i(Y)=(1+Y)^{r^i}-1$. Lift the minimal matrix of size $s$ arbitrarily to $B(Y)$ over $R[[Y]]$ from the level $l$ group ring. Modulo $\mathfrak m$ the matrix has zero constant and invertible linear coefficient by the chosen direction and base change. The same holds for the other component by transpose duality.

The cokernel $W$ before imposing $\omega_l$ is free of rank $s$ over $R$, with basis the images of the constant coordinate vectors. Here are details allowing for zero divisors of $R$. The determinant is distinguished of order $s$ modulo $\mathfrak m$, so preparation makes the cokernel finite over $R$. Modulo $\mathfrak m$ the matrix is $Y$ times an invertible matrix, so the constant vectors generate by Nakayama. If a constant vector $x$ equals $B(Y)z(Y)$, reduction modulo $\mathfrak m$ gives $x=z=0$ there, by the constant term and injectivity. Repeating on $\mathfrak m^i/\mathfrak m^{i+1}$ proves $x=z=0$. In this basis the action of $Y$ is a matrix $U\in M_s(\mathfrak m)$. Thus the component of the compact dual at each level is
$$
                M_i=W/\omega_i(U)W.
$$
Restriction is dual to projection and corestriction is dual to multiplication on lifts by the appropriate norm polynomial. These statements are intrinsic on the quotients even though the matrix lift was arbitrary.

## The exponent suffices even for many generators

In $\overline R=(O/r)[G]$ the $r^m$-power of each element of the augmentation ideal is zero by commutativity and the exponent of $G$. Apply Cayley–Hamilton to $\overline U$ and raise its relation to the $r^m$-th power. The scalar coefficients below the leading term are in the augmentation ideal, and the powers of this one matrix commute. Consequently
$$
                    \overline U^{s r^m}=0 .
$$
For $i\ge b$ put $V=\omega_i(U)$. Modulo $r$ it equals $U^{r^i}$, so $V^{r-2}\in rM_s(R)$ by (1). The step norm is
$$
 N_i=\sum_{a=0}^{r-1}(1+V)^a
         =r I+\sum_{d=1}^{r-2}\binom r{d+1}V^d+V^{r-1}
         =r(I+VZ)
$$
for an integral $Z$ commuting with $V$ (divide $V^{r-2}$ by $r$ in the last term). Since $V$ has entries in $\mathfrak m$, $I+VZ$ is invertible. It follows that $\omega_{i+1}(U)W=r\omega_i(U)W$ and $N_i$ acts as $r$ modulo this very submodule. By composition
$$
       M_{b+j}=W/r^j\omega_b(U)W,\qquad
       M_b\longrightarrow M_{b+j},\quad x\longmapsto r^j x .
$$
The displayed norm map is injective by $r$-torsion freeness of $W$. Its cokernel is $W/r^jW$, free over $(O/r^j)[G]$. Duality and the regular trace pairing, counting both CM lines or one quadratic coefficient ring, prove (2) and the map identities on $S$.

After inverting $r$ the two levels coincide. In particular the point ranks are equal and the point lattices agree at $r$ by absence of $r$-torsion and taking differences of conjugates. Thus restriction identifies Kummer subgroups and induces an injection on $A$. It identifies the divisible subgroups as well, by equality of coranks. This proves the remaining map statements. Finally $S_{b+j}[r]$ has dimension $2s|G|$, and $r^j C_{b+j}\simeq C_b$. The freeness in (2) forces every positive finite length upstairs to be at least $j$, giving (3).

The original corank remains to be controlled. This free module law over a general abelian base does not assume finiteness of its usual primary group.
