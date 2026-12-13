# The binary word of a CM two-isogeny path at three forces strict characters

Let $p>73$ be 7 modulo 24. Set $K=\mathbf Q(\sqrt{-p})$, $H$ its Hilbert class field and $C=\operatorname{Cl}(K)$. Thus 2 splits and 3 is inert. Fix a prime $\mathfrak p$ over 2. Let $t\in C$ denote the class which moves a CM lattice along its $\mathfrak p$-isogeny, so $t$ is $[\mathfrak p]$ or its inverse according to convention. Let $o$ be its order. Use $k=\overline{\mathbf F}_2$ and the strict group $\mathcal S(\chi)$ of [the half-line theorem](R2119-a-dyadic-obstruction-from-sums-over-half-the-lines.md).

**Theorem (proved).** Let $E/\mathbf Q$ be an actual source with good supersingular reduction at two up to a quadratic twist and $p$-vertex $x'_a$ in the conductor-two block, $a\ne1$. Suppose the two-division sign is ramified at three, or more generally that the prime 3 satisfies the full bad-prime ray splitting condition of [the common bad-prime theorem](R2119-a-common-elementary-extension-at-all-bad-primes-of-a-dyadic-source.md) with [the full ray quotient](R2119-both-ordinary-branches-force-the-full-elementary-ray-quotient.md). Then the characters
$$
       \{\chi\in\widehat C:\ \chi(a)\ne1,\quad\chi(t)\ne1,\quad
                                             {\cal S}(\chi)\ne0\}
                                                               \tag{1}
$$
restrict faithfully as a family to $\langle a\rangle$. In particular if the strict group is zero for every character nontrivial on both $a$ and $t$, then the two-division sign cannot be ramified at three, and $v_3(j(E)-1728)$ is even. The order of $a$ is bounded by $2^s-1$ if $s$ is the number of characters in (1). For every prime power $\ell^e$ dividing the order of $a$ there is a character in (1) whose order is divisible by $\ell^e$. Consequently
$$
                  s\ \ge\ \operatorname{ord}_{\ell^e}(2).
$$
Each such direction contributes independently to the 2-class quotient of $H(\sqrt[4]{-p})$ with the primes over two killed, by [the strict dihedral class theorem](R2119-dyadic-contacts-force-strict-dihedral-classes-in-a-fixed-tower.md). No lower bound of positive proportion is claimed here without further information on $\operatorname{ord}(a)$ and on the multiplicative orders of two.

We prove this by using a single function on $X_0(16)$.

## 1. The two degeneracy maps

On $X_0(8)$ take the rational coordinate $z$ sending the cusps $0,1/2,\infty$ to $0,\infty,1$. Then $1/4$ has coordinate $-1$. Indeed $X_0(4)$, $X_0(8)$ and $X_0(16)$ are genus zero by the genus formula and have no effective elliptic stabilizers. The degree-two map forgetting the final step from $X_0(8)$ to $X_0(4)$ branches at 0 and $1/2$, by the cusp widths. The cusps $\infty$ and $1/4$ are interchanged by its involution, which is $z\mapsto-z$.

On $X_0(16)$ normalize $u$ with values $0,\infty,1$ at $0,1/2,\infty$. The map forgetting the final step and that forgetting the initial step, respectively, have coordinates
$$
                         z=u^2,\qquad z'=\frac{2u}{u^2+1}.          \tag{2}
$$
For the first, use the same two branch cusps. The full cusp set in $u$ is $0,\infty,\pm1,\pm i$. In fact $\infty$ and $1/8$ give 1 and $-1$, and $1/4,3/4$ give $\pm i$. For the second use the cusp map $\tau\mapsto2\tau$. Its zeros are at $u=0,\infty$, its poles at $\pm i$, and its value at $u=1$ is 1. This proves the equations. The coordinates and equations are good at all odd primes since the smooth genus-zero models have the three indicated disjoint rational cusp sections, so they give a projective-line coordinate over each odd local ring. Equivalently, these fine-up-to-sign modular curves of 2-power level have good reduction away from two and the cusp sections stay disjoint there.

In characteristic 3 the sole geometric supersingular curve $E_*$ has projective automorphism group of order six. For any cyclic subgroup of order at least four of 2-power order the effective stabilizer is trivial. A projective involution lifts to an automorphism squaring to $-1$, impossible on a stable cyclic subgroup modulo four. An automorphism of projective order three acts without a line on the two-torsion. Thus the number of geometric supersingular points on $X_0(16)$ is $24/6=4$. All four are defined over $\mathbf F_9$. Take a model over $\mathbf F_3$ with trace zero and hence squared Frobenius $[-3]$, so every cyclic subgroup is defined over $\mathbf F_9$. The six cusps are also rational over $\mathbf F_9$. It follows that the four supersingular coordinates are exactly
$$
                            u=A+iB,\qquad A,B\in\{1,-1\}
$$
in $\mathbf F_9$. Each such point has the property
$$
                (u-1)^{(9-1)/2}=A .                             \tag{3}
$$
Indeed for $A=1$ the difference is $\pm i$, a square, and for $A=-1$ it is $1\pm i$, a nonsquare.

## 2. The word and unique recovery of a CM class

Index the maximal-order CM curves of $K$ by $c\in C$, all with the same CM type. At each $c$ take the four successive $\mathfrak p$-steps, a cyclic sixteen-isogeny. Let $u_c$ be its coordinate. The marked curves are defined over $H$ since the CM action is defined there and the $\mathfrak p^4$-kernel is intrinsic. The class group acts by translations as usual. Moreover $u_c-1$ is a 2-unit of $H$. The CM invariant is integral so the marked point never specializes to a cusp at an odd prime. In the coordinate $u$ this excludes both the zero and pole of $u-1$ there.

Fix a prime of $H$ above three. It has residue field $\mathbf F_9$ since three is inert in $K$ and its ideal in $K$ is principal. All these CM points reduce to supersingular points. For $c$ fixed, write
$$
                u_{ct^j}\bmod3=A_j+iB_j\qquad(j\in\mathbf Z),
$$
and define the binary function $v:C\to\mathbf F_2$ by
$$
            (-1)^{v(ct^j)}=A_j .
$$
It is the quadratic residue bit of the 2-unit $u_{ct^j}-1$ by (3). The overlap of successive four-step paths and (2) give
$$
      (A_{j+1}+iB_{j+1})^2
                    =\frac{2(A_j+iB_j)}{(A_j+iB_j)^2+1}.
$$
The two sides simplify to $-i A_{j+1}B_{j+1}$ and $-i B_j$, respectively. Therefore
$$
                            B_j=A_j B_{j-1}.                    \tag{4}
$$
In particular the product of the $A_j$ over a $t$-cycle is one, so the projection of $v$ to every character trivial on $t$ is zero. Moreover the word $(A_j)_{j\ge0}$ determines the full coordinate sequence up to simultaneous conjugation $i\mapsto-i$.

We claim that **different $c$ give different binary words**. If two words are equal, after possibly applying the three-Frobenius simultaneously to every point along one reduced path, all the length-four windows agree as points on $X_0(16)$. The corresponding infinite two-isogeny paths are then isomorphic with their directions. Indeed the isomorphism between two successive matched windows restricts compatibly on the common length-three window, since its only automorphisms are signs by §1. Equivalently, after an isomorphism of the initial curves the entire nested family of cyclic kernels is the same. To see this on finite segments, glue the isomorphisms window by window, adjusting the sign on the next window to agree on the overlap. The automorphisms of every whole initial window are only signs and those act trivially on the kernels.

Consequently the two chosen CM embeddings in the geometric endomorphism algebra of the identified supersingular curve act by the same scalar on one common line of its rational two-adic Tate module. Namely the nested cyclic subgroups are the reductions of the successive $\mathfrak p^n$-kernels, so their inverse limit is a rank-one direct summand and the action there is the fixed component of $\mathcal O_K\otimes\mathbf Z_2$ at the **same** prime $\mathfrak p$. This remains true after Frobenius transport of one of the embeddings. For each element of $\mathcal O_K$ the difference between its two images kills this nonzero line. A nonzero element of the rational endomorphism algebra is invertible since the algebra is a division algebra. Hence the embeddings agree.

The possibility of simultaneously applying the three-Frobenius to one path is excluded by the differential action of $\mathcal O_K$ on the special curves. Before that transport the two reductions induce the same chosen embedding $\mathcal O_K/3\mathcal O_K\to\mathbf F_9$, since all curves have the same CM type at our fixed place. Frobenius transport changes this to the other embedding, whereas an isomorphism of elliptic curves cannot change the induced scalar action on differentials. Finally a fixed special identification with the same CM embedding gives equal lifted CM invariants. This follows by uniqueness of the unramified CM deformation at the inert prime. More explicitly choose an element of $\mathcal O_K$ with nonzero residue outside $\mathbf F_3$. Its norm is prime to 3, and lifting its kernel and quotient identification gives a map on the framed deformation disk whose tangent multiplier is the square of the residue divided by its norm, or its inverse. This is not one. There is therefore a unique fixed deformation by Hensel's lemma, also after any finite ramification. Both CM lifts give it. Thus the invariants coincide and the original ideal classes are equal. This proves the claim.

## 3. Application to bad primes

The nonzero Fourier characters of $v$ generate the entire dual group of $C$. Indeed an element in their common kernel would act on $v$ by a translation preserving it, so the two words at $c$ and its translate would be equal, contrary to §2. All these characters are nontrivial on $t$ by (4).

Now assume the ray splitting at three in the theorem. If $\chi(a)\ne1$, $\chi(t)\ne1$ and $\mathcal S(\chi)=0$, the $\chi$ and $\chi^{-1}$ parts of $v$ vanish. To verify this, the Kummer characters of the 2-units $u_c-1$ are additive characters on $G_H$ unramified outside two. Interpreted by local reciprocity their components of $C$-type nontrivial on $t$ factor through the ray modulus $4p$. As in the full ray theorem, $1+8\mathcal O$ consists of squares in the unramified dyadic fields, and the remaining contribution from $1+4\mathcal O$ is a trivial decomposition character. The global characters associated with the $u_c-1$ are translates of one another. Evaluating those translates at the fixed prime over three gives exactly $v$, by (3). Complete splitting of that prime in the selected ray quotient kills their $\chi$ and $\chi^{-1}$ components. Equivalently take the character idempotent of the translated Kummer classes before evaluating. The inversion convention does not matter since the selected family is closed under inversion.

All Fourier directions nontrivial on $a$ therefore belong to (1), and the others restrict trivially to $\langle a\rangle$. The generating assertion of §2 proves faithfulness on that subgroup. For the order estimates, (1) is stable under coefficient Frobenius. A Frobenius orbit of size $d$ contributes a character of order dividing $2^d-1$. The least common multiple of their restricted orders is $\operatorname{ord}(a)$, hence is at most the product of these bounds, at most $2^s-1$. For $\ell^e$ dividing $\operatorname{ord}(a)$ some orbit has order divisible by $\ell^e$, giving $d\ge\operatorname{ord}_{\ell^e}(2)$. This completes the proof.
