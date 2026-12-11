# Recovering the original local classes with a small product of auxiliary primes

Use $p$ sufficiently large, $L=\mathbf Q(\zeta_p)$, $F=L^+$, $s=(p-1)/2$ and $X=X_{\rm ns}^+(p)$. Keep the [normalized products](R2119-exact-twelfth-power-orbit-products-for-every-odd-coefficient-and-the-stronger-finite-count.md) and put $U_r=\prod V_i^{m_i}$ with $m_i$ any integer lifts of $s^{-1}i^{-r}$ for $i\in\mathbf F_p^\times/\{\pm1\}$. Throughout $r$ is even in $[2,p-3]$.

**Theorem.** There is an explicit set $\mathcal S$ of rational primes different from $p$, depending only on $p$, with
$$
               \log\prod_{\ell\in\mathcal S}\ell=O(p\log p),             \tag{1}
$$
such that the following local classes at $p$ of an actual point are determined by its marked reductions at these primes:
$$
       e_r[V_1]\quad\text{for all }r>s+1\text{ and for all }
                    r<s\text{ with }p\mid B_{p+1-2r}.
$$
If $J$ is integral all $r$ are recovered. This includes **irregular** indices without any class number hypothesis. One can instead use only primes $\ell\equiv1\bmod p$ at cost $O(p\log^2 p)$ in (1). For any **single** $r$ the auxiliary primes needed have product at most
$$
                              H_p=(3+2/(p-1))^s .                      \tag{2}
$$
For a single regular $r$ one prime $\ell\le H_p$ suffices and it satisfies $\ell^{r-1}\equiv1\bmod p$.

Marked reductions here can be taken upstairs on $X(p)$ over an algebraic closure of each residue field, with the fixed pairing component and the label plane as in [the independent-cover theorem](R2119-independent-covers-of-the-original-curve-and-a-joint-residue-bound-for-all-denominators.md). Only values of the projected products or their cusp unit terms are needed. In particular the theorem does not assume that a bare residue of $j$ always specifies a marking.

For integral $J$ and fixed generic $j_0=J\bmod p$ (different from $0,1728$), just one split prime as in (2) leaves at most two possible $J\bmod p^2$. In this assertion the **bare** $J\bmod\ell$ suffices when generic and when the trace of a model with this reduced invariant is outside $\{0,2,-2\}\bmod p$. A further separation result is given in §4.

## 1. Reciprocity on one character

Let $\beta_r\in e_r(F^\times/F^{\times p})$ have divisor zero modulo $p$. Write $\mathfrak P$ for the prime of $L$ above $p$. In $L_{\mathfrak P}^\times/L_{\mathfrak P}^{\times p}$ its character line is perfectly paired by the local $p$-th Hilbert symbol with the line of character $n=p-r$, using exponents of the cyclotomic character. Indeed local reciprocity gives a perfect pairing with values in $\mu_p$, so only characters with exponents adding to $1\bmod p-1$ pair. Here both lines have dimension one. To check dimensions, write $z=\zeta_p-1$. The units $1+(z)$ are the product of $\mu_p$ with $1+(z^2)$, on which the logarithm gives the lattice $(z^2)$. Modulo $p$ times that lattice the graded degrees are $2,\ldots,p$, each of weight its degree modulo $p-1$. The valuation quotient adds only a trivial character. The characters used here are neither zero nor one. Passage from the completion of $F$ is injective by norm.

For any algebraic integer $\gamma$ prime to $\mathfrak P$ with nonzero $n$-component in this local space, the single value
$$
        (\beta_r,\gamma)_{\mathfrak P,p}
            =\prod_{\lambda\mid\gamma}(\beta_r,\gamma)_{\lambda,p}^{-1} \tag{3}
$$
determines the whole local class of $\beta_r$. This is Hilbert reciprocity: outside $p$ the valuation of a representative of $\beta_r$ is a multiple of $p$, so the symbol is trivial off the indicated support. At each $\lambda$ in the support the tame symbol requires just the $p$-power residue of the unit part of $\beta_r$ raised to the known valuation of $\gamma$, up to the fixed reciprocity convention. This residue is independent of the chosen local uniformizer modulo $p$-th powers. At a prime over $\ell$ its value can be nontrivial only if $\ell^{r-1}=1\bmod p$, since Frobenius acts on $\beta_r$ by $\ell^r$ and on $\mu_p$ by $\ell$.

Apply this to $\beta_r=[U_r]$ at the actual point. The divisor condition follows from [the local calculation, §3](R2119-one-digit-for-every-irregular-eisenstein-test-on-the-original-color-products.md). At a noncusp the value reduces directly. The functions are regular units there even upstairs at $\ell=2,3$: the full-level model is smooth with a single geometric special component, and the Fourier leading terms are units away from $p$, as in §2 of the independent-cover theorem. At a pole the indicated row condition makes the full-level cusp order a multiple of $p$. One uses the normalized leading term, as in [the common-field theorem, §1](R2119-a-common-field-at-the-split-poles-and-a-two-prime-restriction-without-a-class-number-hypothesis.md). For clarity, any true pole has $q\equiv\pm1\bmod p$: on twisting to Tate reduction the projective semisimple Frobenius has eigenvalue ratio $q$ and a split element of a nonsplit normalizer is scalar or a projective involution. The $-1$ case is invisible by the Frobenius condition. At $+1$ a Tate parameter root is defined over the base and the leading term suffices. The projected values before reduction belong to $F$, so on noncuspidal reductions the computed residues lie in the required residue fields even if a marking was taken over their algebraic closures.

## 2. Trinomials for a single direction and for the whole upper range

In the truncated ring modulo $(p)$ use
$$
                  T=\sum_{i=1}^{p-2}(-1)^{i+1}z^i/i .
$$
The ring is $\mathbf F_p[T]/(T^{p-1})$, with $\sigma_j T=jT$ and $\zeta_p=\exp T$. The finite formal logarithm on the augmentation ideal, applied to units of constant one, uses only degrees $<p-1$. It defines a homomorphism since the formal identities through these degrees have invertible denominators. For an arbitrary unit first divide by its constant in this ring. The resulting logarithm kills $p$-th powers. Thus a nonzero coefficient at $T^n$ certifies the required local component. This is a calculation in the truncated ring, avoiding evaluation of an untruncated logarithm at a root of unity.

Take $b\in\mathbf F_p\setminus\{0,-1\}$ and
$$
               \gamma_b=1+\zeta_p^b(1-\zeta_p).
$$
The coefficient at $T^n$ of $\log(1+\exp(bT)(1-\exp T))$ is a polynomial in $b$ of degree precisely $n-1$ with leading coefficient $-1/(n-1)!$. Indeed the term with outer logarithm degree $j$ has degree at most $n-j$ in $b$. As $n\le p-2$, some one of the $p-2$ choices works. The sum of squares of absolute values of all conjugates of $\gamma_b$ is $3p-1$ by orthogonality, including first the trivial evaluation and then subtracting its square one. Hence $|N_{L/\mathbf Q}\gamma_b|\le H_p$ by arithmetic-geometric mean. This proves (2).

For $r>s+1$ we have $n<s$, so strictly fewer than half the choices fail for any index. Given a remaining set of indices, averaging supplies one $b$ covering at least half of them. Iterating uses at most $1+\lfloor\log_2 p\rfloor$ such norms. For a split-only version replace $\gamma_b$ by $c-\zeta_p$ with $c=2,\ldots,p-1$. Now the normalized logarithm is $\log(1-(\exp T-1)/(c-1))$. Its coefficient at $T^n$ is a degree $n$ polynomial in $(c-1)^{-1}$ with leading coefficient $-1/n$. Still $n\le s-1<(p-2)/2$, so the same averaging works. Each norm is at most $p^{p-1}$ and all its prime factors are $1\bmod p$ since the reduction of $\zeta_p$ is the rational element $c$ of order $p$.

If $r$ is regular, use (3) with the nonzero local class $e_r[C_a]$ for $a$ primitive, as computed in §3 of the local calculation. Some prime of the chosen trinomial has nonzero symbol on it. Fix such a prime, independently of the point. By (2) of the [global class theorem](R2119-a-positive-proportion-of-the-original-power-classes-for-every-denominator.md) the actual class is a multiple of this circular class **globally**. The ratio of the two symbol exponents at that prime recovers this multiplier, even if all the symbols of the actual class are trivial. This proves the one-prime assertion.

## 3. A single support for the entire lower range

Write $G=\sum_{i=1}^{p-1}(\frac ip)\zeta_p^i$ for the quadratic Gauss sum. Take
$$
                            \gamma=1+G\zeta_p.
$$
Here $G^2=(-1)^s p$. In the truncated ring $G$ is a nonzero scalar times $T^s$ since it has valuation $s$ in $z$ and weight $s$. Thus $\log\gamma=G\exp T$ there. Every coefficient in degrees $s$ through $p-2$ is nonzero. The one support therefore suffices for every $r\le s+1$ under consideration. All rational primes supporting $\gamma$ are $1\bmod p$, since $\zeta_p^2$ reduces to $1/((-1)^s p)$ at these primes. Its norm is at most $(1+\sqrt p)^{p-1}$. With §2 this proves both versions of (1).

## 4. Lift digits

For $r=2$ use the single-prime assertion. It forces $\ell\equiv1\bmod p$. In the fixed pairing frame the scalar $\Gamma^2$ is fixed at each generic $j_0$ by §3 of the independent-cover theorem. The recovered class specifies $P_2(u)$ by (9) of the local calculation. This leaves at most two digits by (11) there.

For the bare-residue assertion, a generic $j\bmod\ell$ at $\ell>3$ gives a good model over $\mathbf Q_\ell$ up to a quadratic twist, by taking a short equation with this invariant and unit discriminant. Twisting acts by scalars on the marking. On such a fiber the Frobenius after reduction has determinant one modulo $p$. Outside the Cartan its trace would vanish. Inside the Cartan a scalar would have trace $\pm2$. In the indicated range the centralizer is therefore exactly the nonsplit Cartan, determined by the reduced curve. Its symplectic identifications with the reference Cartan differ by the determinant-one normalizer, which fixes all the products. Changing the reduced model by a quadratic twist changes no such value. This proves the claim.

In fact for fixed generic $j_0$ a single additional support of product at most $H_p$ separates the two possible digits except for at most $(p-3)/6$ unordered distinct pairs. For arbitrary denominators this additional support alone leaves at most $p/3$ digits. We supply the argument because the separator need not be regular.

Work on the reference curve with $A B_0\ne0$ and write $x(T)$ for the reduced Laurent expansion in the local calculation, using here its differential coordinate. Let $N$ be the largest weight $4\le N\le p-5$ with $N\equiv p-1\bmod4$ and $c_N^0\ne0$. The set is nonempty by $c_4=-A/5$ and $c_6=-B_0/7$. We claim $3N\ge p+3$. The substitution
$$
                     T\longmapsto T+(c_{p-1}^0/2)T^p
$$
kills weight $p-1$ by its contribution to $T^{-2}$ and preserves all lower weights. It has derivative one in characteristic $p$. The transformed series $w$ therefore satisfies the same differential equations to the precision used below, which requires weights less than $2p$ if the claim fails. The original integral truncation goes through these weights. Put $f=(w(T)-w(iT))/2$, $g=(w(T)+w(iT))/2$, where $i^2=-1$. They retain respectively weights zero and two modulo four, with weight $j$ denoting exponent $j-2$.

The curves for $w(T)$ and $-w(iT)$ have coefficients $(A,\pm B_0)$. Their differential equations $x''=6x^2+2A$, $(x')^2=4(x^3+Ax\pm B_0)$ give
$$
 \begin{split}
 f''''&=60 f f''-240 f^3-48Af,\\
 0&=g^2g''''-5gg'g'''+5(g')^2g''+48Ag^3+72B_0g^2 .
 \end{split}
$$
Indeed $g''=12fg$, $f'g'=6f^2g+2g^3+2Ag+2B_0$ and $g''''=360f^2g+120g^3+72Ag+48B_0$, giving the second identity by substitution. The first follows from $f''=6(f^2+g^2)+2A$ and averaging the fourth derivatives.

If $p\equiv1\bmod4$, truncate $f$ through weight $N$. The next possible weight is at least $p+3$. At exponent $3N-6$ in the first identity only the cubic of the truncation contributes, with nonzero coefficient, impossible if $3N<p+3$. For $p\equiv3\bmod4$ truncate $g$ the same way. Its first weight is six. At exponent $3N-6$ the only contribution of the truncation in the second identity is $48A(c_N^0)^3$. An omitted term starts at exponent at least $p+1$ and even after four derivatives cannot affect this comparison if $3N<p+3$. This proves the claim.

Now $r=(p-1+N)/2$ is even and $s+1<r\le p-3$. The slope formula in §5 of the local calculation gives $P_r$ odd **degree** $d=(p+1-N)/2\le p/3$ with nonzero leading coefficient. The local class determines its value by the leading-degree argument of §2 of the common-field theorem, also at an irregular $r$. This proves the single-support bound without integrality. In the integral case center the quadratic $P_2$ by a translation $u=u_*+v$. Distinct equal-value pairs have parameters $v,-v$ with $v\ne0$. Dividing $P_r(u_*+v)-P_r(u_*-v)$ by $v$ gives a nonzero polynomial in $v^2$ of degree $(d-1)/2$. This proves the stated pair count. The assertion is conditional on the indicated auxiliary reductions and does not exclude points giving matching residues at every support.
