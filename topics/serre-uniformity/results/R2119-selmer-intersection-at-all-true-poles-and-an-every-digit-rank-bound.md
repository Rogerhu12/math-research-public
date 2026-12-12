# Selmer intersection at all true poles and an every-digit rank bound

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM, $p>37$, and assume an actual nonsplit Cartan normalizer level $p^e$, $e\ge1$, with sign character $\varepsilon$ cutting out $K$. For **any** quadratic character $\eta$, including the trivial one, put $B=E^\eta$, $B'=B^\varepsilon$. Identify the torsion by the trace-zero graph map $u$ at level $p^e$ and its restrictions. Write $S_i,S'_i$ for the two $p^i$-Selmer groups in the same cohomology, for $1\le i\le e$, and take $S_0=S'_0=0$.

At every true pole $q$ of $j(E)$ let $\rho_q$ denote the local Tate splitting character of $B$. Put
$$
 h_q=\begin{cases}
 0 & \rho_q\text{ ramified},\\
 1 & \rho_q\text{ unramified and }\varepsilon(q)=-1,\\
 2 & \rho_q=1\text{ and }\varepsilon(q)=1,\\
 0 & \rho_q\ne1\text{ unramified and }\varepsilon(q)=1,
 \end{cases}
 \qquad h=\sum_{q\text{ pole}}h_q .
$$
The poles are away from $p$ and the sign is unramified there.

1. The intersection $D_i=S_i\cap S'_i$ equals the subgroup of **either** Selmer group whose classes vanish locally at all the poles. In particular any matched rational Kummer classes at this level come from points locally divisible by $p^i$ at every pole.
2. Write $s_i=\log_p|S_i|$ and similarly $s'_i$. For every $1\le i\le e$,
$$
    d_i=(s_i-s_{i-1})-(s'_i-s'_{i-1})\in\{-h,-h+2,\ldots,h\}.
                                                                  \tag{1}
$$
The root numbers satisfy $W(B)W(B')=(-1)^h$.
3. For $h=1$ the quotients $S_i/D_i$ and $S'_i/D_i$ are cyclic of orders $p^{i-a_i}$ and $p^{a_i}$, respectively, where $a_0=0$ and $a_i-a_{i-1}\in\{0,1\}$. Their images determine the whole relaxed localization at the unique contributing pole.

## Local calculation

Away from the poles use the good and potentially good comparison in §§1–2 of the [simultaneous signs theorem](R2119-simultaneous-positive-even-analytic-ranks-on-the-matched-rational-twists.md), including its small-ramification argument at $p$. Those comparisons required no local hypothesis on $\eta$ away from the poles. The same proof excludes a pole at $p$ and gives unramified sign at the poles.

Fix a pole $q$. Use the common geometric Tate identification and set $R_i=\mathbf Z/p^i$. The Tate line $T_i=R_i(1)\otimes\rho_q$ in $V_i=B[p^i]$ and the pullback $T'_i$ of the second Tate line are complementary. Indeed geometrically the second line is the same line before applying $u^{-1}$, and modulo $p$ the trace-zero unit in the nonsplit Cartan has no invariant rational line. Both lines are Galois stable, so
$$
         V_i=T_i\oplus T'_i,\qquad
         T'_i\simeq R_i\otimes\rho_q\simeq R_i(1)\otimes\rho_q\varepsilon.
$$
The first isomorphism for $T'_i$ follows by projection to the Tate quotient and the second by the graph. In particular $q\equiv\varepsilon(q)\pmod {p^e}$.

The local Kummer image on the first side equals $H^1(\mathbf Q_q,T_i)$ inside this decomposition. For inclusion, over the splitting field a Tate parameter representing a point admits a $p^i$-th root, giving a cocycle in the roots of unity. Restriction to that field detects zero on the other summand by the prime-to-$p$ degree. For equality, the order of the Kummer image equals $|H^0(\mathbf Q_q,V_i)|$ by the open pro-$q$ subgroup of the compact local points. This equals $|H^1(\mathbf Q_q,T_i)|$ by Euler characteristic and local duality since $T'_i$ is the Tate dual of $T_i$. The same argument gives $H^1(\mathbf Q_q,T'_i)$ on the second side. Thus the two conditions are complementary. This proves assertion 1.

Each of these local images is free of rank $h_q$ over $R_i$. In fact the two unramified eigenvalues when $\rho_q$ is unramified are $\rho_q(\mathrm{Frob}_q)$ times $\varepsilon(q),1$ modulo $p^e$. For ramified $\rho_q$ inertia has a scalar $-1$. Hence the $p^i$-torsion of the local group is $R_i^{h_q}$ for every $i\le e$, giving the same structure for the quotient by $p^i$ by the structure theorem on the finite $p$-primary part. The other side has the same rank. In these local Kummer images the maps up one level from torsion inclusion are injective, and the maps down from multiplication by $p$ are reduction. Indeed on point quotients the up map multiplies representatives by $p$, and all cyclic factors contributing to the local $p$-primary group have length at least $e$.

## Global comparison

Let $X_i,Y_i$ denote the respective sums of local conditions at the poles. They are complementary totally isotropic free summands of rank $h$ in the sum of the local cohomology groups, with perfect cross pairing. Use the symmetric local Tate pairing induced by the alternating Weil pairing. The graph multiplier is a unit, so both Kummer conditions are self-dual. Let $\Lambda_i\subset X_i\oplus Y_i$ be the localization image of global classes satisfying the common conditions away from the poles, with no restriction at the poles. By Poitou–Tate duality for the strict and relaxed structures,
$$
              \Lambda_i=\Lambda_i^\perp,\qquad |\Lambda_i|=p^{ih}.
$$
Indeed the local-to-dual-Selmer arrow in the comparison sequence pairs with precisely the relaxed localizations, since the dual of the strict structure is the relaxed one. Its kernel is the localization image. In particular
$$
 S_i/D_i\simeq A_i=\Lambda_i\cap X_i,\qquad
 S'_i/D_i\simeq A'_i=\Lambda_i\cap Y_i .
$$
Under the natural inclusion of local conditions $A_{i-1}$ embeds into $A_i$, and under reduction $A_i$ maps into $A_{i-1}$. These inclusions follow by functoriality on global Kummer conditions, with injectivity needed only locally. The kernel of local reduction has order $p^h$. Thus $0\le\log_p|A_i|-\log_p|A_{i-1}|\le h$, and likewise on the other side. Subtracting proves the absolute bound in (1).

Over $\mathbf F_p$, project $\Lambda_1$ to $X_1$ with image $U$. Its kernel is $A'_1=U^\perp$ in $Y_1$ by self-duality. Consequently $\Lambda_1$ gives a linear map $U\to Y_1/A'_1=U^*$ with alternating form, by isotropy and odd characteristic. Its kernel is $A_1$, so $h-\dim A'_1-\dim A_1$ is even. This gives $d_1\equiv h\bmod 2$.

Both curves have zero rational $p$-torsion. Therefore $s_i-s_{i-1}$ is the $p^\infty$-Selmer corank plus the number of cyclic factors of length at least $i$ in the finite $p$-primary Tate–Shafarevich quotient by its divisible part. This follows by taking the $p^i$-kernel in the divisible part and in the finite quotient. The latter number is even by the Cassels–Tate pairing. This proves the parity for every digit in (1) and gives the root-number formula by [Dokchitser–Dokchitser](https://doi.org/10.4007/annals.2010.172.567).

Finally suppose $h=1$. In dual bases write the projection of $\Lambda_i$ to $X_i$ as $p^{a_i}R_i$. Then $A'_i=p^{i-a_i}R_i$ by orthogonality. If $a_i<i$, lift its projected generator to $(p^{a_i},y)$. Isotropy gives $2p^{a_i}y=0$, so $y\in A'_i$. Hence $\Lambda_i=p^{a_i}X_i\oplus p^{i-a_i}Y_i$, also true when $a_i=i$. The up and down maps on $A'_i$ give the asserted steps. This local control allows arbitrarily large common strict groups and gives no absolute bound on the exceptional prime.
