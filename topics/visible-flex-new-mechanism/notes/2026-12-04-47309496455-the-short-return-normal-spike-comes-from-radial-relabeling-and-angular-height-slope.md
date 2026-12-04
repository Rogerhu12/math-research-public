# Radial relabeling times angular height slope dominates the normal spike on the short return

At $(y,\Theta,u)=(.02666667,1.78070551,1.98731403)$ the restored periodic small-core field has $P=.81935467$, angular density $j=1.26874897$, height $Z=.08573763$, $Z_\Theta=-12.29230337$ and $v=\partial_y u|_\Theta=-58.97133472$. The normal differential in unit spherical longitude and height directions, with physical coordinate columns $u,y$, was

$$
D_N=\begin{pmatrix} .78527571 & 46.30875691 \\ -9.72433027 & -569.39512771\end{pmatrix},
\qquad \|D_N/P\|_{\mathrm{op}}=697.327401.
$$

Writing $b=\sqrt{1-Z^2}$, the lower-right entry is $t_y j/b-v Z_\Theta/(bj)$. The first term is 4.06160740. The large derivative occurs where the angular height slope and the rate of material relabeling are both large. The measured density at the peak is larger than one. At the earlier mirror $y=.01018118$, both $v$ and $Z_\Theta$ are zero within floating error, and the area term itself reaches 15.42263. The two effects call for separate radial controls.

| Material radial interval | $y$ of measured peak | $j$ | $Z_\Theta$ | $u_y|_\Theta$ | $\|D_N/P\|_{\rm op}$ |
|---|---:|---:|---:|---:|---:|
| [0.0000, 0.0110] | 0.0101812 | 5.880653 | -0.000000 | 0.000000 | 18.82312 |
| [0.0110, 0.0218] | 0.0216763 | 1.259558 | -8.966282 | -60.984666 | 528.73099 |
| [0.0218, 0.0370] | 0.0266667 | 1.268749 | -12.292303 | -58.971335 | 697.32740 |
| [0.0370, 0.0900] | 0.0374984 | 0.357410 | 9.425592 | -3.697549 | 128.48534 |
| [0.0900, 1.8993] | 0.0938529 | 0.125348 | -0.993176 | -4.561542 | 64.37519 |

## Two finite density feasibility programs

In the attempted new family the angular density and height over the entire physical conformal coordinate take the form $j=1+B(\Theta)c(y)$ and $Z=t+B(\Theta)h(y)$, with $h_y=t_yc$. Six centered original angular donor functions and four centered periodic cubic approximations to cosine modes supplied $B$. One linear integral condition per angular function fixes the terminal height graph. The first and last two cubic B-spline coefficients fix the two endpoint densities and radial derivatives. Interior control coefficients are shared through all changes of sign of $K$.

The 180-variable program made twenty different LPs with accumulating angular Bernstein cuts. Each returned an optimum on its active rows. Its twentieth candidate still had density control lower bound −.09430758, compared with a required .028. The height control enclosure on its guard radii reached .99925000000144. The program added 48 new rows on this last check and reached its exchange limit. The 260-variable program made four successful LPs and one further call ending with HiGHS status 4, “Not Set.” Its fourth candidate had density bound −3.63190692. The stored estimates of negative Bernstein coefficients are insufficient to assert a negative physical density at a material point.

These attempts give 25 LP calls total, including 24 optimized active sets. No candidate reached the prescribed chart guard. The run performed zero four-by-four matrix-cone optimizations, zero spatial solves, zero older single-center fits and zero older sphere map paths. No new density definition was selected. The two finite programs do not exclude a physical longitude chart or a surface on the metric.

## Reproduction and cost

[Actions run 47309496455, job 144960906831](https://github.com/Rogerhu12/math-research-public/actions/runs/47309496455/job/144960906831) used the frozen original frame `1b13bcc41315943a4cec5289af61a6e53cb8af1fa70fd9e16fa12dc48c5f7eb7` and original periodic field `90a51da85708da4ff83b785fcdaecd2fe88e5f5937f9049b8604ed04a2eb46c5`. Trigger `eadace9fa32da8b11c2ea5abbf86cf0d84b88fa9`, density source `6741fb24fb82eefcf482d9259ac1456af023d890`, cone source `d493ee2a08ea15bc1b2d76ef9794e3ad1e62f8b1`, entry `3c7c500fc60df001926129dadac913283f6857d2`, config `676846328c46ce6eb99ce04ccfea63b8adf2db4f`, workflow `03dee29fe6fb3aef51431b8fa5c750b413be7b66`. Config SHA-256 `1b08fd8ca93b161ddfafaed3b586e68c43e5f512dc6e5fd707a62412aa6ca313`. The outer timer was 425817939261 ns, including 425166751357 ns of inner computation.

Artifact 15827094749 contains 4112 bytes, SHA-256 `41e6a78d5f7154782b902653de14d7a9a768572dce68477752613069fbe1c1e4`. The 12827-byte summary has SHA-256 `247a81f3a103e0c4fd46fe5e17800c7929fde48b3c9cd49d4c54c155acfd860f` and contains every active-set count and the two signed normal columns at every reported peak.
