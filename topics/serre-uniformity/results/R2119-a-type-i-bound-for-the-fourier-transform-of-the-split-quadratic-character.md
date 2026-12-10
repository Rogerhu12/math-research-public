# A Type I bound for the Fourier transform of the split quadratic character

**Proved.** Write $\chi$ for the Legendre symbol modulo an odd prime $p$ and let
$$
          K(t)=p^{-1/2}\sum_{x\bmod p}\chi(x(x+1))e_p(tx).
$$
Let $l\ge 2$ be a fixed even integer and let $10p^{1/l}\le N\le p^{1/2+1/(2l)}$. For a set $\mathcal M\subset\mathbf F_p^\times$ of size $M>0$ and $|\alpha_m|\le1$ we have
$$
 \left|\sum_{m\in\mathcal M}\alpha_m\sum_{N\le n<2N} K(mn)\right|
   \ll_{l,\epsilon} p^\epsilon MN
           \left(\frac{p^{1+1/l}}{MN^2}\right)^{1/(2l)}.              \tag{1}
$$
This is the particular bilinear input needed for the signed conductor-two Gross average. The method is that of J. Xu, [*Stratification for multiplicative character sums* (2020)](https://doi.org/10.1093/imrn/rny096), and É. Fouvry, E. Kowalski, P. Michel and W. Sawin, [*Bilinear forms with trace functions* (2025), §§2, 6–7](https://arxiv.org/pdf/2511.09459). We prove the required estimate here, including the stratification and diagonal assertions. For this kernel, opening the Fourier transforms first makes the stratification come from just two families of varieties over the integers.

## 1. A moment over complete shift parameters

Over $k=\mathbf F_{p^a}$, $Q=|k|$, let $K_k$ be defined by the same formula with the quadratic character of $k$ and the trace additive character. For $\mathbf b\in k^{2l}$ set
$$
 S_k(\mathbf b)=\sum_{r\in k,\ s\in k^\times}
       \prod_{j=1}^{l} K_k(s(r+b_j))
          \overline{K_k(s(r+b_{j+l}))}.
$$
We claim that over **every** extension
$$
                  \sum_{\mathbf b\in k^{2l}}|S_k(\mathbf b)|^l
                              \ll_l Q^{3l}.                          \tag{2}
$$
On expansion of $l/2$ copies and $l/2$ conjugates the left side is the sum over $l$ pairs $(r_i,s_i)$ of the $2l$-th power of the absolute value of
$$
       \sum_{b\in k}\prod_{i\le l/2} K_k(s_i(b+r_i))
                   \prod_{i>l/2}\overline{K_k(s_i(b+r_i))}.          \tag{3}
$$
This sum is $O_l(\sqrt Q)$ if some $(r_i,\{\pm s_i\})$ is a singleton. Otherwise there are only $O_l(Q^l)$ tuples, by partitioning $l$ indices into groups of size at least two and choosing one pair up to sign for each group. The trivial bound $O_l(Q)$ on these tuples then proves (2).

Here are the details of the singleton estimate. For $t\ne0$, counting points on $y^2=x(x+1)$ by $x=(u+u^{-1}-2)/4$, $y=(u-u^{-1})/4$, gives
$$
             K_k(t)=e_k(-t/2)\mathrm{Kl}_2(t^2/16;k),
$$
where the Kloosterman sum is normalized by $\sqrt Q$. At zero $K_k(0)=-Q^{-1/2}$. On the complement of the at most $l$ finite singularities the factors in (3) are traces, up to constant signs, of pure weight-zero sheaves and their duals. We use the following classical facts on the rank-two Kloosterman sheaf: its geometric monodromy is $\mathrm{SL}_2$, the local monodromy at zero is a single unipotent block, and after the square pullback the two wild characters at infinity are the additive characters of $2u$ and $-2u$ in the square-root coordinate $u$. See N. Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups* (1988), Chapters 7 and 11, and L. Fu and D. Wan, [*Functional equations of L-functions for symmetric products of the Kloosterman sheaf* (2010), local monodromy at infinity](https://www.ams.org/tran/2010-362-11/S0002-9947-2010-05172-4/S0002-9947-2010-05172-4.pdf).

Consequently the connected geometric monodromy of each factor is $\mathrm{SL}_2$: a finite étale square pullback preserves the connected group, and the additive twist has finite order. The projective local monodromy at $-r_i$ remains nontrivial unipotent. The adjoint trace-zero representation at infinity has wild characters with linear coefficients $0,s_i,-s_i$ in the variable $b$, because the common additive twist cancels. Different coefficients give distinct wild characters: a nonzero linear pole is not an Artin–Schreier difference modulo regular functions. Thus an isomorphism of projective geometric representations requires equal $r_i$ and equal $s_i$ up to sign.

For clarity, take the connected geometric group of the direct sum. Its Lie algebra projects onto every $\mathfrak{sl}_2$, and lies in their direct sum since each determinant has finite image geometrically. Its solvable radical projects to zero in each simple factor and hence vanishes. Each simple summand therefore maps isomorphically to every factor where it acts nontrivially, and every factor receives just one summand. If two factors receive the same summand then their connected projective joint group is the graph of an inner automorphism of $\mathrm{PGL}_2$ (all automorphisms of $\mathfrak{sl}_2$ are inner). The full geometric joint group normalizes this graph, whose normalizer is itself by triviality of the center. This would give the projective isomorphism just tested. A singleton consequently has an independent $\mathfrak{sl}_2$ acting on its factor only. The tensor in (3) has no geometric coinvariants, so compactly supported top cohomology vanishes. Its first Betti number is $O_l(1)$ by Grothendieck–Ogg–Shafarevich: the rank is at most $2^l$, the finite ramification tame and all breaks at infinity at most one. The trace formula and Deligne's weight bound give $O_l(\sqrt Q)$, including the omitted $O_l(1)$ terms. This completes the proof of (2).

## 2. Passing to a short box

Let $\epsilon_j=1$ for $j\le l$ and $-1$ otherwise. Opening $K$ and summing first over $r,s$ gives
$$
 S_k(\mathbf b)=Q^{2-l}
  \sum_{\sum\epsilon_j x_j=\sum\epsilon_j b_jx_j=0}
       \prod_j\chi_k(x_j(x_j+1))
     -Q^{1-l}
  \sum_{\sum\epsilon_j x_j=0}\prod_j\chi_k(x_j(x_j+1)).              \tag{4}
$$
In particular there is a single constructible complex, in the sense of an alternating sum for the trace, over the integral parameter space $\mathbf A^{2l}_{\mathbf Z[1/6]}$, with this trace at every finite field of characteristic greater than three. Indeed use 3-adic coefficients, the quadratic Kummer sheaf on the product $\prod_j x_j(x_j+1)$ extended by zero, compactly supported pushforward from each indicated incidence variety to $\mathbf b$, and the two Tate twists in (4). The minus sign is a shift by one. All cohomology sheaves are constructible by the finiteness theorem for compactly supported direct image, and the finite-field restrictions are mixed of integral weights by Deligne, [*La conjecture de Weil II* (1980), §§3.3–3.4](https://doi.org/10.1007/BF02698701).

Stratify the base so these finitely many sheaves are lisse of bounded rank on each stratum. For all sufficiently large primes we can use smooth strata of bounded degree and bounded number of geometric components, uniformly in $p$. To see this, take a finite stratification into smooth locally closed pieces refining the lisse loci on the generic fibre. Spread the pieces and their defining equations out, inverting finitely many primes to retain the stratification, smoothness, relative dimensions and the lisse restrictions. The latter also follows by starting with a constructible stratification over $\mathbf Z[1/6]$ and refining its generic fibre. Degrees and numbers of components of the closures are then bounded by Bézout applied to fixed equations. All these operations depend on $l$ alone.

On one geometrically connected smooth component of dimension $d$, after a finite extension defining that component, consider the signed sum of the lisse sheaves. Cancel equal simple constituents in opposite signs in its arithmetic semisimplification. If any remain, let $w$ be the largest weight left. There is a pointwise bound $O_l(Q^{w/2})$ by the weight filtration of mixed lisse sheaves. We show
$$
                               d+lw/2\le3l.                         \tag{5}
$$
Here one uses the component over its field of definition when computing the weights. In particular a component with a rational smooth-stratum point over $\mathbf F_p$ is stable under Frobenius, and the argument may be taken over $\mathbf F_p$ itself.

We give the lower-moment justification to account for possible signs in (4). For the top-weight virtual sheaf, the squared absolute trace divided by $Q^w$ is the trace of its tensor with its dual. The trace formula summed over the component gives, after division by $Q^d$, the trace of Frobenius on the geometric endomorphism spaces with their signed multiplicities, up to $O(Q^{-1/2})$ with a constant allowed to depend on this fibre. Indeed this is top compactly supported cohomology by duality and geometric semisimplicity of pure sheaves, with the smaller degrees bounded by weights. The invariant part under arithmetic Frobenius on these geometric Hom spaces has signed dimension equal to the sum of the **squares** of the nonzero arithmetic multiplicities, by Schur's lemma. To take the Cesàro mean in the extension degree, the other eigenvalues have modulus one. This also follows directly from purity at any closed point by restricting the actions on the Hom spaces to their geometric invariants; arithmetic semisimplicity makes the invariant eigenvalue-one multiplicity the dimension of the fixed space. Explicitly the Zariski closure on the direct sum of arithmetic simple constituents is reductive in characteristic zero, and on the geometric invariant spaces its action factors through a commutative quotient, hence is semisimple. Thus the average leading coefficient is positive. Lower weights cost $O(Q^{-1/2})$ in the normalized second moment by the rank bounds and the point count. On an unbounded subsequence of extensions the second moment of the original trace on this component is therefore $\gg Q^{d+w}$. Hölder and the $O(Q^d)$ point count give an $l$-th absolute moment $\gg Q^{d+lw/2}$. Comparison with (2) proves (5). A component with zero virtual class contributes zero throughout.

It follows that outside components of dimension at most $3l/2$ the original sum is $O_l(p)$, and outside those of dimension at most $l$ it is $O_l(p^{3/2})$. Everywhere it is $O_l(p^2)$ trivially. A subvariety of degree bounded in terms of $l$ and dimension $d$ meets a product of $2l$ sets of size at most $V$ in $O_l(V^d)$ points. This follows by induction on dimension, slicing each irreducible component by a nonconstant coordinate and using Bézout on the slices. Hence on any such box
$$
              \sum_{\mathbf b}|S_{\mathbf F_p}(\mathbf b)|
        \ll_l p V^{2l}+p^{3/2}V^{3l/2}+p^2 V^l.                     \tag{6}
$$

## 3. Shifting the long variable

Take $V=\lfloor p^{1/l}\rfloor$, $U=\lfloor N/(5V)\rfloor$ and shift the $n$-sum by $uv$ with $1\le u\le U,1\le v\le V$, averaging. The new variable lies between $N/2$ and $2N$, with the original interval imposed on $n+uv$. Group by
$$
                 r=n/u\bmod p,\qquad s=mu\bmod p.
$$
We keep the interval condition by taking a maximum over subintervals of the shift variable.

Write $I(r,s)$ for the multiplicity. We have $\sum I\ll MUN$, $\sum I^2\ll MUN\,p^{o(1)}$. Indeed $2NU<p$ for large $p$ by the upper limit on $N$ and the factor five. Thus a collision gives $nu'=n'u$ over the integers. For each $m,n,u$ there are at most $U\gcd(n,u)/u$ choices of $u'$ and then $m',n'$ are determined; summing in $u$ costs at most $U\tau(n)(1+\log U)$.

Use the interval directly on $n+uv$; for each $n,u$ the permitted $v$ are a subinterval of $[1,V]$. Denote by $D(r,s)$ the maximum of the absolute sums of $K(s(r+v))$ on those or any other subintervals. We claim
$$
                         \sum_{r,s}D(r,s)^{2l}\ll_l p^{3+o(1)} .
$$
Decompose every subinterval into at most two aligned dyadic pieces at each scale, extending the ambient interval to the next power of two. By the power-mean inequality it suffices, up to a logarithmic power, to sum the $2l$-th moments of all the aligned pieces. For length $H$ expansion and (6) bound each by $O_l(p H^{2l}+p^{3/2}H^{3l/2}+p^2 H^l)$. There are $O(V/H)$ pieces of that length. Summing gives the claim since $V^l\le p$ and $l\ge2$.

Finally the original sum is at most $(UV)^{-1}\sum I D$. Apply Hölder to the first and second multiplicity bounds and the $2l$-th moment. Dividing by $MN$ gives
$$
       \ll_l p^{o(1)}
       \left(\frac{p^3}{MUN V^{2l}}\right)^{1/(2l)}
       \ll_l p^{o(1)}
       \left(\frac{p^{1+1/l}}{MN^2}\right)^{1/(2l)} ,
$$
as asserted. All finitely many small characteristics are absorbed by enlargement of the constant.
