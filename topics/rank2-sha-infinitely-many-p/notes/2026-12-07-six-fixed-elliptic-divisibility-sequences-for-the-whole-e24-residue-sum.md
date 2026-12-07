# All non-$p$ residues of the native $E_{24}$ pairing over one fixed number field

Let $N=p^m$, $1\le k\le m$, $p$ sufficiently large and inert in $K=\mathbf Q(\omega)$, $M=p^2-1$, and take the rational functions, $P_m$, and rank-one point $R$ of [the single-place pairing](2026-12-07-one-ramified-steinberg-input-over-the-single-p-place-of-e24.md). Write $S=[p^{m-1}]P_m$. Fix the Weil-pairing orientation $e_n(\Omega z/n,\Omega\omega z/n)=\exp(2\pi i\,z\bar z/n)$ on the lattice $\Omega\mathcal O_K$. Reversing the conventional definition of the Hilbert or Weil symbol changes a common sign below. All discrete logarithms are in the explicitly specified finite cyclic group.

Put $F=K(72)$, the ray class field of ideal modulus $(72)$, **independent of $p$**. In $E'[72]$ fix a generator $T_0$ in the original orbit $\mathcal P$. Write $\epsilon=-\omega^2$, $T_j=[\epsilon^j]T_0$, $A_j=R+T_j$, $0\le j<6$. On all primitive marks label the classes by $w([\epsilon]^j\mathcal P)=\epsilon^j$, so $m_T=w(T)+w(T)^{-1}$. All six $A_j$ are nontorsion and defined over $F$. For each $A=A_j$, run over the prime ideals $\mathfrak l$ of $F$ of good reduction with
$$
 \mathfrak l\nmid 6p,\qquad \operatorname{Ann}_{\mathcal O_K}(\bar A)=(N).
$$
This is a finite set of primitive divisors of the CM division sequence of the fixed point $A$. Write $\nu_{\mathfrak l,A}=v_{\mathfrak l}(B_{(N)}(A))$, using $x([N]A)\mathcal O_F=\mathfrak a B_{(N)}(A)^{-2}$. Let $k_{\mathfrak l}$ denote the residue field and define
$$
 \xi_{\mathfrak l,A}=e_N(\bar A,[\omega]\bar A)^{N/p^k},\qquad
 H_{\mathfrak l,A}(\gamma)=
 \log_{\xi_{\mathfrak l,A}}\left(
  U([\gamma p^{m-1}]\bar A)^{(\#k_{\mathfrak l}-1)/p^k}\right).
$$
Inside $[\gamma p^{m-1}]$ any lift in $\mathcal O_K$ of $\gamma\in\mathbf F_{p^2}^\times$ gives the same point. The value of $U$ is finite and nonzero. Only $\widetilde\gamma$ multiplying the discrete logarithm below is the Teichmüller lift to the external unramified coefficient ring.

Up to the common sign, the discrete exponent of the **entire local symbol**
$(e_pU_R(P_m),e_1U(S))_{p^k}$ at the unique $p$-place of $K(E'[N])$, taken in the base $e_N(P_m,[\omega]P_m)^{N/p^k}$, is
$$
 \boxed{\displaystyle
 \frac{6}{M}\sum_{j=0}^5\epsilon^{-j}
 \sum_{\mathfrak l:\,\operatorname{Ann}(\bar A_j)=(N)}
   \nu_{\mathfrak l,A_j}
   \sum_{\gamma\in\mathbf F_{p^2}^\times}
       \widetilde\gamma^{-1}\,H_{\mathfrak l,A_j}(\gamma)
 }\quad \bmod p^k .                                                  \tag{1}
$$
The condition $\mathfrak l\nmid6p$ applies throughout. In particular, no conductor-$p^m$ division field or principal-unit Galois enumeration is needed on the right. All the multiplicities are integral and are retained modulo $p^k$.

## The fixed field and the six orbits

The conductor of the Grössencharacter of $E'$ is $(72)$ by [the original $E_{24}$ conductor computation](2026-12-07-the-native-six-torsion-lame-sum-for-e24.md). The conductor of $E_{108}$ over $\mathbf Q$ is $432$ (Cremona $432\,b\,2$). Automorphic induction gives norm $432/3=144$ for its CM Hecke conductor, so that ideal is $(12)$, since $2$ is inert and $3$ ramifies. For either curve the CM torsion field at level $72$ is $F$: on principal ideals prime to $72$ the CM Artin symbol mod $72$ has the form $t\mapsto t/w_E(t)$, with $w_E$ a finite character of conductor dividing $(72)$ whose restriction to $\mu_6$ is the identity. This map on $(\mathcal O_K/72)^\times$ has kernel precisely $\mu_6$, so has the full ray quotient as image of order $2592/6=432$. Inverse Artin convention gives the same field. The ratio of the two CM Hecke characters is the twist character of the scaling $\eta^6=-6$. It has conductor dividing $(72)$ and cuts out $K(\eta)$ because $\mu_6\subset K$. Thus $R$ and all $72$-marks lie in $F$.

For $g\in\operatorname{Gal}(F/K)$ write $gR=[u_g]R$; $u_g\in\mu_6$ comes from the twist. On the $72$-marks the modified action $T\mapsto[u_g^{-1}]gT$ is exactly the action for $E_{108}$ under the same scaling. It is free on primitive marks and has six orbits of size $432$, each represented by one $T_j$: its image has intersection $1$ with $\mu_6$ and index six in the unit group. For the unmodified action one has $w(gT)=w(T)$. This distinction is needed in reducing (1) to six rows.

## Accounting for the places and the orientation

Set $L_m=K(E'[N])$, $F_m=FL_m$. Since $L_m/K$ is totally ramified at $p$ and $F/K$ is unramified there, $[F_m:L_m]=432$ and $\operatorname{Gal}(F_m/F)$ is the entire $\left(\mathcal O_K/N\right)^\times$. Use the global pairing with first slot $e_pU_R(P_m)$ and the unprojected second slot $U(S)$. At the unique $p$-place of $L_m$, equivariance with respect to the Teichmüller subgroup leaves only $e_1$ in the second argument, since the target has determinant $\zeta^{p+1}$. Taking the sum of local invariants after scalar extension to $F_m$ multiplies the invariant over that single $p$-place by $432$. Global reciprocity gives its negative as the sum at non-$p$ places.

At $2,3$ the second slot is uniquely $p$-divisible by the reduction argument in the single-place note. At all other non-$p$ primes it is a unit. The divisor of $U$ has no vertical components at any good $\mathfrak l\nmid6$: all the $72$-torsion sections are distinct, none of its marks meets $O$, and $U(O)=1$. Each translate defining $U_R$ is an automorphism of the good elliptic scheme over $F$, hence also contributes no vertical component. Thus all remaining tame symbols can be computed by taking the valuation of the first slot and the power residue of the second.

For the moment keep $A=T+[\alpha]R$ with $T$ primitive and $\alpha\in\mu_6$. A contribution to $v(U_R([\widetilde\beta]P_m))$ from this horizontal zero or pole requires $[\widetilde\beta]\bar P_m=\bar A$. In particular $\operatorname{Ann}(\bar A)=(N)$. Conversely this annihilator condition implies $\mathcal O_K\bar A=E'[N]$ in the residue field: all endomorphisms are defined over $F$ and $N$ is prime to the residue characteristic. Therefore $\mathfrak l$ splits completely in $F_m/F$. For each $\beta\in\mathbf F_{p^2}^\times$ there is exactly one of its places where $\bar P_m=[\widetilde\beta^{-1}]\bar A$. At this place the contribution to the valuation is $m_T\nu_{\mathfrak l,A}$, since $[N]$ is étale and preserves the valuation of the local parameter of the difference. Multiple colliding branches count with their signed multiplicities.

In this place the chosen global base of roots of unity reduces to $\xi_{\mathfrak l,A}^{\operatorname{Norm}(\widetilde\beta)^{-1}}$. The change of discrete logarithm base multiplies the coefficient by $\operatorname{Norm}(\widetilde\beta)=\widetilde\beta^{p+1}$. Multiplying by the first idempotent weight $\widetilde\beta^{-p}/M$, then setting $\gamma=\beta^{-1}$, gives precisely $\widetilde\gamma^{-1}/M$. No residue-field extension changes the depth here. The displayed Weil pairing is primitive since $\bar A,[\omega]\bar A$ are a $\mathbf Z/N$ basis. Grouping $A=[\alpha](R+T')$ leaves $\xi$ and $\nu$ unchanged, while the inner $\gamma$ sum gains a factor $\alpha$. Summing over the six rotations now gives $\sum_\alpha\alpha m_{\alpha T'}=6w(T')^{-1}$.

Finally replace $T$ by $T'=[u_g^{-1}]gT$ and reindex all primes of $F$ by $g$. The inner $\gamma$ sum gains $u_g^{-1}$, and $w(T')^{-1}=u_gw(T)^{-1}$. Thus all $432$ rows in each modified orbit agree. This cancels the scalar extension degree and proves (1).

## Two adjacent CM division functions supply the orientation

There is a completely algebraic way to read the same residue orientation in $F$. For the equianharmonic sigma function with lattice $\Lambda=\Omega\mathcal O_K$ define
$$
 C_N(z)=\omega^2\frac{\sigma((N-\bar\omega)z)}{\sigma((N-\omega)z)}
       =\omega^2\frac{\Psi_{N-\bar\omega}(z)}{\Psi_{N-\omega}(z)} .  \tag{2}
$$
The two CM indices have equal odd norm $N^2+N+1$; the common power of $\sigma(z)$ in the division functions cancels. The sigma quasi-period exponent cancels by $\eta(\lambda)=\pi\bar\lambda/\operatorname{area}(\Lambda)$, and the parity sign cancels since each index is a unit modulo $2$. This is an elliptic function over $K$, equivalently the function with divisor $[E'[N-\bar\omega]]-[E'[N-\omega]]$ and value $\omega^2(N-\bar\omega)/(N-\omega)$ at $O$.

On a primitive $N$-torsion point $z=\Omega b/N$, use quasi-periodicity to translate by $Nz=\Omega b$. The two residual arguments are $-\bar\omega z$ and $-\omega z$, so that their sigma ratio is $\omega$ and cancels the displayed prefactor. The exponential is $\exp(2\pi i\,b\bar b/N)$. Thus $C_N(z)=e_N(z,[\omega]z)$ with the stated convention. This can be specialized at the primitive primes in (1), even if their residue characteristic divides $N^2+N+1$: the support of the horizontal divisor remains disjoint from the $N$-torsion sections since $N$ and both endomorphism indices are coprime. A possible vertical scalar is a unit there, by evaluating $C_N$ on any nonzero $N$-torsion section after unramified base change, where its exact value is a root of unity. Hence
$$
                 \xi_{\mathfrak l,A}=\overline{C_N(A)}^{N/p^k}.
$$
This retains the orientation of each individual residue group rather than identifying its generators noncanonically.

Streng's theorem guarantees primitive divisors for each of these six points at sufficiently large indices. It does not control the signed sum in (1). In particular a valuation divisible by $p$ loses a digit of sensitivity, one divisible by $p^k$ contributes zero, and other terms can cancel a nonzero term. The stated criterion concerns the complete weighted sum.
