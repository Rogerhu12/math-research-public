# The uncorrected supersingular modular-symbol comparison stops at one digit

**Proved intermediate result.** The infinitude target remains open.

Let $d=137$ or $219$, let $f=f_d$ be the elliptic form at $N=32d^2$, and let $g=\operatorname{AI}_{\mathbf Q(i)}^{\mathbf Q}(\psi_d^p)$. Fix a sufficiently large good inert prime $p$. Write $w_g(r)$ for the plus projection of $\operatorname{Re}(2\pi i\int_{i\infty}^r g(z)dz)$ with any fixed scaling making the word integral with a unit reference. Write $w_f(r)=s_d(pr)$ with the same original elliptic word as the four-digit comparison. The integral bottom evaluation in the Pollack–Weston comparison is proportional to the latter modulo $p$. There is no $p$-adic unit $u$ such that $w_g(r)\equiv u w_f(r)\bmod p^2$ holds at every rational cusp. This holds for each of the two curves individually and for each such $p$.

Take a Gaussian residue class $a\equiv 1\bmod 4d,\ a\equiv i-p\bmod p^2$. The Chinese remainder theorem makes this an invertible class. The ray class of $(a)$ contains infinitely many prime ideals. One can take residue degree one over $\mathbf Q$: degree-two prime ideals have $O(\sqrt X)$ count to norm $X$, whereas the fixed ray class has positive prime-ideal density. Since the field has class number one, a prime ideal in this ray class has a Gaussian generator $\alpha$ satisfying *both* specified congruences: its quotient by $(a)$ has generator congruent to one at the modulus. Put $\ell=N\alpha$. Exclude the old primes and $p$. The first congruence removes the old finite character, so
$$
 a_\ell(f)=\alpha+\bar\alpha\equiv-2p\pmod{p^2},\qquad
 a_\ell(g)=\alpha^p+\bar\alpha^p\equiv0\pmod{p^2}.
$$
The same class gives $\ell\equiv (i-p)(-i-p)=1\bmod p^2$.

For a weight-$k$ form of level prime to $\ell$ with trivial character, the integrated Hecke identity, including the bottom-polynomial weight, is
$$
 a_\ell w(r)=\ell^{k-2} w(\ell r)
                +\sum_{j=0}^{\ell-1} w((r+j)/\ell).
$$
It follows by integration of $T_\ell$ from infinity and passes to real plus projections and their period scalings. For $w_f(r)=s_d(pr)$ the same identity follows by replacing $j$ by $pj\bmod\ell$ and using integer-translation invariance. The two weights are $2,p+1$. Their factors are congruent modulo $p^2$ since $\ell\equiv1\bmod p^2$. A pointwise congruence would imply $u(a_\ell(f)-a_\ell(g))w_f(r)=0\bmod p^2$ at every cusp. At the actual fixed-denominator reference $r=b_p/h$ of the four-digit proof, $pb_p\equiv b_0\bmod h$ and $w_f(r)=s_d(b_0/h)$ is a unit. This contradicts $a_\ell(f)-a_\ell(g)\equiv-2p\bmod p^2$.

This excludes one proportionality of the two original words on all cusps. Divisibility in a particular weighted sum, or a comparison including a genuine correction, calls for its own arithmetic argument.


## Source normalization

The actual integral word and its fixed-denominator unit reference are those in [the complete CM four-digit calibration](R102-supplement-the-original-supersingular-coefficient-as-a-four-digit-cm-torsion-sum.md), which records the published Pollack–Weston comparison and its exact original conductor. The [mixed two-layer negative test](R102-supplement-the-second-signed-digit-and-the-mixed-two-layer-kernel.md) uses only the first digit after its exact parent relation, so the present obstruction does not invalidate that calculation.
