# R57.382. A simultaneous cyclotomic lift of the original pure and second mixed digits with exponential common denominators

For the two original curves, the characteristic-zero sequences of fixed analytic germs in R305 and in the direct pure expansion R379 have superexponential common denominators. The following arithmetic sequences realize the same designated reductions with exponential common denominators and exponential house. The construction uses one finite group algebra throughout each full interval of indices, independently of the old marks. It uses ordinary finite geometric sums and a single common multiplier. The coefficient algebra has rank $O_h(B^2/\log B)$ on an interval starting at $B$; no extension of that degree is required for the outputs. It does not take residues of the original coefficient, of the inverse elliptic integral, or of its logarithmic coefficients to define the lift. The resulting sequence has block-dependent arithmetic data. No holonomicity or cross-prime nonvanishing follows from its height estimate.

Use the fixed old germs and the branch of R305. Write
$$
 s=w^4,\quad D=d^2,\quad\Delta=1-Ds,\qquad
 F(s)=\sum_{j\ge0}\frac{\binom{2j}{j}(D/4)^j}{4j+1}s^j,\qquad
 Z(s)=-\sum_{j\ge0}\frac{\binom{2j}{j}(D/4)^j}{4j-1}s^j .
$$
Here $d=137,219$. Let $K_0$ be a common fixed number field of definition of the old germs. Fix a precision $h\ge1$, for instance $h=4$. There exist fixed sequences $U_{d,n}^{(h)},V_{d,n}^{(h)}$ in $K_0$ such that, at every sufficiently large good inert prime $p=4n-1$,
$$
 U_{d,n}^{(h)}\equiv [z^{p-1}] B_-(z)\pmod {p^h},\qquad
 V_{d,n}^{(h)}\equiv S_{d,n}\pmod {p^h}.
 \tag{1}
$$
The latter reduction at precision one is $2K_{2p,3}$ with all the original marks, by R305. We claim no higher-precision comparison of $S_{d,n}$ with that mixed coefficient. The least rational common denominator of all the outputs with $n\le N$ is at most $\exp(C_h N)$; at every complex embedding each output has absolute value at most $\exp(C_h n)$.

**One coefficient algebra for an interval.** Begin with $B=16$, then take $B'=\lceil5B/4\rceil$ as the next endpoint. For $B\le n<B'$ use $J=2B'$, and take all primes of the form $4n-1$ in the interval, a set $\mathcal P$. If empty set all outputs there to zero. Otherwise put
$$
 \mathcal A(X)=\prod_{p\in\mathcal P}\Phi_p(X)^h,\qquad
 M=\mathcal A(1)=\prod_{p\in\mathcal P}p^h,\qquad R=\mathbf Z[X]/(\mathcal A).
$$
Then $\log M=O_h(B)$ and $D_R=\deg\mathcal A=O_h(B^2/\log B)$ by the elementary prime-counting upper bound. The ring is free of rank $D_R$ and evaluation at one gives an augmentation to $\mathbf Z/M$. For $(a,M)=1$ the polynomial $[a]_X=(1-X^a)/(1-X)$ is a unit in $R$. Indeed multiplication by it has determinant one: at the nontrivial $p$-th roots the numerator and denominator have the same product by permutation, and each root has multiplicity $h$. Equivalently apply the resultant formula. All numbers $4j+1$ for $1\le j\le J$ are coprime to $M$, because any multiple of a study prime congruent to one modulo four is at least $3p>4J+1$. The use of $\Phi_p^h$, not just $\Phi_p$, is needed for the full precision at one.

Deform only the elliptic logarithm:
$$
   {\cal F}(s)=1+\sum_{j=1}^J \binom{2j}{j}(D/4)^j[4j+1]_X^{-1}s^j .
 \tag{2}
$$
All formal inversions and logarithms below use this constant-one series in the truncated ring through degree $J$. The auxiliary ring and the replacement of $1/(4j+1)$ in (2) work simultaneously for both curves.

**The common multiplier.** For the dyadic intervals $I_k=[2^k,2^{k+1})\cap[1,J]$ let
$$
    H_k=\operatorname{lcm}_{j\in I_k}(4j+1),\quad r_k=\lfloor J/2^k\rfloor,\quad
    r=\sum_k r_k=O(B).
$$
We have $(H_k,M)=1$ and $\log H_k\le C 2^k$ by the elementary exponential bound for the lcm of the integers up to $2^{k+3}+1$. The following deterministic common multiplier suffices. Let $b_1,\dots,b_r$ cycle repeatedly through $1,2,\ldots,B$ in order, and take $c$ the least positive representative of $\prod b_i/\prod H_k^{r_k}\bmod M$. Define
$$
           {\cal W}=c\prod_k[H_k]_X^{r_k}\prod_i[b_i]_X^{-1}\in R .
$$
Its augmentation is one. At any root $\zeta$ of $\mathcal A$,
$$
                \prod_i|1-\zeta^{b_i}|^{-1}\le \exp(C B).             \tag{3}
$$
Indeed in one cycle, including any partial cycle, the powers are distinct nontrivial $p$-th roots. The sum over the whole group excluding one of the positive parts of $-\log|1-\zeta^j|$ is $O(p)$, using $|1-e^{2\pi i j/p}|\ge4\min(j,p-j)/p$ and the factorial bound. There are only boundedly many cycles, and $p=O(B)$. Also $c\le M=\exp(O_h(B))$.

A coefficient expression of total degree $\le J$ in ${\cal F}^{-1}$, $\log{\cal F}$, or a fixed number of their products expands into ordered positive indices $j_1,\ldots,j_v$ with $\sum j_i\le J$. In such a monomial the number of occurrences from $I_k$ is at most $r_k$. For each occurrence, pair one factor $1-\zeta^{H_k}$ from ${\cal W}$ with its denominator $1-\zeta^{4j_i+1}$. Their quotient is a genuine finite geometric sum and has absolute value at most $H_k/(4j_i+1)\le\exp(Cj_i)$. Each inverse $[4j_i+1]_\zeta^{-1}$ also supplies $1-\zeta$, of absolute value at most two. Every unused common numerator is at most two. The remaining inverse factors obey (3). Hence the product of ${\cal W}$ with the cyclotomic part of **each** such monomial has absolute value at most $\exp(C_h B)$, simultaneously on the whole complex spectrum. The bound uses $\sum j_i\le J$; charging $\log H_k$ on every unused factor would give a larger bound. The number of ordered compositions at this degree and the ways to split these among a fixed number of factors are themselves bounded by $\exp(C_h B)$. The ordinary $1/v$ in a formal logarithm is retained as a rational scalar.

**The two outputs.** Put $B_-(z(w))/\sqrt\Delta=w^2 T_d(s)$ and $m=n-1$. This is a fixed algebraic germ on the old cover. Take the pure row in the coefficient algebra to be
$$
 {\cal U}_{d,n}=[s^m]T_d(s)
       \sum_{a=0}^{h-1}\frac{(-(4n-1))^a}{a!}\bigl(\log{\cal F}(s)\bigr)^a .
$$
For the mixed row put $Z^\circ=Z-Z_n s^n$ through degree $2n$, where $Z_n=[s^n]Z$, and set
$$
 \begin{split}
 {\cal J}^\circ&=(A_*Z^\circ-sB_*/\sqrt\Delta)/(\sqrt\Delta\,{\cal F}),\\
 {\cal H}^\circ&=\{A_*((Z^\circ)^2+1)-2sZ^\circ B_*/\sqrt\Delta+2sC_*\}/
                                      (\sqrt\Delta\,{\cal F}),\\
 {\cal V}_{d,n}&=[s^{2n}]{\cal H}^\circ
             -2(4n-1)Z_n[s^n]({\cal J}^\circ\log{\cal F}).
 \end{split}
$$
The true original identity for the last line, upon replacing ${\cal F}$ by $F$, is exact in characteristic zero: $A_*(0)=0$, so restoring $Z_n s^n$ in $H^\circ$ adds precisely $2Z_n j_n$, and restoring it in $J^\circ\log F$ leaves the degree-$n$ coefficient unchanged. Also $(4n-1)Z_n=-\binom{2n}{n}(D/4)^n$. At the designated prime all other $Z_i,\ i\le2n,\ i\ne n$, are integral. The first two possible factors of $p$ in $4i-1$ have multiplier $1,5$, and the second lies outside the window.

For $g\in K_0\otimes R$, let $I(g)$ be the evaluation at $X=1$ of its unique polynomial representative of degree $<D_R$. This is a $K_0$-linear operation. Define
$$
        U_{d,n}^{(h)}=I({\cal W}{\cal U}_{d,n}),\qquad
        V_{d,n}^{(h)}=I({\cal W}{\cal V}_{d,n}).
$$
Since $\mathcal A$ is monic, clearing a rational coefficient denominator before $I$ clears it afterwards. A fixed integer to the power $O(B)$ clears the algebraic old coefficients and $4$-powers. The coefficients through $2n$ of $Z^\circ$ cost in addition at most a fixed power of the lcm of the integers through $8B'+1$ (at most two copies of $Z^\circ$). The formal logarithm denominators cost another fixed power of $\operatorname{lcm}(1,\ldots,J)$; $a!$ is bounded in terms of $h$. This gives an $\exp(O_h(B))$ common denominator throughout the interval. The product over all earlier geometric intervals still has logarithm $O_h(N)$ through index $N$. At each actual $p$ the localized expressions have no $p$-denominators. Reduction of $I$ agrees with augmentation at $p^h$, including when another index in the interval has a different denominator. The multiplier contributes one, (2) specializes to $F$ in the window, and formal change of variables gives $[z^{p-1}]B_-=[s^m]T_d F^{-p}$. Truncating $\exp(-p\log F)$ at $a=h-1$ is valid through this window for large $p>h$, since $m<p$. This proves (1).

**The house at the multiple nodes.** The preceding complex estimate for every composition continues to hold for all derivatives in $X$ of order $<h$ at each node. In a neighborhood of a node write the paired quotients as geometric sums, as above. The order-$j$ derivative of a sum with $N$ terms of degree at most $H_k$ is bounded by $N H_k^j$. A leftover factor $1-X^{H_k}$ likewise costs at most $2H_k^j$. Derivatives of the reciprocal factors in (3) cost at most an additional $O_h(B^{2j})$ times their own absolute values, since all nonzero distances here are at least $4/p$ and $b_i\le B$. The total number of Leibniz assignments for fixed derivative order is polynomial in $B$, and the differentiated factors incur at most $\exp(O_h(B))$ extra in total. This applies to local rational representatives of the inverses since the modulus vanishes to order $h$ at the node. The original old germs, $Z_i$, and all remaining scalars have the required exponential bounds at every embedding. Hence for either output before $I$ the jets of orders $0,\ldots,h-1$ are all $\exp(O_h(B))$.

Let $P(X)$ be its canonical polynomial representative and consider $P(X)/\mathcal A(X)$. At a primitive $p$-th node $\zeta$, write $\mathcal A(X)=(X-\zeta)^h L_\zeta(X)$. Then
$$
  L_\zeta(\zeta)=\Phi_p'(\zeta)^h
          \prod_{l\in\mathcal P\setminus\{p\}}\Phi_l(\zeta)^h.
$$
The derivative of the first factor before taking its power has modulus $p/|1-\zeta|$; the other values satisfy $|\Phi_l(\zeta)|=|1-\zeta^l|/|1-\zeta|\ge2/p$. It follows that $|L_\zeta(\zeta)|^{-1}\le\exp(O_h(B))$ because there are $O(B/\log B)$ primes.
The derivatives of the reciprocal up to order $h-1$ have the same bound. Indeed the other distinct roots are at distance $\gg B^{-2}$ by spacing of reduced fractions and there are $O_h(B^2)$ roots with multiplicities. Factoring out $L_\zeta(\zeta)$ in the product of linear factors therefore costs only a polynomial in $B$ at any fixed derivative order. All coefficients in the principal parts of $P/\mathcal A$ are thus $\exp(O_h(B))$ in absolute value. There is no polynomial part. Evaluating the partial fractions at one costs at most a further $O_h(B^h)$ per term; multiplying by $\mathcal A(1)=M$ proves the house bound on $I$. This proves both estimates with one common algebra of polynomial rank and no choice of random units.

**One common holonomic interpolation on each whole interval.** The local jet in $X$ of (2) admits an extension to an algebraic germ in $s$ coefficientwise in the jet. Indeed fix a primitive $p$-th node $\zeta$. For any fixed derivative order $a<h$ the value at $\zeta$ of the derivative of
$(1-X)/(1-X^{4j+1})$ is polynomial in $j$ of degree at most $a$ on each class of $j\bmod p$ for which $p\nmid 4j+1$. This follows by ordinary differentiation. Set the coefficients on the excluded class equal to zero; that class does not occur through $J$. Expand the periodic polynomial coefficients by finite Fourier inversion. After multiplying by the binomial coefficients in (2), each such sequence is generated by a finite linear combination of Euler derivatives through order $a$ of
$$
                    (1-D\zeta^b s)^{-1/2},\qquad b\bmod p.
$$
These are algebraic germs. The zeroth jet has constant one. Its reciprocal is algebraic, and its logarithm is a primitive of an algebraic differential. Higher jets of reciprocal and logarithm use only the same algebraic functions by finite Taylor expansion.
The old algebraic germs, $Z$ and these new factors are G-functions. Here the assertion for a primitive follows by termwise integration, whose extra common denominator through degree $k$ divides $\operatorname{lcm}(1,\ldots,k+1)$, together with the linear differential equation for an integral of a holonomic function.

Writing ${\cal F}^{\rm alg}_\zeta$ for this extended jet in its truncated Taylor ring, we obtain a common interpolation as follows. The pure block generator is obtained by applying the fixed finite Euler polynomial to $T_d(\log{\cal F}^{\rm alg}_\zeta)^a$ as in the pure proof and taking the fixed linear combination of Hermite jets implementing $I$ with the same multiplier. For the mixed block generator restore the full $Z$ and use exactly the characteristic-zero formula $h_{2n}-2Z_n(j_n+(4n-1)l_n)$ for the deformed $H,J,J\log{\cal F}$. The cancellation proving the equality to the version with $Z^\circ$ is valid in the coefficient algebra before applying $I$. The even subsequence, coefficientwise products, sums, and Euler operations used here preserve holonomicity, near-zero convergence, and exponential common denominators for each fixed block. Thus the two arithmetic sequences are represented on every interval by one G-function apiece, simultaneously for all its original prime indices. The abscissas and number of algebraic branch points of this interpolation depend on the block. A fixed-order recurrence valid across all blocks is not supplied by this construction.
