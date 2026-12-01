# Integral local descent at the study prime and the signed duality on the faithful norm label

**已证明。** 以下给出二阶混合标签插值所用的整局部下降，并写出同一范数核上的迹与 Cassels–Tate 符号。取 $E=E_{137}$，$K=\mathbf Q(\sqrt{-7})$，$p$ 充分大，$V=E[p]$。各 $C_i/K$ 是插值中出现的真实 $p$ 次环类商。记 $z=s^{1/2}-s^{-1/2}$、$A_i=\ker(\operatorname{Res}_{C_i/K}E\to E)$。

## The actual filtered local cohomology at $p$

Let $F=K_v$ for $v\mid p$. Let $F'/F$ be the common completion of the compositum splitting all the $C_i$ in the interpolation under consideration. It is unramified of $p$-power degree, with cyclic group $D$. The residue degree of $F/\mathbf Q_p$ is at most two. The reduction of $E$ has no $p$-torsion over the residue field of $F'$: for ordinary reduction its étale Frobenius eigenvalue modulo $p$ is $a_p(E)$ and a $p$-power residue extension creates no new prime-to-$p$ order of this eigenvalue. Already at residue degrees one and two, $a_p\not\equiv\pm1\bmod p$ because $a_p$ is even (full rational $2$-torsion) and $|a_p|\le2\sqrt p<p-1$. For supersingular reduction the assertion is immediate. The formal logarithm and exponential give inverse isomorphisms on $p\mathcal O_{F'}$ since the absolute ramification index is one and $p\ge5$. In particular
$$
 E(F')^\wedge_p=p\mathcal O_{F'},\qquad V(F')=0 .
$$
The first equality is the canonical composite of completion, passage to the formal subgroup using the prime-to-$p$ reduction, and the formal logarithm.

On a split norm kernel write $I_i=z\mathbf Z_p[C_p]$ for its augmentation lattice. Put $M_i=A_i(F')^\wedge_p$. The full local lattice and its Galois action are
$$
 M_i=p\mathcal O_{F'}\otimes_{\mathbf Z_p}I_i,\qquad
 d(u\otimes a)=d(u)\otimes s^{d_i(d)}a\quad(d\in D).
$$
Here $d_i$ is the actual quotient character restricted to $D$, with the same permutation convention throughout. The invariants are $A_i(F)^\wedge_p$. Indeed the split reduction has order prime to $p$, as does the rational reduction; on the formal group the restriction identifies the rational points with the exact $D$-invariants in the displayed logarithmic lattice.

An unramified extension of local fields has an integral normal basis: lift a normal basis generator of the finite residue extension, using Nakayama for its conjugates. For any lattice $I_i$ the diagonal twist of $\mathcal O_F[D]\otimes I_i$ is induced, via $d\otimes a\mapsto d\otimes d(a)$ from the untwisted action on the second factor. This applies to $M_i$ and $z^2M_i$. In particular $H^1(D,z^2M_i)=0$ and
$$
 A_i(F)^\wedge_p/z^2A_i(F)^\wedge_p
   = M_i^D/z^2 M_i^D
   \ \xrightarrow{\ \sim\ }\ (M_i/z^2M_i)^D .
 \tag{1}
$$
Injectivity of $z^2$ on $M_i$ gives $(z^2M_i)^D=z^2M_i^D$.

The coefficient embedding in the split $p$-torsion is the actual one,
$$
 A_i[z^2]=V\otimes_k\Lambda_i,\qquad
 \Lambda_i=(p/z^2)I_i/pI_i\subset I_i/pI_i .
$$
In fact $p/z^2\in\mathcal O$, and on the split variety the equality of Kummer cocycles is
$$
 \kappa_{z^2}(P)=\kappa_p\bigl((p/z^2)P\bigr)
 \quad\text{in }H^1(F',V\otimes I_i/pI_i).
 \tag{2}
$$
A $z^2$-division point for $P$ is a $p$-division point for $(p/z^2)P$. For local completed points take reduction of the same identity modulo the isogeny. Thus the image of $M_i/z^2M_i$ is exactly $H^1_{\rm Kum}(F',V)\otimes_k\Lambda_i$, since $I_i/z^2 I_i\to\Lambda_i$ is an isomorphism. The label is a trivial $G_{F'}$-module and this tensor inclusion in cohomology is injective. Since $V(F')=0$, restriction is an isomorphism on the ambient cohomology onto $D$-invariants. Combining (1) and (2) gives the identity of filtered local groups
$$
 \operatorname{res} H^1_{\rm Kum}(F,A_i[z^2])
 =
 \bigl(H^1_{\rm Kum}(F',V)\otimes_k\Lambda_i\bigr)^D
 \ \subset\ H^1(F',V\otimes\Lambda_i)^D .
 \tag{3}
$$
The invariants on the right use the specific action $d_i$ of that slope.

Identify each $\Lambda_i$ with $k[\epsilon]/\epsilon^2$ using a label $e_i$ whose $z$-multiple is the physical diagonal and taking the odd part of $e_i$ under inversion. The equalities after restriction to $F'$ are all with the same finite subspace $H^1_{\rm Kum}(F',V)\otimes k[\epsilon]/\epsilon^2$. For two lifts with the same residual cocycle $b(g)$, write them $b(g)+\epsilon h_i(g)$. A linear interpolation which is a cocycle for a third label is the corresponding linear combination after restriction to $F'$. It lies in this one finite subspace. Its cohomology class is invariant for the *third* descent action because the interpolated cocycle is defined over $F$ with that coefficient. Formula (3) for that label proves its actual finite Kummer condition. This also proves the residual comparison with $V$ itself, replacing $z^2$ by $z$.

## Integral duality and the nonzero socle functional

Use $R=\mathbf Z_p[C_p]$, $\mathcal O=R/(N)$, the augmentation label $zR$ for $A$, and the label $\mathcal O$ for $A^\vee$, with $\#s=s^{-1}$. The group-ring dot product between $za$ and $b\bmod N$ is the coefficient of $1$ in $za b^\#$. Under evaluation at $\zeta_p$ it is exactly
$$
 \frac1p\operatorname{Tr}_{\mathcal O/\mathbf Z_p}(za b^\#).
$$
The trivial character contributes zero. The factor $z/p$ generates the inverse different, so this is the unscaled integral perfect pairing of the two dual lattices. The isomorphism $\phi:A^\vee\to A$ is multiplication by $z$. It is defined by integral permutation matrices on the exact kernel and quotient, and $\phi^\vee=-\phi$, $c\phi c^{-1}=-\phi$.

For Tate inputs $u\otimes za$ and $v\otimes zb$, conjugating the second input sends the label to $-z b^\#$. Transporting it by $\phi^{-1}$ sends this label to $-b^\#$. Hence the conjugate-place Cartier pairing uses the $\mathbf Z_p$ contraction
$$
 -\operatorname{Tr}\bigl((z/p)ab\bigr)\,e_E(u,c_Ev)
$$
of the symmetric $\mathcal O$-valued twisted form. On the quotient of length two, $z^2$ is self-adjoint on the labels. The corresponding additive character on $\mathcal O/z^2\mathcal O$ is
$$
 w\longmapsto -\operatorname{Tr}\left(\frac{w}{pz}\right)
 \pmod{\mathbf Z_p}.
$$
It kills constants and takes $z$ to $-(p-1)/p\ne0$ in $\mathbf Q_p/\mathbf Z_p$. Thus a finite–singular cup in the socle, obtained from $\epsilon v_-$ and a primitive opposite Frobenius line, gives a nonzero ordinary local Tate invariant under this contraction.

Finally let $S=\Sha(A/K)[p^\infty]$ be finite, and set $[u,v]=\langle u,\phi^{-1}v\rangle_{\rm CT}$. The perfect Cassels–Tate pairing on the two actual dual varieties is functorial and skew under passage to the dual. Consequently $[u,v]=[v,u]$ by $\phi^\vee=-\phi$, $[cu,cv]=-[u,v]$ by anti-equivariance of $\phi$, and $[zu,v]=-[u,zv]$ by $z^\#=-z$. Therefore $(S[z])^\perp=zS$. When its physical socle is wholly positive, that socle is isotropic and is contained in $zS$. Applying the negative projector to a $z$-preimage gives a genuine negative $z^2$-torsion element mapping to any prescribed positive socle element. These properties use the pairing on the finite usual group.
