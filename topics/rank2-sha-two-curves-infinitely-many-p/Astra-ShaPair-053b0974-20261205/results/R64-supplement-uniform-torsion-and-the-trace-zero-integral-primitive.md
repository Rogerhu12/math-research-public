# Uniform torsion and the trace-zero primitive of the original angular tensor

This supplements [R64](R64-all-tame-depths-and-one-bounded-original-angular-tensor.md), committed at 14e09f28f89efd3743832bfac1b78100b65f3e37. All points and old weights are those of that result. In particular the new field is the **projective ring-class field with fixed old data**, not the full new-division field. Fix either original curve $E=E_{137}$ or $E_{219}$. Enlarge the fixed old field once to cover both rows if desired.

## 1. A uniform torsion exponent

There are a fixed old field $H_0$ containing $K=\mathbf Q(i)$, a fixed old modulus $m$, and a fixed integer $B>0$ such that
$$
                         B E(H_q)_{\rm tors}=0                         \tag{1}
$$
for every allowed new prime $q$, apart from two fixed harmless primes. The same $B$ works for both original curves.

Here are the field and reduction details. The complete old maps, their Gaussian coefficients, the quartic transport, and all old normalizer phases are defined over a fixed abelian extension of $K$. Each single-star point is obtained from the old CM point by a cyclic $q$-isogeny, retaining only the old level on its target. Thus its field is contained in the compositum of that fixed extension with the ring-class/old-ray class field of modulus $mq$, whose new local coordinate is
$$
                    \mathcal O_{K,q}^{\times}/\bigl(\mathbf Z_q^\times(1+q\mathcal O_{K,q})\bigr)
 \simeq\mathbf F_{q^2}^{\times}/\mathbf F_q^\times.
$$
There is no requirement to adjoin a basis of $q$-torsion. This is the CM reciprocity field used to construct the full projective star in R59 and R64.

Choose fixed rational good primes $r,r'$, inert in $K$, avoiding the old level and each other. At the Gaussian prime $(r)$, its Frobenius class is represented by the principal ideal $(r)$. In the new projective coordinate at every $q\ne r$, its generator is a rational scalar and is trivial. The remaining coordinates lie in the fixed old ray quotient. Choose $f>0$, independent of $q$, killing this old class and the Frobenius in the fixed old extension. Equivalently one can take an exponent with $r^f\equiv1\pmod m$ and then multiply it by the fixed old extension degree. Every residue degree of $H_q$ at $r$ divides $2f$. The same argument at $r'$ gives a fixed $f'$. This argument does not require the old and new class groups to be a direct product.

At good inert $r$, both original curves have
$$
                  \mathrm{Fr}_r^2=[-r],\qquad
 E(\mathbf F_{r^{2f}})=E[(-r)^f-1].
$$
The first identity follows from $a_r=0$ for these Gaussian CM curves and the Frobenius characteristic polynomial. The second follows by taking the kernel of $\mathrm{Fr}_r^{2f}-1$; its integer multiplier is prime to $r$. Good reduction injects the prime-to-$r$ torsion of $E(H_q)$ into this finite group. Indeed the kernel is in the formal group, on which multiplication by an integer prime to $r$ is invertible. Consequently the prime-to-$r$ torsion is killed by
$b_r=|(-r)^f-1|$. Use $r'$ to kill the remaining $r$-primary torsion, and take
$$
                          B=b_r\,|(-r')^{f'}-1|.
$$
This proves (1). The construction works uniformly for both curves after choosing common old data. If a chosen conductor equals one of $r,r'$, omit that isolated conductor.

## 2. The actual group-ring identities

Put $N=q+1$. A generator of the full local projective torus gives an Artin automorphism $\sigma$ fixing the old field, with $\sigma^N=1$, and
$$
                         Y_q(j)=\sigma^jY,\qquad Y=Y_q(0).
$$
In the full old signed trace the torus idèle is nontrivial only at $q$; hence it fixes the old ray labels, maps, coefficients and quartic transport and moves each actual neighbour in the same direction. If Gaussian units identify some neighbours, $\sigma$ can have order properly dividing $N$. We keep all repeated terms. None of the following identities assumes faithful action.

Write
$$
 \mathcal N=\sum_{j=0}^{N-1}\sigma^j,\qquad
 \Delta=\sum_{j=0}^{N-1}j\sigma^j,\qquad D=\Delta Y.
$$
The zero marginal in R64 says that $\mathcal N Y$ is torsion. The exact group-ring identities are
$$
 (\sigma-1)\Delta=N-\mathcal N,\qquad
 \mathcal N\Delta=\frac{N(N-1)}2\mathcal N.                              \tag{2}
$$
Under $U_q\otimes E(H_q)\simeq E(H_q)/N E(H_q)$, after choosing the generator of $U_q$, the actual tensor $T_q$ is precisely the class of $D$.

## 3. The free lattice: an exact equivalence

Let $\Lambda=E(H_q)/E(H_q)_{\rm tors}$, and use bars for its points. The following equivalence is exact for any fixed integer $C$:
$$
 \begin{split}
 C\bar D\in N\Lambda
 \quad\Longleftrightarrow\quad
 &\text{there is }\bar Z\in\Lambda\text{ with}\\[-2mm]
 &(\sigma-1)\bar Z=C\bar Y,\qquad \mathcal N\bar Z=0.                    \tag{3}
 \end{split}
$$
For the forward direction put $N\bar Z=C\bar D$. Since $\Lambda$ is torsion free and $\mathcal N\bar Y=0$, (2) gives both equations in (3). Conversely apply $\Delta$ to the first equation and use the second:
$$
                       C\bar D=(N-\mathcal N)\bar Z=N\bar Z.
$$
There is at most one such trace-zero primitive in $\Lambda\otimes\mathbf Q$. The difference of two is $\sigma$-fixed, and its norm is $N$ times itself; in characteristic zero it must vanish. Thus the putative integral primitive is the particular point
$$
                         \bar Z=\frac C N\,\Delta\bar Y,               \tag{4}
$$
not a freely chosen solution.

In particular R64's failed-target consequence $1244T_q=0$ gives the exact $C=1244$ version of (3) in the actual free Mordell–Weil lattice.

## 4. Restoring actual points, and why the norm cannot be dropped

Suppose $C T_q=0$ in the actual tensor group. Choose $Z\in E(H_q)$ with $N Z=C D$. By (2), both
$(\sigma-1)Z-CY$ and $\mathcal N Z$ are torsion. To see this without cancellation of torsion, multiplication by $N$ takes the first to $-C\mathcal N Y$, and takes the second to $C N(N-1)\mathcal N Y/2$. Both images are torsion, so both elements are torsion. The uniform integer $B$ from (1) therefore gives actual equalities
$$
               (\sigma-1)(BZ)=CBY,\qquad \mathcal N(BZ)=0.             \tag{5}
$$
Conversely an actual trace-zero point $Z'$ satisfying
$(\sigma-1)Z'=C Y$ gives $C D=N Z'$, and hence $C T_q=0$, by the exact identity (2). Thus uniform boundedness of the actual tensors has precisely the uniform trace-zero-integral-primitive interpretation, up to the single fixed torsion exponent.

It is essential to retain the second equation. For an arbitrary primitive $V$ satisfying $(\sigma-1)V=C Y$, the actual equality is
$$
                           C D=N V-\mathcal N V.                      \tag{6}
$$
Its norm term is fixed by $\sigma$, and may be a nonzero old Mordell–Weil point. In the free lattice its class modulo $N\Lambda^\sigma$ is independent of the chosen primitive, since two primitives differ by an invariant vector. Moreover
$\Lambda^\sigma/N\Lambda^\sigma\to\Lambda/N\Lambda$ is injective: if an invariant point is $N W$, torsion freeness forces $W$ invariant. Equation (6) therefore identifies the precise missing obstruction. An ordinary coboundary without a trace condition need not kill the original tensor.

These statements supply no nonvanishing. In particular a uniform lower bound for non-torsion heights does not rule out (4): division by $\sigma-1$ can increase the height. The remaining sufficient input is still R64's actual paired tensor nonvanishing on every progression attached to a finite exceptional set.
