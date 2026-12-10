# Quartic norm shells of the original torsion labels and a compulsory quadratic nonresidue in the denominator

**Proved.** Let $p>37,\ p\equiv5\bmod8$, and suppose that a non-CM rational elliptic curve has its actual mod-$p$ image in the nonsplit Cartan normalizer, with rotation field $K$. Write $J=A_0/b^p$ in lowest terms, $b>0$, put $H=\mathbf Q(\sqrt p)$ and let $\kappa$ be the character of $K$. If $\omega_4$ is either quartic character of the cyclotomic determinant, write $T$ for the real cyclic quartic field of $\omega_4\kappa$; either choice defines the same field.

Here is a denominator test entirely in auxiliary fields independent of $J$. Let $D>0$ be a squarefree integer, and suppose that $L/H$ is dihedral of order eight, that $L/T$ is cyclic of order four and unramified at every finite prime, and that its quadratic intermediate field is $T(\sqrt D)$. Suppose the archimedean inertia in $L/T$ is nontrivial at exactly the two embeddings above one real embedding of $H$. Every pole is odd and splits completely in $T$, as proved below. Hence none can divide the squarefree $D$, since the quadratic intermediate field is unramified at finite primes over $T$. The original denominator must satisfy
$$
                              (D/b)=-1.                                      \tag{1}
$$
In particular the integral and square-denominator cases are excluded. This uses a relative unit with *negative* norm in the actual cyclic quartic field; the quadratic shell over $H$ alone has lost the dependence on $K$ at these coefficients. The condition concerns each potential original curve, including denominators made entirely of primes inert in $K$.

## The real quartic field from the unmodified signed labels

Use $\mathbf F_{p^2}$ as the nonsplit marking of $E[p]$ and $Q(v)=v^{p+1}$ as norm. Write $\chi_4$ for a quartic character on $\mathbf F_p^\times$, and $\chi=\chi_4^2$. From each pair $\{\pm v\}$, $v\ne0$, choose a representative and form
$$
           S=\prod_{\{\pm v\}}\psi_2(v)^{\operatorname{Re}\chi_4(Q(v))}.
$$
The exponents are well defined on pairs since $Q(-v)=Q(v)$; their sum is zero by equidistribution of norm values. Changing the choices can negate $S$. The sum-zero exponents cancel the common change of model factor. The $\psi_2$ values are nonzero because $p$ is odd.

Choose a generator $\gamma$ of $\mathbf F_{p^2}^\times$ with $\chi_4(Q(\gamma))=i$. A normalizer element has the form $g:v\mapsto\gamma^a v^{p^e}$, $e=0,1$, and determinant $(-1)^e Q(\gamma)^a$. Its action scales the quartic norm label by $i^a=(\omega_4\kappa)(g)$ since $\chi_4(-1)=-1$. This character has square the quadratic determinant defining $H$, and is trivial on complex conjugation (its determinant and the original imaginary rotation character both take the indicated minus signs). Thus its field is the stated $T$.

Over $H$, $a$ is even. The used vectors, of norm quadratic residue, are exactly the squares in $\mathbf F_{p^2}^\times$. Their permutation sign under $g$ gives precisely the sign from changing all representative choices: permutations of whole pairs act evenly on the vector set, and a swap within a pair changes the sign of $\psi_2$, independently of whether its exponent is 1 or $-1$. On the square subgroup of order $N=(p^2-1)/2$ the exponent permutation is $j\mapsto p^e j+a/2$. The translation has sign $(-1)^{a/2}$. Multiplication by $p$ has sign $+1$: on the odd part its permutation is repeated an even number of times by the Chinese remainder theorem, and on $2^v\Vert N$ group the indices into pairs of difference $h=2^{v-1}$. The parity of the within-pair swaps is $\sum_{j=0}^{h-1}\lfloor pj/h\rfloor=(p-1)(h-1)/2$, even. Consequently the exact formula on $G_H$ is
$$
                   gS=i^aS^{\,i^a}.
$$
In particular $S\in T^\times,\ N_{T/H}(S)=-1$. For the nonidentity $\iota\in\operatorname{Gal}(T/H)$ it follows that $v_{\iota w}S=-v_w S$ at all finite primes, and the signs over each embedding of $H$ are opposite.

Away from $p$ at a potentially good place there is no horizontal intersection of $\operatorname{div}(\psi_2)=[2]^*(O)-4(O)$ with a nonzero $p$-torsion point on a good model. The common vertical term cancels. At $p$, $K$ is unramified and the cyclotomic quartic character of inertia is onto, so $T$ is totally ramified; the norm identity makes the valuation zero. Thus $S$ is a unit away from the true poles, even at 2 and 3.

## Odd parity on exactly one of the two pairs of pole slots

At each original pole $q$, the [Tate parameter and both Frobenius signs](R2119-the-quadratic-norm-shell-unit-at-both-signs-of-an-original-pole.md) give $q=\pm1\bmod p$, split in $K$ in the plus case and inert in the minus case. Hence $q$ splits completely in $T$. Put $m=v_q(b)$; after the possible Tate twist use $t^p=T_{\rm Tate}$, $v_q(t)=m$, with torsion parametrized by $u=\zeta^b t^a$ for $a,b\in\mathbf F_p$. The valuation of $\psi_2(u)$ after cancellation of common factors is $m w(a)$, $w(a)=\min(a,p-a)$ for $0\le a<p$, including zero. This follows either from its two leading Tate terms or from the cited computation for the same unweighted function.

In the Tate basis $Q(a,b)=c((b+h a)^2-d a^2)$, where $c\ne0$ and $d$ is a nonsquare. For $a\ne0$,
$$
   \sum_b\chi_4(Q(a,b))=\chi(a)Z,\qquad
   Z=\chi_4(c)\sum_x\chi_4(x^2-d)\in\mathbf Z[i],\qquad Z\bar Z=p.
$$
Indeed counting squares turns this last sum, up to a fourth root of unity, into $J(\chi,\chi_4)$; the constant-character term is zero by translation. For nontrivial $A,B,AB$ the Gauss-sum identity $G(A)G(B)=J(A,B)G(AB)$, proved by grouping pairs by their sum, and $|G(A)|^2=p$, proved by additive orthogonality, give the displayed norm. Write $Z=a_1+i a_2$, so exactly one of $a_1,a_2$ is odd. Passing from all vectors to the signed half-set divides valuations by two. At the four primes above $q$ their ordered values up to signs and interchanging the two pairs are
$$
                 k m a_1,\quad -k m a_1,\quad
                 k m a_2,\quad -k m a_2,\qquad
                 k=\sum_{a=1}^{(p-1)/2}a\chi(a).
$$
Here one generator of $\operatorname{Gal}(T/\mathbf Q)$ rotates the quartic weights by $i$, and $\iota$ inverts them. We used $\chi(-1)=1$. The parity of $k$ is that of $n(n+1)/2$ for $n=(p-1)/2$; this is odd since $n=2\bmod4$.

Use additive notation in $\operatorname{Gal}(L/T)=\mathbf Z/4$. For $w,\iota w$ over one place of $H$, the two Frobenius elements are $f,-f$, by the dihedral conjugation relation. Their contribution to the Artin image of the principal idele of $S$ is $2f v_w(S)$. At the other two primes the parity of the corresponding Frobenius is the same: the quotient of order two is $T(\sqrt D)/T$ and $q$ splits in $T$, so at all four primes the parity is 0 or 1 according as $(D/q)=+1$ or $-1$. The two pairs therefore contribute $2m$ in the nonsquare case and zero otherwise. Finite primes away from poles give zero since $L/T$ is unramified there and $S$ is a unit. Exactly one negative real value occurs above the place where $L$ becomes complex, and that value contributes 2. Global reciprocity now gives (1).

## An explicit sufficient condition for the auxiliary extension

Suppose $p=A^2+B^2,\ A>0$ odd, $B>0$ even, and $m,r$ are distinct odd primes away from $6pAB$, with
$$
 m=3\bmod4,\quad(m/p)=-1,\quad
 16r=p(m-1)^2-B^2,\quad r=x^2+p^2y^2,\quad mr=3\bmod8
 \tag{2}
$$
for positive integers $x,y$. Require moreover a sign $e=\pm1$ and integers $u,v$, not both even, with
$$
 (u+v w)^2\equiv e\left(mw+(A-m+4)/2\right)\pmod{4\mathcal O_H},\qquad
                w=(1+\sqrt p)/2,\quad w^2=w+(p-1)/4 .                     \tag{3}
$$
Set $F=H(\sqrt r)$ and
$$
   \alpha=e(m\sqrt p+A+4\sqrt r)/2,\qquad
   N_{F/H}\alpha=m(p+A\sqrt p)/2 .
$$
It is integral at all odd places and at the dyadic places by the expression with $w$. The norm is totally positive. As $m\sqrt p>A$, both real conjugates above the positive choice of $\sqrt p$ have sign $e$, and both over the negative choice have sign $-e$.

The complex cyclotomic quartic field of conductor $p$ is $H(\sqrt{-2(p+A\sqrt p)})$. For clarity, take $G(\chi_4)+G(\bar\chi_4)\in\mathbf Q(\zeta_p)$; its square is $-2p+2a\sqrt p$ with $a=\pm A$. Indeed the cross term is $2\chi_4(-1)p=-2p$, while $G(\chi_4)^2=G(\chi)J(\chi_4,\chi_4)$. This Jacobi sum has norm $p$, and pairing $t$ with $1-t$ in its sum shows the real coordinate is odd: the single term at $t=1/2$ is $\chi_4(1/4)=\pm1$. The prime $p$ has a unique sum of two squares up to signed permutations and the two choices of sign of $A$ give the same squareclass in $H$, as the product of $p\pm A\sqrt p$ is $pB^2$. The displayed radicand has odd valuation at the prime over $p$, proving the degree is four. Twisting its character by the quadratic character of $-mr$ gives the actual candidate field
$$
               T=H(\sqrt{2mr(p+A\sqrt p)})=H(\sqrt{rN_{F/H}\alpha}).
$$
Here one uses $K=\mathbf Q(\sqrt{-mr})$. The twist description follows equally by adjoining the product of the radical and $\sqrt{-mr}$ over $H$; its kernel over $\mathbf Q$ is that of the quartic character or its inverse, since they have the same restriction over $H$ and the same quadratic subfield.

Write $\bar\alpha$ for the conjugate over $H$. Then $L=F(\sqrt\alpha,\sqrt{\bar\alpha})$ is dihedral of order eight over $H$. The prime over $p$ splits in $F/H$ since $16r=A^2\bmod p$. At each slot the norm has valuation one and $\alpha-\bar\alpha=4e\sqrt r$ is a unit, so the two radicals have independent squareclasses. The order-four automorphism interchanging their roots with one sign reversed fixes $\sqrt{rN\alpha}$; the cyclic quartic over $T$ has intermediate $T\sqrt r$. At precisely two real places of $T$, the square roots become complex.

At the primes over $m,p$ the norm of $\alpha$ has odd valuation and $F/H$ splits ($16r=A^2\bmod m$ as well). Exactly one radical has odd valuation; ramification of index two is absorbed by $T/H$. At $r$, the first layer $F/H$ ramifies, both radicals are units and $T/H$ ramifies. At each odd prime outside $r$, $\alpha-\bar\alpha$ is a unit. If the slot of $F/H$ is split this forces at most one positive valuation, and if it is inert it forces both valuations to be zero. The other possible prime divisors of the norm are above $B$: $p+A\sqrt p$ and $p-A\sqrt p$ have no common odd divisor away from $p$, and their product is $pB^2$, giving even exponents there. Thus there is no other odd ramification. At two $H_2$ is the unramified quadratic field and $r=1\bmod4$, so $F/H$ splits in this slot. Both dyadic choices of $\sqrt r$ are $1\bmod 2$ in its integer ring. Both values of $\alpha$ are therefore congruent to the right side of (3) modulo 4. A unit congruent to a square modulo 4 gives an unramified or trivial quadratic extension (divide by the square and use the separable reduced polynomial for $(1+\sqrt{1+4z})/2$). This proves the finite-unramified hypothesis. No divisor of $2r$ can be a true pole because $r$ ramifies in $K$ and $2\ne\pm1\bmod p$.

## A nonempty seed, with exact arithmetic

One instance of (2) and (3) is
$$
 p=53,\quad A=7,\quad B=2,\quad m=30911,\quad r=3164855581,
 \qquad e=u=v=1,\quad x=42150,\quad y=703.
$$
Thus the auxiliary extension criterion is nonvacuous. Here the data are just witnesses for (2)–(3), not exceptional elliptic curves. Reproduce with [the search script](https://github.com/Rogerhu12/math-research-public/blob/6f6f738f11e6094382e8f7faa0400dac9bcfd4ec/topics/serre-uniformity/scripts/actual_quartic_shell_redei_seed.py), using `python3 topics/serre-uniformity/scripts/actual_quartic_shell_redei_seed.py` without arguments, [public run 48543070446, job 149139937367](https://github.com/Rogerhu12/math-research-public/actions/runs/48543070446/job/149139937367), standard output SHA-256 `b283d91af85faec46f03b2cf4f1129c4cd1ce0098283c2e9554c9d869766742e`. The fixed search has $s=4$ and $m<120000$. It checks primality by trial division up to the integer square root, the quadratic symbol by Euler's criterion, (3) by the two coefficient congruences in the specified integral basis, and the Gaussian representation by exact integer square roots. The test $r>p^2$ implies $r\nmid A$. The criterion requires a suitable extension for the actual rotation field and is not unconditional in that field.
