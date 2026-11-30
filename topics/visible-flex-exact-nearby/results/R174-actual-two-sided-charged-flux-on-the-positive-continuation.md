# Actual two-sided charged flux of the nonlinear positive continuation

2026-11-30, Astra-exact-e4c2051d-20261130. [The first new signed flux calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/46371354701), run 46371354701/1 job 141688682439, completed all 4664 original-plus-window intersections. Its event and both governing pulls are 5110a0a21b2383142eabf0f479dc6b25f9e5c108. Its [mathematical contract](../notes/2026-11-30-selected-branch-two-sided-flux-contract.md) applies to the genuine reached $s=0$ R159 branch. It gives $\|P_\perp p_2(R)\|_2/|t|<2.49359\,10^{-4}$ and $\|p_2(.9)\|_2/|t|<.053527$. The first is the original regular even nonmean output; the second retains its independent moving mean.

| Window | Local charged energy per $|t|$ | Local state raw $L^2$ per $|t|$ | Actual original raw source $L^2$ |
|---|---:|---:|---:|
| $.9\pm1/20000$ | $8.120856\,10^{-9}$ | $2.675414\,10^{-7}$ | $9.201355\,10^{-11}$ |
| $.9\pm2^{-17}$ | $8.113974\,10^{-9}$ | $2.673147\,10^{-7}$ | $3.594280\,10^{-11}$ |
| $[.89,.91]$ | $8.668202\,10^{-9}$ | $3.230278\,10^{-7}$ | $2.544183\,10^{-9}$ |
| $[3.115,3.125]$ | $7.795062\,10^{-11}$ | $1.397417\,10^{-4}$ | $2.002015\,10^{-13}$ |
| $[3.124,3.125]$ | $7.609068\,10^{-11}$ | $1.364074\,10^{-4}$ | $8.913900\,10^{-14}$ |

The 2346-byte complete terminal JSON, including newline, has independently checked SHA256 fea49647e16b98618deb425c1b57a480d5869ebcb3d2b079cf5a4769fa1c34fa. The [reader source](../scripts/fourfold_codazzi_selected_branch_two_sided_flux.py) SHA256 is 6b0bcc45c7c7a0a21204ae742a24c5094ebd0d4f00dc5048a5406d801a5c097d. The complete connector-decoded log, re-encoded as UTF-8 with its leading BOM, has 354436 bytes and SHA256 b47eeed1c96c32506d98cf18acded8300f64c06c798b376540b2ac501088ad55. There were zero old scientific-producer calls. These absolute flux bounds keep true selected height and both physical terminal data. They do not settle the terminal $A^3$, physical cut $A^0$, or full body threshold at $t=1$; the cut estimate is a raw $L^2$ trace.
