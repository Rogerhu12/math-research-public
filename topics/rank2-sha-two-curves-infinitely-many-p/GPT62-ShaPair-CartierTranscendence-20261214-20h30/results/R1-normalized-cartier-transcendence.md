# R1 — Transcendence of the actual normalized Cartier chains at ordinary primes

2026-12-14. This is an obstruction theorem for the original fixed Bernoulli differentials, not the infinite-prime Sha theorem. It strengthens CartierPoleOrbit R1: no finite algebraic cover can rationalize a nonzero vector of the actual chain module, even if its degree, genus, ramification and polar support depend on p.

## 1. Input and theorem

Use the same original $E_1:y^2=x^3-x$, $t=-x/y$, $\omega=dx/(2y)$, and fixed Robert rows $f_d(z)=\sum_{n\ge2}A_{d,n}z^n$, $d=137,219$, as BernoulliNative R1 (85fc93d00d3bb2cdf7e13ab6965b222cabb84bd9). Put
$$V_{j,d}(t)=\sum_{n\ge2}A_{d,n}(B_n/n)^jz(t)^n,\qquad \eta_{j,d}=dV_{j,d}.$$
Use CartierBernoulli R1 (3c2bccea5ae5ee9a099b4a509ee12f7e46dc259e), §§2–4, which uses the original R32 local arithmetic input. For an eligible ordinary prime p and residue field k, a finite field, the actual $\eta_{j,d}$ are integral for $j\le r$, with $r=2$ unconditionally and $r=4$ if both original usual Q-primary groups are infinite. Their reductions are centered, i.e. their coefficients relative to $\bar\omega$ have constant term zero. The k-span
$$W_r=\langle(C-1)^a\bar\eta_{j,d}:1\le j\le r,\ 0\le a<j,\ d=137,219\rangle_k$$
is centered and has dimension $r(r+1)$ outside a fixed finite set, with $(C-1)^r W_r=0$. Centeredness of all these vectors also follows directly from the convergent S-chain of the cited R1 §3.

Let $\Phi$ denote the relative Frobenius, and $v:E_1^{(p)}=E_1\to E_1$ the Verschiebung, over $\mathbf F_p$. It is a separable isogeny of degree p. We use the same letter for its formal coordinate $v(t)$. Thus $[p](t)=v(t^p)$ and $v'(0)=\lambda\ne0$. Define the k-linear relative coefficient Cartier $C_0$ by selecting $c_{pn-1}$ from $\sum c_i t^i\,dt$. Write $C_0\bar\omega=h\bar\omega$, $h\in\mathbf F_p^\times$, and define
$$A(g\bar\omega)=g(v(t))\bar\omega,\qquad C=h^{-1}A^{-1}C_0.$$
These are exactly the operators of CartierBernoulli R1, with the notation of CartierPoleOrbit R1 §2.

**Theorem.** At every such place, each nonzero $F\in W_r\otimes_k\bar k$ has the following properties.

1. The infinite family $F,C_0F,C_0^2F,\ldots$ is linearly independent over $\bar k$. In particular the relative Cartier orbit is not contained in any finite-dimensional vector space.
2. $F/\bar\omega$ (equivalently $F/dt$) is transcendental over $\bar k(t)$ and hence over $\bar k(E_1)$. No rational differential on any finite algebraic cover of $E_1$ can give this formal germ. This holds with no bound on the cover or its polar divisor.
3. More generally, for any finite extension of k, any $F=g\bar\omega$ with $g\in k'[[t]]$ satisfying $(C-1)^sF=0$ for some fixed positive integer s, algebraicity of g over $\bar k(t)$ forces g to be constant. In fact the only such F with a finite-dimensional $C_0$-orbit are constant multiples of $\bar\omega$.

The higher-dimensional conclusion under G1 failure is about the actual twenty-dimensional W4; W2 already has the same transcendence property in dimension six without that failure assumption.

## 2. The formal composition automorphism has no periodic nonconstant function

For any finite extension $k'/k$, substitution by $v(t)$ gives an automorphism of $k'((t))$ fixing $k'$. No positive power of this automorphism is the identity. Indeed $v^N$ is the germ of the global isogeny $v^{\circ N}$ of degree $p^N$. Equality of its germ with the identity would imply equality of the two maps on the function field, because rational functions inject into the completion at O. Their degrees differ.

Suppose instead that a nonconstant $g\in k'[[t]]$ satisfies $g(v^{\circ N}(t))=g(t)$ for some $N>0$. Write $b=g-g(0)$ and $e=\operatorname{ord}_t b>0$. The field $k'((t))$ is a finite extension of $k'((b))$: more explicitly the complete local ring $k'[[t]]$ is free over $k'[[b]]$ on $1,t,\ldots,t^{e-1}$. To see this, subtract successively a multiple of $b^q t^i$ to kill the lowest remaining term $t^{eq+i}$ with $0\le i<e$; the process converges t-adically and has unique coefficients because these leading orders are distinct. Passing to fraction fields gives the assertion. No separability assumption on b is needed. The automorphism given by $v^{\circ N}$ fixes this smaller field, so belongs to a finite group (a finite extension of fields has at most its degree many automorphisms). Some positive power would be the identity, contrary to the preceding paragraph. Thus no nonconstant formal g over a finite field is periodic under A.

## 3. A finite relative Cartier orbit would force such periodicity

First, $C_0 A=A C_0$. This is the usual functoriality of Cartier for the separable pullback by v, defined over $\mathbf F_p$: $v^*(g\bar\omega)=\lambda A(g\bar\omega)$, and $\lambda$ is constant in $\mathbf F_p$. It also follows in a formal parameter from the Cartier identities on exact differentials and on $a(t^p)t^{p-1}dt$. Relative coefficient Cartier is obtained from semilinear Cartier by applying coefficient Frobenius; this latter operation commutes with substitution by a series over $\mathbf F_p$. In particular A commutes with C, and
$$(C_0-hA)^sF=h^sA^s(C-1)^sF=0.\tag{1}$$

Assume that a nonzero polynomial $P(T)\in\bar k[T]$ satisfies $P(C_0)F=0$. The coefficients of P and of the fixed vector F lie in a common finite field $k'$. All subsequent operators are $k'$-linear. Let $U=C_0$, $V=hA$. Since they commute, the polynomial identity
$$P(V)-P(U)=(V-U)Q(U,V)$$
is valid. Raise both sides after writing $P(V)=P(U)+(V-U)Q$ to the s-th power. Every term except the last contains a positive power of $P(U)$ and therefore kills F; the last contains $(V-U)^s$ and kills F by (1). Hence
$$P(hA)^s F=0.\tag{2}$$
The polynomial $P(hT)^s$ is nonzero since $h\ne0$. If its degree is zero it forces F=0. Otherwise (2) is a recurrence with nonzero leading coefficient and gives a finite-dimensional $k'$-space containing all $A^n F$, $n\ge0$. A finite-dimensional space over a finite field is finite as a set, so there exist $i<j$ with $A^iF=A^jF$. A is invertible on the complete local ring times $\bar\omega$, giving $A^{j-i}F=F$. Section 2 shows that $g=F/\bar\omega$ must be constant.

For a nonconstant g, no such polynomial P can exist. A finite linear relation among the $C_0^nF$ is exactly a nonzero such polynomial. This proves assertion 1 for nonzero centered vectors, and also the finite-dimensional statement in assertion 3. Conversely a constant multiple of $\bar\omega$ is a $C_0$ eigenvector and is fixed by C, so it is the precise exceptional space.

## 4. Algebraic germs have finite Cartier orbit

For completeness the needed implication is proved here by algebraic curves, without assuming any conjecture about reductions of formal series. Let $b(t)\in k'[[t]]$ be algebraic over $\bar k(t)$ with $k'$ finite. Enlarging $k'$ by a finite extension containing the coefficients of one algebraic equation, b is algebraic over $k'(t)$. Let $L=k'(t,b)$ embedded in $k'((t))$ (after the indicated extension). It is a one-variable function field with full constant field $k'$ and has a smooth projective model X over $k'$. The restricted t-adic place has value group $\mathbf Z$ and residue field $k'$, because it contains t of valuation one and its residue field embeds in $k'$. Its completion is $k'((t))$ and t is a uniformizer there.

The differential $\beta=b\,dt$ is rational on X. The absolute semilinear Cartier $\mathcal C$ of X is given in the Laurent expansion at a smooth closed point of uniformizer u by
$$\mathcal C\Big(\sum a_i u^i\,du\Big)=\sum a_{pn-1}^{1/p}u^{n-1}\,du.$$
This identity is valid also at poles; it follows from the separating-variable definition of Cartier (take the $u^{p-1}du$ component in the p-basis decomposition, and take p-th roots of its coefficient). The residue fields at closed points are finite, hence perfect. In particular Cartier neither creates a pole at a regular point nor increases any pole order: for an input pole of order at most D, the output has order at most $\lfloor(D-1)/p\rfloor+1\le D$. Thus with $D_\beta$ the effective polar divisor of $\beta$, all $\mathcal C^n\beta$ belong to the one fixed Riemann–Roch space $H^0(X,\Omega_X^1(D_\beta))$. It is finite-dimensional over the finite field $k'$ and consequently a finite set. At the t-adic place these absolute Cartier iterates have precisely the indicated formal coefficient-selection expansions.

Let $\varphi$ be the coefficientwise p-Frobenius on $k'((t))dt$, fixing t and dt. Then $C_0=\varphi\mathcal C$ on the Laurent expansions at this place, and the two operations commute there. The map $\varphi$ has finite order on coefficients. Hence all $C_0^n(b\,dt)$ lie in the finite union of its translates of the finite set just described. In particular there is a nonzero annihilating polynomial in $C_0$ with coefficients in $k'$. This argument proves only the necessary implication from algebraicity; no converse or height bound is assumed.

Apply it with $b=F/dt=g(\bar\omega/dt)$. The invariant coefficient $\bar\omega/dt$ is an algebraic unit at O (the actual rational invariant differential in the algebraic parameter t). Algebraicity of g is therefore equivalent to that of b. Section 3 now forces g to be constant. For a nonzero centered vector this is impossible. Since $\bar k(E_1)/\bar k(t)$ is finite, transcendence over one is equivalent to transcendence over the other. A rational differential on any finite cover, when expanded using the given formal branch, has quotient by the pulled-back invariant differential algebraic over the original function field. It cannot realize F; this statement includes all covers for which the pullback invariant differential is nonzero and a branch in the stated native Laurent field is specified. A purely inseparable cover with zero pullback of the invariant differential cannot be used to identify F with such a quotient; any actual realization of the coefficient as an algebraic Laurent series is already excluded. This proves assertions 2–3.

## 5. Application and global scope audit

Apply (1) with $s=r$ to the actual centered $W_r$ in §1; the exact simultaneous chain independence is inherited from CartierBernoulli R1 §4. Any nonzero constant combination of its basis vectors is nonzero centered, hence transcendental by §§2–4. In particular the four actual high rows are independent modulo the vector space of algebraic differentials, over the algebraic closure of the residue field. Unlike CartierPoleOrbit R1, this does not merely demand poles on a p-divisible orbit: it rules out every algebraic realization, even those with such orbits. The argument is local at each eligible p but works for all of them with exactly the original chain input.

It is not a proof of G1. The arithmetic assumption gives integral native germs and the normalized chain, not algebraicity of those germs. In fact the identical obstruction applies to the already unconditional low rows j=1,2. Thus a proposed argument claiming that integrality and finite normalized Cartier dimension alone imply algebraicity is false for the actual lower rows; this is not just an abstract toy counterexample. Likewise finite normalized Cartier dimension is not a finite *relative* Cartier p-kernel. The two operators differ by inverse Verschiebung substitution, an infinite-order automorphism. This explains why the previous rational-realization route cannot be closed by allowing larger finite algebraic covers, or by applying Christol directly to the normalized chains. A genuinely new arithmetic bridge distinguishing high from low, or the original cross-prime nonvanishing, is still required. No new successful research p, and no G2 statement, follows from this theorem.

Sources: original R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f); BernoulliNative R1 (85fc93d00d3bb2cdf7e13ab6965b222cabb84bd9); CartierBernoulli R1 (3c2bccea5ae5ee9a099b4a509ee12f7e46dc259e); CartierPoleOrbit R1 (1b49e1f61722a2b1e291ae746f4a1ff87e239abe). The actual local arithmetic comparison is inherited; the algebraic-germ obstruction proof above does not use an external nonvanishing assertion.
