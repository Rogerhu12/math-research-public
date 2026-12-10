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


## 补证：Initial interval cancellation for all ordinary ray primitives

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-power-saving-for-every-cyclic-interval-and-higher-primitive-of-the-original-ordinary-ray.md)。以下保留全部证明正文。

# A power saving for every cyclic interval and higher primitive of the original ordinary ray

Fix a good ordinary split prime $p>3$ in the physical degree-ninety comparison, $p=\pi\bar\pi$. For $N=p^h$ put $\rho=\pi^h$, $G_h=(\mathbf Z/N)^\times/\mu_{p-1}$ and $n=|G_h|=p^{h-1}$. Denote by $A_{h,S}$ the actual group row of [the opposite-ray normal basis](../notes/2026-12-10-the-integral-opposite-ray-normal-basis-and-the-exact-dual-fourier-law-for-the-physical-ordinary-ratio.md), with $S=C=s_{225}$ or $V=a_{5625}/a_{5625}(0)$. We prove at every complex embedding, uniformly in the initial point, chosen generator of $G_h$, and length at most $n$,
$$
 \left|\sum_{j\text{ in a cyclic interval}}
       \left(A_{h,S}(g^j)-\frac{\nu_{\pi,S}(1)}n\right)\right|
        \ll_p N^{5/12}(\log(2N))^{3/2}.                             \tag{1}
$$
Constants can depend on the fixed curve and old sections. The mean being removed is exactly zero for $C$. For the unique zero-mean solution $X_{h,r}$ of $(g-1)^rX=A_{h,C}$ on the cyclic row over characteristic zero, the sup norm satisfies
$$
 \|X_{h,1}\|_\infty\ll_p N^{5/12}(\log(2N))^{3/2},\qquad
 \|X_{h,r}\|_\infty\ll_{p,r} N^{r-1+5/12}(\log(2N))^{1/2}
                                      \quad (r\ge2).                 \tag{2}
$$
These are archimedean estimates on the unmodified rows, independent of the value of the central logarithmic derivative.

## The primitive sum on the opposite two-dimensional lattice

It suffices first to bound a primitive multiplicative Fourier evaluation $\widehat A_{\pi,S}(\chi)$ of conductor $N$ and $\chi$ tame-trivial. From [the exact opposite-ray transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md), it is a scalar of absolute value $N^{-1/2}$ times the full primitive sum of the actual $S_{\bar\pi}$ values on $E_1[\bar\rho]$, with character $\chi$ in its original scalar index. Changing a generator introduces a factor of absolute value one. We work on this opposite line; switching the two markings gives the same proof. Write $\Lambda=\Omega_\infty\mathcal O_K$, $\mathcal O_K=\mathbf Z[\omega]$ with $\omega^2+\omega+1=0$. Use the lifts $\Omega_\infty z/\bar\rho$ for $z\in\mathcal O_K$ in a fixed fundamental parallelogram multiplied by $\bar\rho$. Each residue class modulo $\bar\rho$ occurs once, taking the parallelogram half-open. The torsion phase for these lifts is
$$
 S_{\bar\pi}(\Omega_\infty z/\bar\rho)
       =e_N(c\,Nz)\,S^*(\Omega_\infty z/\bar\rho),\qquad
 S^*(v)=e^{-90|v|^2/(2A_\Lambda)}S(v),                              \tag{3}
$$
where $Nz=z\bar z$ in the argument of $e_N(x)=\exp(2\pi_{\mathbf R}ix/N)$ denotes the norm of the lattice element, and $c$ is an integer modulo $N$ independent of $z$. Indeed the exponent in the sigma multiplier for a CM endomorphism fixing the whole torsion line is proportional to $|\Omega_\infty z/\bar\rho|^2$, with sign killed by $90$ and exponent prime to $N$ as in the Fourier comparison. Thus its formula for integer lifts extends with the quadratic norm $z\bar z$ to these particular lifts. The smooth function $S^*$ and its first real derivatives are bounded where its argument ranges. This use of a compact fundamental parallelogram does not require $S^*$ itself to be a scalar periodic function.

For $z=x+y\omega$, the multiplicative character has the form $\chi(x+\lambda_h y)$ with $\lambda_h$ the reduction of $\omega$ under $\mathcal O_K/\bar\rho\simeq\mathbf Z/N$; extend it by zero on nonunits. The norm in (3) is $x^2-xy+y^2$. The parallelogram has $O(\sqrt N)$ integer $y$ rows. For fixed $y$, the allowed $x$ form a consecutive interval of length at most $C_0\sqrt N$. On it the smooth weight in (3) has bounded sup norm and total variation bounded by a fixed constant, because a step in $x$ has length $|\Omega_\infty|/\sqrt N$ in the argument. Partial summation reduces every such row to the unweighted interval estimate below, including all prefixes. Global conjugacy changes the old section among finitely many choices, the generator by a unit and, if necessary, interchanges the two CM places. This leaves these bounds uniform in the embedding.

## One differencing step and a complete stationary-phase estimate

Let $I$ be any interval of length at most $C_0\sqrt N$, $b\in\mathbf Z_p$ arbitrary, and $F(x)$ an integral polynomial of degree at most two. Uniformly for primitive $\chi$ modulo $N$ we claim
$$
       \left|\sum_{x\in I}\chi(x+b)e_N(F(x))\right|
                         \ll_{p,C_0}N^{5/12}\sqrt{\log(2N)}.          \tag{4}
$$
The finitely many small $h$ can be absorbed in the fixed-$p$ constant. Put $s=\lfloor h/3\rfloor$ and take $H\asymp_p p^{h/6}$ so $H p^s\le p^{h/2}/p^2$ for large $h$. Apply van der Corput by the shifts $j p^s$, $1\le j\le H$. More explicitly extend the sequence by zero, average these translations and use Cauchy–Schwarz on the union of the translated intervals, of length $O_{C_0}(\sqrt N)$. Writing $L=C_1\sqrt N$ with fixed $C_1$ gives
$$
 |S_I|^2\ll_{C_0} L^2/H+
          (L/H)\sum_{j=1}^{H}
          \left|\sum_{x\in I\cap(I-jp^s)} a_{x+jp^s}\bar a_x\right|.
                                                                    \tag{5}
$$
For $d_0=jp^s$, let $v=v_p(d_0)$, $e=h-v$ and $q=p^e$. The permitted shifts give $e\ge h/2+1$ for large $h$. The difference of the two quadratic phases is linear with its nonconstant coefficient divisible by $d_0$. Its exponential hence has modulus $q$. On the unit classes put $X=x+b$; both factors are zero off these classes. Write $\chi(1+w)=e_N(\lambda\log(1+w))$ on $p\mathbf Z_p$, $\lambda\in\mathbf Z_p^\times$ since $\chi$ is primitive for $h\ge2$. Up to constants, the complete additive twists of the differenced sequence are sums modulo $q$ of
$$
      e_q\big(f(X)\big),\qquad
      f(X)=\lambda p^{-v}\log(1+d_0/X)+kX,\qquad X\in\mathbf Z_p^\times
$$
for varying integral $k$. The derivatives on each unit residue class give
$$
 f'(X)=k-\frac{\lambda(d_0/p^v)}{X(X+d_0)},\qquad
 f''(X)=\frac{\lambda(d_0/p^v)(2X+d_0)}{X^2(X+d_0)^2}.
$$
The second derivative is a unit. The first derivative has at most two roots modulo $p$ on the unit classes, and they lift uniquely to any higher precision. Taylor expansions about unit representatives have integral coefficients here: the original logarithm divided by $p^v$ has terms with coefficients $d_0^j/(jp^v)$ on the negative powers of $X$, all integral, and expansions of these powers are integral.

Each complete sum has absolute value at most $2\sqrt q$. For $e=2l$, sum first on $X=a+p^l y$. Additive orthogonality kills every $a\bmod p^l$ except the roots of $f'(a)=0\bmod p^l$, each of which contributes at most $p^l$. For $e=2l+1$, $l\ge1$, the analogous expansion first kills the classes except these same roots by summing the higher digits of $y$. The remaining last digit gives a quadratic Gauss sum with nonzero quadratic coefficient $f''(a)/2\bmod p$. The bound per root is $p^l\sqrt p$. This works for all the additive twists, including $k=0$. Finite Fourier completion of an interval modulo $q$ costs $O(\log(2q))$ by the geometric-sum bound for its Fourier coefficients. The length here is $O_{C_0}(q)$; any complete periods in it obey the same estimate. Consequently each correlation in (5) has size $\ll_{C_0}p^{(h-s)/2}\log(2N)$. The right side of (5) is $\ll_{p,C_0}N^{5/6}\log(2N)$, which proves (4).

Summing the rows, restoring the smooth weight and dividing by the actual Fourier factor $\sqrt N$ proves
$$
        |\widehat A_{\pi,S}(\chi)|
                        \ll_p N^{5/12}\sqrt{\log(2N)}                \tag{6}
$$
for the entire primitive character orbit. For a character of conductor $p^c$ with $2\le c<h$ its evaluation at level $h$ is exactly the evaluation at level $c$ by pushforward of the same physical row. Its bound in (6) may therefore be used with $p^c$ in place of $N$.

## Inverting on the true cyclic group

The additive Fourier coefficients of an indicator of an interval on a cyclic group of order $n$ have absolute-value sum $O(n\log(2n))$ in counting normalization. Finite Fourier inversion and (6) prove (1), with the trivial-character contribution precisely the removed mean. For (2) the multiplier on a nontrivial character indexed by $1\le j<n$ has absolute value $|e_n(j)-1|^{-r}$. The sum of these sizes is $O(n\log(2n))$ for $r=1$ and $O_r(n^r)$ for $r>1$. Division by $n$ in Fourier inversion and the same bound (6) give (2). These estimates concern the physical numerator or reference before convolution division; they place no lower bound on the complex size of a reference eigenvalue.


## 补证：Two conjugate translation lattices and the improved ray bound

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-two-dimensional-ordinary-ray-bound-from-the-two-conjugate-translation-lattices.md)。以下保留全部证明正文。

# The two-dimensional ordinary ray bound from the two conjugate translation lattices

Let $E_1=\mathbf C/\Omega_\infty\mathcal O_K$, $\delta=\sqrt{-3}$ with positive imaginary part, and use $S=C=s_{225}$ or $S=V=a_{5625}/a_{5625}(0)$ with the actual reduced degree $d=90$ frame. Suppose $p=\pi\bar\pi$ is a sufficiently large good ordinary split prime, $h\ge2$ and $N=p^h$. For a native tame-trivial primitive character $\chi$ of conductor $N$, the physical multiplicative Fourier evaluation satisfies the uniform bound
$$
           |\widehat A_{\pi,S}(\chi)|
             \ll p^{s/2}+p^{(h-s)/4},\qquad 1\le s<h.               \tag{1}
$$
The implicit constant depends only on the finite set of original complex sections. In particular at the first wild layer $h=2$ the bound is $O(\sqrt p)$. For $h\ge3$ take $s=\lfloor h/3\rfloor$, giving $O(p^{(h\bmod3)/12}N^{1/6})$. The exponent $1/6$ has an absolute implicit constant when $3\mid h$. The same bounds hold at all complex embeddings.

For fixed $p$, the [cyclic interval and higher primitive estimates](../notes/2026-12-10-a-power-saving-for-every-cyclic-interval-and-higher-primitive-of-the-original-ordinary-ray.md) improve to
$$
  O_p(N^{1/6}\log(2N)) \quad\text{for cyclic intervals after the mean
  and for the first zero-mean primitive},\qquad
  O_{p,r}(N^{r-1+1/6})\quad(r\ge2)                                  \tag{2}
$$
for the actual zero-mean $r$th primitive of $A_{h,C}$. These estimates bound the unmodified numerator and the reference separately. They do not bound the reciprocal of an individual reference eigenvalue.

## The correlation with its actual frequency

By the [opposite-ray Weyl identity](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md), the absolute value to be bounded is $N^{-1/2}$ times the complete multiplicative twist of the original physical theta values on a cyclic CM ray of length $N$. Relabel its generator if necessary; this costs one character of absolute value one. In this proof denote the generator of the ray ideal by $\rho$, equal to either $\pi^h$ or $\bar\pi^h$ according to the marking, and write $\rho=\varpi^h$. Parameterize the torus in units of $\Omega_\infty$, with lattice $\mathcal O_K$ and $A_0=\sqrt3/(2\pi_{\mathbf R})$. Denote $S^*(\Omega_\infty z)$ by $V(z)$ just in the proof of the correlation (the letter here denotes the normalized smooth form of whichever physical section was chosen). Its quasi-period is
$$
           V(z+\lambda)
            = \exp\{d(\bar\lambda z-\lambda\bar z)/(2A_0)\}\,V(z)
                    \quad(\lambda\in\mathcal O_K)
$$
since $d$ is even. On the original cyclic group the actual values are
$$
 U_x=e_N(c_h x^2)V(x/\rho),\qquad
                2c_h\equiv-d/\delta\pmod\rho,\qquad x\in\mathbf Z/N .
                                                                    \tag{3}
$$
For either ray this follows from the sigma multiplier with $b\equiv1\bmod\rho$, $\bar b\equiv0\bmod\rho$; reversing the chosen complex orientation reverses the corresponding pairing throughout. The product in (3) is a function on the finite group. Individual complex lifts in it need not be bounded.

For a class $t\in\mathbf Z/N$ choose the unique $R_t$ in a fixed half-open fundamental parallelogram for $\rho\mathcal O_K$ with $R_t\equiv t\bmod\rho$. Thus $t/\rho=z_t+\lambda_t$ with $z_t=R_t/\rho$ in a fixed compact set and $\lambda_t=(t-R_t)/\rho\in\mathcal O_K$. Define a genuine smooth periodic kernel on the torus by
$$
          J_{z_t}(z)=
             e^{-d(\bar z z_t-z\bar z_t)/(2A_0)}V(z+z_t)\overline{V(z)} .
$$
The quasi-periods cancel exactly. For its Fourier modes use $e_m(z)=\exp((\bar m z-m\bar z)/A_0)$, $m\in\mathcal O_K$; these give the full dual lattice by the principal alternating form. If $c_m(z_t)$ are the Fourier coefficients, there is a fixed summable majorant $b_m$ for $|c_m(z_t)|$, uniformly in the shifts. This follows by integration by parts in two torus variables with any fixed number greater than two of bounded derivatives, since $z_t$ remains in a compact set.

Substituting (3) and this Fourier expansion into $U_{x+t}\overline{U_x}$ gives, up to a common factor of absolute value one independent of $x$, the modes $c_m(z_t)e_N(k_{t,m}x)$, where
$$
 k_{t,m}=2c_ht
          +\frac{d(\bar\lambda_t\bar\rho-\lambda_t\rho)
                         +\bar m\bar\rho-m\rho}{\delta}\pmod N .
$$
In fact the phases linear in $x$ contributed by the two smooth frame shifts add to $d(\bar\lambda_t/\rho-\lambda_t/\bar\rho)x/A_0$. The remaining $2c_htx$ comes from the coherent torsion factor. Reducing modulo $\rho$ and using $\bar\lambda_t\bar\rho=t-\bar R_t$ gives
$$
                         \delta k_{t,m}\equiv
                                   \bar m\bar\rho-d\bar R_t\pmod\rho. \tag{4}
$$
In particular the frequency uses the opposite conjugate of the small representative $R_t$.

## Averaging all shifts in a CM subgroup

Let $f(x)=\chi(x)U_x$, with $\chi$ extended by zero off the units, and $H=p^s\mathbf Z/N$. Cauchy–Schwarz applied after averaging all translations in $H$ gives
$$
 \left|\frac1N\sum_x f(x)\right|^2
  \le \frac1{|H|}\sum_{t\in H}\frac1N\sum_x
                                       f(x+t)\overline{f(x)} .
$$
The $t=0$ term before division by $|H|$ is bounded absolutely, since $|V|$ is periodic and bounded. For $t\ne0$ put $v=v_p(t)$ and $e=h-v$. The multiplier $\chi(x+t)\bar\chi(x)$ on a unit $x$ is $\chi(1+t/x)$ and depends only on $x\bmod p^e$. The corresponding complete sum twisted by $e_N(kx)$ vanishes unless $p^v\mid k$. If this holds and $e\ge2$, the normalized sum has absolute value at most $2p^{-e/2}$. Indeed in modulus $p^e$ its phase is
$$
 \lambda p^{-v}\log(1+t/x)+(k/p^v)x,\qquad \lambda\in\mathbf Z_p^\times.
$$
On each unit class its second derivative is a unit, and its first derivative modulo $p$ has at most two zeros since it is a constant minus a nonzero scalar over $x^2$. The even and odd stationary-phase sums, including the last quadratic Gauss sum in odd modulus exponent, are given in the [one-dimensional interval proof](../notes/2026-12-10-a-power-saving-for-every-cyclic-interval-and-higher-primitive-of-the-original-ordinary-ray.md). For $e=1$ the bound one suffices here.

Fix a smooth Fourier mode $m$ and a value of $v\ge s$. For a surviving correlation (4) implies
$$
             R_t\equiv0\bmod\varpi^v,\qquad
                  dR_t\equiv\rho m\bmod\bar\varpi^v .                 \tag{5}
$$
The first congruence uses $R_t\equiv t\bmod\rho$ and $p^v\mid t$. For the second one, the *integer* $k_{t,m}$ is divisible by $p^v$ if and only if it is zero modulo $\varpi^v$; use (4) and conjugate. As the two ideals are relatively prime and $p\nmid d$, (5) specifies one coset of $p^v\mathcal O_K$. Inside the parallelogram of diameter $O(\sqrt N)$ it has at most $O(1+p^{h-2v})$ points. The map $t\mapsto R_t$ is injective because $\mathbf Z/N\simeq\mathcal O_K/\rho$. This simultaneous geometric count uses both CM directions and is uniform in the mode, the prime and the angular label.

Sum the absolute bounds using $\sum b_m<\infty$. For $e=1$, the number per mode is $O(1)$ since $v=h-1$ and $h\ge2$. For all other $v$ the contribution before division by $|H|$ is bounded by a constant times
$$
       \sum_{v=s}^{h-2}(1+p^{h-2v})p^{-(h-v)/2}
                  \ll 1+p^{h/2-3s/2}.
$$
The constant is absolute by summing two geometric progressions. Hence
$$
 \left|N^{-1}\sum_x f(x)\right|^2
          \ll p^{-(h-s)}+p^{-(h+s)/2}.
$$
Multiplying the resulting upper bound by $\sqrt N$, as required for the original normalized toric evaluation, proves (1). A character of smaller conductor at a larger level pushes down to its exact conductor by the true trace law, and the trivial character is the fixed mass. The cyclic interval indicator and the inverse difference of order $r$ have the Fourier multipliers in the interval proof. Inserting (1) there gives (2), including every starting point and every cyclic generator. No estimate here supplies a positive lower bound for the native linear moment.


## 补证：Complex tame values in every small angular coset

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-pure-tame-spectrum-of-the-ordinary-ray-in-every-small-angular-coset.md)。以下保留全部证明正文。

# The pure tame spectrum of the ordinary ray in each small angular coset

Use the two fixed degree $90$ sections $S=C=s_{225}$ and $S=V=a_{5625}/a_{5625}(0)$ of the original [opposite-ray transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). All estimates in this note are complex. Let $p=\rho\bar\rho$ be a sufficiently large good split prime and choose a generator of the indicated CM ray. Write $U_x=S_\rho(xP)$ at level $p$, with the physical torsion rigidification, for $x\in\mathbf F_p$. Up to a factor of absolute value one and relabeling by a unit, the actual toric evaluation at a character $\chi$ of $\mathbf F_p^\times$ is
$$
                   A_S(\chi)=p^{-1/2}\sum_{x\ne0}\chi(x)U_x.
$$
The trivial character has bounded value by the unit-ball mass formula $(1-\eta_{\pi,S}/\bar\pi)S(0)$. For every nontrivial character,
$$
                              |A_S(\chi)|\ll p^{1/4}.                 \tag{1}
$$
Let $H\subset\mathbf F_p^\times$ have order $g$, and let $\nu$ be a character of $H$ trivial on $H\cap\mu_6$. For either original section there is a fixed real $I_S>0$ such that
$$
 \sum_{\chi|_H=\nu}|A_S(\chi)|^2
       =\frac{p-1}{g}\left(|H\cap\mu_6| I_S+
                         O_S(p^{-1}+g p^{-1/g})\right).              \tag{2}
$$
The error is uniform in the prime, subgroup and character. If $g\le(1-\epsilon)\log p/\log\log p$, then at least $\gg_{S,\epsilon}\sqrt p/g$ of the characters in this coset have $|A_S(\chi)|$ bounded below by a fixed positive number. Each such character is trivial on the six rotations of the original section. The conclusion concerns each section separately.

## The prime-level mixed sum

The [two-lattice correlation formula](../notes/2026-12-10-the-two-dimensional-ordinary-ray-bound-from-the-two-conjugate-translation-lattices.md) holds at $h=1$ before any restriction on translations. For every $t\in\mathbf F_p$, choose $R_t\equiv t\bmod\rho$ in a fundamental parallelogram of diameter $O(\sqrt p)$. For each smooth mode $m\in\mathcal O_K$ the correlation $U_{x+t}\overline{U_x}$ is a sum of additive characters $e_p(k_{t,m}x)$, with a fixed summable coefficient majorant $b_m$, and
$$
                  \delta k_{t,m}\equiv\bar m\bar\rho-d\bar R_t
                    \pmod\rho,\qquad d=90,\quad\delta=\sqrt{-3}.
                                                                    \tag{3}
$$
For $t\ne0$ a multiplicative twist supplies the additional factor $\chi((x+t)/x)$, interpreted as zero at $0,-t$. At frequency zero its complete sum is $-1$, by the bijection $x\mapsto1+t/x$. At nonzero frequency the mixed Weil bound gives $2\sqrt p$. Indeed the multiplicative function has its simple zero and pole at $-t,0$, and the linear additive argument has its single pole at infinity; the nontrivial Kummer factor has multiplicities prime to its order at both finite points. One can use [Cochrane and Pinner, Theorem 1.1](https://www.math.ksu.edu/~cochrane/research/stepmix.pdf) for this bound. Thus every nonzero translation has normalized correlation $O(p^{-1/2})$ after summing its smooth modes. Averaging all translations expresses the squared absolute value of the mean exactly as the mean correlation. The zero translate contributes $O(p^{-1})$ to that average. Multiplication by $\sqrt p$ proves (1).

## Independence of the angular dilations

Put $K_S(u)=p^{-1}\sum_{x\ne0}U_{ux}\overline{U_x}$. The omitted origin affects complete normalized sums by $O(p^{-1})$. For $u\in\mu_6$ the two rigidified values agree for every $x$. The positive constant $I_S$ is the normalized area integral of $|S^*|^2$ over the complex elliptic curve, where $S^*$ is the original section in the unitary frame. Its smooth norm square has rapidly decreasing Fourier coefficients. The average over the $\rho$-grid selects the annihilator lattice of spacing $\sqrt p$, so that the full-grid mean differs from $I_S$ by $O_{S,A}(p^{-A})$ for any fixed $A$. In particular $K_S(u)=I_S+O_S(p^{-1})$ on the six rotations.

For $u\notin\mu_6$, let $o$ denote its order. Apply the complete translation identity to the function $x\mapsto U_{ux}\overline{U_x}$. In the two correlation expansions (3), an $x$-average survives only at $u k_{ut,m}=k_{t,n}$. With $X=R_{ut}, Y=R_t$, the simultaneous conditions are
$$
   X=uY\bmod\rho,\qquad d(uX-Y)=\rho(um-n)\bmod\bar\rho.            \tag{4}
$$
For each pair of modes the possible $(X,Y)$ therefore belong to a translate of a rank-four real lattice $\mathcal L_u$ with the homogeneous versions of (4). The Chinese remainder theorem gives one residue $a\in\mathcal O_K/p$ such that $\mathcal L_u$ is $X=aY\bmod p$. Its real covolume is a fixed constant times $p^2$. Write $\ell$ for the Euclidean length of a shortest nonzero vector $(A,B)$. Minkowski's theorem gives $\ell\ll\sqrt p$. If $\ell<\sqrt p$ then its coordinates satisfy $A^o=B^o\bmod p$ in the full ring $\mathcal O_K$. Equality in $K$ would give $A/B\in\mu_6$ and $u=A/B\bmod\rho$, since a nonzero $B$ of length $<\sqrt p$ is a unit modulo $\rho$. A zero coordinate would force the other into $p\mathcal O_K$, also impossible at this length. Hence $|A^o-B^o|\ge p$, proving $\ell\gg p^{1/o}$ in all cases.

In a box of side $O(\sqrt p)$ each translate of this lattice has $O(1+p/\ell^2)$ points. To see this, take the exterior product with $(A,B)$. Differences of exterior products belong to $p\mathcal O_K$, and the products lie in a disk of radius $O(\ell\sqrt p)$. There are $O(1+\ell^2/p)$ possibilities. On a fixed complex line so obtained, distinct points are at least $\ell$ apart. Disk packing gives $O(1+p/\ell^2)$ points on the line, and $\ell\ll\sqrt p$ absorbs the first factor. The pair $(X,Y)$ determines $t$, so this bounds all surviving translates for the two chosen modes. Summation with $b_m b_n$ and the complete translation identity now give
$$
                         |K_S(u)|\ll_S p^{-1/2}+p^{-1/o}.            \tag{5}
$$

Finally character orthogonality gives exactly $(p-1)g^{-1}\sum_{u\in H}\nu(u)K_S(u)$ for the left side of (2). On each excluded angular coset, for which $\nu$ is nontrivial on $H\cap\mu_6$, every evaluation vanishes by rotation. On the allowed cosets the stated uniform main term follows from (5). In the specified range of $g$, the error $g p^{-1/g}$ tends to zero. There are at most $(p-1)/g$ characters in a coset, so the characters with square magnitude below $I_S/4$ contribute at most one fourth of the first main term. The upper bound (1) on each remaining term proves the count. These angular bounds retain the true cyclic group and actual coherent theta phases. They supply neither a lower bound for the trivial linear $p$-adic moment nor a simultaneous lower bound for the original numerator and reference.

## 补证：Finite-field support on the first ordinary ray

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-uniform-power-lower-bound-for-the-finite-field-mellin-support-of-the-true-first-ordinary-ray.md)。以下保留全部证明正文。

# A uniform power lower bound for the finite-field Mellin support of the true first ordinary ray

Let $E=E_1$, $L=\mathcal O_E(90[O])$, and take either original section $S=C=s_{225}$ or $S=V=a_{5625}/a_{5625}(0)$. Let $p=\pi\bar\pi$ be a sufficiently large good ordinary split prime, with $\pi$ connected. Work over $k=\overline{\mathbf F}_p$ in this paragraph and throughout the proof. On $G=E[\bar\pi]^\times$, the punctured étale kernel, let $s(P)$ be the actual reduction of the opposite-ray value $S_{\bar\pi}(P)$. These are the values occurring in the [first native digit](../notes/2026-12-10-the-ordinary-native-digit-from-special-fibre-data-and-two-cm-divisions-of-square-root-degree.md). Choose one generator $P_*$, so that $G$ is indexed by $xP_*$ for $x\in\mathbf F_p^\times$.

There is a fixed $c_S>0$ with the following property. If a collection of nonzero Eisenstein integers $\alpha$ has distinct norms $N\alpha\le c_S p^{1/3}/(\log p)^{1/6}$, then the functions
$$
                         P\longmapsto s([\alpha]P),\qquad P\in G,      \tag{1}
$$
are linearly independent over $k$. Consequently the finite-field Mellin transform of $x\mapsto s(xP_*)$ has at least $\gg_S p^{1/3}/(\log p)^{7/6}$ nonzero coefficients. All its coefficients are taken in characteristic $p$. No comparison of the complex size of a value with its reduction is needed.

There is also a linear lower bound for the span of the exponents. In the cyclic frequency group of order $m=(p-1)/6$ allowed by the original six rotations, any interval containing the support, after any translation and any choice of cyclic generator, has length $\gg_S m$. The two lower bounds measure different features of the same discrete transform.

## The rigidified lifts on a fixed ruled surface

On $X^\circ=(L^\vee)^\times$ let $f(P,w)=w(S(P))$ be the evaluation function. The symmetric rigidification defines
$$
  \Phi_\alpha(P,w)=([\alpha]P,w^{\otimes N\alpha})
$$
through $[\alpha]^*L\simeq L^{\otimes N\alpha}$. This is the specific rigidified isomorphism for the CM line. Concretely write $S=\sigma^{90}R_S$, and use $\sigma^{90}$ as a meromorphic frame. On its nonvanishing locus the evaluation is $w R_S(P)$, and the map on this fiber coordinate is
$$
               (P,w)\longmapsto
             ([\alpha]P,\psi_\alpha(P)^{90} w^{N\alpha}).             \tag{2}
$$
Here $\psi_\alpha$ is the division function with leading scalar $\alpha$ in the additive parameter. Its divisor is $[\alpha]^*[O]-(N\alpha)[O]$. The reduced sigma distribution gives the rational quotient $\sigma(\alpha z)/\sigma(z)^{N\alpha}$ with this normalization, up to the multipliers already killed by the power $90$. Formula (2) gives the line isomorphism everywhere. For $p\nmid N\alpha$ it reduces to a line isomorphism: multiplication is étale, its kernel has good reduction, and the leading scalar is a unit. The identity for the original $\bar\pi$-adic rigidification is the same division formula, evaluated at the prime-power torsion before reduction.

More explicitly on $G$ take $w_P=\sigma_{\bar\pi}(P)^{90}$ in this frame and then reduce at $\pi$. These coordinates are units: their $p$th powers in $k$ are $(\bar\pi/D\psi_{\bar\pi}(P))^{90}$, where $D$ is the invariant derivative and the étale division zeros are simple. Thus $\widetilde P=(P,w_P)$ belongs to $X^\circ$, $f(\widetilde P)=s(P)$, and
$$
                        \Phi_\alpha(\widetilde P)
                                  =\widetilde{[\alpha]P}              \tag{3}
$$
for $\alpha$ prime to $p$. In particular $\Phi_2$ permutes the $p-1$ lifts. This use of the reduction preserves the old section, the torsion phase and the orientation.

Compactify using $X=\mathbf P(\mathcal O_E\oplus L^\vee)$, with zero and infinity sections as boundary. All the maps extend using the homogeneous coordinate powers on each fiber. Choose a fixed very ample divisor $H$ obtained by twisting the tautological bundle by a sufficiently large fixed power of $L$ from the base. For $\Phi=\Phi_2$ there is an isomorphism $\Phi^*H\simeq4H$ in additive notation. This follows from the fourth powers on the two homogeneous coordinates and $[2]^*L=L^4$. All intersection constants below depend only on this fixed polarization and remain bounded under good reduction.

Suppose a nonzero relation among (1) holds, and set $D_0=\max N\alpha$. The rational function
$$
                        F=\sum_\alpha c_\alpha f\circ\Phi_\alpha
$$
is nonzero on $X$: the summands have distinct degrees on the generic affine fiber and each leading coefficient is nonzero. Its poles are confined to the infinity section with order at most $D_0$, so the closure $Z$ of its zero divisor on $X^\circ$, taken with reduced structure, has $H$-degree $D\ll D_0$. All lifted points lie in $Z$ and, by (3), remain in $Z$ under every iteration of $\Phi$.

## A uniform bound for the number of these lifted points on a curve

Let $C_0$ be any irreducible horizontal component of $Z$, with $H$-degree $e\le D$. For $j\ge0$ put $C_j=\Phi^j C_0$, and take normalizations of both curves. Let $S_j$ denote the inverse image of the zero and infinity sections on the normalization of $C_j$. Then $g(C_j)\ge1$ since the curve dominates $E$. The tautological fiber coordinate is a nonzero meromorphic section of the pullback of $L^\vee$ to this normalization. Its degree is negative, so $|S_j|\ge1$. Moreover the inverse image of $S_j$ under the map from the normalization of $C_0$ is exactly $S_0$.

The restriction on curves is separable, since $\Phi$ is finite étale on $X^\circ$ in characteristic $p>2$. Riemann–Hurwitz, with the full inverse images of the marked points, gives
$$
 \deg(C_0\longrightarrow C_j)\,
             (2g(C_j)-2+|S_j|)
                      \le 2g(C_0)-2+|S_0| \ll e^2.                  \tag{4}
$$
For the last bound, a projective curve of degree $e$ has geometric genus at most $(e-1)(e-2)/2$ by generic projection to a plane. Its number of boundary branches is bounded by its intersection with the fixed boundary divisor, which is $O(e)$ since a sufficiently large fixed multiple of $H$ minus that divisor is ample. The parenthesis on the left of (4) is at least one. The projection formula therefore gives
$$
                 \deg_H(C_j)=\frac{4^j e}{\deg(C_0\to C_j)}
                                           \gg\frac{4^j}{e}.         \tag{5}
$$
The same marked Riemann–Hurwitz argument applies to $\Phi_\alpha$ whenever $p\nmid N\alpha$, and to all its powers. These maps are polarized with factor $N\alpha$, from (2) and the choice of $H$. For each $C_0$, the images $\Phi_\alpha C_0$ corresponding to distinct norms are distinct curves. Indeed if $\Phi_\alpha C_0=\Phi_\beta C_0$, commutation gives $\Phi_{\alpha^j}C_0=\Phi_{\beta^j}C_0$ for every $j$. The ratio of their degrees on the normalization of $C_0$ would be $(N\alpha/N\beta)^j$, by the projection formula. Both degrees are at least one and at most a fixed multiple of $e^2$ for every $j$ by (4), a contradiction. Commutation here also follows directly from the sigma quotient (2).

Choose $Y$ a sufficiently large fixed multiple of $(D^2\log(2D))^{1/2}$. We may assume $p>2Y$ since otherwise the claimed point bound below is immediate. For each split rational prime $Y/2<q<Y$ choose one endomorphism of norm $q$. The sum of the $H$-degrees of their distinct images of $C_0$ is $\gg Y^2/(e\log Y)$, by (5) with $q$ in place of $4^j$ and the fixed-progression prime number theorem. This exceeds $D$ uniformly in $e\le D$. Enlarging the fixed cutoff handles bounded $D$. Thus for each horizontal component some $\Phi_\alpha$ of norm $\le Y$ takes it out of $Z$. Every prescribed point on this component still lies in $\Phi_\alpha^{-1}Z$ by (3). By Bézout its number of such points is at most $e\,\deg_H(\Phi_\alpha^{-1}Z)=e(N\alpha)D$. Each vertical component supplies at most one of the prescribed lifts. Summing over the horizontal components yields
$$
                   p-1\ll D+YD^2\ll D_0^3\sqrt{\log(2D_0)}.         \tag{6}
$$
Choosing $c_S$ smaller than the resulting fixed constant proves (1).

To count the Mellin coefficients, the multiplicative group $\mathbf F_p^\times$ acts semisimply on its function space in characteristic $p$. The dimension of the span of the dilations of any one function is exactly its number of nonzero Fourier coefficients, since the regular character spaces are one-dimensional. Each split rational prime below $c_S p^{1/3}/(\log p)^{1/6}$ has a generator of that norm in the class-number-one Eisenstein ring. The prime number theorem in the fixed progression $1\bmod3$ and (1) prove the stated lower bound. The same independence statement includes every positive rational integer $\alpha$ whose square lies below the norm cutoff.

One obtains joint independence for the two physical sections. At norm $N\alpha$ the top fiber term now contains a pullback of $c_\alpha C+d_\alpha V$. It is identically zero only when both coefficients vanish, since the numerator has positive order at the origin, the reference has value one there, and the numerator retains its nonzero degree-six leading coefficient outside a fixed finite set of primes. The rest of the proof uses the same ruled surface. In particular there is no group-ring relation expressing the whole reduced raw source $s_C(P)$ as a linear combination of $s_V([\alpha]P)$ with one endomorphism of each distinct norm in this range, including the identity as the norm-one representative. This assertion concerns the full prime-to-$p$ angular group before a projection to one character.

## Width in every cyclic ordering

The fixed rational functions
$$
 U(P)=\psi_2(P)^{90}\frac{R_S(2P)}{R_S(P)^4},
                  \qquad V_0(P)=\frac{U(2P)}{U(P)}
$$
give $U(P)=s(2P)/s(P)^4$ on the punctured kernel wherever the quotient is defined. The divisor of $U$ is $[2]^*\operatorname{div}_0(S)-4\operatorname{div}_0(S)$, where $\operatorname{div}_0(S)$ is the zero divisor of the global section. It is nonzero: the finite nonempty support of that divisor cannot equal its full inverse image under an étale map of degree four. Thus $U$ is nonconstant and $V_0$ is nonconstant as well, by degrees. The degrees of these functions are bounded independently of $p$.

If the support in the order-$m$ group is contained in a translated interval of width $w$ in a primitive direction $a$, then
$$
             s(xP_*)=x^{6b}L_0(x^{6a}),\qquad \deg L_0\le w
$$
for some $b$, where $\gcd(a,m)=1$. Put $z=x^{6a}$ and $q=2^{6a}\in k^\times$. On this group,
$$
 V_0(xP_*)=H_0(z),\qquad
 H_0(z)=2^{-18b}\frac{L_0(q^2z)L_0(z)^4}{L_0(qz)^5},
 \qquad V_0(2xP_*)=H_0(qz).                                        \tag{7}
$$
Only a bounded number of base points must be omitted in these identities, since each division by a value of $S$ removes at most its fixed number of zeros and multiplication by two permutes $G$. There are at least $m-O_S(1)$ values of $z$ left. If $H_0$ is constant, (7) contradicts the fixed degree of $V_0$ for all sufficiently large $p$. Otherwise the maps $H_0(z)$ and $H_0(qz)$ have the same positive degree, at most $5w$.

The irreducible curve parametrized by $(V_0(P),V_0(2P))$ has ratio four between the degrees of its second and first projections. Its bidegrees are bounded by the fixed degrees of the two functions. The rational curve parametrized by $(H_0(z),H_0(qz))$ has projection-degree ratio one, so its image is different. Substitution in a bihomogeneous defining equation of the former curve gives a nonzero function of degree $O_S(w)$ on $\mathbf P^1$. Equation (7) gives at least $m-O_S(1)$ distinct zeros. This proves $w\gg_S m$.

For the original numerator the zero-average primitive $Y$ of the first-digit formula satisfies $(T_u-1)Y=s$ for a generator $u$ on the quotient of order $m$. On nontrivial characters this multiplies the corresponding Fourier coefficient by a nonzero scalar, and both trivial coefficients vanish. Thus the same support bounds hold for the actual $Y$. The native digit is a specific pairing of these values with two further weights from the division logarithm and the original section. The support bounds establish nonvanishing in many residue-field modes and do not evaluate that pairing.

## 补证：The residue-field logarithmic derivative at each tame angle

完整补证原稿见 [来源笔记](../notes/2026-12-10-many-nonzero-ordinary-tame-logarithmic-derivatives-in-the-actual-residue-field.md)。以下保留全部证明正文。

# Many nonzero first ordinary logarithmic derivatives in the actual residue field

Take the original section $S=C=s_{225}$, or the original reference $S=V=a_{5625}/a_{5625}(0)$, with $S=\sigma^dR$, $d=90$. Fix a sufficiently large good ordinary prime $p=\pi\bar\pi$ in the conventions of the [single-isogeny logarithmic digit](../notes/2026-12-10-the-first-ordinary-logarithmic-digit-as-an-unweighted-trace-on-the-single-opposite-p-isogeny.md). Use $\kappa=\eta_{\pi,S}/\bar\pi$ and the associated physical measure on the units. For $u\in\mathbf F_p^\times$ let
$$
        m(u)=\int_{x\bmod p=u}
             \frac{\log\langle x\rangle}{\log(1+p)}\,d\nu_{\pi,S}(x)
                                   \pmod p.                           \tag{1}
$$
All functions, linear independence and Fourier coefficients below are over $k=\overline{\mathbf F}_p$. In particular the Mellin coefficients of (1) are reductions of the first logarithmic derivatives for the actual Teichmüller twists of this measure.

For each fixed $\epsilon>0$ there is $c_{S,\epsilon}>0$ such that for any collection of nonzero Eisenstein integers $\alpha$ of distinct norms
$$
                    N\alpha\le
                c_{S,\epsilon}\frac{p^{1/3}}{(\log p)^{49/6+\epsilon}},
                                                                         \tag{2}
$$
the mass functions $s([\alpha]P)$ and first derivative functions $m([\alpha]P)^p$ for all these $\alpha$ are jointly linearly independent. Here $P=[u]A$ for the actual opposite generator specified below, $s(P)=S_{\bar\pi}(P)\bmod\pi$, and $m(P)$ denotes (1) with this indexing. In particular every $m^p+c s$ for $c\in k$ has
$$
                 \gg_{S,\epsilon} p^{1/3}/(\log p)^{55/6+\epsilon}   \tag{3}
$$
nonzero tame Mellin coefficients. This includes the original first derivatives themselves, since the Fourier characters take values in the prime field and raising to the $p$th power preserves their zeros. The six original rotations are retained.

## A formula on each individual residue class

Use $P_2=Q'_2$, $A=[\bar\pi]P_2$, $T=[p]P_2$, $c_T=B(T)\bmod p$ and $J=D\log\psi_{\bar\pi}$ in the conventions of the single-isogeny formula. On each nonzero point of the opposite $p$-kernel put
$$
           b(P)=\frac{\bar\pi B(P)^{1-p}-1}{p}\pmod p,\qquad
                 B(P)=\frac{D^2\psi_{\bar\pi}(P)}{2D\psi_{\bar\pi}(P)} .
$$
This quotient is integral before reduction and $B(P)$ is a unit. The formula without summing over $u$ is
$$
 \frac{m(P)^p}{\kappa^p}
    =s(P)\left(b(P)+c-\frac{D\log R(P)}{d B(P)}\right),\qquad
                    c=-b(A)-J(P_2)/c_T.                              \tag{4}
$$
As throughout, a product with $D\log R$ is evaluated after canceling the old zero of $R$. The same $c$ applies on the entire punctured kernel.

Here are the individual constants. Take an integer $n_u$ congruent to the Teichmüller lift of $u$ modulo $p^2$. Equations (5)–(9) of the linked source use the true $p$ children with the digit $i$ and, before summation over $u$, give
$$
 -\frac{m(P)^p c_T}{\kappa^p}
    =s(P)\left(J(P_2)+\bar\pi\frac{D\log\psi_{n_u}(A)}{n_u^2}
                           +\frac{\bar\pi}{d u}D\log R(P)\right).
$$
This uses only the trace and its derivative and therefore also holds for the reference, without imposing zero total mass. In the middle term the exact division identity is $(B(A)-n_u^{-1}B(P))/p$, and $n_u^{-1}=B(A)^p/B(P)^p\bmod p^2$. Also $c_T=B(A)^p=\bar\pi B(A)\bmod p$, with $B(P)=uB(A)\bmod p$. Substituting these equalities in the integral difference gives (4), including $-b(A)$. Passing from $s(P)$ to the reduction of the actual residue-class mass introduces only the fixed factor and generator change of the opposite-ray identity, which preserve linear independence and the support count.

For $p\nmid N\alpha$ define
$$
 q_\alpha=\frac{\bar\alpha^{1-p}-1}{p}\bmod\pi,\qquad
 H_\alpha=\frac{D\log(\psi_\alpha^d R\circ[\alpha])}{dN\alpha}.
$$
The scalar $q_\alpha$ is well defined since $K_\pi=\mathbf Q_p$, and $q_{\alpha\beta}=q_\alpha+q_\beta$. In characteristic zero, $B(P)=-p\zeta_{\bar\pi}(P)$ at the opposite division zeros, and the CM sigma division identity gives
$$
     B([\alpha]P)=\bar\alpha B(P)
                          -\frac p\alpha D\log\psi_\alpha(P).
$$
Taking the first quotient by $p$ gives
$$
 b([\alpha]P)=b(P)+q_\alpha-\frac{D\log\psi_\alpha(P)}{(N\alpha)B(P)}.
$$
In particular
$$
 \frac{m([\alpha]P)^p}{\kappa^p}
   = f_\alpha(\widetilde P)
           \left(b(P)+c+q_\alpha-H_\alpha(P)/B(P)\right),            \tag{5}
$$
where $f_\alpha=f\circ\Phi_\alpha$ on the punctured dual line of the [physical finite-field support theorem](../notes/2026-12-10-a-uniform-power-lower-bound-for-the-finite-field-mellin-support-of-the-true-first-ordinary-ray.md). Its value is precisely $s([\alpha]P)$. Formula (5) keeps the moving division-logarithm contribution and the term at the old zero in one rational expression.

## A small dilation with nonzero first quotient

For every $\delta>0$ there exists a positive rational prime $\beta\le(\log p)^{2+\delta}$ with $q_\beta\ne0$ for all sufficiently large $p$. Indeed put $Z=(\log p)^{2+\delta}$ and $k_0=\lfloor2\log p/\log Z\rfloor$. If all primes up to $Z$ had zero first quotient, every product of $k_0$ distinct such primes would be a Teichmüller unit modulo $p^2$. These are distinct positive integers less than $p^2$, and there are at most $p-1$ such classes. By the elementary prime lower bound $\pi(Z)\gg Z/\log Z$ and $\binom{n}{k}\ge(n/k)^k$, the logarithm of their count is at least
$$
       \left(\frac{2(1+\delta)}{2+\delta}+o(1)\right)\log p>\log p ,
$$
a contradiction. This uses a dilation chosen for each prime and imposes no fixed-base non-Wieferich hypothesis.

## Eliminating the moving digits on the ruled surface

Suppose there were a joint linear relation of the proposed masses and moments. Absorbing the unit $\kappa^p$, write $a_\alpha$ for the moment coefficients and $b_\alpha$ for the mass coefficients. If all $a_\alpha$ vanish, the cited finite-field support theorem applies directly. Otherwise evaluate the relation on each $[\beta^j]P$, for $j=0,1,2$. Form three rows of rational functions on the same fixed ruled surface. In row $j$ write $\gamma=\alpha\beta^j$ inside each sum and put
$$
   L_j=\sum_\alpha a_\alpha f_\gamma,\quad
   K_j=\sum_\alpha(a_\alpha q_\gamma+b_\alpha)f_\gamma,\quad
   T_j=\sum_\alpha a_\alpha f_\gamma H_\gamma .
$$
Equation (5) shows that at every lifted kernel point the rows $(L_j,K_j,T_j)$ annihilate the common nonzero vector $(b(P)+c,1,-1/B(P))$. Thus their determinant vanishes there.

This determinant is nonzero as a rational function. First suppose the largest norm among all nonzero coefficients occurs at $\alpha_0$ with $a_{\alpha_0}\ne0$. The highest fiber term of each row at the generic point of $E$ is a common nonzero multiple of
$$
           \left(1,q_{\alpha_0}+j q_\beta+b_{\alpha_0}/a_{\alpha_0},
                               H_{\alpha_0\beta^j}\right).
$$
Its determinant is, up to sign, $q_\beta(H_{\alpha_0}-2H_{\alpha_0\beta}+H_{\alpha_0\beta^2})$. The last rational function $H_{\alpha_0\beta^2}$ has a simple pole absent from both previous functions. Indeed the divisor of $\psi_\gamma^d R\circ[\gamma]$ is $[\gamma]^*\Sigma_S-d(N\gamma)[O]$, with $\Sigma_S$ the effective zero divisor of $S$. The $\beta^4N\alpha_0|\operatorname{supp}\Sigma_S|$ distinct preimages contributing to the last support outnumber the preceding two supports and $O$. All maps here are étale, and at any such new point the residue is a nonzero old multiplicity divided by $dN\gamma$, a unit denominator. This proves the assertion.

If the largest mass norm is $N\alpha_b$ strictly greater than the largest moment norm $N\alpha_a$, the highest fiber degree assigns the middle column to row $j=2$, since $N(\beta)^j(N\alpha_b-N\alpha_a)$ is strictly increasing. The first and third columns in rows $0,1$ then give a nonzero leading coefficient proportional to $H_{\alpha_a\beta}-H_{\alpha_a}$. The same preimage count supplies a new pole. These alternatives exhaust all joint relations with a moment term.

Let $D_0=\max_\alpha N\alpha$. The poles of $L_j,K_j$ occur only at fiber infinity and their orders are at most $\beta^{2j}D_0$. The same infinity bound holds for $T_j$, with at most one further vertical pole of order one over $O$: at each other pole of $H_\gamma$, the section $f_\gamma$ vanishes to at least the required order. Thus the determinant has total infinity order at most $(1+\beta^2+\beta^4)D_0$ and at most a simple vertical pole at $O$. Its zero closure off the boundary has fixed-polarization degree
$$
                              D\ll_S \beta^4 D_0 .
$$
The point bound (6) of the finite-field support theorem applies to *any* such curve containing the $p-1$ actual rigidified lifts. It gives $p\ll D^3\sqrt{\log(2D)}$. Choosing $\delta<\epsilon/4$ above and then the constant in (2) small enough contradicts this inequality. This proves joint independence. Distinct split rational primes below the norm cutoff yield the count (3) by multiplicity-one of the characters of the finite cyclic group.

For the numerator, summing (1) over $u$ is exactly the native first digit. The theorem proves that many Teichmüller twists have nonzero first digit in the reduction for each large ordinary prime. The original native digit is the single trivial-character coefficient; selecting it among the nonzero coefficients remains a separate arithmetic question.

## 补证：A near square root bound for the derivative spectrum

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-square-root-lower-bound-up-to-logarithms-for-the-true-ordinary-first-derivative-spectrum.md)。以下保留全部证明正文。

# A square-root lower bound up to logarithms for the true ordinary first derivative spectrum

Use the fixed surface and the genuine reduced $p-1$ opposite-ray lifts in the [finite-field mass theorem](../notes/2026-12-10-a-uniform-power-lower-bound-for-the-finite-field-mellin-support-of-the-true-first-ordinary-ray.md), together with the individual logarithmic digits of the [first derivative theorem](../notes/2026-12-10-many-nonzero-ordinary-tame-logarithmic-derivatives-in-the-actual-residue-field.md). There are two sharper uniform conclusions. The mass functions for the original numerator and the reference remain jointly independent up to distinct CM norms $c\sqrt{p/\log p}$. For either one of the two sections $S$, set $s(P)=S_{\bar\pi}(P)\bmod\pi$ and take $m(P)$ to be its first logarithmic residue-class integral. For each $\epsilon>0$ the combined family
$$
         s([\alpha]P),\quad m([\alpha]P)^p,\qquad
     N\alpha\text{ distinct},\quad
     N\alpha\le c_{S,\epsilon}\frac{\sqrt p}{(\log p)^{5/2+\epsilon}}
                                                                    \tag{1}
$$
is linearly independent over $\overline{\mathbf F}_p$ for every sufficiently large good split prime. In particular the actual mass has $\gg\sqrt p/(\log p)^{3/2}$ nonzero tame coefficients. The actual first derivative, and each $m^p+c\,s$, has at least
$$
                         \gg_{S,\epsilon}
                         \frac{\sqrt p}{(\log p)^{7/2+\epsilon}}     \tag{2}
$$
nonzero tame coefficients. The projections and nonvanishing here are in the residue field.

## Counting the points that reach a component leaving the curve

Let $\mathcal T$ be the set of the $p-1$ original nonzero rigidified lifts on the punctured dual line. Suppose its points lie on a curve $Z$ of degree $D$ in the fixed very ample polarization of the ruled surface. The fixed map $\Phi=\Phi_2$ permutes $\mathcal T$. For each irreducible horizontal component $C$ of $Z$ of degree $e$, the marked Riemann–Hurwitz and projection formulas (4)–(5) of the mass theorem say
$$
                         \deg_H(\Phi^jC)\gg 4^j/e .
$$
Only the horizontal components meeting the punctured surface are needed. It follows that some image leaves $Z$ in at most $J\ll\log(2D)$ steps, since $e\le D$.

Consider the union of the horizontal components for which $\Phi C$ is already outside $Z$, and intersect this union with $\Phi^{-1} Z$. Call the resulting finite set $B$. The two curves have no common component by construction, so the *one-step* Bézout bound gives $|B|\le4D^2$. Starting at a point of $\mathcal T$ on any horizontal component and following that component up to just before its first exit shows that one of $\Phi^jP$, $0\le j<J$, belongs to $B$. Every one of these points still belongs to $\mathcal T$. On $\mathcal T$ each iterate is a bijection; hence at most $|B|$ of the original points enter $B$ at a specified time $j$. The vertical components cover at most $O(D)$ further original points. Therefore
$$
                            p-1\ll D^2\log(2D).                      \tag{3}
$$
In particular the curve cut out by a mass relation, whose degree is at most a fixed multiple of the maximum norm, gives the first assertion. The argument works for a joint relation in $C$ and $V$ because their top fiber coefficients are independent, as proved in the mass theorem.

## Eliminating the first digits with two coprime CM degrees

For $p\nmid N\beta$ write $q_\beta=(\bar\beta^{1-p}-1)/p\bmod\pi$. There is a generator $\beta$ of an ideal of split rational prime norm with
$$
                     N\beta\le(\log p)^{2+\epsilon},\qquad
                                  q_\beta\ne0.                       \tag{4}
$$
For the proof choose one generator for each split rational prime below $Z_0=(\log p)^{2+\epsilon}$, and assume every conjugate generator is a Teichmüller unit modulo $\pi^2$. Choose $k_0=\lfloor\log(p^2/16)/\log Z_0\rfloor$ distinct such primes in all possible ways. Products of the corresponding conjugate generators are distinct by unique ideal factorization. Each has absolute value at most $p/4$ in the complex embedding, so distinct products remain distinct modulo $\pi^2$: the shortest nonzero element of this ideal has absolute value $p$. The number of products is at most $p-1$ by the Teichmüller assumption. On the other hand the number of split primes is $\gg Z_0/\log Z_0$, and the binomial lower bound gives log count at least $(2(1+\epsilon)/(2+\epsilon)+o(1))\log p$. This contradiction proves (4).

Keep $\gamma=17$ as a rational endomorphism. It has norm $289$ and is coprime to $\beta$, since $17$ is inert in $K$. In the three rows of the first derivative proof use $t=1,\beta,\gamma$ in place of $1,\beta,\beta^2$. In each row the endomorphism in the summands is $\alpha t$. The same three columns annihilate $(b(P)+c,1,-1/B(P))$ at each true lift. It remains to check that their determinant is nonzero with this choice, since the positive degrees need no longer be in their previous order.

Write $\Sigma=\operatorname{supp}(\operatorname{div}_0 S)$, so $1\le|\Sigma|\le90$ in the good special fibre. If the largest occurring norm has a nonzero moment coefficient at $\alpha_0$, the highest fiber term again reduces, up to nonzero factors, to the determinant of the rows $(1,\text{constant}+q_t,H_{\alpha_0t})$. In its expansion $H_{\alpha_0\gamma}$ has coefficient $\pm q_\beta\ne0$. This function has a pole absent from $H_{\alpha_0}$ and $H_{\alpha_0\beta}$. Indeed, for any $B_0\in\Sigma$ the fiber $[\gamma]^{-1}B_0$ has $289$ distinct points. Multiplication by $\beta$ is injective on that fiber, so at most $2|\Sigma|+1$ of its points are in $\Sigma$, map into $\Sigma$ by $\beta$, or equal the origin. Lift any other point under $[\alpha_0]$. At this lift $H_{\alpha_0\gamma}$ has a pole of nonzero residue, while both other terms are regular. This argument uses the zero divisor of the actual old section.

If the largest pure mass norm strictly exceeds the largest moment norm, assign the middle column to the row with the largest of $1,N\beta,N\gamma$. These three norms are distinct. In the other two rows the leading minor is proportional to $H_{\alpha_a t_1}-H_{\alpha_a t_2}$ for $t_1=1$ and $t_2$ equal to either $\beta$ or $\gamma$, where $\alpha_a$ is the largest moment norm representative. A pole of the second outside the first exists because the size of the inverse image of $\Sigma$ increases by $Nt_2$ and the only further possible pole is the origin. The chosen $t_2$ has norm at least seven. This establishes nonvanishing in both cases. If all moment coefficients are zero, use the mass bound directly.

The determinant has at most a single vertical pole over the origin, by the cancellation at the old points in $f_{\alpha t}H_{\alpha t}$. Its maximal pole order at infinity is now bounded by
$$
                      (\max N\alpha)(1+N\beta+289).
$$
Therefore (3)–(4) prove (1), decreasing the positive constant when necessary. Counting distinct split prime norms as in the mass theorem proves (2). These are lower bounds on the number of nonzero first logarithmic twists for each ordinary study prime. The central derivative corresponds to one specified tame character.