# R4551 — Linear pole growth at all precisions for the actual inert Fermat differential by two-ended logarithmic interpolation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-linear-pole-growth-at-all-precisions-for-the-actual-inert-fermat-differential-by-two-ended-logarithmic-interpolation.md)。以下保留全部证明正文。

# Linear pole growth at all precisions for the actual inert Fermat differential by two-ended logarithmic interpolation

Let $q=19$ or $37$ and let $p$ be a sufficiently large prime inert in $K=\mathbf Q(\sqrt{-3})$. On the fixed modular curve of the [proper trace formula](../notes/2026-12-14-a-single-fixed-proper-modular-parametrization-traces-the-true-inert-fermat-differential-to-its-original-rubin-derivative.md), keep the original normalized differential $\alpha=\mathcal H_{q,p}\,dQ/(p\delta Q)$, $\delta=\sqrt{-3}$. Write $A=E_{p-1}$ for the normalized rational Hasse lift. Put $d=p^2-1$, $e=2(p+1)$. For every $H\ge2$ set
$$
 b=\lceil H/d\rceil,\qquad L=H-1+b,\qquad M_H=eL,\qquad
 s_H=H-\lfloor\log_p H\rfloor-1.
$$
There is a rational meromorphic weight-two differential $\alpha^{(H)}$ on this fixed tame curve whose poles occur only at the actual characteristic-zero zeros of $A$, of order at most $M_H$. It is integral on the ordinary completion and congruent there to $\alpha$ modulo $p^{s_H}$. Thus the pole order grows linearly in the desired precision at each study prime. In an integral coordinate at any of these lifted zeros the negative Laurent coefficients of the *actual* differential, written $\alpha=\sum a_i t^i dt$, satisfy
$$
                    \liminf_{n\to\infty}\frac{v_p(a_{-n})}{n}
                       \ \ge\ \frac{d}{e(d+1)}.                        \tag{1}
$$
The same slope bound holds after integral unramified translation of the centre within its residue disc. The normalized rational residue readings from the fixed second-kind test now approach the native derivative's scalar with loss only logarithmic in $H$.

## The common Hasse factor inside the two logarithms

For indeterminates write $P_H(T)=\sum_{l=b}^L c_l T^l$, where
$$
 P_H(T)=T^b\sum_{i=0}^{H-1}
       [u^i]\big((1+u)^{-b}\log(1+u)\big)(T-1)^i .                   \tag{2}
$$
A common denominator for all the coefficients is $\operatorname{lcm}(1,\ldots,H-1)$: the negative integral power has integral binomial coefficients. In any $p$-adically complete integral coefficient algebra, at $T\in1+pR$ one has
$$
                   P_H(T)-\log T\in p^{H-\lfloor\log_p H\rfloor}R .
$$
For the tail of degree $i\ge H$ use the lower bound $i-\lfloor\log_p i\rfloor$, nondecreasing in $i$. At $T\in p^dR$ the polynomial itself has the same divisibility by the leading factor $T^b$. These two estimates also hold for $R=\mathcal O_{K_p}[[Q]]$ with its coefficientwise bounded $p$-adic norm.

For $l\ge1$ let $J_l$ be the output of the [original two-branch formula (5)](../notes/2026-12-14-two-ordinary-weight-one-branches-at-the-inert-study-prime-project-to-the-single-original-fermat-line-throughout-the-noncritical-spectrum.md) with its doubly depleted logarithmic insertion replaced by the undepleted power difference $w^{dl}-\bar w^{dl}$, $w=b_0\bar a_0$ for the two actual lattice elements $a_0,b_0$ in each summand (the integer $b$ in (2) is unrelated). Write both orientations as products of genuine holomorphic harmonic CM theta series of weight $1+dl$. Retain the actual divisibility-by-nine restrictions in the two patches, the subtraction of the inverse cubic character, $36/\delta$, $\Pi_1(U_q+1)$ and the final $[3q]$. The Fourier-index extractions defining these operations are the same for every $l$. In particular at a selected output index they sum the same set of marked lattice pairs with the same old factors. The series $J_l$ has weight $2+2dl$ and a bounded tame level. It is integral at the study prime. Put
$$
                  \alpha^{(H)}
                    =\frac1{p d\delta}\sum_{l=b}^{L}
                                c_l\,\frac{J_l}{A^{el}}\frac{dQ}{Q}.    \tag{3}
$$
These quotients have weight two. The two antisymmetric differences, the old color divided by $\delta$ and the harmonic power divided by $\delta$, give rational Fourier coefficients.

To check (3) at the Tate curve, first perform all old coefficient extractions in each $J_l$. In the expansion of its product with $A(Q)^{-el}$, a marked pair contributing at a given output index now supplies the $l$th power of
$$
              T_+=w^d A(Q)^{-e},\qquad T_-=\bar w^d A(Q)^{-e}
$$
in the two orientations, times the same marked monomial $Q^n$. This operation is made *after* the old extractions, so it does not require a commutation of $A$ with any Hecke operator. At a unit pair both $T_\pm$ are in $1+pR$ and
$$
                  \log T_+-\log T_-=d\log_p(w/\bar w).
$$
The $Q$-dependent contribution of the Hasse lift cancels exactly, at every precision. At a nonunit pair both $T_\pm$ belong to $p^dR$ since the study prime is inert. The estimates following (2) prove the required congruence modulo $p^{s_H}$ with the *true* doubly depleted insertion after division by $pd\delta$. Every coefficient is a finite sum of such comparisons. In particular, after clearing the Hasse denominator the numerator of (3) is an integral global section by the integral Fourier expansion principle. In the same way the difference of consecutive approximants, after clearing $A^{M_{H+1}}$, is globally divisible by $p^{s_H}$. This gives the stated congruence on the completed ordinary open: the limit there exists and is identified with the given overconvergent differential by its Fourier expansion.

## Bounds at the supersingular ends

The Hasse zeros are simple at this tame level. An integral parameter $t$ at a true lifted zero identifies the $H$th increment to the next approximant with a Laurent differential of pole order at most $M_{H+1}$ and coefficients in $p^{s_H}\mathcal O$. For $n$ large let $H_n$ be the largest $H$ with $M_H<n$. The polar coefficient of index $-n$ then has valuation at least $s_{H_n}$. Since $M_H=e(1+1/d)H+O(e)$, this proves (1). Moving the centre at unramified distance in $p\mathcal O$ preserves the lower asymptotic slope: re-expanding a pole $(t-t_0)^{-m}$ adds valuation at least $n-m$ to its contribution at index $-n$, and the slope on the right of (1) is less than one. An integral analytic change of uniformizer preserves the same bound on annuli outside the corresponding smaller disc. More globally, on the locus $v_p(A)\le v$ with normalized integral Hodge frames, the increments have norm at most $p^{-s_H+vM_{H+1}}$. Thus for every $v<d/(e(d+1))$ one obtains a single strict neighbourhood on which the rational differentials converge uniformly. This estimate comes from a proper integral model bound for the entire increment and does not assume uniformity of Fourier expansions on an unspecified neighbourhood.

Apply now the [anchored second-kind pairing](../notes/2026-12-14-half-loss-for-a-fixed-second-kind-fermat-primitive-and-rational-residue-approximants-to-the-entire-original-inert-derivative.md) to (3), with the same characteristic-zero centres and the fixed cusp principal parts; call its rational value $D_H$. Write $D_\infty=288\deg\Phi\,\log_p(\gamma)B'_q(0)/(q c_M p^2\delta^2)$. At each centre the regular $t^n$ coefficient of that primitive loses at most $\lceil\lfloor\log_p n\rfloor/2\rceil$. Consequently
$$
 v_p(D_\infty-D_H)\ \ge\
 \inf_{k\ge H}\left\{s_k-
            \left\lceil\frac{\lfloor\log_p M_{k+1}\rfloor}{2}
                          \right\rceil\right\}
                 = H-O(\log_p(H+1)+1).                                \tag{4}
$$
Use the infimum in the first bound if two rounding jumps coincide. The fixed cusp terms are integral outside the fixed exceptional primes. Uniform convergence on the stated strict neighbourhood or the integral polar coefficient bounds justify taking the residue limit. Formula (4) retains the entire proper trace and the original normalization. It does not establish any upper bound for the valuation of this trace as $p$ varies.
