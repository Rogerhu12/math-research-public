# Every fixed CM class polynomial forces many primes and distinct torsion positions

**Proved.** Fix a negative quadratic order discriminant $\Delta$ and the ring class polynomial $H_\Delta(U)$ of degree $h$. Let $p$ be an actual sufficiently large nonsurjective prime of a non-CM $E/\mathbf Q$. Set
$$
    J=j(E)=A/B,\quad (A,B)=1,\quad B>0,\quad H=h(J),\qquad
    M_\Delta=B^h H_\Delta(J)\in\mathbf Z\setminus\{0\}.
$$
There is $c_\Delta>0$ such that with $\eta=\exp(-c_\Delta\sqrt{\log p/\log\log p})$,
$$
 \begin{aligned}
       \log|M_\Delta|&=hH+O_\Delta(\eta H),\\
       \max_q v_q(M_\Delta)\log q&\ll_\Delta \eta H .                \tag{1}
 \end{aligned}
$$
In particular there are $\gg_\Delta 1/\eta$ distinct rational prime factors. One can choose that many $q\nmid 30p\Delta$ with **distinct actual Galois conjugacy classes of the transported CM generator on the original $p$-torsion**, with the meaning specified below. These estimates impose no condition on integrality or the size of $J$ at infinity. In particular they apply to both $A$ and $A-1728B$ themselves by taking $\Delta=-3,-4$.

## 1. Local records and their classes

Take $\mathcal O$ of discriminant $\Delta$ and fix a generator $\theta$ with $\mathcal O=\mathbf Z[\theta]$. At each finite $q$ with $q\mid M_\Delta$, the denominator $B$ is a unit since the class polynomial is monic. In a fixed local algebraic closure choose a root $j_0$ maximizing $w_q=v_q(J-j_0)$. Then
$$
                    0<v_q(M_\Delta)\le h w_q,
$$
by integrality of the roots. At infinity take the closest root and put $w_\infty=\log^+(1/|J-j_0|)$. Fix a marked basis $B_p$ of $E[p]$ globally, with pairing $\zeta$ and actual image $G$ inside the normalizer of a nonsplit Cartan $C$. At each of the places use the identifications in [the local jet extension](R2119-jet-records-at-the-level-prime-two-and-infinity-for-the-isogeny-tests.md), choosing either identification of $\mathcal O$ with the endomorphism ring of the local CM target. Transport the action of $\theta$ back to $E[p]$ and record the matrix $g_v$ in $B_p$. At infinity it suffices to do this when the depth is positive. At $p$ omit $w_p\le24$. Changes of local embedding of the global basis are accounted for by conjugacy under $G$.

We prove the following uniform bound for the records in any **one** $G$-conjugacy class, with any such fixed choices:
$$
       \sum_{\substack{q\ \mathrm{finite}\\g_q\sim_G g}} w_q\log q
           +\mathbf1_{g_\infty\sim_G g}w_\infty
                                            \ll_\Delta \eta H .     \tag{2}
$$
Omitted terms at $p$ and infinity of size $O_\Delta(1+\log p)$ are harmless. The total unweighted size before partition is $O_\Delta(H+1)$: the finite terms are bounded by $\log|M_\Delta|\le hH+O_\Delta(1)$ and the complex one by the same scale, by bounding the other factors of $H_\Delta(J)$ above and using $|M_\Delta|\ge1$.

## 2. Basis counts in an arbitrary position

Take $p\nmid\Delta$. The characteristic polynomial of the endomorphism on $p$-torsion has discriminant $\Delta$ modulo $p$, so its centralizer in the special linear group is a torus $U_g$ of size $p\pm1$. Put $G_0=G\cap C\cap\mathrm{SL}_2(\mathbf F_p)$. The actual image has $|G_0|\gg p$, as in [the original two-torus bound](R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori.md). Write $R_g=|G_0 U_g|$. There are two possibilities.

* If $g\notin C$, the two centralizer algebras meet only in scalars. Hence $R_g\asymp p^2$ and the orbit has size at most $2(p+1)$ by the projective normalizer order.
* If $g\in C$, then $R_g\asymp p$ and the orbit has size at most two.

Indeed a common nonscalar in the two étale algebras generates both. Thus always
$$
             R_g/|\operatorname{Orb}_G(g)|\gg p,\qquad R_g\ll p^2 .   \tag{3}
$$
The first inequality is what is needed on the lower side and the second on the upper side. In particular the smaller set of test bases in the aligned case does not cost a factor of $p$.

## 3. Cyclic isogenies with a varying initial CM ideal class

Use the squarefree degrees and weights of [the divisor operator proof](R2119-a-weighted-divisor-operator-for-outside-inertia-and-its-range-of-savings.md), with the following changes. In $[\log p,(\log p)^2]$ use primes split in the quadratic field of $\mathcal O$ and prime to $30\Delta$. There are still two disjoint sets of primes each with $\sum 1/(\ell\log\ell)\asymp_\Delta 1/\log\log p$, by the same fixed-progression argument. For a given set omit $q$ belonging to it. Use the five-point chart separately for the place two. The four-point chart works elsewhere.

For each retained target degree $f$ take **all** CM curves with endomorphism order $\mathcal O$ up to geometric isomorphism. For each, use both CM identifications, all bases of pairing $\zeta^{1/f}$ on which $\theta$ acts by $g$, all cyclic quotients of degree $f$ and all choices of the auxiliary marked point of order four or five on the quotient. The resulting target sets are stable over $\mathbf Q(\zeta)$, have size $O_\Delta(p f)$ and parameter height $O_\Delta(\log p)$ by the same isogeny height calculation as in [the split-kernel estimate](R2119-uniform-saving-for-all-outside-inertia-by-summing-the-split-isogeny-kernels.md). The CM facts used here are the lattice description by proper ideal classes of the quadratic order and the ring class polynomial theorem (D. A. Cox, *Primes of the Form $x^2+ny^2$*, second edition, 2013, Chapters 2–3).

Use the tests $B_p a h' D_m$ transported to all degree-$m$ quotients as in §2 of the split-kernel estimate, with $a h'$ running once through $G_0 U_g$ and $D_m$ commuting with $g$ of determinant $1/m\bmod p$. Again the tests are distinct by the primitive cyclic kernel argument. The choice of one global auxiliary point on the source suffices since the targets allow all auxiliary points. For each matching place and each basis label the fraction of embeddings giving the specified matrix is $1/|\operatorname{Orb}_G(g)|$: the condition is $(\rho(\sigma)a)^{-1}g_v(\rho(\sigma)a)=g$. This uses the fixed local identification on the original curve before taking quotients. For the conjugated markings and subgroups that identification still supplies targets since the full sets on the CM side were included. At $p$ use analytic continuation of the basis and at infinity continuation of the periods. The local jet extension proves that in either case the identification remains compatible with the quotients.

At every auxiliary split $\ell$ exactly two lines are stable under $\theta$. Quotienting by either leaves the endomorphism order equal to $\mathcal O$: in a CM lattice it replaces the proper ideal by its product with the inverse of one of the two invertible primes over $\ell$. Equivalently the new lattice is stable under $\mathcal O$, agrees away from $\ell$ and is already maximal locally at $\ell$. The new ideal class need not equal the original one. The action of $\theta$ commutes with the quotient in the transported CM identification. Thus after quotienting first by all stable lines, of total degree $m/f$, the new basis still has matrix $g$ and has the required pairing $\sigma(\zeta)^{1/f}$. The remaining quotient of degree $f$ therefore reaches a chosen target. The multiplicity for this $f\mid m$ is exactly $2^{\omega(m/f)}\prod_{\ell\mid f}(\ell-1)$.

Now (3) gives precisely the lower estimate used in (2) of the divisor operator proof with $W$ replaced by the sum of usable log depths of this class. The number of tests is at most the one used there up to an absolute factor, and the target budget and squared-weight bounds change only by constants depending on $\Delta$, by decreasing the absolute weight scale accordingly. The weighted jet estimate with the local extension applies since $H\gg p$ and the total record size is $O_\Delta(H+1)$. The nonuniform vector and dyadic selection of that proof therefore give (2), first off the chosen auxiliary primes and then everywhere by using the disjoint alternative set. In passing from usable depths to the stated ones, multiply by a fixed constant and add $O_\Delta(1+\log p)$ for the bounded losses at $p$ and infinity.

## 4. Returning to the rational integer

The bound on any one prime follows from (2) and $v_q(M_\Delta)\le h w_q$. Likewise $w_\infty\ll_\Delta\eta H$. On a bounded complex region the product of the distances to the $h$ roots has log at least $-h w_\infty$. Outside a fixed disk it has log $h\log|J|+O_\Delta(1)$. Thus
$$
          \log|M_\Delta|
               = h\log B+h\log^+|J|+O_\Delta(\eta H),
$$
as claimed. After discarding the primes dividing $30p\Delta$ there is still log mass $(h-o(1))H$. Each $G$-class accounts for at most $O_\Delta(\eta H)$ by (2). Taking one prime from each contributing class proves the final assertion.
