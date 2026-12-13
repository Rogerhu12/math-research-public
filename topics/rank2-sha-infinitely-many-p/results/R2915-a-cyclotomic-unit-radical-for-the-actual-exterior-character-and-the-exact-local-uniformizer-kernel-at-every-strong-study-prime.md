# R2915 — A cyclotomic-unit radical for the actual exterior character and the exact local uniformizer kernel at every strong study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-cyclotomic-unit-radical-for-the-actual-exterior-character-and-the-exact-local-uniformizer-kernel-at-every-strong-study-prime.md)。以下保留全部证明正文。

# A cyclotomic-unit radical for the actual exterior character and the exact local uniformizer kernel at every strong study prime

Let $K=\mathbf Q(\omega)$ with $\omega$ a primitive cube root, let $q$ be a sufficiently large strong prime, and choose a generator $\pi$ of the selected prime over $q$ with $\pi\bar\pi=q$. Use the embedding at $\pi$ throughout and write
$$
 C=(1-q^{-1})d_0,\qquad d_0=-(1+\omega)/(1-\omega),\qquad
 \nu=v_q(C\log_q\bar\pi).
$$
The integer $\nu$ is finite and nonnegative at **every** such $q$. The unit $\bar\pi$ cannot be a root of unity because its algebraic norm is $q$, and the kernel of the local logarithm on $\mathbf Z_q^\times$ is the group of roots of unity.

For $h\ge1$ put $n=q^h$, $L_h=K(\zeta_n)$ and $\epsilon_h=(1-\omega\zeta_n)/(1-\omega^{-1}\zeta_n)$. Let $D_h$ be the class field of the following ideal character of order $n$:
$$
 \rho_h((a))=C\log_q(a/\bar a)\pmod n,\qquad (a,q)=1.
$$
As $h$ grows these give the anticyclotomic $\mathbf Z_q$-extension of $K$. By the [exact exterior reciprocity formula](../notes/2026-12-13-a-fixed-cubic-cyclotomic-unit-evaluates-the-entire-original-ordinary-logarithm-on-its-actual-exterior-prime-divisors.md), at every split exterior prime ideal $\mathfrak b$ the value of $\rho_h$ is precisely the calibrated physical summand $k_{q,h}(\mathfrak b)$ before multiplication by the divisor of the original theta product.

There is an explicit global unit $W_h$, well-defined modulo $n$th powers, giving the entire base-changed ring class extension:
$$
 W_h=\prod_{b\in(\mathbf Z/n)^\times}\sigma_b(\epsilon_h)^{\,\widetilde{b^{-1}}},
 \qquad L_hD_h=L_h(W_h^{1/n}),                                        \tag{1}
$$
where $\sigma_b$ fixes $K$, $\sigma_b\zeta_n=\zeta_n^b$ and each exponent is any integral representative.

At a place over $\pi$ in $L_h$, the relative inertia in $L_hD_h/L_h$ has order $q$ and the **relative residue degree** is
$$
                         q^{(h-1-\nu)_+}.                                \tag{2}
$$
In particular the residue degrees become unbounded at each fixed strong prime. Yet the local Artin image of the norm-one uniformizer $\pi/\bar\pi$ in $D_h/K$ is zero for every $h$. For any original norm-one product $U$, including a raw product of nonzero $\pi$-valuation, the local Artin element is exactly that of its normalized unit part
$$
                          U^\circ=U(\pi/\bar\pi)^{-v_\pi(U)}.
$$
The permanently nonzero unramified parameter giving (2) cannot occur through the local valuation of a norm-one source.

## Ray class and radical

The class number of $K$ is one and changing $a$ by a unit does not affect its angular logarithm. The value of $\rho_h$ depends only on the two unit residues of $a$ modulo $\pi^{h+1}$ and $\bar\pi^{h+1}$. The Chinese remainder theorem makes the two residues independent, and $C\log_q$ maps $\mathbf Z_q^\times$ onto $\mathbf Z_q$, so the character has exact order $q^h$ and full conductor at both places. It is trivial on rational ideals and conjugation changes its sign. Equivalently, in the ring class group of conductor $q^{h+1}$ the $q$-part is exactly cyclic of order $q^h$: the two local unit coordinates are divided by the diagonal units and the old units of order six. This proves the anticyclotomic description. $L_h$ and $D_h$ are disjoint over $K$ because complex conjugation acts trivially on the cyclotomic Galois group over $K$, and by inversion on the odd group of $D_h/K$.

At a degree-one prime $\lambda$ of $L_h$ lying over a split rational $l$ and $\mathfrak b$ of $K$, reduction identifies $\zeta_n$ with a primitive $\xi\in\mathbf F_l$. The power-residue index of $W_h$ at $\lambda$ is
$$
 \sum_{b\in(\mathbf Z/n)^\times} b^{-1}
      \operatorname{ind}_\xi\big(f(\xi^b)^{(l-1)/n}\big)
        = k_{q,h}(\mathfrak b)=\rho_h(\mathfrak b),
 \qquad f(T)=(1-\omega T)/(1-\omega^{-1}T).
$$
These are exactly the two arithmetic Frobenius characters on $G_{L_h}$, identifying the Kummer character with its index to $\zeta_n$. Such degree-one primes have density one among prime ideals of $L_h$; Chebotarev applied over $L_h$ identifies the characters. This proves (1), including exact degree $n$. At a prime of relative residue degree $s$ over $\mathfrak b$, restriction to $G_{L_h}$ gives $s\rho_h(\mathfrak b)$, in accordance with multiplication of the full product over $b$ by the coset size $s$ in the residue formula. No division by $s$ is necessary.

## Two local parameters and the loss in transferring the unit

Use arithmetic Frobenius in the Artin map, and denote its $\rho_h$-value at $\pi$ by $\rho_\pi$. For a local unit $u$ at the selected place one has $\rho_\pi(u)=-C\log_q u$: represent its prescribed residue by a global $a$ which is $1$ at the conjugate place to sufficiently high precision, then apply the principal idèle relation. At the conjugate place the formula is $+C\log_q u$ in the coordinates transported by conjugation. Apply the principal idèle relation to $\pi$. All its places away from $q$ are units in an unramified extension, and its unit coordinate at $\bar\pi$ becomes $\bar\pi$ in the selected embedding. Therefore
$$
 \rho_\pi(\pi)=-C\log_q\bar\pi,\qquad
 \rho_\pi(\pi/\bar\pi)=0,\qquad
 \rho_\pi(q)=-2C\log_q\bar\pi.                                         \tag{3}
$$
These are equalities in the inverse limit $\mathbf Z_q$. They determine the character on the entire local multiplicative group. The first unit formula shows also that $D_h/K$ itself is totally ramified of full degree $q^h$ at each marked place.

After the base change to $\mathbf Q_q(\mu_n)$ the character operates on norms to $\mathbf Q_q$. The local cyclotomic norm subgroup is $q^{\mathbf Z}(1+q^h\mathbf Z_q)$; the norm of $1-\zeta_n$ is $q$ and the norm of the units is exactly $1+q^h\mathbf Z_q$. Thus the inertia image in $\mathbf Z/q^h$ is $q^{h-1}\mathbf Z/q^h$. The whole decomposition group is generated by this subgroup and the value $-2C\log_q\bar\pi$ in (3). Taking the quotient by inertia gives (2), including $h=1$.

There is a corresponding precise loss if one uses the transferred radical $W_h$ itself in a local Hilbert symbol. At the selected ordinary place write $[a,b]$ for $\operatorname{rec}(b)$ acting on an $n$th root of $a$, divided by that root. For $U\in\mathbf Q_q^\times$ the cyclotomic automorphisms fix $U$ and act on $\mu_n$ by $b$. Consequently
$$
          [U,W_h]=[U,\epsilon_h]^{\varphi(n)} .
$$
For the genuine $q$-unit double difference, $[U,\epsilon_h]$ retains every available digit of the derivative by the linked reciprocity theorem. The transferred symbol has order at most $q$, and sees only whether that first digit is a unit. Formula (3) shows that starting instead with a norm-one product of nonzero valuation adds no independent local Artin coordinate in the descended anticyclotomic tower.
