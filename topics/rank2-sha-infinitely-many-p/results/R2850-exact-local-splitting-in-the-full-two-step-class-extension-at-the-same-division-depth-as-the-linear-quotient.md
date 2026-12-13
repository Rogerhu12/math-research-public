# R2850 — Exact local splitting in the full two-step class extension at the same division depth as the linear quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-local-splitting-in-the-full-two-step-class-extension-at-the-same-division-depth-as-the-linear-quotient.md)。以下保留全部证明正文。

# Exact local splitting in the full two-step class extension at the same division depth as the linear quotient

Use [R2826](../notes/2026-12-13-arbitrary-splitting-intervals-for-the-complete-usual-group-in-a-pure-torsion-field-at-additive-extra-depth.md) for the fixed rank-two non-CM curve $E:y^2=x^3+5x^2-12x$. Let $p\ge5$ be sufficiently large for the full $p$-adic image and the marked class-group construction. Write $F_b=\mathbf Q(E[p^b])$, $b=m+j$ with $m\ge1$ and $j\ge0$, and $A_m=\Sha(E/\mathbf Q)[p^m]$. The abelian translation group of the construction is $\operatorname{Hom}(B,E[p^m])$, where $B$ is the finite group of strict usual marks. The central group is $C=W_B/L$, using the actual cyclic local quotient at $p$. These are finite abelian groups of exponent dividing $p^m$, and as an abstract group the translation group is two copies of $B$. The class field of nilpotence class at most two is unramified over $F_b$ and all places over $p$ and the old bad places split. A good rational prime $\ell\ne p$ is called split below if every prime above it in $F_b$ splits completely in this class extension.

**The interval.** Every good $\ell\ne p$ such that
$$
            p^{j+1}\nmid(\ell-1),\qquad
            p^{j+1}\nmid\#E(\mathbf F_\ell)                          \tag{1}
$$
is split in the *whole two-step extension*. In particular all rational primes through
$$
                    2p^{j+1}-4p^{(j+1)/2}                            \tag{2}
$$
can be required to split at this depth. The quotient from the abelianization after removing this interval still surjects onto $(\mathbf Z/p^m\oplus A_m)^2$. R2826 obtained the full two-step interval by bounding two conjugation denominators; here one needs only the same extra depth as for the linear quotient, including at nontrivial unipotent Frobenius.

**The exact local obstruction.** Write $\bar F$ for Frobenius on $E[p]$. All primes with nonsemisimple $\bar F$ split. If $\bar F$ is semisimple, put $d=\operatorname{ord}(\bar F)$, prime to $p$. A prime splits for every unramified one-mark Heisenberg lift of precision $p^m$ except possibly when both conditions
$$
 F^d=1\bmod p^{j+1},\qquad
       \big(1\text{ is an eigenvalue of }\bar F
                  \text{ or }\det\bar F=1\big)                      \tag{3}
$$
hold. In every case of (3) some unramified one-mark Heisenberg lift over the local field really fails to split at this precision. This universal obstruction is a condition on $F\bmod p^{j+1}$, independent of $m$. The exact fraction that fails to split in the *actual global marked extension*, including all its labels and the local central quotient $L$, is given below.

## Residue degree in the torsion field

Let $F$ be arithmetic Frobenius on the integral Tate module at $\ell$, and $f=\operatorname{ord}(F\bmod p^b)$. All local marking lifts used in R2826 are unramified, so the Frobenius above $\ell$ is the $f$th power of a rational Frobenius lift. A one-mark lift, including its center, has an integral matrix lift of shape
$$
         H=\begin{pmatrix}\det F&w&z\\0&F&v\\0&0&1\end{pmatrix}
$$
with middle block of size two; the actual upper middle block is determined by the Weil pairing and the translation $v$. In mixed precision one may test the diagonal one-mark matrices and, for every pair, the one-mark matrix of their sum at common precision, exactly as in R2826. This recovers each separate cross center.

Put $d_0=\operatorname{ord}(\bar F)_{p'}$, the prime-to-$p$ part. The reduction of $H^{d_0}$ is unipotent, so $N=H^{d_0}-1$ satisfies $N^4=0\bmod p$. For $t\ge0$ and $k\ge1$ we have
$$
 v_p\binom{p^t}{k}\ge t-v_p(k),\qquad
                  N^k\equiv0\bmod p^{\lfloor k/4\rfloor}
$$
in the range $k\le p^t$. Since $\lfloor k/4\rfloor\ge v_p(k)$ for $p\ge5$, this gives $H^{d_0p^t}=1\bmod p^t$. In particular $v_p(f)\ge m$ is sufficient for complete splitting before quotient by $L$.

If $\bar F$ is nonsemisimple, $\bar F^{d_0}$ is a nontrivial unipotent in dimension two. Every integral lift $U$ of a nontrivial residual unipotent has $U^p=1+pN_0\bmod p^2$ with $N_0\ne0\bmod p$. To see this choose a basis and lift the residue as $U_0=1+N_0$, $N_0^2=0$. In expanding $(U_0+pD)^p$ the linear correction is $p\sum_{i=0}^{p-1}U_0^i D U_0^{p-1-i}$, whose reduction after division by $p$ vanishes as a sum of polynomials of degree at most two in $i$. Thus $v_p(f)=b$ (including $b=1$); each successive $p$th power beyond that first one increases the depth by exactly one. All these primes split.

If $\bar F$ is semisimple, $d_0=d$ and
$$
           s=v_p(F^d-1)\ge1,\qquad t=v_p(f)=\max(0,b-s),           \tag{4}
$$
where the valuation of a matrix is the minimum entry valuation and an infinite value is allowed. This follows by the binomial expansion for the principal congruence group. Thus $s\le j$ forces splitting. If $F-1$ is invertible over $\mathbf Z_p$ and $\det F-1$ is a unit, conjugating away the translation and then the center is integral, giving splitting at every depth even when $s>j$. More explicitly the translation changes by $(F-1)x$ under translation conjugacy and, once translation vanishes, the central entry changes by $(\det F-1)y$ under central conjugacy.

When $s>j$ and $\bar F$ has eigenvalue one, the eigenvalue at one remains one modulo $p^{j+1}$ in the following sense. For distinct eigenvalues the two residual lines lift integrally by Hensel factorization, and the eigenvalue $\lambda\equiv1\bmod p$ satisfies $\lambda^d=1\bmod p^{j+1}$, which implies $\lambda=1\bmod p^{j+1}$. For $\bar F=1$, $d=1$ and the entire matrix is $1\bmod p^{j+1}$. Thus $p^{j+1}\mid\det(1-F)=\#E(\mathbf F_\ell)$. If $\det\bar F=1$, then $\ell^d=1\bmod p^{j+1}$ and $\ell\equiv1\bmod p$ give $\ell=1\bmod p^{j+1}$. This proves (1). Both possible integers in (1) are even at good odd primes for this curve, using its rational two-torsion. For $\ell$ in (2), Hasse gives $\ell+1+2\sqrt{\ell}<2p^{j+1}$, and $\ell-1<2p^{j+1}$ as well. Good small primes and the places treated separately by R2826 give (2).

## Which actual lifts split

For any finite abelian $p$-group $D$ define $u_D(t)=\log_p|p^tD|$. Condition on a semisimple residual Frobenius and the value $t$ of (4). The complete splitting probabilities over its possible global marking coordinates are
$$
\begin{array}{c|c}
 \text{residual type} & \text{probability of full splitting}\\ \hline
 \text{distinct eigenvalues, one equal to }1
                 &p^{-u_B(t)}\\
 \text{regular semisimple of determinant }1,\ \text{or scalar }-1
                 &p^{-u_C(t)}\\
 \text{scalar }1 &p^{-2u_B(t)-u_C(t)}\\
 \text{all remaining semisimple types}&1 .
\end{array}                                                         \tag{5}
$$
The first two rows are disjoint. This counts uniform lifts in the true finite Galois group. For fixed $F\bmod p^b$, all translations occur and each occurs with all central fibers, by the full translation and commutator assertions of R2826. Thus the central twisting used to impose the old local conditions affects (5) only through the actual quotient $C$. In particular one may also put $C=0$ to count splitting in the translation quotient alone.

In the first row the two distinct eigenvalues are in $\mathbf F_p$. On the lifted unit-eigenvalue line the scalar $1+\lambda+\cdots+\lambda^{f-1}$ has valuation $t$, by the lifting-the-exponent formula (also for $\lambda=1$). On the other eigenspace the corresponding sum is zero modulo $p^b$ because the denominator is a unit. The translations therefore vanish with probability $p^{-u_B(t)}$. Given their vanishing, the $f$th power lies in the pure center at marking precision. It commutes with the original Frobenius, which acts on that center by the scalar $\det F$. Since $\det F-1$ is a unit, the central element is zero. This proves the first row.

In the determinant-one row without eigenvalue one, $F-1$ is invertible and all translations can be removed by a translation conjugacy. As the original center ranges uniformly over $C$, the resulting central coordinate does too. Its $f$th power is multiplied by $1+\ell+\cdots+\ell^{f-1}$ of valuation $t$, so the probability of zero is $p^{-u_C(t)}$. This also works for the scalar $-1$.

Finally, for $\bar F=1$, write $F=1+pU$. The normalized matrix $(1+F+\cdots+F^{f-1})/f$ is integral and congruent to the identity modulo $p$. Indeed after the constant term its $i$th term is $\binom f{i+1}(pU)^i/f$, divisible by $p^{i-v_p(i+1)}$ for $i\ge1$. This gives the translation probability $p^{-2u_B(t)}$. For each choice of translations, the central coordinate of the power varies as $S_f(\ell)z+w(v)$ in $C$, with $v_p(S_f(\ell))=t$ and $w(v)\in p^t C$. The last inclusion follows before projecting to $C$ by the integral unipotent-matrix power calculation above, applied to diagonal labels and to the pair sums. For these labels $\bar F=1$ and $d_0=1$, so the entries of the $f$th power minus one are divisible by $p^t$. The top right entry gives exactly the indicated central contribution in each coordinate. Passing to the simultaneous quotient preserves divisibility. Conditional on the vanishing of translations the further probability is therefore $p^{-u_C(t)}$. This proves (5).

For the universal sharpness in (3), take one full translation mark of precision $p^m$ when there is a unit eigenvalue. Choose a primitive translation on its lifted one line, or any primitive translation for the residual identity. At $t<m$ the power then has a nonzero translation. When there is no unit eigenvalue but $\det\bar F=1$, take zero translation and a primitive central coordinate of depth $m$, which survives the power. Each choice defines an unramified local lift by specifying Frobenius. These local witnesses concern the full one-mark group before a quotient of its center.

## Frobenius density

Let $G_0=\mathrm{GL}_2(\mathbf F_p)$. Define
$$
 w_A=\frac{p-2}{(p-1)^2},\quad
 w_C=\frac{p-3}{2(p-1)^2}+\frac1{2(p+1)},\quad
 w_I=\frac1{|G_0|}.
$$
These are the weights of the first row of (5), of regular semisimple elements of determinant one, and of either specified scalar individually. For the first weight there are $p-2$ split regular classes with centralizer of size $(p-1)^2$. For the determinant-one split regular classes pair $u$ with $u^{-1}$, excluding $\pm1$, giving $(p-3)/2$ classes with that centralizer. The nonsplit norm-one torus gives $(p-1)/2$ conjugate pairs after excluding $\pm1$, with centralizer of size $p^2-1$.

For semisimple $\bar F$, write $z=2$ for a regular element and $z=4$ for a scalar. Conditional on this residue, the probability of $s\ge k+1$ equals $p^{-zk}$ for every $k\ge0$. To verify this, fix a prime-to-$p$ order lift $F_0$ of $\bar F$ using Teichmüller lifts in its residual torus (or the scalar subgroup). Lifts of matching order modulo $p^l$ are conjugate to $F_0$ by the principal congruence subgroup. Inductively deform $F_0$ by $1+p^lD$ and impose $F^d=1\bmod p^{l+1}$. This kills the average of the conjugates of $D$ under $F_0$. The averaging map has rank $z$, the dimension of the residual centralizer, since $d$ is a unit. Its kernel is the image of $\operatorname{Ad}(\bar F)-1$, so each solution is again conjugate to $F_0$ at the next depth. This gives the claimed conditional probability. The calculation uses only the finite image up to depth $b$ if $t$ is recorded with the truncation (4).

In particular the density of rational primes where the universal one-mark obstruction (3) occurs is exactly
$$
                    (w_A+w_C)p^{-2j}+2w_I p^{-4j}.                 \tag{6}
$$
For the linear mark alone it is $w_Ap^{-2j}+w_Ip^{-4j}$. Both are uniform in the primary precision $m$. At one extra layer (6) is $O(p^{-3})$ as the study prime varies.

For the exact density in the actual global extension, put $t_h=\max(0,m-1-h)$ and, for a nonnegative integer-valued function $a$ on the nonnegative integers, set
$$
 {\cal D}_z(a)=p^{-zj}\sum_{h\ge0}(1-p^{-z})p^{-zh}
                         \big(1-p^{-a(t_h)}\big).
$$
This is a finite calculation because the value at $t_h=0$ is constant on the final geometric tail. The natural density of rational primes **not** split in the full marked extension over their primes in $F_b$ is
$$
 w_A{\cal D}_2(u_B)+w_C{\cal D}_2(u_C)
            +w_I{\cal D}_4(2u_B+u_C)+w_I{\cal D}_4(u_C).          \tag{7}
$$
Chebotarev applies to the full finite marked Galois extension, and (7) follows from (4)–(5) and the preceding lift count. In particular at fixed $\bar F$ of the first type, and any prescribed attainable $t<m$, the splitting density inside that Frobenius condition is exactly $1/|p^t B|$. In the determinant-one regular type it is exactly $1/|p^t C|$. The formulas distinguish the actual marks and the surviving center; neither an upper estimate for the old usual primary group nor its finiteness is assumed.

Formula (7) counts rational primes ordered by their rational norm, using their relative Frobenius after passage to the division field. The complete usual truncations remain in the linear quotients for every $m$ after the splitting conditions above. Controlling the remaining class group in those quotients is still required for the original fixed-curve question.
