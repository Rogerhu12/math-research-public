# A common field at the split poles and a two-prime restriction without a class number hypothesis

Fix a sufficiently large prime $p$. Use $L=\mathbf Q(\zeta_p)$, $F=L^+$, $s=(p-1)/2$, $\pi=(1-\zeta_p)(1-\zeta_p^{-1})$ and the [original normalized products](R2119-exact-twelfth-power-orbit-products-for-every-odd-coefficient-and-the-stronger-finite-count.md). Let $E/\mathbf Q$ be non-CM with mod $p$ image in a nonsplit Cartan normalizer and arbitrary rational $J=j(E)$. Consider all true poles $q$ with $q\equiv1\bmod p$. No assumption on the own-prime type, the depth or any class number is made.

Define
$$
 \begin{split}
 U&=\{r\ \text{even}:s+1<r\le p-3\},\qquad u_0=|U|,\quad n(r)=2r-(p-1),\\
 T&=\{r\in U:p\nmid B_{n(r)}\},\qquad b=|T|,\\
 v^-&=v_p\big(h(L)/h(F)\big),\qquad a_0=u_0-v^- .
 \end{split}
$$
The regularity test here is at the **target** $n(r)$, with no requirement of regularity at $r$. Then
$$
                  b\ge a_0\ge \frac{\log24}4\frac p{\log p}-O(1).
                                                                         \tag{1}
$$

**Theorem.** There is a list depending only on $p$ of at most
$$
                       p(p+2)\,p^{2b-a_0}
$$
elementary abelian extensions of $L$, each of degree $p^b$ and unramified away from $p$, with the following property. One member $M$ works for **all** the indicated poles of the same $E$. For every such $q$ some prime of $L$ above $q$ splits completely in $M$. The choice of prime above $q$ can depend on $q$.

For each $t\ge2$, the corresponding necessary condition on $t$ distinct primes is a finite union of products of Chebotarev sets. Its upper proportion among ordered distinct $t$-tuples of primes $q\equiv1\bmod p$ up to $Y$, as $Y\to\infty$ for fixed $p,t$, is at most
$$
            \boxed{\displaystyle p(p+2)s^t p^{-a_0-(t-2)b}.}            \tag{2}
$$
In particular the two-prime test has relative density at most $\exp(-(\log24)p/4+O(\log p))$. The density assertion concerns the explicit necessary condition, without appealing to finiteness of rational points at fixed $p$.

## 1. A triangular system at any actual split pole

Use additive notation for classes modulo $p$-th powers and put
$$
                B_r^*=\tfrac1{12}e_r[V_1],\qquad A_n=e_n[\pi].
$$
All these nontrivial projections are classes in $F^\times/F^{\times p}$, which injects into $L^\times/L^{\times p}$ by the degree-two norm. The asterisk distinguishes the class from a Bernoulli number. Each $B_r^*$ for $r\in U$ has divisor zero modulo $p$ by [the exact pole-row computation, §3](R2119-one-digit-for-every-irregular-eisenstein-test-on-the-original-color-products.md). Each $A_n$ for nontrivial even $n$ has the same property since the sole prime above $p$ is fixed. For $r\in T$ the class $A_{n(r)}$ is nonzero even locally at $p$, by the circular unit logarithm there and $C_a^2=\sigma_a\pi/\pi$ for a generator $a$.

For any place $\lambda\mid q$ in $L$ the specialization at the cusp has the form
$$
              B_r^* = h^{-r} A_{n(r)}
                \quad\text{in } L_\lambda^\times/L_\lambda^{\times p},
                        \qquad r\in U,                                  \tag{3}
$$
where $h$ is one common element of $\mathbf F_p^\times/\{\pm1\}$. To see this, the Tate parameter has a $p$-th root over $\mathbf Q_q$: after the possible quadratic twisting for multiplicative reduction the image still has order prime to $p$, so the Tate sequence on $p$-torsion splits by averaging. A fixed lift of $1$ then gives a fixed $p$-th root in the Tate uniformization. The roots of unity are already present. Use $z$ the local image of $\zeta_p$ on the multiplicative axis and diagonalize the color form by translating the other basis vector by a multiple of this axis, changing the parameter root by a power of $z$. The axial color is $[hy^2]$. The expansion in §2 of the normalization theorem has leading coefficient
$$
                      \prod_{[hy^2]=i}(1-z^y)^{12}
$$
on color $i$, over all nonzero $y\in\mathbf F_p$. The order term in the translated parameter root disappears after projection modulo $p$ by the same pole-row computation, and the remaining principal units are $p$-th powers by Hensel lifting. Pairing $y$ with $-y$ in the leading coefficient and summing with weights $s^{-1}i^{-r}/12$ gives precisely $h^{-r}e_{2r}[\pi]$. This proves (3), including its normalization.

Consider the radicals
$$
                          D_r=A_{n(r)}-B_r^*,\qquad r\in T .
$$
They are linearly independent over $\mathbf F_p$. Indeed $n(r)<r$ and these targets are strictly increasing. In a nonzero relation use the smallest participating $r$. Projection to character $n(r)$ picks its nonzero first term alone. Hence the Kummer field
$$
                        M=L\big(D_r^{1/p}:r\in T\big)                   \tag{4}
$$
(using any representatives) has degree $p^b$. It is unramified away from $p$ by the divisor conditions. For each $h$ the classes $A_{n(r)}-h^r B_r^*$ generate a Galois translate of this radical space: apply $\sigma_{h^{-1}}$ and rescale each vector by $h^{n(r)}$. By (3) all these translated classes vanish simultaneously at $\lambda$. Transferring the prime back proves the common-field assertion. In particular it does not require $M$ to be Galois over $\mathbf Q$.

## 2. Paying for the unknown classes only once

Let $\Delta=\operatorname{Gal}(L/\mathbf Q)$, with mod $p$ cyclotomic character $\omega$. Put
$$
            d_r=\dim_{\mathbf F_p}
          (\mathrm{Cl}(L)/p\mathrm{Cl}(L))^{\omega^{1-r}},
             \qquad d_T=\sum_{r\in T}d_r.
$$
The possible vectors of local classes $B_r^*$ at $p$, including the irregular directions, number at most $p(p+2)$. In fact (5) and (10) of the local calculation give their projected logarithms. More explicitly each nontrivial projected logarithm modulo $p$ in $F_{\mathfrak p}$ lies on a line, with its leading coefficient at degree $r$ in the cyclotomic parameter determining the whole class. To verify this, in the full cyclotomic completion write $z_0=\zeta_p-1$. The successive degrees $j=0,\ldots,p-2$ modulo $(p)$ have distinct characters $\omega^j$, since $\sigma_i z_0\equiv iz_0\bmod z_0^2$. A nonzero $r$-projection has leading degree exactly $r$. Dividing the projected (5) by $z_0^r$ and reducing therefore determines it from $P_r(u)\Gamma^r$ with the constants there, regardless of regularity. The local logarithm detects these classes by §3 there. The frames and digit count of [the fixed-color argument, §3](R2119-independent-covers-of-the-original-curve-and-a-joint-residue-bound-for-all-denominators.md) give the asserted list.

For a fixed local vector, the difference of two choices at $r$ gives a Kummer character over $L$ unramified everywhere, since its class is locally trivial at $p$ and has trivial divisor modulo $p$. This character factors through the class group by Artin reciprocity and uses only character $\omega^{1-r}$ of that group by the Kummer pairing. The injection into the corresponding homomorphism space gives at most $p^{d_r}$ possibilities for each $r$. Thus it suffices to take at most $p(p+2)p^{d_T}$ fields. This list can be defined without any actual curve by using the finite local frame list and all classes satisfying these divisor and local conditions. The spaces are finite by the unit theorem and finiteness of the ideal class group. Every field in it has the degree in (4).

## 3. The discarded targets and the list size

By [Ribet's theorem (1.1)](https://math.berkeley.edu/~ribet/Articles/invent_34.pdf), each of the $u_0-b$ distinct discarded targets $n(r)$ with $r\in U\setminus T$ has $d_{n(r)}\ge1$. On the other hand the sum of the dimensions over all odd characters is at most $v^-$ by norm and extension of ideals for $L/F$ (the degree is prime to $p$). Thus $u_0-b\le v^-$. At most $b$ discarded targets can themselves be indices of $T$. All the rest consume dimensions **outside** $d_T$. This yields
$$
                       d_T\le v^--(u_0-b)+b=2b-a_0.                    \tag{5}
$$
This use of the discarded targets is important when $b$ is small.

For the numerical bound recall $b_\chi=p^{-1}\sum_{j=1}^{p-1}j\chi(j)$ for odd characters. The relative analytic class number formula gives
$v^-=1+v_p(\prod_{\chi\ {\rm odd}} b_\chi)$.
Indeed taking the ratio of the two zeta leading terms at zero gives the product of $L(0,\chi)=-b_\chi$, the quotient of roots-of-unity orders is $p$ and the regulator ratio is a power of two. For the last fact the logarithmic embedding on real units doubles each row and the remaining unit index modulo roots of unity is a power of two, since $u/\bar u$ is a root of unity and $u^2$ is real up to such a root. The rational product has no denominators away from $p$. The determinant and mean-square arguments of [the independent-cover theorem, §4](R2119-independent-covers-of-the-original-curve-and-a-joint-residue-bound-for-all-denominators.md) and [the global class theorem, §2](R2119-a-positive-proportion-of-the-original-power-classes-for-every-denominator.md) give
$$
          2^{s-1} p^{v^--1}
          \le \left|\prod_{\chi\ {\rm odd}} b_\chi\right|
          \le \left(\frac{(p-1)(p-2)}{6p}\right)^{s/2}.
$$
As $u_0=p/4+O(1)$ this proves (1).

## 4. Relative density

For one field in (4) form the compositum of its translates over $\mathbf Q$. In the Galois group over $L$, the subgroup fixing each particular translate pointwise has relative size $p^{-b}$. There are at most $s$ translates since all the radicals are real. For primes splitting in $L$, the condition that **some** prime above the rational prime split in $M$ is the union of these subgroup conditions on Frobenius. This is conjugation stable. Chebotarev therefore gives relative density at most $s p^{-b}$ among primes $1\bmod p$. For ordered distinct tuples the relative upper bound for this field is $(s p^{-b})^t$ by taking products of the one-prime count and discarding the diagonals. Multiplication by the one common list size from (5) proves (2).

When $p\nmid h(F)$ one can even take $T=U$ in the construction, with $b=u_0$. All nontrivial circular classes $A_n$ are then nonzero by the circular unit index and the character decomposition of units. The exact list bound $p(p+2)p^{d_U}$ with $d_U\le v^-$ gives the single-prime relative bound $p(p+2)s p^{-a_0}$ in that case.

These are restrictions on actual pole sets. The upper density bound for the necessary condition gives no upper bound on the size of a pole or its valuation. In particular a single curve with arbitrarily large pole primes is not excluded.
