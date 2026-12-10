# Ramified binary CM periods for the negative discriminants −4d and −8

**Proved.** Let $p>37,\ p\equiv5\bmod8$, and let $g$ be one of the weight-two trivial-character systems of exact level $4p$, of binary sign type at two and Steinberg up to unramified twist at $p$, whose residual semisimplification at the indicated place over two is $1\oplus1$. Write $\kappa_p=\chi_p$ and use fundamental discriminants as character subscripts. If $d>0$ is a prime discriminant with $(d/p)=-1$, then
$$
 L(g\otimes\kappa_p\chi_{-4d},1)\ne0,\qquad L(g\otimes\kappa_p\chi_{-8},1)\ne0.
$$
Consequently these two binary discriminants are excluded for the original point under the hypotheses of the signed Steinberg level-lowering theorem. The second assertion concerns one of the genuine residual possibilities for two-supported binary ramification.

## The maximal local order at two

We use the primitive definite quaternionic vector $\Phi$ of [the signed-period theorem](R2119-two-symmetries-of-a-signed-cm-period-exclude-every-positive-prime-binary-discriminant-at-the-actual-4p-system.md). It has odd values in $\mathbf Z_2$ at every alternating binary orientation, changes sign on reversing that orientation, and has uniformizer eigenvalue $-1$ at $p$. The quaternion algebra is definite of discriminant $p$.

Take $F=\mathbf Q(\sqrt{2u})$ with $u$ odd, negative and squarefree and $p\mid u$. Its local maximal order at two has basis $1,\pi$, $\pi^2=2u$. The unit $a+b\pi$, with $a$ odd, acts on this basis modulo two by a lower unipotent element with lower entry $b$. Its sign is $(-1)^b$. Its norm has residue $1\bmod8$ for even $b$, and $1-2u\bmod8$ for odd $b$. Conjugation preserves both alternating orientations since $\pi\mapsto-\pi$ is the identity modulo two. This also gives a global CM base orientation preserved by conjugation.

Let $\theta$ be an even quadratic Dirichlet character, unramified at $p$ with $\theta(p)=-1$, such that $\theta\circ{\rm N}_F$ cancels this unit sign at two and is unramified on all other finite local units. Give CM lattice labels the transported orientation from the principal lattice; equivalently work with finite torus ideles and include their local unit action on the binary basis. Then
$$
          V(a)=(\theta\circ{\rm N})(a)\Phi(\overline{x_a})
$$
is independent of the finite integral units. It descends to $C=\mathrm {Cl}(F)$, with odd values. Here reduction is at one fixed place over $p$; changing that place is unnecessary. The same construction on the ray class group of modulus two gives the identical sum up to the size of the unit kernel.

Translation by $t=[\mathfrak p_p]$ preserves $V$, since the local norm character and the bilateral quaternionic uniformizer both act by $-1$. The fixed inertia reflection above $p$ acts on classes by $a\mapsto t_0a^{-1}$. Choose its lift in the binary CM ray field at this same place; the ray field is unramified over $F$ at $p$. Inertia acts trivially on the reduced labels, including the alternating binary basis, which is prime to $p$. Conjugation preserves the chosen principal orientation, and $\theta(c)=\theta(\mathrm{inertia}_p)=1$. By class field reciprocity the toric character of the lifted reflection parameter is thus $+1$. The weighted function satisfies $V(t_0a^{-1})=V(a)$, independently of a lift of $t_0$.

## The two class-group calculations

For the discriminant $-4d$ take $F=\mathbf Q(\sqrt{-2pd})$, $\theta=\chi_8$. Since $u=-pd\equiv3\bmod4$, odd $b$ gives norm 3 modulo 8 and $\chi_8$ cancels the sign. Its value at $p$ is $-1$. In the genus field with coordinates $(\sqrt p,\sqrt d,\sqrt{-8})$ the signs of $t$ are $(+,-,-)$. The last two entries follow by evaluating at the local norm $p$; the first follows from their product. The ramified ideal above $d$ has first sign $(p/d)=-1$. Thus two involutions give a basis modulo squares, and the two-primary class group is elementary of order four. Inertia at $p$ gives $(-,+,+)$ and conjugation gives $(+,+,-)$, whence $t_0=(-,+,-)$ modulo squares. Neither $t_0$ nor $tt_0$ is a square. Consequently $t$ and the fixed reflection act freely in four-element orbits. An odd number of such orbits occurs, and $\sum_{a\in C}V(a)/4$ is a two-adic unit.

For $-8$ choose a prime $\ell\equiv3\bmod4$, $(-\ell/p)=-1$, and take $F=\mathbf Q(\sqrt{-2p\ell})$, $\theta=\chi_{4\ell}=\chi_{-4}\chi_{-\ell}$. At $\ell$ the ramified local quadratic character and the character of the ramified quadratic extension differ by an unramified character, so the norm character is unramified on units. At two $\chi_{-4}(1-2u)=-1$ for any odd $u$; $\chi_{-\ell}$ is unramified. At $p$, $\theta(p)=-1$. In the three genus coordinates $(\sqrt p,\sqrt{-\ell},\sqrt8)$, $t=(+,-,-)$, the ramified ideal above $\ell$ has first sign $-$, and $t_0=(-,-,+)$. Again the two-primary group has order four and both reflections act freely, giving the same unit calculation.

Waldspurger's toric-period formula applies to the exhibited nonzero period of the transferred representation, with trivial central character and the indicated quadratic norm character. Quadratic base change factors its central value as $L(g\otimes\theta,1)L(g\otimes\theta\chi_{D_F},1)$. The second factor is respectively the asserted $\kappa_p\chi_{-4d}$ or $\kappa_p\chi_{-8}$ twist. Both factors in each product are nonzero. The original signed rank projection forces the corresponding factor to vanish for its true binary character, giving the exclusions.


The formula used here is J.-L. Waldspurger, *Sur les valeurs de certaines fonctions L automorphes en leur centre de symétrie* (1985), Théorème 2, in the same normalization as the signed-period theorem.
