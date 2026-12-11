# R1. Mutually integral prime blocks for the bounded lifts, with a joint split-denominator sieve

**Proved intermediate result, not G1/G2.** Use the *same* smooth rational lifts \(W_{d,p}\), for \(d=137,219\), of GPT62-ShaPair-e641b90c-20261212 [R2](../../GPT62-ShaPair-e641b90c-20261212/results/R2-smooth-shift-lift.md). No new angular weight or local comparison is substituted.

For every integer \(k\ge2\) and real \(\epsilon>0\), there exist \(k\) disjoint positive-density sets of inert primes \(\mathcal P_1,\ldots,\mathcal P_k\), such that for every sufficiently large \(X\), any choice
\[
p_j\in\mathcal P_j\cap[X,21X/20]\quad(1\le j\le k)
\]
has the following properties:
1. All the \(W_{137,p_j}\) are nonzero and uniformly bounded, with \(v_2(W_{137,p_j})=4\). The 219 lifts have the same uniform bound.
2. Every individual rational summand in either row at \(p_i\) is integral at **every** \(p_j\). More strongly, the displayed Gaussian denominators themselves and the rational row denominators are units at all these primes.
3. One positive integer \(D\), prime to \(\prod_j p_j\), clears the denominators of **all individual summands** of both complete rows on this block, and \(\log D\le\epsilon X^2\). The same bound (without the coprimality assertion for additional primes) holds on the union of the \(k\) families in the interval.

Consequently there are blocks of unbounded cardinality with one common clearing integer, prime to all the study primes, and \(\log D=o(X^2)\). The modulus and the densities are allowed to change with \(k,\epsilon\); no uniform density in that limit is asserted. This improves the full denominator budget for the bounded smooth lift, not the different R662 meromorphic lift with its stronger linear-order budget.

## 1. Inputs and the exact local obstruction

Keep R664--665 of Astra-ShaPair-053b0974-20261205 and R2 cited above. For a study prime \(p\), let \(B_a=G(s_a,t_a)\) be the primary norm-\(p\) representatives, \(A_a=N(s_a)\), \(B'_a=N(t_a)\), so \(A_a+B'_a=p\), \(A_a\equiv2\pmod4\), \(B'_a\) odd. For \(a\ne c\) put \(U=s_a\bar s_c+t_a\bar t_c\) and let \(V\) be the other Gaussian coordinate of their quaternion product. Thus
\[
N(U)+N(V)=p^2,\quad |U|\le p.
\]
The original lift is
\[
W_{d,p}=\operatorname{Im}\sum_{a\ne c}H_d(a,c)
\frac{-(s_a\bar s_c+3t_a\bar t_c)}
{(A_a+3B'_a)(U+2p)}.
\]
The weights \(H_d\) are the original fixed integer colors of R665. The displayed denominators are \(p\)-units by R2. Also R2 gives a fixed finite Galois extension \(F/\mathbf Q\) and a conjugacy class therein giving a positive-density inert set \(\mathcal C\) with \(v_2(W_{137,p})=4\). We enlarge its finite exclusions as needed.

Let \(p,q\) be **distinct** inert study primes in \([X,21X/20]\). Suppose there are inert auxiliary primes \(r,s>3\), distinct from \(p,q\), with
\[
v_r(p-q)=1,\qquad v_s(3p-2q)=1,\qquad v_s(2q-p)=0. \tag{1}
\]
We prove that \(q\) divides none of the displayed denominators for \(p\).

If \(q\mid A_a+3B'_a\), write \(A_a+3B'_a=mq\). Since the left side is odd and between \(p\) and \(3p\), \(m=1\) or \(3\). In the first case \(B'_a=(q-p)/2\), in the second \(A_a=3(p-q)/2\). Either is impossible because it is a Gaussian norm with \(r\)-valuation one, whereas every nonzero Gaussian norm has even valuation at an inert prime. Negative values are also impossible.

If \(q\mid U+2p\) in \(\mathbf Z[i]\), write \(U+2p=qC\). With \(t=p/q\in[20/21,21/20]\) we have \(|C-2t|\le t\). The only Gaussian integers in this union of disks are
\[
C=1,2,3,2+i,2-i.
\]
Indeed the real coordinate is an integer between \(t\) and \(3t\), hence lies in \(\{1,2,3\}\); the imaginary coordinate lies in \(\{0,\pm1\}\). If the latter is nonzero, either endpoint real coordinate gives squared distance at least \(1+(9/10)^2>(21/20)^2\). The norm identity gives the following possible values of \(N(V)\):
\[
\begin{array}{c|c}
C&N(V)=p^2-N(qC-2p)\\\hline
1 &(q-p)(3p-q)\\
2 &(3p-2q)(2q-p)\\
3 &3(p-q)(3q-p)\\
2\pm i &(p-q)(5q-3p).
\end{array}
\]
In rows 1,3, and \(2\pm i\), \(v_r(p-q)=1\) and the other factors are \(r\)-units, since \(p=q\bmod r\), \(r>3\) and \(p\) is a unit. In row 2 use the two \(s\)-conditions in (1). All contradict the even inert valuation of a Gaussian norm. Inertness of \(q\) also implies \(q\mid N(U+2p)\) if and only if \(q\mid U+2p\). This proves the asserted exclusion for rational denominators as well.

## 2. Simultaneous mutual exclusion, with logarithmically many auxiliary primes

Take \(h=\lceil\log_2 k\rceil\) and assign the \(k\) labels distinct binary words of length \(h\). For each bit choose three distinct inert primes \(r_l,s_l,t_l>3\), all outside the ramification set of \(F\), and disjoint from any other finite auxiliary set specified below. There is no requirement on their relative sizes. In the class for a label with bit \(b\) prescribe
\[
\begin{array}{c|cc}
\text{modulus}&b=0&b=1\\\hline
r_l^2&1&1+r_l\\
s_l^2&1&(3+s_l)/2\\
t_l^2&(3+t_l)/2&1 .
\end{array}
\]
The fractions mean multiplication by the inverse of 2 modulo the indicated square; every residue is a unit. For two different labels use a bit where they differ. The first row forces \(v_{r_l}(p-q)=1\). For the ordered pair with first bit 0 and second bit 1, the second row gives \(3p-2q\equiv-s_l\pmod{s_l^2}\), \(2q-p\equiv2\pmod{s_l}\); for the reverse pair the third row does the same at \(t_l\). Thus (1) holds in both orders. Part 1 proves mutual integrality whenever the selected study primes lie in the same indicated short interval.

We may freely add a *common* residue class \(1\bmod\prod_{r\in R}r^2\) for any finite set \(R\) of further inert primes outside the ramification set of \(F\). By CRT the congruences in each label specify one unit class modulo the product \(M\) of the auxiliary prime squares. The finite cyclotomic extension \(\mathbf Q(\zeta_M)\) and \(F\) are linearly disjoint: their intersection is unramified at every finite prime (the ramification supports are disjoint), hence is \(\mathbf Q\) by the discriminant bound, and both fields are Galois. Chebotarev's prime number theorem in the compositum therefore gives a positive-density set \(\mathcal P_j\) in \(\mathcal C\) for each prescribed residue. In particular for each fixed choice of auxiliaries its count in \([X,21X/20]\) is asymptotic to a positive constant times \(X/\log X\). The classes of distinct labels are disjoint. This proves that the local exclusions are compatible with the nonzero dyadic calibration, and not merely with some finite list of study primes.

## 3. Joint full denominator bound on a common progression

We now choose the common set \(R\) in Part 2. Write \(D_{\rm row}\) for the lcm of all \(A_a+3B'_a\) for every prime and row in the indicated block; its logarithm is \(O(X)\), since all the factors are positive integers at most \(4X\). Write \(D_{\rm shift}\) for the lcm of all \(N(U+2p)\) over these same primes and pairs. The product \(D_{\rm row}D_{\rm shift}\) clears the rational denominators of every weighted summand, by multiplying the Gaussian reciprocal by its conjugate. For the selected tuple both lcms are prime to the study primes, by Part 1, Part 2 and the individual \(p\)-unit property.

We bound \(D_{\rm shift}\) simultaneously for **all** inert \(p\in[X,21X/20]\) with \(p=1\bmod\prod_{r\in R}r^2\). Fix \(L>1\) for now, and set \(Y=11X^2\); all shifted norms are nonzero and at most \(Y\). Prime powers with exponent at least two contribute at most \(\sum_{j\ge2}\vartheta(Y^{1/j})=O(X\log X)\) to the logarithm. Prime divisors \(q\le X^2/L\) contribute \(O(X^2/L)\) at exponent one. A prime \(q>X^2/L\) thus occurs only with exponent one for sufficiently large \(X\). We need only count those for which
\[
N(w)=m q,\qquad w=U+2p,\qquad 1\le m\le11L,\qquad
p^2-N(w-2p)=N(V). \tag{2}
\]
For large \(X\), \(q>m\) and such a \(q\) must be split, since an inert prime cannot occur to exponent one in a Gaussian norm. Unique factorization gives \(w=\delta\pi\), where \(N(\delta)=m\) and \(\pi\) is a Gaussian prime element of norm \(q\). For fixed \(L\) there are finitely many possible \(\delta\) independent of \(X\) and \(p\).

Take any inert \(r> \max(3,11L)\) outside the ramification set of \(F\), and take \(X\) large so \(q,p\ne r\). In (2) \(w\) is an \(r\)-unit. The equation
\[
p^2-N(w-2p)=0\bmod r
\]
has \(r+1\) solutions in \(\mathbf F_{r^2}\) by norm surjectivity; none is zero since \(r>3\). Each has \(r^2\) lifts modulo \(r^2\) in \(\mathcal O=\mathbf Z[i]\). Of these precisely \(r\) still satisfy the equation modulo \(r^2\): the derivative of the norm at the nonzero element \(w-2p\) is the nonzero trace linear functional, so one affine linear condition on the two lift coordinates. The remaining \(r^2-r\) lifts give odd valuation one, prohibited by the second norm in (2). The forbidden fraction among all unit classes of \(\mathcal O/r^2\mathcal O\) is therefore exactly
\[
\frac{(r+1)(r^2-r)}{(r^2-1)r^2}=\frac1r.
\]
If \(p\equiv1\bmod r^2\), the forbidden set is independent of \(p\). Multiplication by any of the fixed \(\delta\) permutes unit classes (as \(r>11L\)). Thus it excludes the same fraction of the possible residue classes of \(\pi\).

For a fixed finite set \(R\) of these primes, use CRT and the prime number theorem in the fixed ray class group of \(\mathbf Q(i)\) of modulus \((\prod_{r\in R}r^2)\). This follows also from the prime ideal Chebotarev theorem in the ray class field and the class-number-one description of this ray class group as \((\mathcal O/M_0)^\times/\{\pm1,\pm i\}\), where \(M_0=\prod_{r\in R}r^2\). Counting **all** four unit associates of Gaussian prime elements makes the individual unit residue classes equidistributed: units have distinct residues, and each prime ideal in the corresponding ray class has exactly one generator in the specified unit residue class. Prime ideals of residue degree two have \(O(\sqrt Y)\) norms up to \(Y\) and can be omitted. For each fixed \(\delta\) the number of candidate Gaussian prime elements of rational prime norm at most \(Y\) is consequently bounded by
\[
4\operatorname{Li}(Y)\prod_{r\in R}(1-1/r)+o_R(Y/\log Y).
\]
This counts a **single union** over every study \(p\) in the progression because the forbidden classes were independent of \(p\). Summing over the finite \(\delta\)'s overcounts the large rational prime divisors, which is harmless for an upper bound. Multiplying by \(\log Y\) and adding the earlier small-prime contributions gives
\[
\limsup_{X\to\infty}X^{-2}\log(D_{\rm row}D_{\rm shift})
 \le C/L+C_L\prod_{r\in R}(1-1/r) \tag{3}
\]
with \(C\) absolute, \(C_L\) finite and independent of \(R\). This uses only fixed-modulus prime number theorems, not a uniform error in growing moduli. Choose \(L\) first so that the first term is less than \(\epsilon/3\); then use divergence of the reciprocal sum of inert primes to choose a finite \(R\) so the second term is less than \(\epsilon/3\). Choose the bit auxiliaries outside this \(R\). For all sufficiently large \(X\), (3) yields the required bound. The selected tuple lcms divide the union lcms, so this proves the theorem.

Taking \(k=j\), \(\epsilon=1/j\) and then \(X_j\) sufficiently large and increasing proves the stated unbounded-block assertion, with no assumption on simultaneous prime values of polynomials. In particular the individual full denominator of the smooth kernel is \(e^{o(p^2)}\) as well (apply the same finite-sieve argument for a single \(p\): for fixed \(R\) there are finitely many unit residues of \(p\); the prime number theorem error is uniform among them).

## 4. Arithmetic scope

If G1 fails, all sufficiently large selected primes have \(W_{d,p_j}=0\bmod p_j\) by the original congruence and the sufficient unit test, so \(p_j\mid D W_{d,p_j}\) as an actual integer with one common \(D\) coprime to every \(p_j\). The \(137\) numerators are nonzero by the same original dyadic calibration. This eliminates cross-study denominators in such blocks; it does **not** prove that the individual numerators agree, or furnish one small nonzero integer divisible by all study primes. The archimedean bound on each numerator is \(O(D)\), and the quadratic-order estimate in (3) is still much too large to derive a contradiction. In particular the statement is not a proof of an infinite set of successful primes. The all-depth product R670 is a different stronger interface for nonunit witnesses and is not asserted to be controlled by these mod-\(p\) lifts.
