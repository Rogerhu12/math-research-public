# Parity and a second independent copy in the common actual Selmer space

Use the fixed $H,G,W,M$ of [the fixed-field theorem](R2119-exact-fixed-field-variation-of-a-common-actual-selmer-subspace.md). We allow any choices of $r,s>p$ satisfying the hypotheses and lower size bound of [the mixed-square theorem](R2119-simultaneous-local-detection-and-saturation-on-actual-mixed-isogeny-squares.md). At every finite place of $H$ away from $p$ impose the unramified condition on $M$, and at places over $p$ impose the common local Kummer condition of Section 1 of the fixed-field theorem. Write $\mathcal S_0$ for this Selmer group and
$$
         X=\operatorname{Hom}_G(W,\mathcal S_0),\qquad D=\dim_{\mathbf F_p}X .
$$
Then
$$
                         D\equiv (rs+1)/2\pmod2 .                 \tag{1}
$$
In particular one can take $s\equiv3\bmod4$ and $r\equiv1\bmod4$ with $r\equiv1\bmod\operatorname{lcm}(p-1,s+1)$, subject to the earlier bounds and congruences, and obtain **at least two independent copies** of $W$ in $\mathcal S_0$. The actual Kummer map gives the first. The assertion about the second is at Selmer level.

Indeed choose $s$ in a Dirichlet progression prescribing $3\bmod4$ and any nonzero class modulo $p^2$ that is neither $\pm1\bmod p$ nor a root of $X^{p-1}=1\bmod p^2$. Then $p\nmid s+1$, so the additional progression for $r$ is compatible with the same exclusions. The primes may be chosen arbitrarily large in succession, with no dependence on the particular maximal exceptional curve. For this assertion no upper size cutoff on the pair is imposed.

## 1. Induced endpoint conditions

Write $0\to C=\mathbf F_p\to M\to B=\mu_p\to0$, using the Weil pairing to identify the quotient. The conditions on $M$ are self-annihilating for the local Tate pairing. At $p$ this follows from the principal polarization and self-adjoint Hecke projection. Elsewhere the representation is unramified and the unramified condition is self-annihilating by local duality. Pull back the conditions to $C$ and project them to $B$. These two induced conditions are exact annihilators by the long exact sequence and duality. Denote the endpoint Selmer groups by $S_C,S_B$.

Away from $p$ both induced conditions are unramified. Inertia acts trivially on the extension, and the map on unramified cohomology onto the quotient is surjective since the procyclic residue Galois group has $p$-cohomological dimension one. At $p$ pulling back to $C$ gives precisely the local isogeny condition for the rational subgroup. Indeed it is the kernel of $H^1(C)\to H^1(A)$ for the supporting abelian variety $A$, because the $M$ condition is the localized kernel of that latter map on $H^1(M)$. The ramification index of $H$ at $p$ is at most six: after an extension of this ramification index the original curve has good reduction and both auxiliary torsion groups are unramified. The local calculation of [the exact isogeny theorem](R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group.md) applies. Thus $S_C$ consists of additive characters of conductor dividing $p\mathcal O_H$, and $S_B$ is the virtual unit kernel of that theorem with no auxiliary places inverted.

## 2. Even rank of the obstruction on each orthogonal multiplicity space

Here are details of the parity step. Work over $H$ with ramification allowed only over $p$ and the infinite places. Write $G_S$ for this restricted group. For each $a\in S_B$ choose a cocycle representative, a global $M$-valued cochain lift $\tilde a$ and local cocycle lifts $A_v$ satisfying the specified $M$ conditions at $v\in S$ and projecting exactly to $a_v$. Put
$$
          t_a=d\tilde a\in Z^2(G_S,C),\qquad
          u_{a,v}=\tilde a_v-A_v,\qquad du_{a,v}=t_{a,v}.
$$
For $b\in S_B$ take $e_{ab}$ with $de_{ab}=t_a\cup b$ in $\mu_p$ coefficients, possible by cohomological dimension two. Define
$$
        P(a,b)=\sum_{v\in S}\operatorname{inv}_v
                              (u_{a,v}\cup b_v-e_{ab,v}).        \tag{2}
$$
We use the invariant scaled to $\mathbf F_p$. This is the Poitou–Tate obstruction pairing for lifting through $M$. We spell out its kernel. Changing $e$ adds a global cocycle and has no effect by reciprocity. Changing the global lift by a $C$ cochain $w$ changes $e$ by $w\cup b$, and changing a local lift uses an annihilating $C$ class. Changing representatives by coboundaries also leaves (2) unchanged: for a change $b\mapsto b+dq$ one takes $e\mapsto e+t_a\cup q$, and a coboundary added to $a$ can be lifted by a coboundary. Thus it is a natural $G$-invariant bilinear pairing.

If (2) vanishes against all $b$, first test the locally trivial $B$ classes. The locally trivial class of $t_a$ then vanishes by Poitou–Tate duality of the degree-two and degree-one local kernels. Explicitly if $b_v=dq_v$ the local expression becomes $t_{a,v}\cup q_v-e_{ab,v}$ modulo coboundaries, the local-trivialization formula for that duality. Hence one can use a global cocycle lift. Now take $e=0$. The remaining obstruction is exactly whether the collection $u_{a,v}$ modulo the induced $C$ conditions comes from a global $C$ class. The Poitou–Tate exact sequence says precisely that it must annihilate $S_B$. This proves that the left kernel of (2) is the image of $\mathcal S_0$. The reverse implication also follows by using a Selmer lift throughout.

To check alternation in cochains, write $L(t,a)(g,h)=t(g,h)a(gh)$ using additive notation for the scalar action on $\mu_p$. Inhomogeneous differentiation gives
$$
 dL(t,a)=t\cup a-a\cup t,\qquad
 u\cup a+a\cup u=L(du,a)-d\big(g\mapsto u(g)a(g)\big)
$$
for a $C$-valued two-cocycle $t$, a one-cochain $u$ and a $B$-valued one-cocycle $a$. Thus in the transposed term replace $u_b\cup a$ by $-a\cup u_b$ and $e_{ba}$ by $e_{ba}-L(t_b,a)$. The sum of the two correcting cochains now has differential $t_a\cup b+a\cup t_b$. It may be replaced by $\langle\tilde a\cup\tilde b\rangle_M$ by global reciprocity, with $\langle C,B\rangle$ the positive evaluation. The remaining local terms are $-\langle A_v\cup B_v\rangle_M$, zero under the invariants by isotropy. This proves skew-symmetry, hence alternation.

The dot products on the two line augmentations give a perfect symmetric $G$-pairing on $W$ since $p\nmid(r+1)(s+1)$. As $p\nmid|G|$ and $W$ is absolutely simple, the restriction of (2) to its isotypic part is this dot product times an alternating form on the multiplicity space. All other types are orthogonal to this part. Its rank on multiplicities is even. Also $B(H)=0$ in additive notation. We conclude
$$
              D\equiv [S_C:W]+[S_B:W]\pmod2,                    \tag{3}
$$
where brackets denote multiplicity.

## 3. Computing the two endpoint terms

In the $G$-equivariant ray exact sequence and the virtual unit exact sequence of the exact isogeny theorem the class group terms cancel on subtracting multiplicities: they occur as the dual of the quotient modulo $p$ and the subgroup killed by $p$, of equal $W$ multiplicity. Indeed the kernel and cokernel of multiplication by $p$ on a finite $p$-group have the same composition factors, and $W$ is self-dual. The two ranks of the same localization map also cancel. Thus modulo two (3) is the sum of the multiplicities of $W$ in the global units modulo $p$ and in
$$
                        \bigoplus_{v\mid p} U_{1,v}/U_{e_v,v}.
$$
By Dirichlet's unit theorem the first is $\dim W^c$, with $c$ complex conjugation, since $H$ is totally imaginary, $W$ is nontrivial and $H$ contains no nontrivial $p$-th root of unity. The characteristic-zero unit character gives the same reduction by prime-to-$p$ semisimplicity.

For the second, logarithm gives the maximal ideals modulo $p$. The full rings of integers modulo $p$ together give the regular representation, by the normal basis theorem in characteristic zero and reduction of a stable lattice for a prime-to-$p$ group. Their residue fields give the representation induced from the trivial inertia character by the finite-field normal basis theorem. The multiplicity difference is $\dim W-\dim W^I$ with $I$ inertia at $p$. This is even: tame cyclic inertia has inverse pairs of eigenvalues by self-duality and even multiplicity of $-1$ since its determinant is one. Indeed the two auxiliary determinants are unramified there and the projective special linear groups have no nontrivial sign character.

Finally complex conjugation fixes two lines in each factor, so its trace on the characteristic-zero tensor of augmentations is one. Thus $\dim W^c=(rs+1)/2$. This proves (1). Opposite residues modulo four make the right side even and the actual mixed-square class gives $D\ge1$, proving $D\ge2$.

The duality inputs are local Tate duality, global reciprocity and the Poitou–Tate sequence for finite modules, as in J. S. Milne, [Arithmetic Duality Theorems](https://www.jmilne.org/math/Books/ADTnot.pdf), Chapters I and III. The height and auxiliary-size estimates enter only through existence of the specified actual class.
