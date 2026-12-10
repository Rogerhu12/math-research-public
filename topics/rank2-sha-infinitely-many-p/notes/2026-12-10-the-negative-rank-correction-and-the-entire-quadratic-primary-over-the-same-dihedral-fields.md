# The negative rank correction and the entire quadratic primary over the same dihedral fields

**Proved.** Retain $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, a large pair $(\ell,p)$ of [R1625](2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md) and its degree-$p$ cyclic extension $D/K$ with reflection subfield $k$. Let $F$ be any imaginary quadratic field split at $2,3,5$ and inert at $\ell$, of fundamental discriminant $\Delta$ with $|\Delta|\le\ell^{1/3}$. Set $A=E^{(\Delta)}$. Assume $A(\mathbf Q)\to A(\mathbf F_\ell)/p$ is nonzero. Write
$$
 S=\operatorname{Res}_{k/\mathbf Q}A,\qquad H=\ker\operatorname{Tr},\qquad H'=S/A,
$$
and
$$
 T=\Sha(A/\mathbf Q)[p^\infty],\quad B=\Sha(A/k)[p^\infty],
 \quad C=\Sha(H'/\mathbf Q)[p^\infty],\quad V=B/\operatorname{res}T .
$$
Put $r=\operatorname{rank}A(\mathbf Q)$, $d=\operatorname{corank}_{\mathbf Z_p}T$. Then on $p$-completion $A(k)=A(\mathbf Q)$; restriction $T\to B$ is injective. The groups $C,V$ are finite, with $\lambda C\subset V\subset C$, and
$$
 \boxed{\ \dim C[\lambda]=r-1+\dim T[p],\qquad
        \log_p[C:V]=r-1+d,\qquad
        V/\lambda C\simeq T/pT.\ }                                  \tag{1}
$$
The final isomorphism is canonical by trace. All dimensions here are over $\mathbf F_p$ and $\lambda$ is the uniformizer place of R1626. In particular the index is exactly $p^{r-1}$ if and only if the whole original primary of this twist is finite, not necessarily trivial.

## Proof

The augmentation factors of $S$ are the quadratic twists of those in [R1626](2026-12-10-the-prime-degree-dihedral-trace-of-the-rational-heegner-residue-on-the-original-curve.md), with forms corresponding to $\psi_E(\chi_\Delta\circ N_{K/\mathbf Q})\theta$ for nontrivial characters of $\operatorname{Gal}(D/K)$. Their common orbit has a nonvanishing central value by (1) of the [growing discriminant theorem](2026-12-10-nontorsion-of-every-original-cartan-trace-in-a-growing-quadratic-discriminant-window.md). Hence $H,H'$ have rank zero and finite Tate–Shafarevich group by the rank-zero case of [S.-W. Zhang, *Arithmetic of Shimura curves*, 2010, Theorem 4.3.2](https://archive.ymsc.tsinghua.edu.cn/pacm_download/355/9141-crmnote.pdf#page=16), over $\mathbf Q$. The prime-to-$p$ isogeny induced by $\sqrt{-3}(\sigma-\sigma^{-1})$ and the uniformizer map $q:H\to H'$ are unchanged by quadratic twisting. Their residual module $A[p]$ remains absolutely irreducible by scalar twisting. Therefore $H'(\mathbf Q)$ has order prime to $p$. Since $A(k)/A(\mathbf Q)$ injects into it we obtain the asserted equality of completions, and the exact sequence for $S\to H'$ gives injectivity of restriction on $T$.

The Selmer condition comparison in [R1625](2026-12-10-the-full-local-hecke-order-and-the-exact-selmer-defect-of-the-auxiliary-cm-quotient.md) works here without a moving exceptional prime. At the old primes the twist is split, and $p\nmid\Delta$ by the bounds on $p$ and $\Delta$. At $v\mid\Delta$, inertia acts on $A[p]$ through the nontrivial sign, so $H^0$ is zero and then $H^1$ is zero by local duality and Euler characteristic.

At $\ell$ Frobenius changes sign but still has trace zero and square $-\ell$, with the same tame inertia calculation. Thus the new residual Selmer group is the strict kernel of the original localization. The rank-zero quotient has no rational contribution, which gives the first equality in (1).

At the added bad primes $A(\mathbf Q_v)$ has trivial $p$-completion by the same inertia calculation. The local norm quotient is again zero except at $\ell$, where it is one-dimensional and filled by global points. Write $\beta:B\to C$ for the projection and $\alpha:\Sha(H/\mathbf Q)[p^\infty]\to B$ for the inclusion map. The two exactness arguments of [R1627](2026-12-10-the-exact-usual-corank-from-two-finite-groups-in-a-dihedral-extension.md) now give
$$
 \ker\beta=\operatorname{res}T,\qquad
 \ker(\operatorname{Tr}:B\to T)=\operatorname{im}\alpha .
$$
Indeed local restriction away from $\ell$ has zero kernel and global reciprocity against the nonzero rational row kills the only remaining localization of a lift. In the second assertion a global lift to $H^1(\mathbf Q,H)$ can be made locally trivial by matching its local norm boundary at $\ell$ with a rational point. Hence $V=\operatorname{im}\beta$ contains $\beta\alpha(\Sha(H)[p^\infty])=\lambda C$ and is finite.

Trace is onto $T$. To see this, $B_{\rm div}=\operatorname{res}T_{\rm div}$ since $V$ is finite and $T$ cofinite. Thus restriction is still injective modulo divisible subgroups. The adjoint map in the perfect finite Cassels–Tate pairings is trace, so trace surjects modulo $T_{\rm div}$. It already contains $pT$ by restriction followed by trace, proving surjectivity. Consequently
$$
             V/\lambda C=B/(\operatorname{res}T+\ker\operatorname{Tr})
                 \simeq T/pT.
$$
Since $\dim T/pT=\dim T[p]-d$ and $|C/\lambda C|=|C[\lambda]|$, this finishes (1).

## The four actual rows

On the family of [R1633](2026-12-10-separating-the-rank-one-and-higher-rank-negative-heegner-rows-by-exact-intervals-and-small-reductions.md), at $\Delta=-71,-239$ we have $r=1$, $T=0$. Thus $C[\lambda]=0$, whence $C=B=0$. Also $\Sha(A/D)[p^\infty]=0$: split the quadratic extension $D=kK$ into its two signs, and use the rational $3$-isogeny between a $j=0$ curve and its $-3$ twist. Therefore for $M=k,D$ we obtain
$$
 \Sha(E/M)[p^\infty]\ \xrightarrow{\;\sim\;}\ \Sha(E/MF)[p^\infty]
$$
by restriction, since the negative primary is precisely that for $A/M$. The added negative Mordell–Weil summand on $p$-completion is the fixed rational twisted line for $k$ and that line and its CM translate for $D$.

At $\Delta=-311,-1511$ the finite $C$ instead has $\lambda$-torsion dimension at least two and the index is at least $p^2$ solely from the known rational points. These lower bounds coexist on the very same fields with the complete vanishing for the other two negative twists. None of them bounds the index in the untwisted positive factor.
