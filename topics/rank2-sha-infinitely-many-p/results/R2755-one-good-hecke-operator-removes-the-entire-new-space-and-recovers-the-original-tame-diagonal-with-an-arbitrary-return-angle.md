# R2755 — One good Hecke operator removes the entire new space and recovers the original tame diagonal with an arbitrary return angle

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-good-hecke-operator-removes-the-entire-new-space-and-recovers-the-original-tame-diagonal-with-an-arbitrary-return-angle.md)。以下保留全部证明正文。

# One good Hecke operator removes the entire new space and recovers the original tame diagonal with an arbitrary return angle

Use the strong $q$-level and fixed old level $N$ of [the two traces of the logarithmic form](../notes/2026-12-12-the-two-old-traces-of-the-actual-tame-logarithmic-form-and-the-original-diagonal-as-its-entire-old-trace.md). Write $F=F_q$, $f=f^*$, $a=a_q(E_{2025})$, $d=\ell_q(Q_q)$, $i(f)=f$ and $j(f)=qf(qz)$. Take $q\equiv1\bmod N$ above the fixed old Sturm bound, and $m=t^h\mid q-1$ at a sufficiently large study prime. No level-raising condition on the old spectrum is needed.

For every prescribed angle $w\in\mathbf Z/m$ there is a positive-density set of strong good primes $s$ with $\ell_q(\pi_s/\bar\pi_s)=w$ such that
$$
 \boxed{\quad (T_s-(1+q^2))F=d\big(a\, i(f)-(q+1)\,j(f)\big)
                    \quad\bmod m .\quad}                          \tag{1}
$$
In fact this same good Hecke operator is zero modulo $m$ on the whole characteristic-zero $q$-new lattice, and is given on the entire weight-two space, integrally, by the degeneracy formula below. The formula applies to the reduction of $F$ even if the old and new lattices have a congruence. For $0<n<q$ and $s>q$, it gives in particular
$$
       a_{sn}(F)-(1+q^2)a_n(F)=d\,a\,a_n(f)\pmod m.              \tag{2}
$$
The right side of (1) has content exactly that of $d$: if $a$ is not a unit, the coefficient at $q$ of $a i(f)-(q+1)j(f)$ is $a^2-q(q+1)$ and is a unit. Here $a_1(f)=1$, $a_q(f)=a$ and $q=1\bmod t$. Thus a single good operator acting on the actual form gives the entire original diagonal to the indicated depth in every case.

## A trace identity on the complete characteristic-zero space

Put $e=(i,j)$ and write $e^*$ for the column of the two unnormalized traces to old level. With $T=T_q$ at old level one has
$$
           e^*e=C=\begin{pmatrix}q+1&T\\ T&q+1\end{pmatrix}.
$$
For an element $b$ of the absolute Galois group write $\mathcal T(b)$ for the operator acting by the trace of $b$ on each weight-two eigenpacket, including its old degeneracies. At $q$ choose any arithmetic Frobenius lift $g$ inside a local decomposition group. For every $\tau$ in its inertia group,
$$
       \mathcal T(g^2\tau)-(1+q^2)
                     =-e\operatorname{adj}(C)e^*.                 \tag{3}
$$
Indeed on both old degeneracies the Galois representation is unramified and has determinant $q$ at $g$, since all old characters are one at $q$. Its trace at $g^2$ is $T^2-2q$. Subtracting $1+q^2$ gives $T^2-(q+1)^2$, which is the right side on the old space. On any $q$-new packet, in the arithmetic normalization, the semisimple local Frobenius eigenvalues are $b_q,qb_q$, where $b_q^2=1$. Inertia acts unipotently on the same local flag. Hence the trace at $g^2\tau$ is always $1+q^2$. Both degeneracy traces are zero there. This proves (3) by the characteristic-zero old and new decomposition, using [local compatibility](https://doi.org/10.24033/asens.1512). The right side preserves the integral lattice. No division by the determinant of $C$ is involved.

The good-prime replacement works on the whole lattice at once. Use all eigenforms of this one finite-dimensional space, stable Galois lattices, and precision high enough to absorb the index between an eigenbasis lattice with its degeneracies and an integral modular-form lattice. The good Hecke operator for any Frobenius conjugate to $g^2\tau$ in this finite quotient then equals $\mathcal T(g^2\tau)$ on the integral lattice modulo $m$. Weight-two cusp forms lift over the good reduction at $t$, as in [the good-prime realization](../notes/2026-12-12-the-original-tame-self-pairing-as-a-good-prime-hecke-coefficient-of-a-weight-two-form-at-every-depth.md). Finally $e^*F=(0,d f)$ and $Tf=af$, so (3) gives (1).

At the chosen split place of $K$ above $q$ the local decomposition group fixes $K$. Include the $720$-ray and $\mu_N$; $g^2\tau$ restricts trivially to them by the strong ray and $q\equiv1\bmod N$. Include also the marked split ray quotient at $q$. Its angle for a prime generator $\pi_s$ is the ratio of its two split components, up to a fixed inversion according to reciprocity convention. Local inertia at the chosen component maps onto the full order-$m$ quotient, since units at just that component give every residue and the six global units have order prime to $t$. One can therefore choose $\tau$ to obtain $w$. At every step Chebotarev over $K$ and a choice of prolongation give positive-density marked degree-one primes. The determinant also gives $s\equiv q^2\bmod m$. Since $s>q$ can be imposed, (2) follows from the usual Fourier coefficient of $T_s$.

## All powers with no division in the residue ring

Define $U_{-1}=0$, $U_0=1$ and $U_{j+1}=aU_j-U_{j-1}$. These are the second-kind Chebyshev polynomials evaluated at $a/2$. For a good prime whose prescribed local Galois image comes from $g^j\tau$, at sufficient finite precision as above, the first Fourier coefficient of the corresponding Hecke translate is
$$
 \begin{split}
      a_s(F)&=a d\, U_{k-1}^{\,2} &&(j=2k,\ k\ge1),\\
      a_s(F)&=d\,(U_k^{\,2}+U_{k-1}^{\,2})&&(j=2k+1,\ k\ge0)
 \end{split}                                                       \tag{4}
$$
modulo $m$. In each case the return angle at $q$ can again be prescribed arbitrarily.

For a proof let $P_j(X,Q)$ be the trace of the $j$th power of a two-by-two matrix of trace $X$ and determinant $Q$. It satisfies $P_0=2,P_1=X,P_{j+1}=XP_j-QP_{j-1}$. For even $j=2k$ subtract the scalar $1+q^{2k}$ on the full modular space. On the old part the remaining polynomial is divisible integrally by $X^2-(1+q)^2$, since it vanishes at $X=\pm(1+q)$. On the new part it is zero exactly. Thus the operator equals (3), with its right side multiplied by the polynomial quotient on the old output. At $q=1$ that quotient specializes to $U_{k-1}(X/2)^2$ in the usual Chebyshev notation: substitute $X=u+u^{-1}$ and use $P_{2k}(X,1)-2=(u^k-u^{-k})^2$. Taking the coefficient at one in (1) gives the even formula, including at $a=\pm2\bmod t$.

For odd $j=2k+1$ subtract $L_k\mathcal T(g)$, where $L_k=(1+q^{2k+1})/(1+q)$ is an integer polynomial in $q$. This kills the new space exactly, since $b_q^{2k+1}=b_q$. The old polynomial is $P_{2k+1}(X,q)-L_kX$, again divisible over $\mathbf Z[q,X]$ by $X^2-(1+q)^2$. Its quotient at $q=1$ is $U_k(X/2)U_{k-1}(X/2)$ by the same substitution. The good-prime realization gives $a_1(\mathcal T(g)F)=d$ from $a_1(W_qF)=0$. Since $L_k=1\bmod m$, the result is $d(1+aU_kU_{k-1})$. The recurrence gives $U_k^2+U_{k-1}^2-aU_kU_{k-1}=1$, proving (4). In particular these calculations do not require either division by $a^2-4$ in $R$ or a lift of an eigenbasis with an integral old and new splitting.

For the levels of [the simultaneous regular specialization](../notes/2026-12-12-the-original-coefficient-in-an-integrally-split-old-summand-avoiding-level-raising-for-every-old-eigenform.md), one may set $d=c(t)$ and require $a$ to be a unit as well: excluding trace zero on this additional CM factor adds at most two forbidden elements in the counting argument. Then the first coefficient in (1) reads $a\,c(t)$ at the good prime $s$. The full output of (1) supplies the same fixed old form on all Fourier indices. This gives a good-prime test of the original coefficient and still requires nonvanishing on the specified Frobenius classes to prove infinitely many successful study primes.
