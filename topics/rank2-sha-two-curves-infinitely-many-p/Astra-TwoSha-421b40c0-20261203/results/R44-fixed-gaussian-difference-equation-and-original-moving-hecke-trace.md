# R44 — A fixed algebraic Hecke difference equation detects the signed slope at every inert prime

**已证明的中间结论；主目标未完成。** Work on either original reference chart with the whole algebraic theta form $F=F_\theta$ of R23 and a fixed fine tame level $N$. Fix once and for all a Gaussian integer $\alpha\equiv1\bmod N$ such that its angular ratio $\gamma$ is not a root of unity. Use the convention that the fixed coprime geometric isogeny branch at the marked CM center acts by $X(A_\alpha)=\gamma X$; according to the CM orientation $\gamma$ is $\alpha/\bar\alpha$ or its inverse. Let $b_\alpha$ be the normalized primitive-frame multiplier with $b_\alpha(0)=1$ and $b_\alpha=B(A_\alpha)/B$. The branch $A_\alpha$ and multiplier $b_\alpha$ are algebraic germs over a fixed number field. Indeed the fixed prime-to-level isogeny of degree $\mathrm N\alpha$ lies on a finite algebraic modular correspondence; its branch through the actual CM endomorphism is étale over the source in characteristic zero. The primitive-frame choice is an algebraic fourth-root rescaling, using the root prescribed at the marked center.

Let $X=tU/B$. The unique formal scalar with zero constant term satisfying this fixed algebraic difference equation is
$$
 b_\alpha(t)H_\alpha(A_\alpha(t))-H_\alpha(t)=F(t),\qquad
 H_\alpha(t)=\frac1{B(t)}
          \sum_{m>0}\frac{\kappa_{\theta,m}}{\gamma^m-1}X(t)^m .
 \tag{1}
$$
Indeed $F(0)=0$ and $BF=\sum_m\kappa_{\theta,m}X^m$, so the equation holds coefficient by coefficient, and its homogeneous solutions are $c/B$. All the coefficients in the formal series belong to the same fixed number field. The prime $p$, an angular projection at $p$, and a $p$-adic logarithm are absent from its definition.

Fix any sufficiently large inert $p\nmid N\cdot\mathrm N\alpha$ and a simultaneous original marking as in R27. In a conjugate chart take the corresponding conjugate of the complete data of (1), including the algebraic Gaussian endomorphism and its tangent. Below we choose the very chart on which $I_{*,F_\theta}$ is evaluated; a fixed finite list of simultaneous algebraic conjugates suffices as usual. Let $M=p+1$, $e_2=p(p+1)$, $s_p=\operatorname{ord}(\gamma\bmod p)$ in the norm-one residue group, and $L_p$ be the R31 primitive multiplier. Its order divides $M$. The logarithm $\log_p\gamma$ is nonzero since its local torsion kernel on units contains no globally non-torsion algebraic unit.

The initially formal product $B H_\alpha$ converges on the entire disk $v_p(t)>1/e_2$. At each of the first $M$ actual quotient nodes $a=t_C$ it has the exact value
$$
  (\log_p\gamma)\,(B H_\alpha)(a)=
            \frac1{|O_a|}\sum_{w\in O_a}I_F(w).
 \tag{2}
$$
Here $O_a$ is the orbit of $a$ under the single actual branch $A_\alpha$ on these nodes, and $I_F$ is the genuine R27 primitive of $FB\,d\log X$ based at zero. In particular
$$
    \frac{\log_p\gamma}{M}\sum_{C}(BH_\alpha)(t_C)=I_{*,F}.
 \tag{3}
$$
There is a corresponding identity for the **whole genuine outgoing trace** as a meromorphic source germ at the square center:
$$
 \boxed{\displaystyle
 \sum_C\lambda_C(t)\,H_{\alpha,\rm tgt}(t_C(t))
               =-\frac{pM}{L_p\,T_s(t)\log_p\gamma}\, I_{*,F}.}
 \tag{4}
$$
The target data here are the fixed germs of (1) in the prescribed R27 Frobenius marking, and $T_s=tU$ is on the source. Thus an infinite original usual $p$-primary group forces this complete moving germ to vanish. No tame or principal generation assumption occurs in (3) or (4).

## One cyclic average at a fixed prime

By the even Newton polygon of R37, $T$ has no nonzero zero in $v(t)>1/e_2$. The function $I_F$ is consequently analytic throughout this open disk, because $F\,dt/((1-z)T)$ is regular there, and one can integrate on strict closed disks by slightly enlarging the radius first. The true prime-to-$p$ branch $A_\alpha$ is an integral disk automorphism (unit tangent), preserves each strict disk and acts on every first-layer node by its actual permutation. Its iterates have bounded integral coefficients, and $(A_\alpha)^{s_p p^k}\to{\rm id}$ uniformly on every strict closed disk as in R40: on each finite Taylor truncation one uses $X^{-1}(\gamma^{s_p p^k}X)$, and the tails are bounded by the integral coefficients. The prime-to-$p$ isogeny is normalized by its fixed algebraic CM branch and multiplies the ordinary rational full tame marking by the identity because $\alpha\equiv1\bmod N$. The conjugation of the multiplier when crossing the supersingular Frobenius is precisely the one in R31.

On any such closed disk inside $v(t)>1/e_2$ form the averages
$$
       V_k(t)=\frac1{s_p p^k}\sum_{j=0}^{s_p p^k-1}
                                  I_F(A_\alpha^j(t)).
$$
For $k$ sufficiently large the composition operator $P$ of $(A_\alpha)^{s_p p^k}$ satisfies $\|P-1\|<1$ on that disk's Tate algebra. For $u\ge0$, $V_{k+u}=p^{-u}\sum_{i<p^u}P^iV_k$. Expanding in $P-1$, the coefficient of $(P-1)^j$ is $\binom{p^u-1}{j}/(j+1)$ for $j<p^u$ and otherwise zero. These coefficients tend to $(-1)^j/(j+1)$ and the terms have a uniform geometric majorant multiplied by $|j+1|_p^{-1}$. Hence the averages converge in the Tate algebra. On a smaller disk near zero use $I_F=\sum_{m>0}\kappa_{\theta,m}X^m/m$ and
$$
 \lim_k\frac{\gamma^{m s_p p^k}-1}
                   {s_p p^k(\gamma^m-1)}
        =\frac{m\log_p\gamma}{\gamma^m-1}.
$$
The resulting limit is $(\log_p\gamma)BH_\alpha$. A single cyclic average was essential: this formula retains also $s_p\nmid m$. It is not the independent finite tame projector followed by a principal average used to define the different solution in R40.

At a first node the cyclic permutation has order $s_p$ (or its inverse action, with the same orbit). The finite averages are exactly the mean on this orbit for every $k$. This proves (2), and summing the orbit means with their actual multiplicities proves (3). In particular $H_\alpha$ has meromorphic continuation throughout $v(t)>1/e_2$ and its only possible poles there are the simple first-layer zeros of $B$.

For (4) take the source variable sufficiently near zero and sum the finite target averages over the genuine outgoing $p$-lines. Under the prime-to-$p$ isogeny square the target list after the power $A_\alpha^j$ is the full target list from the conjugate source branch applied $j$ times to the source. This moving square holds first as germs by unique lifting of the coprime kernels and quotienting by their sum; it holds on a common neighborhood for purposes of the sum. More explicitly for each fixed $j$ it gives a germ identity with sum $M I_{*,F}$ by R37(10); for all $j$ the trace of the corresponding analytic integrands extends on a single small source disk whose targets lie in $v(t)>1/e_2$, since every $A_\alpha^j$ is an isometry. The identity theorem gives the same sum on that common disk. Uniform convergence in the target Tate algebra now yields $\sum_C (BH_\alpha)(t_C(t))=M I_{*,F}/\log_p\gamma$. The identity $\lambda_C T_s=-p B(t_C)/L_p$ of R31 proves (4) away from poles and then as a meromorphic germ. This argument never chooses an individual complex period above an isogenous quotient or replaces the full actual target by the source determinant component.

## Radii and the unprojected higher equation

The formal radius here is that of $H_\alpha$ at $t=0$ with $v_p(p)=1$. If $I_{*,F}\ne0$, (3) gives a nonzero numerator at at least one first node. Hence the radius is exactly $p^{-1/M}$ for every such $p$, without a generation hypothesis. If $s_p=M$, every value in (2) is $I_{*,F}/\log_p\gamma$. When $I_{*,F}=0$ they all vanish, division by each simple zero of $B$ is regular, and
$$
                R_p(H_\alpha)\ \ge\ p^{-1/(p(p+1))}.
 \tag{5}
$$
This only uses tame generation; the valuation of $\gamma^M-1$ can exceed one. If $s_p<M$, (3) supplies the full polar mean; in general it cannot be replaced by an individual coset vanishing.

If the fixed $\gamma$ happens to generate the **whole** compact angular group at this $p$, there is also an unprojected version of R40. Write $\gamma=\zeta u$ with $\zeta$ generating $\mu_M$ and $u$ generating the principal group, and put $P_\beta G=b_\beta G(A_\beta)$. These commuting integral disk actions for the two factors can be obtained as limits of powers of the original Gaussian branch, exactly as in R24. The $M$ tame eigenspaces split the full analytic space on each strict disk. On a nontrivial eigenspace where $P_\zeta$ has eigenvalue $\zeta^h\ne1$, one has
$$
       P_\gamma-1=(\zeta^h-1)+\zeta^h(P_u-1).
$$
On each radius $R<1$ the operator norm of $P_u-1$ is at most $\max(|u-1|,R)<1$: $A_u$ has unit tangent $u$, integral higher coefficients, and $b_u$ is integral with constant one. Since $|\zeta^h-1|=1$, Neumann inversion works on each such disk and the inverses are compatible. It preserves the actual zero-trace space, by the angular covariance in R40(8) and convergence of the finite analytic trace. On the invariant tame component $P_\gamma-1=P_u-1$ and R40 applies with the true generator $u$. Thus in this case $I_{*,F}=0$ is equivalent to the existence of a whole-disk analytic solution of $(P_\gamma-1)^2 Z=F_\theta$ with the **unprojected** algebraic right hand side. Such a solution may be taken with zero moving trace. Also the first center-normalized solution $H_\alpha$ is analytic throughout the disk if $I_{*,F}=0$. Indeed the first lift on the invariant component then has zero center by R40; each nontrivial tame component has zero center automatically, and the sum is the unique normalized solution of (1).

One may always choose a prime-dependent algebraic $\alpha$ generating the two angular factors by CRT modulo $N p^2$; claims about a *fixed* $\alpha$ in this paragraph require the displayed local generation. The source-local identity (4) for a fixed $\alpha$ has no such restriction. Its coefficients are values of the actual $p$-adic continuation at the isogeny fiber. Although the formal solution and its defining difference equation are fixed over a number field, a common characteristic-zero algebraic value for these analytic Hecke traces has not been established. The finite/infinite-prime conclusion therefore still requires a horizontal arithmetic argument.
