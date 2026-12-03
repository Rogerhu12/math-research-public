# R41 — The crossed theta differential is p-new and its middle-annulus residue is an original Hadamard value

**已证明的中间结论；主目标未完成。** Fix a sufficiently large inert $p$, an original reference chart $E_b:y^2=x^3-b^2x+t$, and a prime-to-$p$ common full fine level on which the R23 theta section and the R27 reference are defined. Write $M=p+1$, $e^M=p$, $X=T/B=tU/B$, $q=1/B$, and retain R26/R31's primitive multiplier $L_p$ for a single outgoing degree-$p$ isogeny. Thus $v_p(L_p)=0$ and put $\rho=-p/L_p^2$. On the entire full-level $p$-line correspondence with projections $\pi_1,\pi_2$, let $\phi:E_s\to E_t$ be the universal degree-$p$ quotient with tame labels transported by $\phi$.

For two classical weight-one sections $F,G$ with zero outgoing trace as in R26/R29, let $G$ be on the source and $F$ on the target. Take at least one of them to be the R23 theta section or one of its indicated finite tame translates. The other can also be the original Robert reference. The product
$$
     \eta_{F,G}=\operatorname{KS}_s\bigl(G(E_s)\cdot\phi^*F(E_t)\bigr)
 \tag{1}
$$
is a global algebraic holomorphic cusp differential of weight two and is $p$-new at this tame level. On the actual middle annulus of the square supersingular tube, oriented in the direction of the source coordinate, its residue is
$$
 \boxed{\displaystyle
   \operatorname{Res}_{\rm mid}\eta_{F,G}
      = k_b L_p\rho\sum_{m\ge0}
            \kappa_m(F_{\rm tgt})\kappa_m(G_{\rm src})\,\rho^m .}
 \tag{2}
$$
The scalar $k_b$ is the fixed, nonzero Kodaira–Spencer coefficient defined by $\operatorname{KS}(\omega^{\otimes2})=k_b\,dt/(1-z)$ in this primitive chart, $\omega=dx/(2y)$. It is independent of $p$. The two indicated markings in (2) are the actual source and its Frobenius-transported target. Choosing $G$ on the source by the finite change of tame basis that identifies its germ with $F_\theta$ on the target gives the **square** $\kappa_{\theta,m}^2$ in (2), including all the original zero coefficients. In this matching the residue has exact $p$-adic valuation $5$ outside a finite set of primes, by the first fixed nonzero coefficient at $m=4$. The same valuation holds in the matched theta–reference case of R25.

## The two traces and the original marked scalars

In primitive frames $\phi^*\omega_t=\lambda\omega_s$, the right hand side of (1) is $G_s\lambda F_t\,\pi_1^*\operatorname{KS}(\omega_s^{\otimes2})$. Both sections are algebraic on a common tame level and pullback of invariant differentials by $\phi$ gives a morphism of the Hodge lines. On the compactified curves in characteristic zero both degeneracy maps and the isogeny on identity components extend in the standard Tate cusp charts. The possible logarithmic pole of the weight-two Kodaira–Spencer image at a cusp is removed by the cusp section factor, whose pullback is cuspidal at every cusp. Thus (1) is an algebraic holomorphic differential. Its $\pi_1$ trace is zero, because $\sum_C\lambda_C F_t=0$ on the full determinant-$p$ component. For theta this is the adelic full-level spherical equation R26. For the reference the initial R29 divisor argument gives the equation on the whole modular family, as checked in R37 for $b=1,3$. For the theta form R26 likewise gives an identity of the full adelic section, hence it holds on every component.

By naturality of the alternating de Rham pairing and the Kodaira–Spencer map, as used in R26,
$$
          \pi_2^*\operatorname{KS}(\omega_t^{\otimes2})
             =(\lambda^2/p)\,\pi_1^*\operatorname{KS}(\omega_s^{\otimes2}).
$$
The same differential is consequently $F_t(p/\lambda)G_s\,\pi_2^*\operatorname{KS}(\omega_t^{\otimes2})$. For the reverse trace the incoming lines are the outgoing dual quotients from the target, with primitive multiplier $p/\lambda$. The dual map transports the target tame basis to $p$ times the original source basis, since $\phi^\vee\phi=[p]$. Correcting that central scalar multiplies the theta section by its central character $\eta(p)^{\pm1}=-1$ for $\eta=\chi_{-4}$. For a Robert reference the same sign follows from invariance of the complete marked divisor under $[-p]$ and its oddification under $[-1]$. A simultaneous finite translate of the tame basis commutes with the central scalar. Thus $\operatorname{Tr}_{\pi_2}\eta_{F,G}=0$ by the outgoing equation for $G$. This keeps the correct Weil pairing component in each direction.

In characteristic zero the $p$-old weight-two cuspidal space at a hyperspecial tame level is the sum of the pullbacks under the two degeneracy maps. The trace of a differential is adjoint to pullback under integration against the Petersson pairing, by change of variables on the finite covering away from its branch points. The joint trace kernel is therefore precisely the orthogonal $p$-new space. This proves the first assertion without claiming that the product is an individual Hecke eigenform.

## Identification of the middle branch

From the Newton polygons of R37, $B(et)$ and $U(et)$ are integral formal series with constant term one. Thus $X(et)/e=t+O(t^2)$ and its formal inverse have integral coefficients. The map $X$ identifies the open disks $v(t)>1/M$ and $v(X)>1/M$ isometrically. For each fixed source value
$$
                  1/M<\sigma=v(X_s)<p/M
$$
the same is true of $\rho/X_s$ because its valuation is $1-\sigma$. There is exactly **one actual outgoing branch** for which the target is in that small disk. It is given by $t=X^{-1}(\rho/X_s)$.

Here are details that distinguish this branch from a choice among infinitely many period preimages. R31 gives the cleared target equation $B(t)-(X_s/\rho)T(t)=0$ for every genuine outgoing quotient. Consider a closed source disk $v(X_s)\ge\sigma$ and choose a rational $\delta$ with $1/e_2<\delta<\sigma/p$. On $v(t)=\delta$ (in particular $\delta<1/M$), the two Newton polygons give $v(B)=M\delta-1$ and $v(T)=\delta$. Hence $v((X_s/\rho)T)-v(B)\ge\sigma-p\delta>0$. By Weierstrass preparation on this target disk, the equation has $M$ roots with multiplicities in $v(t)>\delta$, with none on its boundary, exactly as $B(t)=0$ does. At $s=0$ the $M$ actual roots are the distinct first-division targets. All genuine targets over the closed source disk stay in this domain: the inverse images of its inside and exterior in the finite analytic line scheme are open and closed because the boundary contains no root. Each nonempty open-and-closed piece maps surjectively to the connected source disk since that scheme is finite étale. There is no exterior point over the center. Moreover the multiset of the $M$ actual target parameters equals the full roots there: near the center this follows from distinctness, and the two monic polynomials have analytic coefficients (the isogeny norm on one side, Weierstrass preparation on the other), hence agree on the source disk by the identity theorem. The single preimage $X^{-1}(\rho/X_s)$ in the target small disk is simple by the Wronskian. These identifications patch over the indicated open middle annulus.

Put $h_{F,t}(X)=B(t(X))F_{\rm tgt}(t(X))$ and similarly $h_{G,s}$ for the source. On this branch $X_t=\rho/X_s$ and $\lambda B_s=L_p T_t$. Since $dX_s=ds/((1-z_s)B_s^2)$, (1) is exactly
$$
         k_b L_p\rho\,h_{F,t}(\rho/X_s)h_{G,s}(X_s)
                                      \frac{dX_s}{X_s}.
$$
Both series converge throughout this annulus, uniformly on closed subannuli. Its Laurent constant gives (2). At any sufficiently large good prime the two scaled series $h_F(eW),h_G(eW)$ have integral coefficients, by the inverse coordinate formula and integrality of the fixed tame forms. Thus each summand inside (2) has valuation at least $m(1-2/M)$. In the matched square case $h_F=h_G$ has support on $4\mid m$, starts exactly at $m=4$ and has unit leading coefficient for all sufficiently large $p$, by R25. Terms with $m\ge8$ have valuation greater than $4$ for large $p$, whereas the first term has valuation exactly $4$. The multiplier $k_b L_p\rho$ contributes one, proving the stated valuation. For the theta–reference pairing the same argument uses $\kappa_{b,4}\ne0$ from R25 and the theta support.

To match the two markings, lift both transported prime-to-$p$ bases at the square centers to the common characteristic-zero Weierstrass chart. They differ by one element of $\mathrm{GL}_2(\mathbf Z/N)$ at the chosen common tame level $N$, and their lifts over each disk are determined by the center because the tame torsion is étale. Choosing $G$ as the deck translate of the target global section therefore gives equality of the two functions as germs in the common underlying family. If the target realization also uses a coefficient conjugation, take that whole target section on both sides before the deck translate. There are only finitely many such tame choices and algebraic coefficient conjugates as $p$ varies. Alternatively (2) itself always holds with the precisely indicated two, potentially distinct, germs.

In the exact square matching, R25 gives for $4\mid m$
$$
 \kappa_{\theta,m}^2=(C\ell c_\theta^2)^{-1}
       (\ell^4/\bar u^2)^m\,\kappa_{b,m}\kappa_{d,m}.
$$
For $4\nmid m$ the theta coefficient vanishes. This retains each original arithmetic scale when (2) is used for the original two central rows. The nonzero middle residue comes already from the fixed index $4$.

## The remaining secondary term on this correspondence

There is a related true scalar trace which locates the role of the original slope. With $I=I_\theta$ from R27 and $G=F_b$ in the source marking, write $\omega_G=h_{G,s}(X_s)\,dX_s/X_s$, whose central residue is $a_0=G(0)$. On the same middle branch,
$$
 \operatorname{Res}_{X_s}\bigl(I(t(\rho/X_s))\,\omega_G\bigr)
   =\sum_{m>0}\frac{\kappa_{\theta,m}\kappa_m(G)}m\,\rho^m .
$$
This converges and has valuation four for sufficiently large $p$ and the matched markings, since the additional loss is at most $\log_p m$ and $4$ is a unit. In contrast the **full outgoing** trace of the primitives equals $M I_*$ by R37(10), so the residue from all the other outgoing branches, taken together in the source orientation, is exactly $M a_0 I_*$ minus that displayed sum. Hence the nonzero single-branch term can cancel against the other branches even when $I_*=0$. This identity keeps the finite geometric component and the original signed endpoint separate.

Locally one may replace the target factor $F_\theta$ in (1) by the unique R40 analytic angular antiderivative $W_\gamma$. The resulting analytic differential has zero outgoing trace by R40 and the same middle-branch computation with $h_W=BW_\gamma$. Its constant coefficient is $-I_*$, while its positive coefficients are $\log\gamma\,\kappa_{\theta,m}/(\gamma^m-1)$ for $M\mid m$ only. This local substitution does not establish a global algebraic modular differential. In particular the global characteristic-zero $p$-new space for (1) has no Hecke-equivariant isogeny projection onto the good-reduction $E_d$ at $p$: its new automorphic constituents have conductor exponent one at $p$, whereas the representation of $E_d$ is unramified there. The original usual Selmer implication comes from the signed slope comparison of #17, not from the characteristic-zero $p$-new class or its middle residue.
