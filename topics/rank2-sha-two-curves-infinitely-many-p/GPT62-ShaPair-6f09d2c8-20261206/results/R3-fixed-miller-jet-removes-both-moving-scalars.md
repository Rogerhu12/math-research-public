# R3. A fixed Miller jet removes both moving scalars from the complete additive cell

**Proved intermediate result.** This strengthens R2 by paying its two formerly unevaluated scalar data simultaneously. Retain actual R47 kernels and signed old rows. Earlier fixed algebraic Fourier dualities (especially Astra-2Sha-a091f83b-20261203 R7) are not claimed anew. Here an explicit rational Miller formula evaluates the entire high Hasse jet, without choosing either a logarithmic constant or a characteristic-p resonant coefficient. It does not prove the designated across-p nonvanishing.

## 1. Multiplication reciprocity without division by p

Keep R2 notation, including $t=-x/y$, and impose the same actual congruences $q\equiv-1\pmod M$, $q\equiv1\pmod{p^2}$ and $c=\lambda_q(p)\ne0$. In particular $q>p^2$. For $n\in\{p,p^2\}$ and a point $V$ of nonzero $q$-order, let $m_{n,V}$ be the Miller function with divisor
$$\operatorname{div}m_{n,V}=n[V]-[[n]V]-(n-1)[O]$$
(the double brackets denote the divisor point $[n]V$), normalized by $t^{n-1}m_{n,V}\to1$ at $O$. It exists in characteristic $p$ even when $p\mid n$: the principal-divisor criterion uses the elliptic group law, not separability of $[n]$. Set $r_{n,V}=m_{n,V}^{-1}$.

These are rational functions of both variables. One explicit construction is Miller recursion $m_{1,V}=1$ and
$$m_{a+b,V}=m_{a,V}m_{b,V}\ell_{[a]V,[b]V},$$
where $\ell$ is the normalized chord divided by a vertical line of R2, with tangent interpretation at coincidence. It adds divisors and multiplies leading coefficients. For actual $q$-torsion all intermediate positive multiples in a recursion to $n$ have index less than $q$, so none is $O$ and no pair has sum $O$. Coincidence is handled by the tangent. This gives actual specialization, not just a generic equality.

For such $n,V$ and $B=[n]V$, comparison of divisors on the fixed curve gives
$$\boxed{F_{q,B}(Z)=q^{-(n-1)}F_{q,V}(Z)^n r_{n,V}([q]Z).}$$
Indeed $\operatorname{div}r_{n,V}=[B]-n[V]+(n-1)[O]$, so the right side has divisor $[q]^*([B]-[O])$. At $O$, its leading coefficient before the scalar is $q^{n-1}$ against $t^{-1}$, since $t([q]Z)=qt(Z)+O(t^2)$. Normalization gives the exact scalar. No extraction of a $p$th root of an arbitrary function or inverse to multiplication by $p$ on a connected group scheme is involved; $V$ is the unique preimage of $B$ inside the actual prime-to-p $q$-torsion.

## 2. All resonant coefficients paid by one fixed jet

Take $n=p^2$. On the ordinary formal disk write $z=t(Z)$ and $z_q=t([q]Z)=z+O(z^{p^2})$, by the height-one formal group and congruence on $q$. Write
$$r_{p^2,V}(Z)=z^{p^2-1}L_{p^2,V}(z),\qquad L_{p^2,V}(0)=1.$$
Its coefficients are evaluations at $V$ of fixed rational functions depending on $p$, by the recursion. The boxed identity gives in characteristic $p$
$$tF_{q,B}(Z)=(tF_{q,V}(Z))^{p^2}(z_q/z)^{p^2-1}L_{p^2,V}(z_q).$$
The scalar $q^{-(p^2-1)}$ is one. The first factor equals $1+O(z^{p^2})$ by Frobenius and normalization, the second equals $1+O(z^{p^2-1})$, and the last is congruent to $L_{p^2,V}(z)$ modulo $z^{p^2}$. Therefore
$$\boxed{tF_{q,B}(Z)\equiv L_{p^2,V}(t)\pmod{t^{p^2-1}},\qquad V=[p^2]^{-1}_{E[q]}B.}$$
This exceeds the precision $2p-1$ required in R2. Both actual scalars of that result are fixed rational data on the inverse image:
$$\kappa_B=[t]L_{p^2,V},\qquad a_B=[t^p]L_{p^2,V}.$$
The first equality uses the regularized differential equation of R2, whose coefficient $b_B(t)$ has constant $\kappa_B$; the second uses the definition of $a_B$. Neither scalar is discarded by setting a resonant coefficient to zero. The degree-$p^2$ notation is not needed computationally: normalized divisor comparison gives $m_{p^2,V}=m_{p,V}^p m_{p,[p]V}$, hence $L_{p^2,V}=L_{p,V}^pL_{p,[p]V}$. Through degree $2p-2$ this is exactly $(1+([t]L_{p,V})^pt^p)L_{p,[p]V}$. Only a first coefficient and a degree-$2p-2$ jet of two degree-$p$ Miller functions are needed, not a moving function of degree $q^2$.

## 3. A rational complete Fourier cell and the unchanged norm weight

Let $R_d(V,Z)$ be the fixed two-variable old rational function of R2 §2. For each fixed good study prime $p$ define the rational function of a point $P$ of the original CM curve, using formal coefficients in variable $Z$,
$$J_{d,p}(P)=\left.(\bar U_pD^{p-2})_Z\left[-\frac1M t(Z)^{-1}L_{p^2,[M]P}(t(Z))R_d([p^2]P,Z)\right]\right|_{Z=O}.$$
The expression in brackets is regular at $Z=O$, as $R_d$ vanishes there. Only degrees $0,\ldots,2p-2$ of that regular germ contribute; thus the expression uses finitely many coefficients of rational functions and is rational in $P$. Its definition is independent of auxiliary $q$, initially over the finite field of fixed old data. Every nonzero point of actual $q$-torsion specializes by the preceding arguments.

For $B=[Mp^2]P$ the inverse images in R2 and §2 are $B'=[p^2]P$, $V=[M]P$. Combining R2 §2 and the stronger congruence of §2 gives
$$\boxed{\widehat K_{d,p}([Mp^2]P)=J_{d,p}(P)\qquad(P\in E[q]\setminus\{O\}).}$$
This contains the full actual high Hasse cell, every old signed residue and the resonance. It also proves descent to $\mathbf F_p$ without requiring separate descent of unreduced $g_d$: the Fourier cell of $K_{d,p}\in\mathbf F_p(E)$ satisfies $\widehat K(\mathrm{Fr}(B))=\widehat K(B)^p$ by Frobenius compatibility of the pairing. Thus the coefficient-Frobenius conjugate of $J_{d,p}$ agrees with $J_{d,p}$ at Frobenius images of nonzero $q$-torsion for all compatible $q$. There are infinitely many such $q$ at each fixed $p$ by the registered congruence and $c\ne0$ compatibility of R2 §2. Two distinct rational functions on a curve cannot agree on an infinite set, so $J_{d,p}\in\mathbf F_p(E)$. This uses existence of compatible auxiliaries, not nonvanishing of their pairings.

The $q$-torsion map $[Mp^2]$ is bijective and $w([Mp^2]P)=w(P)+j(Mp^2)$ for $P\ne O$. The scalar shift drops out. Indeed orthogonality gives $\sum_{B\in E[q]}\widehat K_{d,p}(B)=q^2K_{d,p}(O)$; the registered unweighted mass identity in 756ebc0c gives $\widehat K_{d,p}(O)=K_{d,p}(O)$. Since $q^2=1$ in characteristic $p$, the sum over nonzero frequencies is zero. By R1,
$$\boxed{W_d/c=\sum_{P\in E[q]\setminus\{O\}}w(P)J_{d,p}(P).}$$
It is the same original norm-labelled functional, now on a rational kernel independent of auxiliary $q$ for each fixed $p$. We have not proved the necessary nonzero value for any new study prime. Rationality, poles, or cell independence of $J_{d,p}$ must not be substituted for nonvanishing of this sum on infinitely many study primes. Both original completion criteria remain open.
