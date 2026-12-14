# R4444 — Every pair of inert Hecke operators separates the two cubic Hida tangents under weak p-adic Schanuel

**状态：已证明（以文内明确引用的弱p-adic Schanuel独立性断言为输入的推论；该外部依赖单列）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-every-pair-of-inert-hecke-operators-separates-the-two-cubic-hida-tangents-under-weak-p-adic-schanuel.md)。以下保留全部证明正文。

# Every pair of inert Hecke operators separates the two cubic Hida tangents under weak p-adic Schanuel

Let $K=\mathbf Q(\sqrt{-3})$. For $q=19,37$, let $g_{q,+}(s)$ and $g_{q,-}(s)$ be the two ordinary Hida refinements of the normalized weight-one cubic ring-class theta series for $H_q=K(\sqrt[3]q)$, in weight $1+s$. Fix a good inert study prime $p$ in the range of the [eleven-operator result](../notes/2026-12-14-eleven-fixed-inert-hecke-operators-separate-the-two-genuine-cubic-hida-tangents-at-every-large-inert-study-prime.md). For a good inert rational prime $\ell$ outside $3,19,37,p$, put
$$
 d_{q,\ell}=\left.\frac12\frac{d}{ds}
 (a_\ell(g_{q,+}(s))-a_\ell(g_{q,-}(s)))\right|_{s=0}.
$$
Assume the algebraic independence of rationally independent $p$-adic logarithms of algebraic numbers, as stated in the December 11, 2026 preprint cited below. Then **each $d_{q,\ell}$ is nonzero and every two distinct such primes give an invertible two-by-two matrix** $(d_{q,\ell})$. On $\ell\equiv1\bmod 19\cdot37$ these conclusions apply with the same entries up to row signs to the original one-sided cubic series. The assertions are in characteristic zero.

### Identifying the determinant polynomial

Embed the two real radicals in $\mathbf Q_p$ and use the resulting common embedding of $H_{19}H_{37}$ in $\overline{\mathbf Q}_p$. For each $q$ let $\sigma_q$ generate $\operatorname{Gal}(H_q/K)$, and choose a non-torsion norm-one unit $u_q$ in $F_q=\mathbf Q(\sqrt[3]q)$. Write
$$
 A_q=\log_p u_q,\qquad B_q=\log_p(\sigma_q u_q/\sigma_q^2u_q).
$$
For each $\ell$ choose $t$ whose ideal in $F_q$ is the $h_q$th power of its degree-one prime at $\ell$, for a fixed exponent $h_q$ of the class group. Set $x=t^3/N_{F_q/\mathbf Q}t$, $y=\sigma_q x/\sigma_q^2x$, $X_{q,\ell}=\log_p x$, $Y_{q,\ell}=\log_p y$.

By the normalized formula of Darmon–Lauder–Rotger, Theorem 2.3(b), in the preceding note's real and anti-invariant coordinates, there is a constant $\kappa_{q,p}\ne0$ independent of $\ell$ such that
$$
 d_{q,\ell}=\kappa_{q,p}(A_qY_{q,\ell}-B_qX_{q,\ell}).                 \tag{1}
$$
Indeed the sum and difference of the two cubic projected logs are $3\log_p z$ and $\pm(\omega-\omega^2)\log_p(\sigma_q z/\sigma_q^2z)$ for a norm-one $z\in F_q^\times$, where $\omega$ is a primitive cube root of unity. The denominator of the alternating DLR formula is the difference of the two projected unit logs, hence a nonzero multiple of $B_q$. The normalization of $t$ contributes $1/(3h_q)$, and the chosen reflections in both the auxiliary and the study Frobenius positions give a common factor. In particular (1) keeps the same row factor at both primes. Changing a generator $t$ by a unit adds a rational multiple of the unit vector in these coordinates and leaves the alternating form unchanged.

For any finite set of these primes, the four unit logs and all $X_{q,\ell},Y_{q,\ell}$ are rationally linearly independent. To see this, clear exponents in a putative relation. Every argument is a unit at $p$. A product in the kernel of the local logarithm is therefore a root of unity, and its finite-place divisors vanish. The fields $H_{19},H_{37}$ intersect in $K$ by their distinct cubic ramification. Over the prime of $K$ at $\ell$ each cubic extension splits completely, since the Frobenius of $\ell$ over $\mathbf Q$ is a reflection. Thus the valuations in the compositum form a $3$ by $3$ array. On the three coordinates belonging to one field, the divisor vectors of $x,y$ are, up to a common reordering and a sign, $h_q(2,-1,-1)$ and $h_q(0,3,-3)$. The contributions of the two fields depend on separate coordinates and have sum zero in each. A zero array forces each of its two contributions to vanish identically. This kills the four exponents at each $\ell$. For the unit factors, an equality modulo torsion between the fields descends after taking a power to a unit of $K$, hence to a root of unity. Within each pair, complex conjugation fixes $u_q$ and inverts $\sigma_q u_q/\sigma_q^2u_q$. Both have infinite order, since torsion of the latter would force a power of $u_q$ into $F_q\cap K=\mathbf Q$. This proves the independence.

Apply Theorem 1.1 of *The conjectures of Leopoldt and Gross–Kuz’min* at this fixed $p$ and embedding. The four unit logarithms and the private logarithms for the chosen primes are algebraically independent over the algebraic numbers in $\mathbf C_p$. For a single entry, the formal polynomial $A_qY_{q,\ell}-B_qX_{q,\ell}$ is nonzero. For distinct primes $\ell,m$, after stripping the two nonzero row factors, the determinant is
$$
 (A_{19}Y_{19,\ell}-B_{19}X_{19,\ell})(A_{37}Y_{37,m}-B_{37}X_{37,m})
 -(A_{19}Y_{19,m}-B_{19}X_{19,m})(A_{37}Y_{37,\ell}-B_{37}X_{37,\ell}).
$$
The coefficient of $Y_{19,\ell}Y_{37,m}$ is $A_{19}A_{37}$, and the opposite product uses different prime variables. Algebraic independence therefore proves the asserted nonvanishing. More generally, over the field generated by algebraic numbers and the four unit logs, all the **row-normalized** quantities $d_{q,\ell}/\kappa_{q,p}$ for a finite array are algebraically independent. After adjoining the $X_{q,\ell}$, formula (1) is a separate invertible affine change in each remaining variable $Y_{q,\ell}$. This statement requires neither a uniform bound on valuations nor an identification of constants between different study primes.

### Scope of the external input and of the conclusion

The external premise here is a qualitative theorem stated for each fixed prime and algebraic embedding. The December 12 independent verification report lists the challenge `PadicLogarithms` as passing its designated checks and displays the statement `algebraicIndependent_logarithms` over the algebraic closure of $\mathbf Q$ in $\mathbf C_p$. The report distinguishes kernel and comparator checks on formal statements from matching the statements to every assertion in a manuscript. This note supplies the arithmetic reduction to the displayed independence assertion. The unconditional eleven-column argument remains available separately.

The original norm-centered Fermat period uses the derivative of the **average** of the two refinements. Formula (1) concerns their half-difference. In the original projected pairing the undeformed source has zero mass. Exhibiting these independent difference derivatives neither bounds the valuation of the average period nor proves finiteness of the usual primary group.

[DLR, Theorem 2.3(b)](https://web.mat.upc.edu/victor.rotger/docs/DLR4.pdf) · [OpenAI, *The conjectures of Leopoldt and Gross–Kuz’min*, Theorem 1.1, December 11 release](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/paper.pdf) · [Andrew Sutherland, independent verification report, PadicLogarithms](https://math.mit.edu/~drew/leopoldt/).
