# The quadratic unit logarithm modulo sixteen

**Theorem (proved).** Let $p>73$, $p\equiv1\bmod8$, $M=\mathbf Q(\sqrt p)$, $\eta_p>1$ a fundamental unit, $h_p=h(M)$, $h_-=h(-4p)$ and $v=v_2(\eta_p^2-1)$. Then
$$
             \frac{h_p\log_2\eta_p}{\sqrt p}
                       \equiv h_--(p-1)\pmod{16}.                       \tag{1}
$$
The quotient is the same at the two embeddings into $\mathbf Q_2$, since $N\eta_p=-1$. In particular when $n=|\operatorname{Cl}(-4p)[2^\infty]|\ge8$ one has
$$
            (p-1)/8+\mathbf1_{n=8}\equiv1\pmod2
                                     \quad\Longleftrightarrow\quad v=4.   \tag{2}
$$
Thus in [the cubic disk](R2119-the-cubic-dyadic-disk-and-the-real-kummer-bit.md) with $p\equiv17\bmod24$ and order-three inertia the exact rule of [the first coefficient](R2119-the-rational-squareclass-of-the-unit-and-the-exact-dyadic-reflection-test.md) and [the second coefficient](R2119-the-conductor-four-cm-pair-and-the-second-dyadic-coefficient.md) simplifies to $v_2(b_P)=k-3$ for **all** $v\le4$, with the same crossing of the reflection sign at $k=3$. For $v\ge5$ [the third-coefficient test](R2119-dyadic-interpolation-at-all-depths-by-ring-class-units.md) is the applicable one.

## 1. A cyclotomic calculation

Choose the usual primitive root of unity $\zeta=\exp(2\pi i/p)$, viewed also at a dyadic place. Write $\chi=(\cdot/p)$ and use $\sqrt p=\sum_a\chi(a)\zeta^a$ by the quadratic Gauss sum. The real quadratic class number formula in its circular unit form gives
$$
            \prod_{a=1}^{p-1}(1-\zeta^a)^{\chi(a)}=\eta_p^{-2h_p}.
$$
Indeed the logarithm of its positive real value is $-\sqrt p L(1,\chi)$ by the Fourier expansion of $\log|1-\zeta^a|$, and $L(1,\chi)=2h_p\log\eta_p/\sqrt p$. Apply the dyadic logarithm, killing roots of unity. Since $\chi(2)=1$, the weighted log sum does not change upon replacing $1-\zeta^a$ by $(1-\zeta^a)/(1+\zeta^a)$. Put
$$
             F(z)=z/(1-z)^2,\qquad w(z)=z/(1+z)^2=F(z)-4F(z^2).
$$
The square of the replacement is $1-4w(\zeta^a)$. It follows that
$$
        h_p\log_2\eta_p\equiv
          \sum_{a=1}^{p-1}\chi(a)\left(w(\zeta^a)+2w(\zeta^a)^2\right)
                                                         \pmod{16}.
$$
Here $w(\zeta^a)$ is dyadically integral and $4^{j-1}/j$ is divisible by sixteen for $j\ge3$.

Write $D=z\,d/dz$ and $B_{j,\chi}=p^{j-1}\sum_a\chi(a)B_j(a/p)$. The generating identity
$$
          \sum_{a=1}^{p-1}\chi(a)\frac{\zeta^a e^t}{1-\zeta^a e^t}
                  =\sqrt p\frac{\sum_a\chi(a)e^{at}}{1-e^{pt}}
$$
shows that the weighted sums of $F,D^2F$ at $\zeta^a$ are $-\sqrt p B_{2,\chi}/2$ and $-\sqrt p B_{4,\chi}/4$ respectively. Thus the sums of $w,D^2w$ are $3\sqrt p B_{2,\chi}/2$ and $15\sqrt p B_{4,\chi}/4$. As $D^2w=w-6w^2$, we obtain
$$
              \frac{h_p\log_2\eta_p}{\sqrt p}
                     \equiv 4 B_{2,\chi}/2-5 B_{4,\chi}/4\pmod{16}.       \tag{3}
$$

## 2. Two short sums

Put $p=8l+1$, $m=4l$ and $G_a=a(p-a)/2$. Pairing $a,p-a$ gives
$$
       B_{2,\chi}/2=-\frac2p\sum_{a=1}^m\chi(a)G_a,\qquad
       B_{4,\chi}/4=\frac2p\sum_{a=1}^m\chi(a)G_a^2.
$$
The character sum on $a\le m$ in the two classes $2,3\bmod4$ is exactly $-h_-/2$. Indeed by symmetry it is the sum over all $a<p$ congruent to $2\bmod4$. Dividing the indices by two and then subtracting the even indices from the zero half sum gives $-\sum_{a=1}^{2l}\chi(a)$. For completeness this last quarter sum equals $h_-/2$ by the odd quadratic class number formula. To see it use
$$
 h_-=-\frac1{4p}\sum_{n=1}^{4p} n\chi(n)\chi_{-4}(n).
$$
On summing first over $n=a+jp$ with $0\le j\le3$, the inner sum without $\chi(a)$ is $2p$ for $a\equiv2,3\bmod4$ and $-2p$ otherwise. This yields $h_-$ equal to minus the full sum of $\chi$ on those two classes, as required.

Now $G_a$ is odd just on $2,3\bmod4$, and $G_a^2\bmod8$ equals one there, four for $a\equiv4,5\bmod8$ and zero otherwise. The sum of $\chi(a)$ on these last contributing two classes up to $m$ has parity $l$. Here $4\mid h_-$: the nonprincipal ramified ideal at two has square principal and lies in the principal genus, since the genus character of $p$ has value $(2/p)=1$ and the discriminant $-4p$ has two prime discriminant factors. Nonprincipality follows from $x^2+py^2\ne2$. We obtain
$$
               4\mid B_{2,\chi}/2,\qquad
               B_{4,\chi}/4\equiv-h_-+8l\pmod{16}.
$$
Substituting in (3) proves (1). Finally $h_p$ is odd by genus theory, and $v_2(\log_2\eta_p)=v-1$ by the logarithm of the square. This proves (2).
