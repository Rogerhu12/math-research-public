# Four simultaneous amplitude matches and a degree-twelve smooth thick sphere

**Proved.** There is a single smooth rotational metric $g$ on a sphere and a position polynomial $X_e=\sum_{j=0}^{12}e^j X_j$ with smooth coefficients, all three mirrors and, for all sufficiently small real $|e|$,
$$
 \operatorname{diam} X_e<6.232,\qquad \operatorname{reach} X_e>.64,\qquad
        X_e^*g_{\rm Eucl}=g+O(e^{13})
$$
uniformly relative to $g$. The waist speed in normal angle $\eta$ is $1+e\cos2\eta+C e^2\cos4\eta+O(e^3)$ with $2.343<C<2.344$. In particular the signed parameter moves the first-axis half chord by $2|e|/3+O(|e|^3)$ between its two signs. The specific content here is a **nondegenerate simultaneous zero** in four block coordinates for a finite, explicitly given family, with a regular constant-coefficient pole and controlled fourth harmonic. The proof does not need tiny resonant layers near the pole. It does not prove convergence of the position series.

## Parameters

Use [the order-ten definitions](./R940-a-tenth-order-real-amplitude-isometric-jet-on-one-smooth-closed-sphere-with-reach-above-0-70.md) and normalize $U_{11}(0)=-1/2$. Here each block takes one Taylor step. Input signed rate $a$ and phase $h$ give physical signed rate $l=ba$, coefficient $B=l|l|$ and length $h/|l|$. The first three columns of the table give the exact inputs, with four free variables. The last five give bounds within $.000002$ for the physical parameters and endpoint fields on the entire interval box defined below.

| index | $a$ | $h$ | $l$ | phase after tuning | $f$ | $p$ | height |
|---|---|---|---|---|---|---|---|
| 0 | -1.48534135518006 | $s_4$ | -0.905156 | 0.107317 | 0.994247 | -0.096952 | 0.119019 |
| 1 | -1.63865799932137 | 0.11572042384818 | -0.998585 | 0.115720 | 0.976387 | -0.210939 | 0.238126 |
| 2 | 1.88080895865267 | 0.15119284540493 | 1.146150 | 0.151193 | 0.959636 | -0.043512 | 0.379450 |
| 3 | 2.05801011306306 | 0.15374473527072 | 1.254135 | 0.153745 | 0.965645 | 0.141737 | 0.512263 |
| 4 | 1.67917383844707 | 0.16419199910465 | 1.023276 | 0.164192 | 1.001536 | 0.306623 | 0.678920 |
| 5 | 1.63550352603970 | 0.15883061475899 | 0.996663 | 0.158831 | 1.063265 | 0.469710 | 0.829201 |
| 6 | -1.24894073139034 | 0.14403693992385 | -0.761095 | 0.144037 | 1.140840 | 0.348688 | 0.984678 |
| 7 | -1.46626552668683 | 0.13673680405129 | -0.893531 | 0.136737 | 1.183385 | 0.206481 | 1.097675 |
| 8 | $s_1$ | 0.15580169571110 | -0.462090 | 0.155802 | 1.238389 | 0.119127 | 1.326817 |
| 9 | -1.20131007467958 | 0.13994972302917 | -0.732069 | 0.139950 | 1.248980 | -0.008501 | 1.450011 |
| 10 | $s_2$ | 0.14731165570331 | -0.353915 | 0.147312 | 1.231928 | -0.073290 | 1.719553 |
| 11 | -0.83572135782116 | $s_3$ | -0.509282 | 0.100412 | 1.211296 | -0.135813 | 1.851458 |

Compute the last positive rate $q$ by linear decay, then the dilation $b$ by the cubic rule using the two undilated tests as in the order-ten proof. Work with the same zero resonant waist data at every higher order. The four functions are
$$
            G=(\Delta_{51},\Delta_{71},\Delta_{91},\Delta_{11,1}).
$$
Only modes of index at most $\min(d,12-d)$ in degree $d$ are needed for these rows by the frequency addition rule. All homogeneous denominators are tested separately up to index twelve.

## Integer verification and reproduction

Use [the four-coordinate integer calculation](https://github.com/Rogerhu12/math-research-public/blob/5bf5772b2fd7409b64fe69f89f578e506f5c640d/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5bf5772b2fd7409b64fe69f89f578e506f5c640d/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49139302408, archive 16686254968 SHA-256 0f5bf05345e7e9299b268a67e75c15bdafa0269e4ef991f042d0931531e02f38. The floating selection phase uses high0.json from run 49137936844 (archive 16686870282 SHA-256 a5cf5f3f03eff98f6530b6a27b9f02884a167ffed5dfc91eb0b4fedcf243f67a), record 71, input SHA-256 63f720b5dd3567d1a6c41d668d1aebf4c841f136ec1d983b5ce724aaf2b71299. This file is unnecessary for reproducing the integer calculation. Replace the part of the Python driver from the read of high0.json through the two template substitutions with assignments feeding exactly the table above into PROFILE and the following four strings into CENTER:
$$
        (-0.75827904553226, -0.58076621056850, 0.10041179048160, 0.10731676911910).
$$
More precisely PROFILE is the JavaScript array of rows $[a,h,1]$ with $s_i$ written as t[i-1] and all constants written as div of their signed integer numerator and $10^{14}$, and CENTER is the JSON array of the four displayed decimal strings. Both templates use the same PROFILE. The point calculation takes just these data and creates point.json. The independent interval calculation takes its integers $x,C$ in units of $10^{-204}$ as a point $s_0$ and constant matrix $P$. The integer point step itself requires no error estimate.

Use the closed maximum-norm box $Q$ of radius $r=10^{-103}$ about $s_0$. The outward arithmetic with derivative and Taylor tail from the [order-eight proof](./R940-a-fixed-thick-sphere-with-a-genuine-change-of-amplitude-through-degree-eight.md) uses units $10^{-252}$ and Taylor order 136. Column $-1$ is evaluated at the singleton center and columns $0,1,2,3$ on the entire box. The integer comparisons give
$$
   \|P G(s_0)\|_\infty<r/16,\qquad
   \|(I-PDG(Q))_{\cdot j}\|_\infty<1/16,\qquad 1\le j\le4 .
$$
All five comparisons pass. Thus $s\mapsto s-PG(s)$ carries this box strictly into itself and has Lipschitz constant at most $1/4$. Its fixed point is a common zero because $P DG$ is invertible there, and the zero is simple. The reproduction SHA-256 values are

- point.json 1f06499d17cd74e8f70f083d7b7759a9c8cd9b844d889ad6364ad96d87a17e16.
- column-1.json f773ffd93cc88b9e11de4d8ec1843cb72bfed0d3172089111350755068960ec4.
- column0.json a0e6cf8c0a72ec0170fb32d56e10900899316870b6ec1b108ef43f34c63a0a0d.
- column1.json 3a5346732fc2ea74e7cec59d91b082ef3d7317c983791ad419767b22986ed7a3.
- column2.json d0df07c79dccb6589136fd6f973454ebac3d9f24473375784a293ab5a5ee9cdb.
- column3.json 758d3cdcd998f2a7440e9bd310982471ed594ef3792e2f1e6024bd5c9f3dc7bc.

The same outward endpoints in billionths give the five right columns above and
$$
 .60939<b<.60940,\quad .65135<q<.65136,\quad
 .94838<\phi(x_d)<.94839,\quad 3.11539<z_\infty<3.11540,
$$
$$
 .03493<A<.03494,\quad -.00675<B_*<-.00674,\quad
    2.34334<C<2.34335,\quad
      |\mathcal D_{2j}|>.0260\quad (2\le j\le12).
$$
Here $\phi$ is the first homogeneous solution and $x_d$ the end of the last negative block. The letter $C$ in this display denotes the speed coefficient, unrelated to the integer matrix field.

## Geometry and passage to a smooth profile

On negative blocks the positive endpoint values and phase less than $\pi$ imply $f>0$ throughout by sine interpolation. On positive blocks use the analogous hyperbolic formula. The extremal values of $n=f/\sqrt{1+p^2}$ occur at the endpoints or $p=0$, since the sign of its derivative is that of $p(1+p^2-Bf^2)$ and the parenthesis is constant. There can be an interior zero of $p$ only on blocks 3 and 9. There $f^2=f_{\rm in}^2-p_{\rm in}^2/B$ at that zero. With the displayed errors one gets the following upper bounds for $n$, respectively on blocks 0 through 11:
$$
 (1.001,\ .991,\ .961,\ .961,\ .960,\ .965,\ 
           1.079,\ 1.160,\ 1.231,\ 1.250,\ 1.250,\ 1.230).
$$
Thus both $n$ and $|B|n^3$ are below $1.54$ there. Also $f>.95$ and $z<1.852$. At the end $f+p/q>0$ and $1+p^2-q^2 f^2>0$, giving $n\le1/q<1.536$ on the positive tail, with the same upper bound for $q^2 n^3$. Here $z-p/f>0$, hence the radius about the origin increases to $z_\infty$. This bounds the whole diameter and all principal rates with strict spare margins.

Smooth each jump by a short flat-ended monotone transition as in the order-ten proof. The nonzero final homogeneous value permits restoring linear decay by tuning the positive tail rate. The cubic dilation stays regular. All four rows converge uniformly on the box with these choices by the rescaled transfer equations and the separated denominators. The box inclusion survives, so Brouwer gives a simultaneous zero on an actual smooth profile. The endpoint and rate inequalities persist because first jets converge and the transition coefficients stay between the limiting neighbors up to $o(1)$. Ordered normal parallels give a tube beyond $.64$ since $1.54\cdot.64<1$. On this fixed smooth sphere carry out the complete [regular-end recursion and frame integration](./R940-a-sixth-order-change-of-signed-waist-amplitude-on-one-thick-smooth-closed-sphere.md) through degree twelve. The last resonant row needed is degree eleven, all even means are fixed by turning, and the remaining modes use the nonzero denominators above. This gives the smooth position coefficients and the uniform Gram order asserted. The stricter reference tube, compact stability and the first two waist coefficients finish the proof.
