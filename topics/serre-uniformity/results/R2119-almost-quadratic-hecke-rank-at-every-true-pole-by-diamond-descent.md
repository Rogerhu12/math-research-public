# A single short angular unit suffices for large principal support

**Theorem (proved).** Use the notation of [the variable Hecke truncation theorem](R2119-harmonic-truncation-for-every-local-type-at-every-true-pole.md) and let $W$ be the regular principal series induced by an even character $\alpha$ of order $d>2$. Suppose that in **one** conjugate of the type, at the actual marked cusp of some true pole, there is an index $1\le n_*\le B<p$ with $c_{n_*}$ a unit. Then
$$
                           t_W\gg p/B.
$$
The implied constant is absolute. In particular, taking $B=L_d=((p-1)/d)2^{\omega(d)}$ from the simultaneous frequency test whenever $L_d<p$ proves $t_W\gg p/L_d$. For $d=(p-1)/2$ this gives $t_W\gg p/2^{\omega(d)}$, hence a rational Hecke rank
$$
                     \gg p\varphi(d)/2^{\omega(d)}=p^{2-o(1)}
$$
for every sufficiently large prime $p$ at a true pole. The main point is to avoid estimating a determinant at a prescribed embedding of a growing character field.

## A simultaneous short-frequency test

We give the argument for the unit used above. Use the notation of [the angular calculation, §4](R2119-the-rational-hecke-spectrum-at-a-true-tate-pole.md). Fix the additive root $\zeta$ of order $p$ at the actual chart. Its reduction has the same order since $\ell\ne p$. For any $1\le n<p$, the test in that calculation for $c_n$ uses $\zeta^{nx}$ instead of $\zeta^x$, by the definition of the additive projector. Suppose that $L_d<p$ and no conjugate has a unit at any $1\le n\le L_d$. Use the same multiplicative quotient $\mathbf F_p^\times/\ker\alpha$ of order $d$ for every frequency. The mixed difference (6) in that calculation must then vanish at every one of these frequencies. Explicitly, with $\mathcal A$ the union of the $2^{\omega(d)}$ distinct translates of $\ker\alpha$ and $\epsilon_v$ their alternating signs, one has
$$
      \sum_{v\in\mathcal A}\epsilon_v
        \sum_{x^2=D_0+jv}\bar\zeta^{nx}=0
          \quad(1\le n\le L_d)
$$
for every $j\in\mathbf F_p^\times$, with $D_0$ the fixed nonsquare. Indeed the omitted primitive frequencies in multiplicative Fourier inversion all vanish by the hypothesis on the conjugates of $\alpha$, and every imprimitive one is killed by the difference for some prime dividing $d$.

There are $L_d/2$ values of $v$ of each sign. Choose $j=(1-D_0)/v_0$ at any one $v_0\in\mathcal A$, so at least one summand occurs. The two multisets of nonzero field elements $\bar\zeta^x$ on the two sides are disjoint, since $x$ determines $v$ uniquely. Each has cardinality at most $L_d$. Pad each with zeros up to $L_d$. Equality of their first $L_d$ power sums forces equality by Newton's identities since $\ell>L_d$. This contradicts disjointness and nonemptiness of the union. Thus the short unit exists, with no restriction on the number of prime factors of $d$.

For $d=(p-1)/2$ the even characters of this order give $\varphi(d)/2$ different types. They are all conjugate, so the rational orbit has the same $t_W$ on each type. Since $L_d=2\cdot 2^{\omega(d)}=p^{o(1)}$ and $\varphi(d)=p^{1-o(1)}$, the rank bound in the statement follows from the estimate below. This uses only the elementary bound on the product of the first $\omega(d)$ primes and $\varphi(d)\ge d/2^{\omega(d)}$.

## Integral truncated rows on the diamond eigenspace

Replace the type by the favorable conjugate, which preserves $t_W$. Work over the integers $R$ of a sufficiently large finite extension of $\mathbf Q_\ell$, containing the required roots of unity, coefficients and the actual cusp parameter $t_0$. Use $v(\ell)=1$ and write $\mathfrak m$ for the maximal ideal. Put $M=\lfloor p/400\rfloor$, $J_0=\lfloor M/(16B)\rfloor$, $N_j=\lfloor M/j\rfloor$ for $1\le j\le J_0$. Cases with bounded $p/B$ are immediate from the variable truncation theorem. The same theorem gives the integral normalized quantities
$$
 \beta_n=(c_n t_0^n/n)/b,\qquad
 v(b)=\min_{1\le n<p}v(c_n t_0^n/n)\le HB,
$$
where $b$ is a term attaining the minimum. The largest unit index $n_0$ is at most $B$.

Twist the level-$p^2$ forms $f$ in this type by the Dirichlet character $\alpha$, choosing the inverse labeling if necessary. They become exactly the normalized forms $g$ of level $p$ and character $\chi=\alpha^2\ne1$, with $a_i(g)=\alpha(i)a_i(f)$ for $p\nmid i$. Indeed the two local inducing characters have unit restrictions $\alpha^{\pm1}$, so twisting makes one unramified and the other ramified of conductor $p$. Conversely level $p$ and nontrivial conductor-$p$ central character force this principal-series description with one unramified character before twisting back. Away from $p$ twisting preserves unramifiedness. There are no oldforms in the nontrivial diamond eigenspace at prime level. The convention for the diamond action is taken so that $g$ has character $\chi$.

Let $\mathcal S$ be the lattice of integral differentials of character $\chi$ on $X_1(p)_R$, and $\mathcal S_0$ its intersection with the span of the missing systems. This is saturated of corank $t_W$. For $1\le i\le M$ use the scaled jet functional $A_i(g)=\alpha(i)^{-1}a_i(g)$. Consider rows in the abstract free module on these $M$ jet functionals,
$$
 L_j=\sum_{n\le N_j}\beta_n\sum_{a\mid(n,j)}a\,A_{nj/a^2}
 \qquad(1\le j\le J_0).
$$
They have independent reductions in this free module, since the largest unit indices are $n_0j$.

For **every** $g\in\mathcal S_0$ one has
$$
                 L_j(g)\in \ell^{m_j}R,\qquad
                 m_j=\lfloor HM/(3j)\rfloor\ge HM/(4j).
$$
Here is the lattice verification. Inverse twisting $g$ gives an integral form in the level-$p^2$ split-vector space: its coefficients away from $p$ are multiplied by units and those divisible by $p$ are zero, by the local newform Euler factor for this type. Integrality follows by the expansion principle on the good connected model of $X_0(p^2)$. Applying the good Hecke operator $T_j$ preserves integrality and the missing span. Pull back to the full projective marking curve and apply a common integral group-algebra element taking $v_D$ to $v_N$ in the model of $W$. Such an element exists because the reductions of the translates of the primitive vector $v_D$ span by absolute irreducibility, hence the integral translates generate by Nakayama. The same element works on every copy by the split-vector normalization. The resulting differential has integral expansion everywhere and its logarithm at the actual point vanishes by linearity on the missing span. The first $N_j$ terms after division by $b$ give exactly $L_j(g)$ by the good Hecke relations. For $n>N_j$ the remaining valuations are at least $Hn-v_\ell(n)-HB\ge HM/(3j)$, proving the assertion.

Choose an $R$-module complement to $\mathcal S_0$ in $\mathcal S$. For each $j$ take the kernel of the map from $R^j$ to the dual of this complement given by $L_1,\ldots,L_j$. These kernels form a nested flag of saturated submodules in $R^{J_0}$, of ranks at least $j-t_W$, increasing by at most one at a time. Take a basis adapted to the flag. Whenever a basis vector first occurs at step $j$, use its combination of the first $j$ rows. The resulting rows are still independent modulo $\mathfrak m$ in the free jet module. Each step-$j$ row annihilates all of $\mathcal S$ modulo $\ell^{m_j}$, since the sequence $m_j$ decreases. At most $t_W$ steps were skipped.

## Principal parts and descent to level $X_0(p)$

Let $Y=X_1(p)_R$, $Z=X_0(p)_R$, and let $D_\infty$ be the reduced inverse image on $Y$ of the cusp $\infty$ of $Z$. Its cusps form a free diamond orbit, unramified over $\infty$. The $M$ jet functionals identify with the character-$\chi^{-1}$ part of the principal parts of order at most $M$ on $D_\infty$, by residue pairing. Explicitly, put the term $\alpha(i)^{-1}q^{-i}$ at the chosen cusp above infinity and project onto $\chi^{-1}$ by the diamond idempotent. The projection is integral since $\ell\nmid (p-1)/2$, and these terms form a basis, also after reduction.

A surviving row at step $j$ therefore gives a function $F_j$ of character $\chi^{-1}$ on $Y$ modulo $\ell^{m_j}$ with the prescribed principal parts and no other poles. In fact the connecting class from
$$
 0\longrightarrow\mathcal O\longrightarrow\mathcal O(MD_\infty)
                  \longrightarrow\mathcal P\longrightarrow0
$$
over $R/\ell^{m_j}$ pairs with holomorphic differentials by the sum of the residues. This pairing is zero on the $\chi$-part by construction and zero on all other characters by equivariance. Relative Serre duality for the smooth proper curve and base change for holomorphic differentials give vanishing of the class. Project any lift to the required character. The reductions of the $F_j$ modulo $\mathfrak m$ are linearly independent, already on principal parts.

If there is no surviving row then $t_W\ge J_0$. Otherwise let $F_*$ be the first, defined to at least the precision of every other row. The Fricke automorphism $w_p$ on $Y$, using the chosen primitive $p$-th root, exchanges the cusps above $0,\infty$ and conjugates diamonds by inversion. It is integral here since $\ell\ne p$. Thus
$$
                              F_j\, w_p^*F_*
$$
at precision $\ell^{m_j}$ descends to a function on $Z$ with poles bounded by $M([0]+[\infty])$. This uses invariance and the tame diamond quotient, so invariants commute with the indicated base change. Both cusp fibers are unramified. Modulo $\mathfrak m$ these functions remain independent, as multiplication by the fixed nonzero reduced function $w_p^*F_*$ is injective on the function field of the geometrically integral curve $Y$. On passing to principal parts on $Z$, independence is lost in at most one dimension, from constants. Discard at most one more index to obtain independent reduced principal parts, each annihilating all integral holomorphic differentials on $Z$ modulo its own $\ell^{m_j}$, by the residue theorem.

## An absolute determinant budget

The two-cusp jet matrix on $Z$ at orders $1,\ldots,M$ has rank $2M$ in characteristic zero. Indeed $2M<(7/800)(p+1)$, so this follows from D. Abramovich, [*A linear lower bound on the gonality of modular curves* (1996), Theorem 0.1](https://arxiv.org/abs/alg-geom/9609012) and Riemann–Roch as in the variable truncation proof. Take as columns the normalized newforms of level $p$ and trivial character. Using Fricke-related parameters, the two blocks of rows have entries $a_n(f)$ and $\pm a_n(f)$ since every column is a Fricke eigenform. Some nonzero $2M$-square minor has a conjugate $\Delta$ with $v(\Delta)\le4M$, by Deligne, Hadamard and the norm bound $|\sigma\Delta|\le(2M\sqrt{2M})^{2M}$. No restriction on this conjugate is needed, since the descended principal parts annihilate **all** integral differentials to the indicated precisions.

Lift the independent principal parts to integral rows and extend them to an invertible row change. The determinant now has valuation at least the sum of the surviving $m_j$. Even after losing $t_W+1$ indices this gives
$$
             4M\ \ge\ \frac{HM}{4}
                  \sum_{t_W+1<j\le J_0}\frac1j .
$$
In particular $t_W+2\ge(J_0+1)\exp(-16/H)$. Together with the variable truncation theorem for bounded $J_0$, this proves the assertion.
