# R1644 — The perfect finite trace-kernel pairing in all depths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-perfect-full-trace-kernel-pairing-at-every-depth-and-a-smith-test-with-no-rational-zeroes.md)。以下保留全部证明正文。

# The perfect full trace-kernel pairing at every depth and a Smith test with no rational zeros

**Proved.** Take a mixed tower at any prescribed depth $j\ge1$ as in [R1640](../notes/2026-12-10-unbounded-length-lifts-of-the-elementary-sha-pencil-and-every-shift-of-the-original-primary.md). Let $m=p^j$, $k=k_j$, $A=\operatorname{Res}_{k/\mathbf Q}E$, $H=\ker(\operatorname{Tr}:A\to E)$, $H'=A/iE$ for the **full** diagonal. As before put $M=J(\sigma-\sigma^{-1})$, and write $T:H'\to H$ for its induced prime-to-$p$ isogeny, $q:H\to H'$ for the natural map, $\alpha$ for inclusion into $A$, and $\beta$ for projection. Put
$$
 D=\Sha(E/\mathbf Q)[p^\infty],\qquad B=\Sha(E/k)[p^\infty],
 \quad C=\Sha(H/\mathbf Q)[p^\infty],\quad s=\dim D[p].
$$
Let $d$ be the corank of $D$ and $b_i$ the lengths of the cyclic factors of $D/D_{\rm div}$. Then $C$ is a **finite free** $\mathbf Z/m$-module of rank $s$. Its perfect alternating form
$$
             (u,v)_C=\langle u,T^{-1}v\rangle_{H,H'}
$$
satisfies the exact identity
$$
              (u,Tqv)_C=\langle\alpha u,\alpha v\rangle_{k}.           \tag{1}
$$
Here $\alpha$ identifies $C$ with $B[m]$. Consequently the Smith exponents of the endomorphism $Tq$ on this finite group are
$$
                 \{\min(b_i,j)\}_i\ \cup\ \{j\}^{d}.                 \tag{2}
$$
A zero diagonal entry is recorded by $j$.

Thus the original primary is finite if and only if for **some** $j$ the single determinant of $Tq$ is nonzero modulo $p^j$, equivalently for every sufficiently large $j$ and every allowed choice of the two auxiliary conductors at that depth. An earlier test uses the Pfaffian of the actual form in (1): it is nonzero exactly when
$$
                   d=0,\qquad 2j>\log_p|D/D_{\rm div}| .            \tag{3}
$$
Use the value one for the empty determinant and Pfaffian. The Pfaffian here is the integral polynomial in the entries and requires no division by a factorial.

## The whole kernel without the point directions

The group $H$ has rank zero and finite primary by its isogeny with the product of all primitive layers in R1640. The isogenies and the full diagonal are as in [the free-layer rotation](../notes/2026-12-10-one-rotation-on-a-free-field-selmer-module-recovers-every-original-smith-index-and-the-first-pairing.md). The only norm quotients at the full degree $m$ are the two cyclic groups of order $m$ at the ramified conductors, and rational points cover them simultaneously. Furthermore $E(k)$ and $E(\mathbf Q)$ agree on completion, so the global norm image on completion is exactly $mE(\mathbf Q)^\wedge_p$. Thus the map from rational points modulo norms to the local norm quotients is an isomorphism on the primary part. The cohomology exact sequence for $H\hookrightarrow A\to E$ now gives
$$
                \alpha:C\xrightarrow{\;\sim\;}
                                \ker(\operatorname{Tr}:B\to D).
$$
Indeed the local norm assertion gives injectivity, and any lift of a trace-zero class can have its local defects removed by subtracting a single rational boundary. By R1640, restriction is injective and $\operatorname{res}\operatorname{Tr}=[m]$ on $B$, by multiplying the stepwise identities. Hence the kernel is $B[m]$. The divisible primary has corank $d$ and the finite reduced lengths of $B$ are $b_i+j$; this proves freeness and rank.

## The form and its spectrum

The product polarization gives $H^\vee=H'$. Since $T$ is symmetric and prime to $p$, the form $(\, ,\, )_C$ is perfect alternating by the same duality as in R1636. Functoriality gives
$$
 \langle\alpha u,\alpha v\rangle_k
      =\langle u,\beta\alpha v\rangle_{H,H'}
      =\langle u,qv\rangle_{H,H'},
$$
proving (1). Identify the values killed by $m$ with $\mathbf Z/m$ by sending $1/m$ to one.

Split off the divisible part of $B$, on which the form is zero. In the finite reduced part choose an orthogonal sum of paired cyclic factors for its perfect alternating pairing. On a pair of length $b+j$ take generators $x,y$ with $\langle x,y\rangle=1/p^{b+j}$. The $m$-torsion of that pair has basis $p^b x,p^b y$, and
$$
             \langle p^b x,p^b y\rangle
                    =p^b/p^j\pmod{\mathbf Z}.
$$
The two off-diagonal entries of the matrix over $\mathbf Z/m$ are therefore $\pm p^b$. This proves (2) because the first form in (1) is perfect. The determinant is the product of the indicated powers up to a unit if $d=0$, and zero otherwise. For the Pfaffian take one copy from each pair; the change of basis is a unit even in the singular case. This proves (3).

There is also a canonical free quotient:
$$
 0\longrightarrow B/\operatorname{res}D
      \xrightarrow{T\beta}C
      \longrightarrow (D_{\rm div}[m])^*\longrightarrow0.
$$
Indeed the first kernel is the diagonal image by the norm-localization argument, and the annihilator of the image in the perfect form is identified by $\alpha$ with $B_{\rm div}[m]=\operatorname{res}(D_{\rm div}[m])$. The first group is $B/mB$, free of rank $s-d$. Trace maps it onto $D/mD$ with kernel $B[m]/\operatorname{res}(D[m])$; at higher depth this last kernel need not vanish.

The finite form (1) removes the two known point directions. Proving the Pfaffian nonzero at some depth for infinitely many distinct $p$ is still required.
