# The Gaussian critical Katz row vanishes at every angle after the plane swap

**已证明。** 在研究素数完全分裂的射线上，使交换后边界临界的 Gaussian 诱导型 Katz 测度，在每个真实的有限环类角上均取零。这个根号结论同时包含平凡角、$137$ 原属行与无字符行。原普通椭圆球向量仍通过其已付的有号对数给出独立的非零判据。

Put $I=\mathbf Q(i)$, $K=\mathbf Q(\sqrt{-7})$, $H=IK$, $r=137$, and write $\psi$ for the primitive Gaussian Hecke character attached to $E_1:y^2=x^3-x$. Use the original complete Hall sums and the two actual genus choices. The Gaussian boundary here is obtained by retaining the moving character on the $I$-plane after the slope exchange, separately from the original $K$-induced CM type.

Suppose now that $p$ splits in $H$ and that the moving prime $q$ is inert in $I,K$. On the side of the plane swap where the entire moving ring character is on $I$, the weight-two boundary at either of the two fixed genera is
$$
 (\bar\psi^{-1}\cdot \epsilon_d\cdot\eta)\circ N_{H/I},
 \qquad \epsilon_d=\chi_d\circ N_{I/\mathbf Q},\quad d=1,137 ,
$$
where $\eta$ is a character of the true order-$p^a$ Gaussian ring quotient at $q$, including the trivial character. Choose the ordinary CM type of $H$ induced from the embedding of $I$ that makes $\bar\psi^{-1}$ critical. In the ideal-value convention of Hida–Tilouine this has $m_0=1$ and both $d_\sigma=0$, so (5.6a) reads the actual complex $L(0)$, including at imprimitive tame levels. The alternative reciprocal convention replaces $\eta$ by $\eta^{-1}$ and gives the same argument. [Hida–Tilouine, Theorem 5.1](https://www.numdam.org/item/10.24033/asens.1671.pdf)

By quadratic Artin factorization and $\psi\bar\psi=\mathbf N_I$, this primitive complex value is
$$
        L(\pi_{d,\eta},1)\, L(\pi_{d,\eta}\otimes\chi_{-7},1),
        \qquad \pi_{d,\eta}=\operatorname{AI}_{I/\mathbf Q}
                             (\psi\,\epsilon_d\,\eta).
$$
The weight-two form has trivial central character: the Gaussian character gives the original elliptic central character and the finite ring twists are trivial on rational ideles. It is self-dual. Its level is $32 r^{2[\,d=137\,]}q^{2[\,\eta\ne1\,]}$. Indeed the Gaussian character has conductor $(1+i)^3$, the quadratic twist over split $r$ has conductor one at both places, and the nontrivial depth-one ring character over inert $q$ has conductor one of norm $q^2$. Since $7$ is prime to the level $N$, quadratic twisting changes the global sign by $\chi_{-7}(-N)=-1$; $2$ splits in $K$ and the odd factors occur squared. The two completed $L$-functions have opposite signs, so their product at the center vanishes. The quadratic-twist sign also follows by taking the Fricke transform of the Gauss-sum twist: its ratio is $\chi_{-7}(N)\tau(\chi_{-7})^2/7=\chi_{-7}(-N)$.

All interpolation Euler factors are finite multipliers at this critical character. Thus every finite Fourier component of this Gaussian-type Katz array is exactly zero. Fourier injectivity over characteristic zero then gives zero for the entire integral array, including the trivial component and all its moments, without dividing an arithmetic class by $p^a$. The spherical elliptic comparison with the complete $(p-uT)$ factor on the original ordinary ray has a different input. The CM type induced from $K$ is noncritical on one conjugate pair at this boundary. Even ordinary reduction does not give an isogeny identifying the two Katz evaluation points: the underlying abelian surfaces for the induced types are isogenous to squares of elliptic curves with CM by $K$ and by $I$, respectively. In the ordinary special fiber their endomorphism algebras are still the two distinct quadratic fields. A normal derivative or a comparison involving the original noncritical type would require further arithmetic input.
