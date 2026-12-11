# The actual cubic unit class and the exact two-part of the reduction order at its detecting primes

Use the integral odd line of [the forced orientation](R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line.md) for an actual sufficiently large $p$. In particular $3\parallel p+1$, $M=\mathbf Q(\sqrt{-3})$ is the rotation field and
$$
 \begin{gathered}
    D=1-c^3,\quad Y=2c^3-1,\quad J=6912c^3D,\qquad c\text{ odd},\\
    B:y^2=f(x)=x^3+3cD x-DY,\qquad
       B[p]\simeq A_C[p],\quad A_C:y^2=x^3+C,\quad C=-D/L^2 .
 \end{gathered}
$$
Let $t=\sqrt[3]D$ be real, $F=\mathbf Q(t)$ and $u=c+t$. Write $F'=F(\sqrt u)$. Use the three factors of [the CM contact tests](R2119-three-separate-cm-contact-products-and-their-split-frobenius-tests-on-the-odd-cubic-unit-line.md),
$$
                    T=4Y^2+121,\qquad H_+=3c^3-128,\quad H_-=3c^3+125 .
$$

**Theorem.** The actual cubic field $F$ has $u^{-1}$ as its positive fundamental unit. The extension $F'/F$ is quadratic and everywhere unramified. All primes over $6pcD H_+H_-$ split completely. Above $T$ they all split unless
$$
             q\equiv13\bmod24,\qquad q>p^2/4.
$$
Even in this exception one needs $q\ge p^2+108$ when $L$ is cubic modulo $q$.

For any rational prime $q$ under a nonsplit prime of $F'/F$, at least one of the following holds.

* $q\ge p^2$.
* $q\ge p^2/16$ is split in $M$, $D$ is cubic modulo $q$ and $L$ is noncubic there.
* $q$ splits completely in $F$, $q\equiv1\bmod12$, $L$ is cubic modulo $q$, and the ordinary reduction of $B$ has endomorphism order $\mathbf Z+b\mathcal O_M$ and Frobenius $\Pi=x+y\sqrt{-3}$ with
$$
                    x,y\in\mathbf Z,\qquad v_2 b=v_2 y\ge1 .       \tag{1}
$$

In fact for $q<p^2$, $q\nmid6pcD$, split in $M$ with $D,L$ both cubic, the third condition is **equivalent** to detection. In that case precisely two of the three primes over $q$ are nonsplit. In particular the ordinary class group of this cubic field modulo all primes outside the three indicated sets, and modulo the additional split primes above, still has an order-two quotient. There is no further choice of an auxiliary field in this test.

## 1. The actual unit and its class

The forced orientation gives $v_2D\equiv1\bmod3$ and $v_2D\ge7$. Thus $F$ is cubic of signature $(1,1)$ with two totally ramified. The identity $u(c^2-ct+t^2)=1$ gives a positive unit of norm one. It satisfies $0<u<1$ for $|c|$ large since $t/c\to-1$. The root $e=ct-t^2$ of $f$ generates $F$ since $t$ cannot have degree two or less. Thus $F$ is the original cubic field of a nonzero two-point. The key derivative identity is
$$
                            f'(e)=3t^2/u.                          \tag{2}
$$
The binary parameter from the three roots can be taken to be $u^{-3}$. Indeed for the fixed root $e$ and the other two roots $e',e''$ the parameter is $-f'(e)/(e'-e'')^2=-f'(e)^3/\operatorname{disc}(f)$, and $\operatorname{disc}(f)=-27D^2$. Thus [the large-height unit theorem](R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height.md) shows $u^{-1}$ is fundamental. Its third power has positive exponent at most four, so that exponent must be three.

In particular $u$ is nonsquare globally. At two we have $v_2(c-1)=v_2D$ and $v_2t\ge7/3$, so $v_2(u-1)>2$ in rational normalization and $u$ is a local square. It is positive at the real place and a unit at every finite prime. This proves everywhere unramifiedness. At each odd prime dividing $cD$, its residue is a cube root of one and hence a square. At three, if $3\nmid cD$, both $c$ and $t$ reduce to $-1$, so $u$ reduces to $1$ there as well.

## 2. A line test on the reductions

Let $q\nmid6cD$. The reduction of $B$ is good. If $q$ is split in $M$ with $D$ noncubic, there is only one residue field of degree three in $F$ and the norm of $u$ is one. Hence $u$ is square in that residue field. If $q$ is inert in $M$, the splitting type is $(1,2)$, and the product of the two residue norms is one. Thus it suffices to test the linear factor. These uses of residue norms follow since an element of a finite field of odd characteristic is square exactly when its norm to the prime field is square.

For a rational root $e$ of the reduced cubic, $f'(e)$ is square exactly when Frobenius stabilizes a cyclic subgroup of order four above the two-point $(e,0)$. Indeed a half of that point has abscissa $e\pm\sqrt{f'(e)}$ by duplication, and fixing its abscissa means preserving the pair of opposite generators.

Suppose first $q$ is inert in $M$ and the source trace is zero. In a basis lifting the fixed line of Frobenius modulo two its matrix modulo four is
$$
                    \begin{pmatrix}a&b\\d&-a\end{pmatrix}
$$
with $a,b$ odd and $d$ even, since the binary action is a transposition. A primitive eigenvector modulo four would imply $-q\equiv1\bmod4$ by squaring. Conversely when $q\equiv3\bmod4$ the determinant gives $d\equiv0\bmod4$ and the first basis vector works. Hence $(f'(e)/q)=-(-1/q)=(3/q)$ by inertness. Equation (2) proves splitting. This applies to every such $q<p^2$, since the trace is even and divisible by $p$ by comparison with the inert CM trace zero, and $2\sqrt q<2p$. At the prime $p$ itself use supersingularity if $p\nmid cD$, as established in §1 of the forced orientation.

Now suppose $q$ splits in $M$, $D$ is cubic and the source reduction is ordinary with Frobenius field $M$. Write its geometric endomorphism order as $\mathcal O=\mathbf Z+b\mathcal O_M$. All two-torsion is rational, so $\Pi-1\in2\mathcal O$ by factoring through multiplication by two. Thus $\Pi=x+y\sqrt{-3}$ with $x,y$ integral and $b\mid y$. Frobenius is scalar modulo four exactly when $\Pi\in\mathbf Z+4\mathcal O$, equivalently $2b\mid y$. Write the action on four-torsion as $I+2X$. The line test above for each two-point is precisely invariance of its binary line under $X\bmod2$.

If $q\equiv3\bmod4$, $x$ is even and $y$ odd. The trace and determinant of $X$ modulo two are given by $x-1$ and $((x-1)^2+3y^2)/4$, both odd. Thus $X$ has no invariant line. All three derivatives are nonsquares, and since $(3/q)=-1$ all three residues of $u$ are squares. If $q\equiv1\bmod4$, $x$ is odd and $y$ even. Now $\operatorname{tr}X=0\bmod2$ and $(3/q)=1$. A scalar $X$ preserves every line. Otherwise $X$ has a repeated eigenvalue and exactly one invariant line. Thus two primes are nonsplit exactly when $2b\nmid y$, proving (1) and the converse in this ordinary situation.

## 3. Exact trace ranges and the three extra contacts

At a prime split in $M$ with $D,L$ both cubic, $A_C$ and $B$ have full rational two-torsion. Their traces agree modulo four by the point counts and modulo $p$ by the comparison. Hence they are equal as integers for $q<p^2$, giving ordinary reduction with Frobenius field $M$. If $D$ is cubic but $L$ noncubic then the companion has odd trace and the source even, so the traces cannot agree over the integers and $4\sqrt q\ge p$. These facts and §2 prove the three alternatives.

At $H_\pm$ the CM contact tests give an isogeny of degree three to an equianharmonic curve over the residue field. Inert primes thus give trace zero regardless of size. For split primes with $D$ cubic the endomorphism order has odd conductor: indeed conjugating all CM endomorphisms across the isogeny and multiplying by three puts $3\mathcal O_M$ inside the order. Thus (1) fails. If $D$ is noncubic, §2 already proves splitting.

At $T$ the degree-two isogeny there gives the same inert calculation and a conductor dividing two at split primes. The latter satisfy $q\equiv1\bmod4$ and $2$ is cubic. By (1) detection requires $v_2 y=1$, so $q=x^2+3y^2\equiv5\bmod8$. This gives $q\equiv13\bmod24$. The bounds on $q$ now follow from (2)–(4) of the CM contact tests, since their sign is negative. Among the excluded primes of those tests, $5,11,17,23$ are all inert and smaller than $p^2$, and two and three were handled directly. This completes the proof.
