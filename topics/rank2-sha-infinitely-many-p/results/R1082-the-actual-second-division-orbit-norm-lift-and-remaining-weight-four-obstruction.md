# The full second-division orbit trace and the remaining weight-four obstruction

**已证明。** 原固定平移 $R$ 具有指定的全域除点 $S=R/p$。在所有 $X[p^2]$ 标上的真正轨道转置给出两个全域二阶类。其归约为 $N_{[p]}$ 修正的低层类，它在原辅助素数和研究素数保留原读数。此修正后的全部剩余良素数奇异支撑须完全分裂第二层 Gaussian 分点。

Keep the notation and hypotheses of [the supersingular CM subray](R1082-the-original-miller-classes-on-the-supersingular-cm-ray-and-the-weight-four-laurent-readout.md) and [the local second Kummer calculation](R1082-the-second-local-miller-moment-and-the-actual-usual-kummer-line.md). In particular $X=X_0(32)$, $p>7$, $I=\mathbf Q(i)$, $K=\mathbf Q(\sqrt{137})$, $q\equiv-1\bmod p^2$ is the same auxiliary prime, and
$$
 B(z)=F((\tau_z)_*H),\qquad H=(J_*-J^{-1}_*)D',
 \qquad S=(p+1)(q+1)P^*/p^2,\qquad R=pS.
$$
Thus $S$ is a specified honest global point over $K$, and $\sigma S=\chi_{137}(\sigma)S$. On $B$ coefficient conjugation acts by $\chi_{-4}$, since $D,D'$ have the same character and $J^\sigma=J^{\chi_{-4}(\sigma)}$. Write $\chi=\chi_{-4}\chi_{137}$.

### Integral global construction, including the labels of order $p$

For $W=X[p^2]$ and $U\in W$ put
$$
             b_U=B(U+S)/B(U-S).
$$
It satisfies $\sigma b_U=b_{\sigma U}^{\,\chi(\sigma)}$. One label is $w_2(U)=U$. For the inverse label on a primitive $U$, so $W=(\mathcal O_I/p^2)U$, use the $\mathbf Z/p^2$-linear functional
$$
    w_2^\vee(U)(x)=
       \mathrm{Tr}_{(\mathcal O_I/p^2)/(\mathbf Z/p^2)}(x/U).
$$
For a nonzero $U$ of order $p$, take any lift $\tilde U$ with $p\tilde U=U$. Its image $\tilde U_0$ in $W/pW$ is independent of this choice. Put
$$
   w_2^\vee(U)(x)=p\cdot
     \mathrm{Tr}_{\mathbf F_{p^2}/\mathbf F_p}
                  ((x\bmod pW)/\tilde U_0).
$$
Here $p$ times a residue denotes the canonical embedding of $\mathbf F_p$ into $\mathbf Z/p^2$ with image $p\mathbf Z/p^2$. At $U=0$ the two labels are zero. All these labels are equivariant for the full Galois action, including semilinear conjugation on $\mathcal O_I/p^2$.

Let $k_0$ be the quadratic field cutting out $\chi$. Over $k_0$, for either choice of label form the sum over the actual $G_{k_0}$-orbits on $W$
$$
    \sum_{[U]} \operatorname{Cor}_{k_0(U)/k_0}
                  \left(w_2(U)\otimes\kappa_{p^2}(b_U)\right).
$$
The values are defined and disjoint by the auxiliary local test below. Twisted restriction in the degree-two extension identifies this eigenclass with a class over $\mathbf Q$. This produces global classes with coefficients $W(1)\chi$ and $W^\vee(1)\chi$, respectively. By the same fixed Weil pairing, Gaussian $[i]$ and degree-prime-to-$p$ isogeny as before these are the second-division coefficients of $E_{137}$ with the positive Tate twist and with no Tate twist. The construction does not divide by the order of a division-field Galois group.

Modulo $p$, identify $W/pW$ with $V=X[p]$ by multiplication by $p$. For every primitive $U$ both weight reductions are the corresponding first-level weight at $T=pU$. For example if $x=aU$, then $(px)/(pU)=a\bmod p$. Every imprimitive label reduces to zero. For a fixed nonzero first-level $T$, transitivity of corestriction first collects all $G_{k_0(T)}$-orbits in $[p]^{-1}T$ and then corestricts from $k_0(T)$. The reduced tensor coefficient is the same invariant $w_1(T)$ on each of these orbits. Projection and the field norm for the multiplicative Kummer map therefore combine their factors to
$$
 \prod_{pU=T} b_U
        =(N_{[p]} B)(T+R)/(N_{[p]} B)(T-R).
$$
Here $N_{[p]}$ means the function-field norm on the elliptic curve, evaluated on its finite étale geometric fiber in characteristic zero. This proves the global equality to the low orbit class for $N_{[p]} B$ by the corestriction tower itself. At first level it also equals the sum-of-all-labels definition after restriction to a degree-prime-to-$p$ splitting field. The full function satisfies
$$
       (N_{[p]}B)(z)=(N_{[p]}F)((\tau_z)_*[p]_*H).
$$
This follows by translating each full $[p]$-fiber by the corresponding point of $H$. Norming $F$ alone would omit the pushforward of the second entire divisor.

### The same nonzero $q$ fiber and the two original study-prime evaluations

For each fixed $p$ make the same torsion-translate exclusion with the finite label set $X[p^2]$. The characteristic-zero finiteness of nonzero torsion differences of the two CM packets holds for all sufficiently large $p$ also for points of order $p^2$, by the same fixed finite set of torsion differences. At the reduction step each nonzero label supplies finitely many fixed characteristic-zero intersections, with the same unequal projection degrees of the two Hecke graphs. A surviving non-CM underlying elliptic curve is supersingular on a density-zero set on each Frobenius coset, by the previous coset argument. The larger torsion field only refines finitely many cosets for fixed $p$. Thus the same positive-density simultaneous prescription for $P\bmod q$ and for the nonpower of $A_q^-$ still has infinitely many $q$ after the enlarged exclusions. No order-$p^2$ translation is presumed to be rational globally.

At $q$ the twist $E_{137}$ is supersingular with $a_q=0$. Its group over $\mathbf F_q$ has order $q+1$ and cyclic $p$-Sylow, by the distinct residual Frobenius roots $+1,-1$. As the chosen $P$ has nonzero reduction modulo $pE_{137}(\mathbf F_q)$, $((q+1)/p^2)P$ has exact order $p^2$ in its $p$-part and has no prime-to-$p$ part. Transport by the fixed isogeny and twist, then multiply by the unit $p+1$. Thus $\bar S$ has exact order $p^2$, and $p\bar S=\bar R$. For $X$ itself, $\mathrm{Fr}_q^2=[-q]$, the identity on $X[p^2]$ since $q\equiv-1\bmod p^2$. The full labels are rational over the unramified quadratic completion, and $\mu_{p^2}$ is contained there. Let $S_0$ be the unique étale torsion lift of $\bar S$. On restriction to that local field the orbit transfer is the literal sum on $W$. Away from the two exceptional labels $\pm S_0$, all evaluations are units reducing to one by the full nonzero-torsion translate exclusion and the two coincident ramified structural branches of $D'$. At each exceptional label, translation in the zero-reduction direction has depth at least one, so the original $q$-adic CM collisions of valuation $1/2$ are unaltered. Consequently the two local weighted evaluations are
$$
      -2\,w_2(S_0)\otimes\kappa_{p^2}(A_q^-)(\mathrm{Fr}_q^2).
$$
Each is unramified of exact order $p^2$: the scalar residue is a non-$p$th power, $S_0$ is primitive and its inverse label is primitive (its value on $S_0$ is $2$). Modulo $p$ these give exactly the previous order-$p$ tests at the same $q$ and the same $R$.

At the study prime the good elliptic curve $X$ has special-fiber $[p]=[-1]\mathrm{Fr}_p^2$. The norm of $B$ on this special fiber is exactly $\bar B\circ[-1]$. To see this in function fields first observe that $B$ is a unit at the generic point of the fiber and that a finite locally free norm commutes with base change. For the purely inseparable map $\mathrm{Fr}_p^2$, pullback sends $f$ to $f^{p^2}$ on $\mathbf F_{p^2}(X)$ and the field norm upstairs is the same power, giving the identity on the exterior copy of this function field. Compose with $[-1]$. Thus the normalized low $N_{[p]}B$ has the same study-prime strict property and the same two local first-root tests as the original $B$: both $s$-indices $j=1,p$ of its invariant logarithmic derivative acquire the factor $(-1)^{j+1}=1$. This uses the unchanged $R$ and retains the same $d=\log_\omega(R)/p^2$, even when the actual local finite class vanishes. No global equality between the original and the norm-corrected low class is asserted. In particular $[p]x$ is multiplication on the elliptic modular curve, not a specified CM isogeny of the marked elliptic curve at $x$.

### Exact global norm-row cancellation and the remaining ramification

For the linear label the corrected low class has an honest global lift in the reference $X[p^2](1)$ lattice after restriction to the sign-splitting field. Hence its reference Bockstein is zero. Equivalently the two full norm rows in the Weil-reciprocity formula for the corrected data $N_{[p]}F,[p]_*H,R$ agree in degree two. Every multiplicity and pushforward is included, and this global cancellation came from the orbit construction. For the physical weight-four lattice the Bockstein on this class is now exactly $c_h\smile Z_{\rm lin}^{N}$, with $c_h=(\rho_h\rho_X^{-1}-1)/p$ in the previously fixed integral bases.

There is an additional restriction on every extra good-prime term. Work over a fixed sign- and first-label-splitting field $k$ as in the norm Bockstein formula, so $I,\mu_p,V\subset k$ in the corresponding sense. For a place $v\nmid 2\cdot137p$ let $Q_v$ be its residue cardinality. The second-division representations are unramified. The tame inertia residue of a global class on $W(1)$ belongs to $W^{\mathrm{Fr}_v=1}$, with the Tate factor removed. Its reduction equals the tame residue $a_v$ of the corrected low class. Since $k$ contains $I$, Frobenius on $W$ is multiplication by an element $u_v\in(\mathcal O_I/p^2)^\times$. If $a_v\ne0$, its second-division lift is an $\mathcal O_I/p^2$ generator, giving $u_v=1$. For the inverse label the target after removing the Tate factor is $W^\vee$ and the contragredient gives the same necessity. Thus $v$ must split completely in $k(X[p^2])/k$. On those places the reference finite-level residue matrix $(Q_v^{-1}\rho_X(\mathrm{Fr}_v)-1)/p$ is identically zero, and the contribution to the physical obstruction, with the common tame-symbol convention, is precisely $c_h(\mathrm{Fr}_v)a_v$. On good places that fail this splitting test the entire singular residue vanishes, not only its contraction with a matrix. At $p$ the corrected residual class is strict, and at $q$ it is unramified. Additional good primes satisfying full splitting can still contribute; no global zero for the physical $c_h$ cup follows from the reference lift.

The same orbit argument works through a prescribed finite $a\ge2$ on choosing $q\equiv-1\bmod p^a$ and keeping $R=(p+1)(q+1)P^*/p$. Now $R/p^{a-1}$ is an actual global point, primitive of order $p^a$ after reduction at $q$. For inverse labels of $p$-adic content $p^j$ use $p^j$ times the trace ratio in $\mathcal O_I/p^{a-j}$. Modulo $p$ the full lift gives the first-level class for $N_{[p^{a-1}]}B$, and nonzero good-prime singular residue requires $u_v=1\bmod p^a$. The supplementary cyclotomic prescription is consistent by the same CM/Kummer extension argument: the intersection of any cyclotomic $p$-power part over the prime-to-$p$ base with the irreducible two-dimensional $P$-division translation module is zero, and the independent $7$-inertia direction of the Gaussian scalar is unchanged. All orbit traces here are finite. There is no asserted compatibility as $a$ varies. The auxiliary prime and the discriminants of the original divisors may change with $a$.
