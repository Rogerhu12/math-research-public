# R1596 — Finite linear ray sums and one simultaneous graph moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-finite-ordinary-ray-sums-on-all-linear-subgroups-and-the-exact-two-prime-denominator-of-one-graph-moment.md)。以下保留全部证明正文。

# Finite ordinary ray sums on all linear subgroups and the two-prime denominator of one graph moment

**Proved.** Fix $E_1:y^2=x^3+1$ with its Néron lattice $\Omega_\infty\mathcal O$ for $\mathcal O=\mathbf Z[(1+\sqrt{-3})/2]$, and a list $S_1,\ldots,S_n$ of the original holomorphic degree-$90$ sections $C=s_{225}$ or $V=a_{5625}/a_{5625}(0)$. The dimension is arbitrary but fixed. At a sufficiently large ordinary split prime $p=\pi a$, $a=\bar\pi$, use the [actual $a$-direction values](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). For **every** $h\ge1$ and every subgroup $H\subset E_1[a^h]^n$ of cardinality $p^e$, including nonfree subgroups over $\mathbf Z/p^h$, the numbers
$$
                    a^{-e}\sum_{P\in H}\prod_{i=1}^n S_{i,a}(P_i)       \tag{1}
$$
belong to a single finite subset of the fixed old number field. The set does not depend on $p,h,e,H$. The theorem does not require a choice of a quaternion generator or a primitive direct summand.

In dimension two use $C,V$ in this order. Put
$$
 H_h(k)=a^{-h}\sum_{P\in E_1[a^h]} C_a(P)V_a([k]P),
 \qquad H_0=0 .
$$
For $D=p^{h-1}$, $g=1+p$ and $\Delta=\mu_{p-1}$ form the **same** finite-alphabet moment at the two primes:
$$
 T_h=\sum_{j=0}^{D-1}j\sum_{\epsilon\in\Delta} H_h(\epsilon g^j).
                                                                    \tag{2}
$$

Let $A_\pi=\int\ell(u)\,d\nu_{\pi,C}$, $\ell(u)=\log_p(u)/\log_p(g)$, and set
$$
          s_\pi=v_\pi\big(A_\pi \,\nu_{\pi,V}(1)\big)
$$
with the same definition at $a$. As usual $\nu(1)$ denotes total mass. Put $v(p)=1$. For every $h\ge1$ the two denominator exponents are
$$
 \boxed{\qquad
 \max(0,-v_\pi(T_h/D))=(h-1-s_\pi)_+,\qquad
 \max(0,-v_a(T_h/D))=(h-1-s_a)_+ .\qquad}                              \tag{3}
$$
The reference masses $1-\eta_{\pi,V}/a$ and $1-\eta_{a,V}/\pi$ are nonzero by complex absolute value, whether or not they are units. Thus at the two original ordinary markings where the [usual comparison](../notes/2026-12-10-one-rational-ordinary-lattice-with-an-exact-global-logarithmic-denominator.md) holds, the entire usual primary group is finite exactly if **both** denominators of this one number eventually grow. In the infinite case all $T_h/D$ belong to a fixed lattice of the old field, without even one varying bad denominator.

## Finite places and descent

Take the old field large enough to contain $K=\mathbf Q(\sqrt{-3})$ and the old data and characters. By the algebraic connected-value expression of the opposite-ray theorem, the Galois action over this field on all components is the same scalar unit modulo $p^h$. It permutes $H$, proving descent. Outside $(a)$ the denominator in (1) does not intervene, and the integral model bound of that theorem applies to all the factors, including at the finitely many old places up to fixed scalings.

At $(a)$ choose the corresponding connected Igusa marking. The $S_{i,a}$ are the additive transforms of integral measures and the product is the transform of the product measure. Summation over $H$ gives $p^e$ times the mass of its annihilator by finite additive orthogonality. Division by $a^e$ leaves an integral value. This proof works at each embedding over this prime with the corresponding conjugate data.

## A compact complex estimate after changing the lattice

Fix one complex embedding, scaling coordinates by $\Omega_\infty$ so the base lattice is $L=\mathcal O^n$. Use the standard Hermitian form $\langle v,w\rangle=\sum\bar v_iw_i$ and $A=\sqrt3/(2\pi_{\mathbf R})$ in these scaled coordinates. Write $S$ for the product section as an entire function in them and $d=90$. Set
$$
 W_v S(z)=\exp\!\left(-d(\langle v,z\rangle+\|v\|^2/2)/A\right)S(z+v).
$$
Thus $W_l S=S$ for $l\in L$ since $d$ is even. The product $W_vW_w$ differs from $W_{v+w}$ by $\exp(d(\langle v,w\rangle-\langle w,v\rangle)/(2A))$, equal to one when $\langle v,w\rangle\in\mathcal O$.

Represent $H$ by a subgroup of the lattice $(\pi^h/a^h)L$ modulo $L$: more precisely let $M$ be the inverse image of $H$ there. This maps onto $H$ since multiplication by $\pi^h$ is a unit modulo $a^h$. It is an $\mathcal O$-module, since the action modulo $a^h$ on $H$ is by rational integer scalars. Pairings within $M$ are integral since $\pi^h/a^h$ has absolute value one. For each $v\in M$ the point value in (1) is exactly $W_v S(0)$ by the special integral-norm lift identity (5) of the opposite-ray theorem. This is why no free choice of roots of unity may be inserted in (1).

Let $L_0=\{l\in L:\langle l,M\rangle\subset\mathcal O\}$. Then $[L:L_0]=p^e$: the ordinary alternating pairing $(\langle l,v\rangle-\langle v,l\rangle)/\sqrt{-3}$ modulo $\mathbf Z$ is perfect between $L/p^hL$ and $p^{-h}L/L$, and its annihilator condition for $M$ is Hermitian integrality because $M$ is closed under $\mathcal O$. Also $M\cap L\subset L_0$. Hence $L'=L_0+M$ is an integral Hermitian lattice of the same covolume as $L$, since $[L':L_0]=|H|$. It is self-dual.


Use the mean square norm of a section, integrating its squared modulus times $e^{-d\|z\|^2/A}$ against probability Haar measure on the period torus. On $L_0$, all $W_v S$ have the original norm, by translation and the Gaussian. Distinct classes of $M/(M\cap L)$ give mutually orthogonal sections there. Indeed the unitary translations $W_l$, $l\in L$, act on these terms by the respective commutator characters. They are distinct because $d$ is prime to $p$ and the classes are distinct in $p^{-h}L/L$. Consequently
$$
               S'=p^{-e/2}\sum_{v\in M/(M\cap L)} W_v S
$$
has the original norm. It is invariant under $W_m$ for $m\in M$ by the integral pairings, hence is a section for $L'$; its normalized norm is unchanged by descent from $L_0$.

Every nonzero vector in $L'$ has squared length a positive integer. A ball of radius $1/3$ therefore embeds in the new torus. The holomorphic mean-value inequality on this ball bounds $|S'(0)|$ by a constant depending only on $n,d$, the fixed covolume and the original norm. This is the desired bound at infinity since $|a|^e=p^{e/2}$. The argument applies to every old conjugate; for embeddings interchanging the primes take complex conjugates first. Fixed field, fixed finite denominators and uniformly bounded archimedean coordinates prove finiteness by discreteness. In particular one needs no classification of unimodular Hermitian forms.

## Removing the inner line without losing either prime

Let $\eta=\eta_{\pi,C}\eta_{\pi,V}$ be the product of the two actual Euler phases. By the opposite-ray identity, for $k$ a unit modulo $p^h$,
$$
 W_h(k)=\sum_{u\bmod p^h}^{\times}
     \nu_{\pi,C}(u+p^h\mathbf Z_p)\,
     \nu_{\pi,V}(ku+p^h\mathbf Z_p)
  =(\eta/a)^h\{H_h(k)-a^{-1}H_{h-1}(k)\}.                         \tag{4}
$$

Indeed the discarded $P$ run through $E_1[a^{h-1}]$, and the remaining classes are precisely the primitive points in that line with their true linear indexing. The sum over $k$ of $W_h(k)$ is zero since the first mass is zero. Inductively $\sum_k H_h(k)=0$ over the units. Thus summing (4) with weight $0\le j<D$ for $k=\epsilon g^j$ yields
$$
  (\eta/a)^h(T_h-\pi T_{h-1})\equiv
             -A_\pi \nu_{\pi,V}(1) \pmod {p^{h-1}\mathcal O}.         \tag{5}
$$
Here $T_0=0$. Under reduction each earlier index occurs $p$ times and the additive offset in their sum multiplies the earlier zero mass. For the left side of (4) the discrete weight is $\ell(ku)-\ell(u)$ modulo $D$; its first integral drops out. This proves (5).

The numbers $T_h$ are integral at the study prime. If $h-1\le s_\pi$, induction in (5) gives $v_\pi(T_h)\ge h-1$. If $h-1>s_\pi$, then $v_\pi(\pi T_{h-1})>s_\pi$, so that $v_\pi(T_h)=s_\pi$ exactly (the coefficients are unramified; the first such layer has $h-2=s_\pi$). This proves the first formula of (3).

For the other use the full line including zero. Write $H_h^\pi$ for the same sum with $\pi,a$ interchanged. Then
$$
                   H_h(k)=\eta^{-h} H_h^\pi(k^{-1}).                 \tag{6}
$$
Indeed the analogue of the left side of (4) summing all $u$ with the full measures is $(\eta/a)^h H_h(k)$. By finite additive Fourier inversion of both factors, the same sum is
$$
         p^{-h}\sum_{P\in E_1[\pi^h]} C_\pi([-k]P)V_\pi(P)
                         =a^{-h} H_h^\pi(k^{-1}),
$$

using evenness. This proves (6) with no uncomputed phase. On inverting the index, its weight changes sign modulo $D$. Hence $T_h\equiv-\eta^{-h} T_h^\pi$ modulo $D$ at $(a)$, by integrality of the whole-line terms. Applying the previous argument with the markings exchanged proves the second formula of (3).

In the infinite case the integrality assertion applies at all places over $p$: the original target has rational Taylor coefficients, so its vanishing condition is independent of the old embedding, and replacing the reference by an old conjugate only changes the nonzero reference mass in the argument. Away from $p$ there are only the fixed denominators of (1). Formula (3) leaves open the exclusion of these simultaneous integral moments for infinitely many study primes. In particular a finite range for each summand in (2) is not a bound independent of $h$ for the weighted sum itself.
