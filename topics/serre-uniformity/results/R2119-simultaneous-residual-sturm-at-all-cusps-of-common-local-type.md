# A simultaneous residual Sturm bound at all cusps of common local type

**Theorem (proved).** Let $N\ge1$, let $M$ be squarefree supported on primes of $N$, and write $N_M$ for the part supported on $M$. Consider a nonzero linear combination
$$
              F(z)=\sum_i b_i f_i(h_i z)\in S_2(\Gamma_0(N))
$$
over a number field, with normalized newforms of trivial character, $h_iN_i\mid N$, where $N_i$ is the level of $f_i$. At each $s\mid M$ suppose the local representations of all the $f_i$ are isomorphic and have conductor exponent $e_s=v_s(N)>0$. No matching at other primes is required.

Write $\psi(N)=N\prod_{s\mid N}(1+1/s)$ and
$$
                  c(e,s)=\sum_{i=0}^e\varphi(s^{\min(i,e-i)}).
$$
For a coefficient prime $\lambda$ of residue characteristic $r\nmid M$, suppose the expansion of $F$ at infinity is integral with nonzero reduction at $\lambda$. Then a nonzero residual coefficient occurs at an index $m$ prime to $M$ satisfying
$$
                 m\ \le\ \frac{\psi(N)}
                                {6\prod_{s\mid M}c(e_s,s)} .       \tag{1}
$$
The same conclusion holds in characteristic zero for nonvanishing over the coefficient field. In particular each exponent two replaces $s(s+1)$ by exactly $s$, and each exponent one replaces $s+1$ by $(s+1)/2$. There is no hypothesis $r\nmid N$. This feature permits a weight-two level-lowering comparison at bad residual characteristics.

## 1. Matching the expansions

Use every cusp with denominator $D\mid N$ divisible by $N/N_M$. Its width $w=N/(D^2,N)$ is supported on $M$. These cusps number $\prod_{s\mid M}c(e_s,s)$ by the usual enumeration with $\varphi((D,N/D))$ numerators per denominator. Represent the cusp by $\gamma\in\mathrm{SL}_2(\mathbf Z)$ sending infinity to it. For $n=n_0m$ with $n_0$ supported on $M$ and $(m,M)=1$, the coefficient of $e^{2\pi i n z/w}$ in $F|_2\gamma$ has the form
$$
                   C(n,\gamma)\,a_m(F),                            \tag{2}
$$
where $a_m$ denotes the ordinary coefficient at infinity. In the residual setting $C$ is integral at every extension of $\lambda$.

We give details of both assertions. Use normalized local Whittaker newvectors with value one at the identity, for the standard global additive character. The coefficient for a normalized newform at a cusp is the product of the local Whittaker values at $a(n/w)\gamma^{-1}$, with $a(u)=\operatorname{diag}(u,1)$, multiplied by $n/w$ in weight two. This is the ordinary adelic Fourier expansion, as in K. Česnavičius, M. Neururer and A. Saha, [*The Manin constant and the modular degree*, 2024, §4, proof of Lemma 4.5](https://ems.press/content/serial-article-files/42577?nt=1). We use the expansion with the actual rational frequency $n/w$ even if the form itself has smaller level. At primes outside $M$, $\gamma^{-1}$ is in the newvector stabilizer and $n_0/w$ is a unit. The local product there times $m$ gives $a_m(f_i)$. The remaining factor is
$$
                 C(n,\gamma)=\frac{n_0}{w}
                        \prod_{s\mid M}W_s(a(n/w)\gamma^{-1}).      \tag{3}
$$
For the oldform $f_i(h_i z)$, the local vectors outside $M$ are translated by $a(h_i^{-1})$ with the global scalar $1/h_i$ in weight two. They are fixed by $K_0(N)$ there since $h_iN_i\mid N$. At $s\mid M$ the translation is by a unit, fixing the newvector. Thus the outside product with its scalar is exactly the coefficient at $m$ of $f_i(h_i z)$, zero when $h_i\nmid m$. This proves (2), also for arbitrary cancellations among oldforms.

To see integrality in (3), choose one normalized $f_i$ regarded at level $N$. Replace $\gamma^{-1}$ at all $s\mid M$ by
$$
                  a(m)\gamma^{-1}a(m)^{-1}.
$$
These matrices are integral of determinant one locally. Realize them to sufficient precision by $\gamma'^{-1}\in\mathrm{SL}_2(\mathbf Z)$ using surjectivity of reduction and require identity modulo the part of $N$ outside $M$. The new denominator has the same valuations truncated at $e_s$ for $s\mid M$, hence the same width $w$. By right invariance under diagonal units and local constancy the coefficient at $n_0/w$ for $f_i|_2\gamma'$ is exactly (3), since the outside index is now one. In particular no assertion about denominators of the $b_i$ is involved. By Lemma 5.13 of Česnavičius–Neururer–Saha, the minimum $r$-adic valuation of a cusp expansion depends only on the valuation at $r$ of its denominator. Here that valuation is $v_r(N)$, the same as at infinity, so the normalized newform has integral expansion. This proves the desired integrality. The same lemma for $F$ itself gives minimum valuation zero at **each** selected cusp.

## 2. The norm argument

Let $m_*$ be the first surviving index at infinity prime to $M$. If no such index existed, (2) already at infinity would give zero everywhere in the relevant sense. By (2) every surviving coefficient at each selected cusp has $n\ge m_*$. The $w$ translates belonging to this cusp in $\Gamma_0(N)\backslash\mathrm{SL}_2(\mathbf Z)$ have order at least $m_*/w$ in the standard parameter, since translation multiplies coefficients by roots of unity. Thus each selected cusp contributes at least $m_*$.

For completeness in the residual case take the product over all right coset representatives of $F|_2\gamma$. Work in one finite coefficient extension containing all the expansions and roots of unity. Normalize each factor by a scalar so that the minimum coefficient valuation is zero, possible by the bounded valuations in the same lemma. For selected cusps this costs no valuation. The product is a scalar multiple of the level-one norm of weight $2\psi(N)$, integral and nonzero after reduction, since the ring of power series in a common fractional parameter over the residue field is a domain. All unselected factors have nonnegative order. The level-one Sturm bound is $\psi(N)/6$ (Sturm, *On the congruence of modular forms*, 1987, Theorem 1). This proves (1). In characteristic zero use the same product and the valence formula without any normalization.

The common representation condition concerns actual local isomorphisms in characteristic zero. An isomorphism of residual representations alone does not justify replacing the Whittaker vectors in (3).
