# Two prescribed cubic nonresidues on the direct part of the odd unit line

Use the hypotheses of [the alternating matrix theorem](R2119-an-alternating-opposite-matrix-and-a-stronger-lower-bound-at-the-isolated-nonreal-cubic-contact.md), with $p$ sufficiently large, $3\parallel p+1$, $m=\pm1$ representing $(p+1)/3\bmod3$ and $J=6912c^3D$, $D=1-c^3$, $c$ odd. Put
$$
   \mathcal C=\{q\ne3:3\nmid v_q(c^2+c+1)\},\qquad
   \mathcal C_{\rm dir}=\{q\in\mathcal C:q\nmid L\},
$$
where $L$ is the opposite product of [the forced orientation](R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line.md). All primes of $\mathcal C$ are split in $M=\mathbf Q(\omega)$ and different from $2,3,p$. For each choose a prime of $M$ above it, read $c\equiv\omega^{s_q}$ there and let $\ell_q$ be the residue exponent relative to $\omega$. Thus $s_q=\pm1$ and $x^{(q-1)/3}\equiv\omega^{\ell_q(x)}$ for rational units at $q$. The product $s_q\ell_q(x)$ is independent of the choice. Write
$$
           T_{\mathcal S}(x)=\sum_{q\in\mathcal S}s_q v_qD\,\ell_q(x)
                      \qquad(\mathcal S\subseteq\mathcal C).
$$

**Theorem.** With integer expressions evaluated before reducing modulo three, put
$$
 \begin{array}{c|c|c|c}
     & n&a&b\\ \hline
    3\mid c&c/3&1&n\\
    c\equiv1\bmod3&(c-1)/3&-n&n(1-6n-7n^2)/3
 \end{array}
$$
These exhaust the possible cases. Then
$$
            T_{\mathcal C_{\rm dir}}(2)=a,\qquad
            T_{\mathcal C_{\rm dir}}(p)=ma,\qquad
            T_{\mathcal C}(3)=b.                                 \tag{1}
$$

In particular unless $c\equiv1\bmod9$, some **direct** prime in $\mathcal C$ has $2$ noncubic and some direct prime in $\mathcal C$ has $p$ noncubic. If $\mathcal C_{\rm dir}$ is a singleton both noncubeness tests hold there and $p/2^m$ is a cube there. At $v_3(c-1)=2$ at least one prime in $\mathcal C$ has $3$ noncubic.

Let $\mathcal D$ be the entire split direct support, including possible primes on $c-1$, and $a_p$ the fixed sextic residue exponent at $p$ of [the direct central character theorem](R2119-a-compulsory-split-prime-on-the-direct-support-from-the-central-character-of-the-other-third.md). If $3\mid c$ and $a_p\ne-m$, then $|\mathcal D|\ge2$. In that case if even one prime of $\mathcal D$ has $p/2^m$ noncubic, then $|\mathcal D|\ge3$.

## 1. The source division character

As in [the explicit source division](R2119-the-nonzero-coarse-descent-branch-is-empty-on-the-pure-cubic-unit-line.md), use
$$
            \gamma=\frac{c-\omega}{1-\omega c}
                  =-\omega^2\frac{c-\omega}{c-\omega^2}.
$$
Since $\bar\gamma=\gamma^{-1}$, its Kummer exponent over $M$ extends to an additive rational cubic character $\varphi$ vanishing on complex conjugation. The local factors away from three are exactly at $q\in\mathcal C$. Indeed $v_q(c^2+c+1)=v_qD$ there and the valuation at the chosen prime is $s_qv_qD$. The tame Hilbert symbol on a local unit $x$ with arithmetic reciprocity gives the value $-s_qv_qD\,\ell_q(x)$. Equivalently the Dirichlet component at $q$ takes the value $s_qv_qD\,\ell_q(x)$, by global reciprocity. At three any Dirichlet component factors modulo nine.

The character vanishes on Frobenius at two, since $\gamma$ reduces to one there by oddness of $c$ and two is inert. It vanishes also on Frobenius at $p$. For $p\mid D$ we have $c\equiv1\bmod p$ by the cube permutation, hence again $\gamma\equiv1$. Otherwise use the point $\pi T=R-P$ in the explicit source division, with $\pi=1-\omega$ and $P=(0,1)$ on $A:y^2=x^3+1$. Write $m'=(p+1)/3$ as an integer here. The forced orientation gives $m'(\bar R-P)=O$. As $3\nmid m'$, the point $\bar R-P$ is divisible by three in $A(\mathbf F_{p^2})$, and hence by $\pi^2$. All its $\pi$-preimages are then divisible by $\pi$ there, since the kernel $\langle P\rangle$ is so by the full rational three-torsion over $\mathbf F_{p^2}$. In particular $\bar T$ is divisible by $\pi$. The formula for the ordered lift gives that $\gamma=(y(T)-1)/(y(T)+1)$ reduces to a cube. At both inert primes the prime of $M$ evaluates the square of the rational Frobenius, which suffices for this vanishing.

## 2. The explicit three-adic correction

The excluded case $c\equiv-1\bmod3$ would give $d=4c^3D\equiv1\bmod9$, contrary to the B2 noncube condition. Write $\theta=1+2\omega$, $\lambda=\omega-1$, so $\theta=-\omega\lambda$ and $\theta^2=-3$. Up to a sign, which is a cube, the local expansion at three is
$$
                        \gamma=\omega^a(1-b\theta^3)
                                              \pmod{\theta^4}.     \tag{2}
$$
For $c=3n$, divide by $-\omega$ to obtain $(1-3n\omega^2)/(1-3n\omega)=1-n\theta^3\bmod\theta^4$. For $c=1+3n$ use
$$
        \gamma=1-\frac{n\omega\lambda}{1-n\lambda}.
$$
Multiplication by $\omega^n=(1+\lambda)^n$ gives zero linear coefficient, quadratic coefficient $-3n(n+1)/2$, and cubic coefficient $n(1-6n-7n^2)/3$. This proves (2), since $\lambda^3=-\theta^3$.

The rational character extending the radical $\omega$ is
$$
                   \tau(r)=\frac{(r/3)r-1}{3}\bmod3
                          \qquad(3\nmid r),
$$
where $(r/3)$ is the quadratic character at three. This follows from the action on a ninth root of unity cubing to $\omega$, removing complex conjugation. In particular $\tau(2)=-1$ and $\tau(p)=-m$. Equation (2) shows $\varphi-a\tau$ is unramified at three and takes value $b$ there. Indeed a radical $1+\theta^3w$ admits cube roots of the form $1+\theta z$ over an unramified extension since the reduced equation is $z^3-z=\bar w$. Frobenius on the cube root has quotient $1+\theta\bar w$ to first order, hence exponent $-\bar w$ because $(\omega-1)/\theta\equiv-1$ in the residue field. Here $\bar w=-b$. The base $M_3/\mathbf Q_3$ is totally ramified of degree two, so unramifiedness descends for a cubic character and the Frobenius exponent is unchanged.

This proves that $\varphi-a\tau$ has precisely the Dirichlet components used in $T_{\mathcal C}$. The vanishing at two and $p$ gives $T_{\mathcal C}(2)=a$ and $T_{\mathcal C}(p)=ma$, and the unramified value at three gives the final equation of (1).

## 3. Removing every opposite factor in the first two evaluations

At each $q\mid L$, two is a local cube by the forced orientation. Moreover
$$
                \sum_{q\in\mathcal C,\ q\mid L}
                         s_q v_qD\,\ell_q(p)=0
$$
by (6) of the alternating matrix theorem, since the terms with $c\equiv1\bmod q$ vanish and every other summand there has the same extra factor two. These removals prove (1).

The individual noncubeness assertions follow directly. At $v_3(c-1)=2$ the second row has $n\equiv0\bmod3$ with $n/3$ a unit, so $b\ne0$. Finally if $3\mid c$ and $a_p\ne-m$, the direct central character theorem gives
$$
          [3]_{\mathcal D}\notin
                          \langle[2]_{\mathcal D},[p]_{\mathcal D}\rangle .
$$
The first vector inside the span is nonzero by (1). If the other is dependent on it, applying the functional $T_{\mathcal C_{\rm dir}}$ to the dependence forces $[p]_{\mathcal D}=m[2]_{\mathcal D}$. Thus whenever $p/2^m$ fails the local cube test at even one prime of $\mathcal D$, the span has dimension two. This gives the claimed lower bounds on $|\mathcal D|$.
