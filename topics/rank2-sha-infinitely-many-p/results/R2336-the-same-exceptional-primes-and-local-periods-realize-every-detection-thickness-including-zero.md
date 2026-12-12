# R2336 — The same exceptional primes and local periods realize every detection thickness including zero

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-same-exceptional-primes-and-local-periods-realize-every-detection-thickness-including-zero.md)。以下保留全部证明正文。

# The same exceptional primes and local periods realize every detection thickness including zero

Keep $k=\mathbf Q$, $E=389\mathrm a1$, $n=p^e$, $R=\mathbf Z/n$, $V=E[n]$, the Mordell–Weil basis $P,Q$, and the assumptions of [R2332](../notes/2026-12-12-one-genus-one-cover-identifies-independent-usual-classes-with-all-everywhere-locally-zero-brauer-constants.md). Write $S_n$ for the usual $n$-Selmer group. Let $H=\langle\xi_1,\ldots,\xi_d\rangle\simeq R^d\subset\Sha(E/k)[n]$ with $d\ge1$. There is one set $W=\{v_0,\ldots,v_d\}$ of good primes, disjoint from any prescribed finite set, and there are $e+1$ genus-one $n$-coverings $\pi_h:T_h\to E$, $0\le h\le e$, with the following properties.

Every $T_h$ has period and index $n$, local period exactly $n$ at every place of $W$, and a local point everywhere else. For each $h$ the entire rational Brauer group injects into $\operatorname{Br}(k(T_h))$. Its subgroup of constants vanishing in every $k_v(T_h)$ identifies with the **same** subgroup
$$
                B_W=\{b\in\operatorname{Br}(k)[n]:
                                  \operatorname{supp} b\subset W\}
                          \simeq R^d
$$
through these injections. Viewing the pullbacks as maps to this fixed group, one has on the **whole** usual group
$$
        \pi_h^*\beta_\xi=p^h\,\pi_0^*\beta_\xi,\qquad
                            \xi\in\Sha(E/k)[n].                        \tag{1}
$$
At $h=0$ the map on $H$ is an isomorphism to $B_W$, sending $\xi_i$ to the vector supported at $v_i,v_0$ with respective invariants $1/n,-1/n$. At $h=e$ the entire $\Sha(E/k)[n]$ maps to zero. Consequently the primes, their order, the precise local periods, the global period, the index, and the group of everywhere locally zero constants can all coincide while the actual restriction maps go through every scalar thickness.

## Frobenius elements whose full evaluations belong to one line

Identify $V$ with its Cartier dual using the Weil pairing. Choose a primitive vector $u\in V$, a primitive character $\lambda_0$ of $V$ with kernel $Ru$, and another character $\lambda$ with $\lambda(u)=1/n$. The characters take values in $\mathbf Q/\mathbf Z$. Let $\mathcal F$ be the local structure equal to zero on a finite set $S$ containing all the prescribed places and all relevant bad places, including $p$ and infinity, and unramified elsewhere. Let $C$ be the *old* dual Selmer group for $\mathcal F$, which is finite and contains all of $S_n$. In particular it includes the two rational Kummer classes and chosen Selmer lifts $y_i$.

We shall use the following elementary fact about any finite list of $V$-cocycles. Over $k(V)$ their joint evaluation group $X\subset V^m$ in the compositum of their affine splitting fields is an $R$-submodule stable under the simultaneous action of $\mathrm{GL}_2(R)$. The stability follows because translating a cocycle by conjugation changes its value on this subgroup by the linear Galois action. Hence $X$ is stable under the full matrix algebra: the elementary transvections minus the identity give the off-diagonal matrix units, and their products give the diagonal units. In particular any fixed $R$-linear projection $J:V\to Ru$ fixing $u$ can be applied simultaneously to all the evaluations and the result is again realized by a Galois element over $k(V)$. Scalar powers and products of the corresponding translations justify this statement at the full level, without a semisimplicity assumption over $R$.

Construct the primes in order $v_1,\ldots,v_d,v_0$. At each step for $1\le i\le d$, work in the compositum cutting out $C$ and the finite cocycles $s_j$ already obtained at earlier steps. First lift an element over $k(V)$ with both rational marked values zero, $y_i$-value $u$, and every other $y_j$-value zero. Its existence is exactly the joint Kummer surjectivity for the marked submodule proved in R2332. Apply $J$ to the joint evaluations on *all* of $C$ and all the earlier $s_j$. The prescribed values are retained. Denote the resulting element on the old field for $C$ by $g_i$. Choose a fresh good prime $v_i$ realizing the full projected element by Chebotarev, with a Frobenius lift chosen accordingly. In particular $v_i$ splits $V$ and the two rational division fibers.

There is a global cocycle class $s_i\in H^1(k,V)$ with zero condition on $S$, unramified away from $S\cup\{v_i\}$, and singular part $\lambda_0$ at $v_i$. In fact, in the Poitou–Tate sequence relaxing the condition at this one prime, the singular character $\lambda_0$ annihilates the evaluation of every old dual class, all of whose values lie in $Ru$. This is the precise orthogonality required for sufficiency. As a Weil–Châtelet class $s_i$ is locally zero everywhere except $v_i$, since all other allowed good local conditions are Kummer. Its theta obstruction $\Delta(s_i)$ is zero as well: it could have at most one nonzero rational local invariant. For every $y\in S_n$ its cup $(s_i,y)$ is zero at $v_i$ by the same line calculation and everywhere else by local Kummer orthogonality. Here and below $(\ ,\ )$ denotes the Weil cup into $\operatorname{Br}(k)[n]$.

For the last prime use $g_0=g_1\cdots g_d$ in the old field of $C$. All values of old classes on $g_0$ are the sums of their values on $g_i$, already in $Ru$. Lift $g_0$ to the larger field also containing all $s_i$, and apply $J$ once more. The old projections, hence the element on the old translation field, are unchanged. All previous $s_i$ values now lie in $Ru$ too. Chebotarev and the one-prime construction produce $v_0$ and $s_0$ with the same properties.

For any two of these one-prime classes, their cup is locally zero everywhere except potentially the two places at which they ramify. At the later of those places the earlier class is unramified with value in $Ru$, whereas the new singular character is $\lambda_0$. The local invariant there is zero, and at the remaining possible place it is zero by global reciprocity. Thus $(s_i,s_j)=0$ for every distinct pair. Putting $s=\sum_{i=0}^d s_i$, theta polarization gives
$$
            \Delta(s)=0,\qquad (s,y)=0\quad(y\in S_n).                \tag{2}
$$
Its singular character at **each** selected prime is $\lambda_0$, hence primitive.

## The simultaneous family

At these very primes put the character $\lambda$ in the singular quotients at $v_i$, $1\le i\le d$, and $-\lambda$ at $v_0$. Since $g_0$ equals the product of the $g_i$ on the old dual field, their total pairing with every old dual class is zero. Poitou–Tate gives the corresponding global $t$ with the original conditions at the other places. As in R2332, $b_i=(y_i,t)$ is the standard two-place basis vector of $B_W$, and $\Delta(t)\in B_W$. Subtract an $R$-linear combination of the $y_i$ to arrange $\Delta(t)=0$. This leaves the singular characters unchanged. In fact $(y,t)$ for every $y\in S_n$ is unchanged, since the Selmer subgroup is everywhere locally isotropic.

For $0\le h\le e$ put $u_h=s+p^h t$. Its singular data are $\lambda_0+p^h\lambda$ at $v_i$ for $i\ne0$ and $\lambda_0-p^h\lambda$ at $v_0$. Each has exact order $n$: for $h>0$ use $\lambda_0\bmod p\ne0$, and for $h=0$ use the independence of the two characters modulo $p$. Outside $W$ both terms are locally Kummer. By (2),
$$
       (y,u_h)=p^h(y,t)\quad(y\in S_n),\qquad
                      \Delta(u_h)=p^h(s,t).                          \tag{3}
$$
Here $\Delta(p^h t)=0$ either by quadraticity of the odd-level theta obstruction or by iterating its polarization, using $(t,t)=2\Delta(t)$ for the symmetric line bundle $n[O]$. For detail, inversion of $E$ lifts to an automorphism of the rigidified theta group of $n[O]$, acting as identity on the central scalars; thus $\Delta(-t)=\Delta(t)$. Polarization at $t,-t$ gives the displayed self-pairing identity.

The Brauer class $(s,t)$ lies in $B_W$ by its local Kummer conditions elsewhere. Write $(s,t)=\sum_i a_i b_i$. Subtract the Selmer class $\sum_i a_i y_i$ from $u_h$. Theta polarization, (3), and $(y_i,u_h)=p^h b_i$ show that the corrected $u_h'$ has $\Delta(u_h')=0$. All $S_n$ pairings and all Weil–Châtelet localizations remain as in (3). Let $T_h$ represent $u_h'$. Its global period is $n$ by its localizations. Vanishing of its theta obstruction supplies a rational degree-$n$ divisor, proving its index is $n$. The two generators $P,Q$ are locally $n$-divisible at $W$, and $T_h$ has local points elsewhere. The degree-zero Picard obstruction consequently vanishes on $E(k)$. The invariant degree-$n$ class also has zero obstruction, so the complete relative Brauer group over $k$ is zero exactly as in R2332. At the selected places it is the full local $n$-torsion by local duality. This gives precisely the asserted common constant group. Finally the cup formula for pullback of the normalized Brauer class on a genus-one cover identifies it with $(y,u_h')$ for any lift $y$ of $\xi$. Equation (3), also at $h=0$, proves (1).

For the cohomological field class of R2304 the same exact scaling holds on the residue of our product with $E$ at $x=P$, since pullback by $(1,\pi_h)$ is étale. This conclusion locates the indispensable local information in the actual direction of the Weil–Châtelet localization inside the Tate pairing. The construction leaves the original finiteness question open.
