# A finite Euler deletion preserves the exact native denominator and makes the archimedean height of the primitive reading tend to zero

Use the two genuine first-layer sums $D_h(\chi),D_{G_0}(\chi)$ and $A(\chi)=90D_h(\chi)/D_{G_0}(\chi)$ from the [full-coset product estimate](2026-12-13-the-full-unnormalized-product-of-the-unit-matched-original-first-layer-quotients-has-polylogarithmic-archimedean-size-in-both-directions.md). Write $e=p-1$, $N=e/6$, and let $\mathcal C$ be the $N$ characters restricting to $u\mapsto u$ on the six CM units. Let $\rho$ be the chosen prime of norm $p$ in $K=\mathbf Q(\sqrt{-3})$. The tautological character $\theta$ at the marked completion sends the residue of $b$ modulo $\rho$ to its Teichmüller lift. The two old residue characters are $\alpha_d$ with $d=2\sqrt{-3},90$. Define the actual algebraic Euler factors by
$$
 E_d(\chi)=
 \prod_{\substack{\mathfrak l=(b),\ \mathfrak l\nmid d\rho\\
                         N\mathfrak l<p/16}}
        \left(1-\frac{\alpha_d(b)\chi(b)}{b^2}\right).
$$
The character values on global units make each factor independent of the generator $b$. All factors belong to $K(\mu_e)$.

Let $c_h,c_G$ denote the fixed archimedean scales of the two rows and write $C=90c_h/c_G$. The following is a fixed rational normalization:
$$
 C^6\in\mathbf Q_{>0},\qquad
 B(\chi)=C^{-6}\left(A(\chi)\frac{E_{2\sqrt{-3}}(\chi)}{E_{90}(\chi)}\right)^6.
                                                                            \tag{1}
$$
For every sufficiently large marked ordinary prime,
$$
 v_{\rm marked} B(\theta)=-6m,\qquad
 \left(\frac{1}{[K(\mu_e):\mathbf Q]}
   \sum_{\sigma:K(\mu_e)\hookrightarrow\mathbf C}
              |\log|\sigma B(\theta)||^2\right)^{1/2}
          \ll \frac{\log\log p}{\sqrt{\varphi(p-1)}}.                    \tag{2}
$$
Here $m$ is the valuation of the original positive-weight ordinary moment. Thus both $B(\theta)$ and its inverse have archimedean contribution to their absolute logarithmic Weil height $O((\log\log p)^{3/2}/\sqrt p)$. For every fixed $\epsilon>0$, at most $O(\epsilon^{-2}(\log\log p)^2)$ embeddings of the full coefficient field have $|\log|\sigma B(\theta)||>\epsilon$. No averaging over the study prime is involved.

## The two arithmetic normalizations

Take the analytic parameter for the fixed rational invariant differential. In the one-old-orbit partial fraction expansion of $H$, choose any one residue $r_H$ of $H$ times that differential at its primitive old poles. The residues of every pole in this orbit are $r_H$ times values in $\mu_6$. Both pole sets are primitive and Galois stable and both $H$ are rational. Hence $r_H^6\in\mathbf Q^\times$. In the unfolded derivative evaluation the row has absolute scale $c_H=6|r_H|\,|d|^2/|\Omega|^2$ with the same lattice period $\Omega$ in both rows. This follows directly by putting the lattice denominator $(b/ d\rho)^2$ in the derivative kernel and summing the six generators of every ideal. The common choice of invariant differential cancels from the ratio. As $|d|^2$ is a positive rational integer, this gives the rational sixth power in (1).

At the tautological place the Euler factor at $(b)$ reduces to $1-\alpha_d(b)/b$. Here $\alpha_d(b)$ has complex absolute value one and $b$ is a nonunit. In particular
$$
              0<N_{K/\mathbf Q}(b-\alpha_d(b))
                  \le(\sqrt{p/16}+1)^2<p .
$$
This rules out divisibility by $\rho$ simultaneously for every prime in the deletion. All factors are units there, as is $C^6$ for large $p$. The original six-torsion comparison gives $v_{\rm marked}A(\theta)=-m$, proving the local assertion.

## Bounding all Fourier coefficients after deletion

For a row $d$ let $L_d^{>}(s,\chi)$ be its incomplete unitary Hecke $L$-function with the additional primes of norm $<p/16$ removed. At $s=1$ each removed Euler multiplier is exactly $1-\alpha_d(b)\chi(b)/b^2$. Consequently
$$
           \log |B(\chi)|
          =6\big(\log|L^{>}_{2\sqrt{-3}}(1,\chi)|
                        -\log|L^{>}_{90}(1,\chi)|\big).                 \tag{3}
$$
We show for each $d$ that the functions $g(\chi)=\log L_d^{>}(1,\chi)$, with Euler branches as in the linked estimate, satisfy
$$
       \left|\sum_{\chi\in\mathcal C}\overline{\chi(t)}g(\chi)\right|
                        \ll\log\log p
                 \qquad(t\in(\mathcal O_K/\rho)^\times).               \tag{4}
$$
For the Taylor expansion centered at $s_0=1+(\log p)^{-15}$, the deleted logarithmic Euler series extends analytically on $|s-s_0|\le(\log p)^{-13}$. Its bound there is $O(\log p)$ by summing the absolute logarithmic expansions of the extra finite factors and the bound on the original branch. For example $n^{O((\log p)^{-13})}=O(1)$ for $n<p$ and all the $k\ge2$ contributions converge absolutely there. The same Taylor degree $\lceil\log p\rceil$ therefore gives a uniform $O(p^{-3})$ remainder in the smoothed Euler formula. The remaining prime powers all have norm $\ge p/16$.

When the coefficients are weighted by $\overline{\chi(t)}$ the orthogonality condition for a surviving prime power $\mathfrak l^k=(\alpha^k)$ becomes $\alpha^k\equiv ut\bmod\rho$ for some $u\in\mu_6$. For each residue class choose one lift $v$. The disc count for $\alpha^k=v+\rho\beta$ in a dyadic interval $[T,2T)$ is uniform in its center. At every auxiliary sieve ideal prime to $\rho$, divisibility still specifies a single residue class of $\beta$. Thus the square upper sieve and small-underlying-prime estimate in the linked proof apply to this shifted disc with unchanged constants. At $T\ge p/16$, the contribution of each shell to the left side of (4) is
$$
 O\left(\frac{1}{\log(2\max(2,T/p))}
                 +\max(2,T/p)^{-9/10}\right).
$$
The smoothed tail above $\exp((\log p)^{17})$ costs $o(1)$. Summing the shells proves (4) for every residue $t$. The cutoff at $p/16$ excludes small representatives from every residue class at once.

Choose representatives for $(\mathcal O_K/\rho)^\times/\mu_6$. Its $N$-by-$N$ Fourier matrix on $\mathcal C$ is an ordinary character table times unit scalars on the rows or columns. Parseval and (4) imply
$$
            \sum_{\chi\in\mathcal C}|g(\chi)|^2\ll(\log\log p)^2 .
$$
Taking real parts and using (3) gives the same estimate for $\sum_{\chi\in\mathcal C}|\log|B(\chi)||^2$. At the embeddings fixing $K$ the primitive character visits each $\theta^j$ with $(j,e)=1$ and $j\equiv1\bmod6$, once each. The two marked torsion sums change by the same character scalar if the generator of the kernel changes. The two old Euler rows are defined over $K$. These facts give exactly the indicated conjugates of (1), including multiplicities if some values coincide. The other half of the embeddings give their complex conjugates. This proves (2) and the exceptional-embedding count.

The product formula includes the finite primes dividing the two corrected algebraic sums. Their contributions are outside the archimedean estimate (2).
