# R59 supplement. The primary order on the actual norm kernel from the fixed quartic fibre

**Status.** Proved intermediate arithmetic comparison. It uses the actual [fixed quartic fibre](R59-the-actual-common-quartic-fibres-on-the-two-fixed-curves.md), the [inert local reading](R59-supplement-the-local-first-digit-and-its-supersingular-jets.md), and the same original usual Selmer conditions of R57. The [real-phase supplement](R59-supplement-one-real-phase-and-one-local-reading-in-both-splitting-types.md) gives a uniform formulation in both splitting types. None proves an infinite set of nonzero readings.


Let $d=137,219$, $K=\mathbf Q(i)$, $\mathscr D=-311$, and let $(p,q)$ be any sufficiently large member of the original R57 packet. Write $L/K$ for its cyclic degree-$p$ ring-class extension, $s$ for a generator and $c$ for a reflection. Set $F=L^{\langle c\rangle}$, $E=E_d$, $e=p-1$, $A=\ker(\operatorname{Res}_{F/\mathbf Q} E\to E)$, and $A^-=A^{(\mathscr D)}$. Use the **actual fixed-curve fibre** $y=y_d$ on $E(L)$ from the quartic test construction, including both old phases in the factorization and its full unaveraged $q$-orbit. Put $D=K(\zeta_p)$, $B=D^+$, $\varpi=i(s-s^{-1})$, and let $M$ be the free norm-zero elliptic point lattice over $L$. For each $\mathfrak P\mid p$ of $D$ write $d_{\mathfrak P}(y)$ for the index exponent of $y$ in $M\otimes\mathcal O_{D,\mathfrak P}$ (that is, the corresponding factor of the completion of $M$). The following formula uses this one elliptic $y$ directly:
$$
 \operatorname{length}_{\mathcal O_{B,\lambda}}\Sha(A/\mathbf Q)[p^\infty]
   =\begin{cases}
     2d_{\mathfrak P}(y),&p\text{ inert in }K,\\
     d_{\mathfrak P}(y)+d_{\mathfrak P^c}(y),&p\text{ split in }K,
   \end{cases}
 \qquad \Sha(A^-/\mathbf Q)[p^\infty]=0.                                 \tag{1}
$$
In both cases $B_\lambda/\mathbf Q_p$ is totally ramified of degree $e$, with residue degree one. In the inert case the right side of (1) is $<e$ by the fixed-curve height bound. All the terms are for the original norm kernel, with its actual integral points, both rational Néron periods and both $q$-component groups. The proof adapts the regulator/period/component computation of private R186, “The whole primary group of the positive one-prime Cartan quotient”. Its input here is the fixed quartic fibre formula (4); the Hodge norm of a moving modular-curve projection never enters.

## Lattices and the full Fourier regulator

Over $L$, $A=I\otimes E$ for $I=\ker(\mathbf Z[C_p]\to\mathbf Z)$, the integral kernel of addition in $E^p$. Its dual factor lattice is $I^\vee=\mathbf Z[C_p]/\mathbf Z\sum s^t$. The product polarization restricts to $h_0:A\to A^\vee$ with geometric kernel the diagonal $E[p]$; the kernel of $\varpi$ on $A$ is the same since $1+s^{-1}$ is a unit on $I$ by $\Phi_p(-1)=1$. Therefore $b=h_0/\varpi:A\to A^\vee$ is an actual isomorphism. It descends to $\mathbf Q$ and is symmetric, since $\varpi$ is self-adjoint for the product polarization. It need not be positive under every embedding: use the absolute regulator of the Poincaré pairing with the dual point lattice.

All Gaussian/cyclotomic multiplications act on $I\otimes E$ over $K$; the order is $\mathbf Z[i,\zeta_p]=\mathcal O_D$, since the two discriminants are coprime. Its real suborder $\mathcal O_B$ descends to $\mathbf Q$. The rational Tate representation of $A$ is the full orbit of $g_j=\theta_K(\psi_d\chi^j)$, $1\le j<p$, by the augmentation representation and induction. Thus $A$ is in the $\mathbf Q$-isogeny class of these modular forms by Faltings. Its positive group has coefficient rank one by R57, and the companion has rank zero. At $p$ the coefficient module $A[\varpi]$ is the actual diagonal $E[p]$, absolutely irreducible over $\mathbf Q$. To transport a statement from a different representative of the same isogeny class at $p$, the Hecke-completed order is $\mathcal O_{B,\lambda}$ by R53 and its inert appendix. The two stable rationally identified rank-two Tate lattices are homothetic: after scaling into the first lattice with nonzero reduction, residual simplicity and Nakayama give equality. A rational scalar in $B$ with the required valuation, followed by prime-to-$p$ denominator clearing, realizes an isogeny of degree prime to $p$. Alternatively one can apply the R53 local Kummer calculations directly to this $I$-tensor. In particular the original R57 comparisons give
$$
 \dim_{\mathbf F_p}\Sha(A)[\lambda]=\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p],
 \qquad \Sha(A^-)[p^\infty]=0.                                          \tag{2}
$$
Here R57 includes the active positive and negative rational mother lines at the very same $q$. Without those marked hypotheses one must not use (2).

Let $M_p=M\otimes\mathbf Z_p$; its positive $c$-part is the $p$-completed free $A(\mathbf Q)$-lattice, by restriction of scalars and absence of $E(K)[p]$. Choose a rational point $u$ in this lattice generating it over $\mathcal O_{B,\lambda}$; such a point in the integral free group can be chosen by reduction at $\lambda$. Since $2$ is invertible and $[i]$ exchanges the two signs, $M_p=M_p^+\oplus[i]M_p^+$. At inert $p$, $\mathcal O_{B,\lambda}[i]$ is the unramified quadratic ring over $\mathcal O_{B,\lambda}$; at split $p$, it is the product of two copies of $\mathcal O_{B,\lambda}$ (the two roots of $X^2+1$ differ by a unit). Thus $u$ is primitive at **each** prime of $D$ over $p$. In the rational $D$-line write $y=\beta u$, $\beta\in D^\times$. Then
$$
 v_p\!\left(|N_{D/\mathbf Q}\beta|\right)
        =\sum_{\mathfrak P\mid p} f(\mathfrak P/p)d_{\mathfrak P}(y).      \tag{3}
$$

For $z\in M$, write $z_j=\sum_{t=0}^{p-1}\zeta_p^{jt}s^t z$ with its chosen Gaussian CM embedding, using the Hermitian extension of the canonical height with $\|z\|^2=\widehat h_E(z)$. Using a reciprocal indexing everywhere has no effect on the products. The $j$-embedding of the $B$-valued Poincaré pairing of $u,bu$ is $\|u_j\|^2/(p\varpi_j)$, with a consistent real sign convention and at most the fixed height factor 2. Indeed for $h_0$ the coordinate pairing is the sum of $p$ conjugate elliptic pairings, while Fourier orthogonality gives $\sum_j\|u_j\|^2=p^2\widehat h_E(u)$. Replacing one argument by any $a u,\ a\in B$, separates all the embeddings by trace duality, and replacing $h_0$ by $b$ divides the $j$-component by $\varpi_j$. Thus, up to an algebraic unit at $p$,
$$
  \operatorname{Reg}(A)=|\operatorname{disc}B|\;
               \left|\prod_{j=1}^e{\|u_j\|^2\over p\varpi_j}\right| .     \tag{4}
$$
For example take a rational basis of $B$ integral at $\lambda$ spanning its maximal order there; the two embedding matrices in the determinant give the discriminant. The use of $u$ in both point lattices contributes only $p$-unit basis determinants, since $b$ is an integral isomorphism. The tame totally ramified different gives $v_p(\operatorname{disc}B)=e-1$, and $v_p(N_B\varpi)=1$. The discriminant and displayed denominators in (4) together have $p$-valuation $-2$.

In the full product $\prod_j\|y_j\|^2=|N_{D/\mathbf Q}\beta|\prod_j\|u_j\|^2$. The fixed quartic Gross–Zagier point formula evaluates the left side: the positive simple derivatives are $L'(g_j,1)$, and the negative values are $L(g_{-j}\epsilon_{\mathscr D},1)$. Only after taking the full product may the latter be relabelled by $j$. Its fixed old constants, differential area conversion and the surviving $q$ factor (from the unaveraged star) are units at all sufficiently large $p$. Hence the following ratio is algebraic and has the indicated valuation:
$$
 v_p\!\left(
 { \prod_{j=1}^e L'(g_j,1)L(g_j\epsilon_{\mathscr D},1)
      \over \operatorname{Reg}(A)\,\mathcal A_E^{e}}
        \right)=2+v_p(|N_{D/\mathbf Q}\beta|).                            \tag{5}
$$
The product of derivatives is the leading *coefficient* of $L(A,s)$ in $(s-1)^e$; no factorial is inserted. Algebraic units in (4)–(5) are taken at the specified $p$-place, or all its conjugates on forming a full product. These equations make no claim about valuations of individual complex heights.

## Both period, torsion and Tamagawa factors

Use Néron differential bases at $p$ on $A$ and $A^-$. The splitting extension $LJ/\mathbf Q$ is unramified at $p$; both are good there. After base change, use an actual $\mathbf Z$-basis of the augmentation kernel, e.g. the $p-1$ independent coordinates with the last equal to minus their sum. The integral product elliptic scheme then identifies the differential lattice with the product elliptic Néron lattice. The determinant of either change of differential basis, as well as that of the quadratic twisting isomorphism, is a unit at each $p$-place. The plus Betti lattice of $A^-$ corresponds to the minus lattice of $A$; plus and minus have 2-primary index in the full Betti lattice. Integrating a rational real basis over these plus/minus lattices gives real/purely imaginary matrices, whose absolute determinants multiply to the full complex volume up to powers of 2. Real component factors likewise have 2-power order. In integral product coordinates that volume is $\mathcal A_E^{e}$; changes of the indicated bases only introduce algebraic $p$-units. It follows that
$$
                   \Omega_A\Omega_{A^-}/\mathcal A_E^{e}
                       \text{ is an algebraic $p$-unit}.               \tag{6}
$$
This keeps the entire rational Néron periods and does not decompose the integral elliptic factors by a rational $1/p$-idempotent.

At every old bad prime away from $q$, both inertia actions become good after a fixed prime-to-$p$ ramification degree: the elliptic curves are potentially good, the ring-class quotient is unramified there over $K$, and the old quadratic inertia degree is at most 2. Over the strictly henselian base, the geometric $p$-component group is therefore zero, by restriction and norm after good reduction (equivalently finite prime-to-$p$ inertia has an integral averaging idempotent). At $q$, tame inertia acts through $s$ on the augmentation factor. There are no rational Tate-module invariants over $\mathbf Q_p$, and its entire discrete invariant $p$-primary group is the geometric diagonal $E[p]$, the kernel of $\varpi$. The kernel of its map onto geometric components is divisible by connected reduction and the prime-to-$q$ formal multiplication map; since the invariant group is finite, it is itself the geometric $p$-component. Frobenius on this diagonal is the original elliptic Frobenius, with the extra sign $\epsilon_{\mathscr D}(q)$ for the twist. The two eigenlines have signs $+1,-1$ on $E[p]$ since $X^2+q\equiv X^2-1\bmod p$. Thus
$$
                 v_p(c_q(A))=v_p(c_q(A^-))=1.                            \tag{7}
$$
There are no global $p$-torsion factors for either abelian variety or either dual: a nonzero fixed $p$-primary group would have a nonzero fixed residual $\varpi$-socle, whereas $E[p]$ and its twist are absolutely irreducible. The same conclusion for the duals uses the integral $b$ and its twist.

For the positive CM weight-two newform use Burungale–Skinner–Wan, *A refined non-vanishing of the p-adic logarithm of a rational point on an abelian variety*, §2.3.2, Theorem 2.11 **including its final CM clause**: for analytic rank one it gives the $\lambda$-part of BSD for any ordinary or nonordinary prime $p\nmid2N$ in the CM case. Here $N=N_d q^2$, $p\nmid2N$ and R57 supplies the simple zero. The squarefree and ramified Steinberg hypotheses in the preceding non-CM alternatives are not conditions of this CM clause. For the negative CM newform use Burungale–Flach, Corollary 8, at its nonzero central value. These are statements for the modular abelian variety isogeny class; the norm kernel has the indicated maximal coefficient order and the preceding prime-to-$p$ comparison also suffices for the $p$-part. There is just one coefficient prime of $B$ over $p$, so its length equals the rational $p$-valuation of the finite group order. Now (5) minus the valuations of (6), (7), together with absence of $p$-torsion and (2), proves (1).

## A first local reading and the original usual group

For an inert study prime define $S(y)\in\mathbf F_{p^2}$ by (1) of the local logarithm calculation, now on the whole norm-zero $K_p$-point instead of only its reflection invariants. Thus $S(y)=\sum_{j=0}^{p-1}j\,\log_{\widehat E}([p+1]s^jy)/(p(p+1))\bmod p$. Its two reflection-invariant readings for the actual points in (5) of the quartic construction are $S(y)-S(y)^p$ and $i(S(y)+S(y)^p)$, respectively, as conjugation reverses the indices. In particular
$$
 S(y)\ne0\ \Longrightarrow\ d_{\mathfrak P}(y)=0\
 \Longrightarrow\ \Sha(A/\mathbf Q)[p^\infty]=0\
 \Longrightarrow\ \Sha(E_d/\mathbf Q)[p]=0.                              \tag{8}
$$
The last implication uses the original usual Kummer conditions in (2). It also yields $\Sha(E_d/\mathbf Q)[p^\infty]=0$: every nonzero $p$-primary group has an element of order $p$. The first implication requires no converse to localization. Each term has a genuine modulo-$p^2$ unramified evaluation, and the supersingular first-jet formula retains its original old weights. Equation (8) makes no assertion that a nonzero $S(y)$ occurs infinitely often, nor that infinitely many primes in the prescribed large-factor packet are inert. The comparison is independent of the moving Cartan point index.

[Burungale–Skinner–Wan, published Theorem 2.11 and its CM clause](https://link.springer.com/article/10.1007/s40316-026-00278-x). [Burungale–Flach, Corollary 8](https://arxiv.org/pdf/2206.09874).
