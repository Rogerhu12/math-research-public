# R2589 — At most the original Selmer dimension many exceptional twists in a full prime power ray family

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-at-most-the-original-selmer-dimension-many-exceptional-twists-in-a-full-prime-power-ray-family.md)。以下保留全部证明正文。

# At most the original Selmer dimension many exceptional twists in a full prime power ray family

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $s=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$, and let $\rho$ have order $r^m$, $m\ge1$, supported above good split primes $q$ with $6r\mid q-1$ and $r\nmid\#E(\mathbf F_q)$. Take an independent **order $r^m$** optimal angular $\chi$ on a fresh regular split prime as in [the free torsion theorem](../notes/2026-12-12-free-selmer-torsion-and-exact-division-over-an-arbitrary-regular-abelian-base.md). Put $h=r^{m-1}$, $n=h(r-1)$, and let
$$
       L_a=K(\rho\chi^a),\quad D_a=K((\rho\chi^a)^r),
                         \qquad a\in\mathbf Z/r^m ,
$$
where $K(\xi)$ denotes the fixed field of the kernel. There are $r^m$ distinct $L_a$ by independence, and the lower fields now vary too. Let $b_{a,i}$ be the primitive Smith lengths, counting a free factor as infinity, for the usual Selmer group of the connected norm kernel for $L_a/D_a$, dualized in one CM component as in [the exceptional direction theorem](../notes/2026-12-12-a-total-bound-for-the-long-cyclic-factors-and-divisible-parts-at-all-exceptional-ray-directions.md).

**Theorem.** There is a monic polynomial $P$ of degree $s$ over the residue field, obtained from just the two first-order matrices at the original field, such that
$$
  \sum_{a\equiv c\bmod r}\#\{i:b_{a,i}>sh\}\le\operatorname{mult}_c P,
       \qquad
  \sum_{a\bmod r^m}\#\{i:b_{a,i}>sh\}\le s .                    \tag{1}
$$
This includes all free factors for every sufficiently large $r$, without any inequality on $s$. If $s\le r-2$, all but at most $s$ of these $r^m$ fields have all the following properties. In the formulas put $L=L_a$, $D=D_a$, $d_a=\sum_i b_{a,i}$.
* The completed point lattices at $r$ coincide, and $\dim_{\mathbf F_r}\operatorname{Sel}_r(E/L)=2d_a$.
* On the usual discrete Selmer, the entire usual primary and its reduced quotient, restriction is injective with image the $r$-multiples, corestriction is onto and restriction after corestriction is $r$.
* For $c_D$ the usual Selmer corank over $D$ and $e_1,\ldots,e_t$ the positive reduced primary lengths there, the reduced primary over $L$ has lengths $e_i+1$ together with $2d_a-c_D-t$ ones.

There is no requirement that $d_a<n$. Even over a singular residue direction, the exception bound counts *individual* excessive lengths across the entire set of lifts, independently of the depth. At a nonsingular residue direction every length is one.

## Reducing the whole family to one operator

Use the free module $W$ over $O[\operatorname{Gal}(K(\rho)/K)]$ in the proof of the free torsion theorem, before imposing the relation at $\chi$. Use coordinates $1+X,1+Y$ for $\rho,\chi$ with value $\zeta=\zeta_{r^m}$ and specialize $X=\pi=\zeta-1$. We obtain a free module of rank $s$ over $O'=O[\zeta]$ with $Y$ acting by a matrix $U$ divisible by $\pi$. The primitive modules of interest are exactly
$$
             \operatorname{coker}(U-y_a),\qquad y_a=\zeta^a-1 .
$$
Indeed specialization of the presentation commutes with cokernels, and the omitted relation $(1+Y)^{r^m}-1$ vanishes at every $y_a$. The local norm argument for the connected kernel applies to each individual field without needing the lower fields to agree.

Write the linear part of the minimal presentation modulo $r$ as $X A+Y B$, with $B$ invertible. In the constant basis of $W$ the columns of the presentation are relations. Modulo $\pi^2$ they say $\pi A+U B=0$, since $v_\pi(r)=n\ge2$. Thus
$$
                  P(Z)=\det(ZI-\overline{U/\pi})
                      =\det(ZI+A B^{-1}).
$$
Here $y_a/\pi$ reduces to the residue of $a$. In particular $P(c)\ne0$ gives the final assertion on the lengths.

## Counting long factors by approximate eigenvectors

Fix $c$. Over $O'$ split $U/\pi$ by the relatively prime factors $(Z-c)^{l}$ and its complementary factor in the reduction of its characteristic polynomial, with $l=\operatorname{mult}_c P$. Hensel lifting, Bézout and Cayley–Hamilton give a stable direct summand of rank $l$ and a complement on which $U/\pi-y_a/\pi$ is invertible for every $a\equiv c$. The complement contributes only lengths one to $U-y_a$.

On the rank-$l$ summand, for each $a\equiv c$ and every length exceeding $sh$, Smith reduction supplies a vector $v$ with
$$
                     (U-y_a)v\in\pi^{sh+1}(O')^l.
$$
The vectors supplied at a fixed $a$ are independent modulo $\pi$, using the source basis of the Smith reduction, also for infinite lengths. If more than $l$ vectors occur across the residue class, select $l+1$. Take an integral linear relation, with at least one coefficient a unit, by clearing and removing common factors over the DVR. Group by $a$ and choose an index $a_0$ with a unit coefficient. Its combined vector is primitive. Apply the polynomial operator
$$
                \prod_{a\ne a_0}(U-y_a)
$$
with one factor for each other distinct index in the selection. Modulo $\pi^{sh+1}$ it kills all the other groups and on the selected group acts by $\prod_{a\ne a_0}(y_{a_0}-y_a)$. Each nonzero difference has valuation $r^{v_r(a-a_0)}\le h$, and there are at most $l\le s$ factors. The product cannot kill a primitive vector at this precision. This contradiction proves (1).

## Recovering the whole primary even when the total length is large

Suppose now every $b_{a,i}\le sh\le(r-2)h$. For the cyclic field $L$ write $T$ for a generator minus one, $Y_0=(1+T)^h-1$ and $N$ for the subgroup norm to $D$. Let $M$ be its compact dual module on the chosen line. The primitive matrix is injective, so norm on lifts injects the lower module into $M$ by [the last-step norm argument](../notes/2026-12-12-exact-full-primary-division-on-general-ray-extensions-using-one-short-sided-character.md). The module $Y_0 M$ is a quotient of the primitive module, hence is killed by $r$ and $T^{(r-2)h}$. Thus $Y_0^{r-1}M=0$ and $N=r$ on $M$.

To recover the dimension, lift the cyclic presentation to $O[[T]]$ and reduce modulo $r$. Its reduction modulo $T^n$ is the reduction of the primitive presentation modulo $r$, since the last cyclotomic polynomial reduces to $T^n$. Every primitive length is strictly below $n$. It follows that the Smith lengths over $k[[T]]$ are precisely the $b_{a,i}$: a longer or free factor would have contributed a length $n$ in that truncation. Truncating at $T^{r^m}$ therefore gives dimension $d_a$. The other component agrees by duality, giving $2d_a$ over $\mathbf F_r$. The point and primary assertions follow from the same restriction, Kummer and divisible quotient argument as in general ray division. The possible extra divisible directions at the original field remain undetermined.
