# Forcing a non-CM rank-one system on the actual dihedral field

Keep $p>37$, the projective division field $M$, its quadratic field $K$, the cyclic quotient $M'/K$ of order $m$, $H$, $b$, $t=b h_K/w_K$, the curve $Y$, the CM marking $y$ and $D=\operatorname{Tr}_{H/M'}y$ of [the full marking theorem](R2119-a-cubic-class-number-range-for-actual-rotation-support-on-full-markings.md). Let $\gamma$ be the geometric gonality of $Y$. Put
$$
 \kappa_p=\begin{cases}
  1 & (p\equiv1\bmod4),\\
  1+a & (p\equiv3\bmod4),
 \end{cases}
$$
where $a$ is the least positive quadratic nonresidue modulo $p$.

**Theorem (proved).** If $12\kappa_p t<\gamma$, some character $\theta$ of $\operatorname{Gal}(M'/K)$ with $\theta^4\ne1$ has a nonzero Heegner projection on a non-CM normalized newform $g$ of level $p$ or $p^2$ and trivial character, for some joint embedding of the two coefficient fields. The corresponding eigenspaces of $A_g(M)$ for $\theta$ and $\theta^{-1}$ each have dimension one over the extended coefficient field. For any $d\mid m$, $d>2$, all primitive characters of order $d$ have these nonvanishing and rank properties, allowing the Hecke embedding to vary, if
$$
                   6\kappa_p 2^{\omega(d)}(m/d)t<\gamma.             \tag{1}
$$
Here the form can be chosen from a single rational newform orbit for all the primitive characters of the given order.

Consequently at any fixed $\epsilon>0$ we obtain exact order $m$ for all sufficiently large $p$ if
$$
                 h_K\le p^{3-1/(4\sqrt{\mathrm e})-\epsilon}.
$$
When $p\not\equiv7\bmod8$ the exponent can be replaced by $3-\epsilon$ and $h_K=o(p^3)$ already gives some order not dividing four.

## 1. Isolating a non-CM quotient

The rational Jacobian of $Y$ decomposes up to isogeny into good-Hecke factors of the indicated two levels as in the full marking theorem. For a CM newform among these, its quadratic self-twist character must be unramified outside $p$. Indeed at any other prime use the two-dimensional representation at a different Tate prime. An unramified representation cannot be isomorphic to its twist by a ramified character. Thus the only possible imaginary CM field is $\mathbf Q(\sqrt{-p})$ for $p\equiv3\bmod4$. Its character is $(\cdot/p)$. The integer $a$ is prime by multiplicativity, and the eigenvalue at $a$ is zero on the entire CM part by the self-twist. Define $V=1$ in the first case and $V=T_a$ in the second. This kills all CM factors in both cases.

For any nonzero integral rotation operator $U$ of augmentation zero suppose that $[UD]$ has zero image in the non-CM part modulo torsion. Then $V[UD]$ is torsion. For an arithmetic Frobenius lift $\lambda$ at five in $\operatorname{Gal}(M'/\mathbf Q)$,
$$
                    (T_5-\lambda-5\lambda^{-1})VUD
$$
is principal by the torsion calculation of the full marking theorem. Its positive degree is at most $6\kappa_p t\|U\|_1$.

It is a nonzero divisor. When $V=T_a$ use a descending $a$-line followed by a descending $5$-line, giving exact CM conductor $5a$. This is possible also for $a=5$, since from a conductor-five child only the ascending line goes back up and all other lines go down. For distinct primes the order after the first step is still maximal at five, so there are at most two horizontal lines at the second step. Each step recovers its parent uniquely by the ascending line at the indicated prime, including the projective marking. Other paths to this conductor have to descend at both steps. Thus all occurrences of a chosen child have the same signed parent coefficient, and the Galois terms, of conductor at most $a$, cannot meet it. The argument with $V=1$ uses just the last step. It follows that
$$
                         \gamma\le6\kappa_p t\|U\|_1.               \tag{2}
$$

Take a generator $\sigma$ of the cyclic group of order $m$. Here $m\ge(p+1)/6>4$. The operator $\sigma^4-1$ contradicts (2) in the first stated range. For (1) take
$$
 U=\left(\sum_{i=0}^{m/d-1}\sigma^{di}\right)
       \prod_{\ell\mid d\ \mathrm{prime}}(\sigma^{d/\ell}-1).
$$
Its character support is exactly the primitive characters of order $d$. Scalar conjugation acts transitively on these characters and preserves the rational isogeny factor. This gives the required nonzero images.

## 2. Passing to the precise character line

Take a rational good-Hecke equivariant map of the Jacobian to one copy of $A_g$ detecting the projection. It exists even if the multiplicity exceeds one, by taking coordinates in the rational isogeny decomposition and clearing denominators. Enlarge the endomorphism order to the ring of integers of the Hecke field by a rational isogeny if necessary. In detail the sum of the images of a lattice for $A_g$ under an integral basis of the larger order is a commensurable Galois-stable lattice at every Tate prime, unchanged at almost all primes. The associated finite Galois-stable subgroup gives the isogeny. Neither the projected nonvanishing nor ranks change.

Apply J. Nekovář, [*The Euler system method for CM points on Shimura curves* (2007), §§3.1–3.4](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf), with $F=\mathbf Q$, split quaternion algebra, the compact open defining $Y$ containing the integral scalars, the above simple quotient, the CM embedding for $y$ and the character inflated from $M'/K$ to $H/K$. The level has full determinant, so the rational base divisor correction, independent of the point, disappears in this nontrivial character. The sum on $H/K$ of the images of $y$ is exactly the corresponding weighted sum of the images of $D$ on $M'/K$. The exclusion of acquisition of CM in Theorem 3.2 holds by construction and §3.4. The theorem gives dimension one for each of the opposite characters after extending the coefficient field at this joint embedding. The same dimensions hold over $M$ since for an inflated character the eigenspace is already fixed by the kernel and rational tensor invariants descend by trace.

## 3. Size of the range

The full marking theorem gives $\gamma\ge7p(p^2-1)/1600$. If $p\equiv3\bmod8$, $a=2$. In general $a\le p^{1/(4\sqrt{\mathrm e})+o(1)}$. To recall the deduction, take $x=p^{1/4+\delta}$ and $z=x^{1/u}$ with $1<u<\sqrt{\mathrm e}$, and $\delta>0$ fixed small. By the short character sum estimate of D. A. Burgess, [*On Character Sums and Primitive Roots* (1962)](https://doi.org/10.1112/plms/s3-12.1.179), the Legendre sum through $x$ is $o(x)$, using the moment parameter $r>1/(4\delta)$. If every prime up to $z$ were a residue, the count of nonresidues through $x$ would be bounded by
$$
       \sum_{z<\ell\le x\ \mathrm{prime}}\lfloor x/\ell\rfloor
                   \le x(\log u+o(1))< (1/2-c_u)x
$$
for some $c_u>0$ by the prime harmonic sum estimate, a contradiction. Now let $u$ approach $\sqrt{\mathrm e}$ and $\delta$ approach zero. Since $2^{\omega(m)}=p^{o(1)}$, the claimed ranges follow.

The result concerns actual division fields. It supplies no bound on $h_K$ in terms of $p$ and no exclusion from the rank-one equations alone.
