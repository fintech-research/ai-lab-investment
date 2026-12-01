# Continuation payoffs and pre-switch entry

**Verdict: partly right.** Fable reproduces the baseline payoffs and identifies a qualification that belongs in the abstract. Its 0.21 is the probability weight that makes a firm indifferent at the *published* trigger. The firm can change its trigger. An even-odds split also requires an economic account of how firms obtain exclusive priority. The paper can retain its benchmark, provided it identifies the continuation it selects and the condition its computation leaves open.

## Which continuation is justified?

Write $L,F,M$ for the post-switch payoffs to leading, following and simultaneous installation at a given demand. On a continuous approach to $X_P^H$ from below, $L=F$ at entry and assigning either firm priority gives the same payoff. A switch can instead start the subgame strictly inside the preemption region. For the reduced timing game with $L>F>M$, the symmetric extended mixed strategy uses investment intensity $a=(L-F)/(L-M)$ in the instantaneous contest. Against that strategy an attempt earns $(1-a)L+aM=F$, the payoff from conceding. Each firm leads alone with probability $(1-a)/(2-a)$, and both enter with probability $a/(2-a)$. Thus each receives $F$ even strictly above the crossing. At $M=F<L$ both enter and earn $F$. If $M>F$, the indifference argument fails. [Fudenberg and Tirole (1985)](https://doi.org/10.2307/2297660), [Riedel and Steg (2017), Proposition 3.1](https://arxiv.org/abs/1409.4597).

The exact solver checks the sign of $L-F$ and the ordering of post-switch triggers. It values the follower facing a leader that optimizes its capacity conditional on leading. It does not compute a simultaneous capacity game, establish $M\le F$ throughout the relevant post-switch states, or verify that its capacity choice is optimal if firms must commit capacity before they learn whether they collide. Internet Appendix B explicitly acknowledges that simultaneous installation is unpriced. State whether capacity is chosen after priority is resolved. Either supply the missing payoff ordering and incentives under that protocol or present $F$ as the assumed rent-dissipating continuation. Neither the existence of a crossing nor the pre-switch no-deviation scan establishes this post-switch result.

A fair priority lottery guarantees one leader, yielding $(L+F)/2$. It is meaningful under a tie-breaking technology such as Grenadier's, or a public draw over two incentive-compatible asymmetric continuations if the model supports them. It does not follow from independent symmetric FT play. At a continuous first crossing even odds have no value implications, so that case in Weeds does not settle how to price a jump into the interior. General $p$ is a sensitivity weight for one firm's payoff. Giving both firms weight 0.25 requires an additional mechanism, for instance randomizing between rent dissipation and fair priority. Selecting asymmetric roles before a publicly observed regime change and symmetric play afterwards is consistent with subgame perfection whenever the continuation is itself an equilibrium and the earlier deviations are checked against it. [Grenadier (1996)](https://doi.org/10.1111/j.1540-6261.1996.tb05221.x), [Weeds (2002), working paper version](https://wrap.warwick.ac.uk/id/eprint/1602/1/WRAP_Weeds_twerp576.pdf).

## Payoffs and timing

The entries below are $L^*(X)/[W(X)+pD(X)]$, with $D=W_{\rm lead}-W$. The last column is $(L^*-W)/D$ at that row's demand. These are discounted pre-switch claims on post-switch outcomes. The baseline ratio $X_L/X_P^H=9.18$ describes two demand levels. A probability that a switch occurs above $X_P^H$ also requires starting demand and a conditioning event, particularly if the sample excludes switches after first entry.

| Arrival rate | Demand | $p=0$ | 0.25 | 0.5 | 1 | Local indifference weight |
|---:|:---|---:|---:|---:|---:|---:|
| 0.10 | $X_L=0.003364$ | 1.0915 | 0.9860 | 0.8991 | 0.7644 | 0.2137 |
| 0.10 | $X_P=0.008570$ | 1.2236 | 1.0718 | 0.9536 | 0.7812 | 0.3948 |
| 0.03 | $X_L=0.00004247$ | 1.1100 | 1.1069 | 1.1038 | 1.0977 | 9.7903 |
| 0.03 | $X_P=0.0001354$ | 1.2517 | 1.2403 | 1.2291 | 1.2072 | 6.8333 |
| 0.50 | $X_L=0.001407$ | 1.0453 | 0.9857 | 0.9325 | 0.8417 | 0.1874 |
| 0.50 | $X_P=0.001444$ | 1.0493 | 0.9884 | 0.9342 | 0.8418 | 0.2001 |

**Re-optimizing at baseline changes the conclusion.** Maximizing $(L^*-W-pD)X^{-\beta_L^+}$ gives triggers 0.003365, 0.007020 and 0.04131 at weights 0, 0.25 and 0.5. Their objective values are 4282, 879 and 18.54. At weight 1 every scanned value is negative. At even odds, the first break-even demand is approximately 0.0241, or 7.2 times the published trigger (shape-preserving cubic interpolation of the local indifference weight in log demand). Fable’s “near 9” overstates this crossing. With $D>0$, the maximum of $(L^*-W)/D$ is the cutoff for any strictly profitable demand on the scan. It is **0.5864**, near $X=0.93$, on the extended domain $[0.00008349,1.1110]$ (largest raw node value 0.586398). This is a finite-domain numerical result. The 0.5 optimum exceeds $X_P$ by a factor of 4.82. By then both firms prefer leading to following. A unilateral stopping trigger against a passive rival is therefore insufficient to establish the two-firm equilibrium. Conversely, a negative margin at the old $X_P$ alone cannot establish that both firms wait forever. The assured-leader comparison already reported in the third caveat is informative, although it assigns the other firm the follower payoff with certainty.

**Reproduction.** With $r$ the cached envelope, par-debt, zero-leverage record at each arrival rate, the fixed-demand calls were as follows. The pair of cached policy keys for $X_P$ carries the prefix `rent_eq_`. All calculations used `uv run --no-sync python`.

```python
g = m.LeveredPreemptionGame(ModelParameters(lam=lam))
w = g.mutual_waiting_claim("reoptimized")
a = g.post_switch_leading_claim()
l = g.subgame(r[k], r[phi]).leader_value(x)[0]
v, d = w(x)[0], a(x)[0] - w(x)[0]
ratios = [l / (v + p*d) for p in (0, .25, .5, 1)]
```

For baseline timing, `m` is `ai_lab_investment.models.preemption_levered`. The exact calls below reuse the same optimized entry values for all weights because the continuation changes only the payoff to waiting.

```python
grid = m.entry_scan_grid(g, m.ENTRY_SCAN)
grid = np.unique(np.r_[grid, r["X_L"], r["X_P"],
                       np.geomspace(grid[-1]*1.08, grid[-1]*12, 18)])
grid, t, *_ = m._scan_leader(g, grid, list(grid).index(r["X_L"]),
                             (r["K_L"], r["phi_L"]))
l, v, d = t[:, 2], w(grid), a(grid) - w(grid)
peaks = [m._spline_peak(grid, (l-v-p*d)*grid**(-g.bp))
         for p in (0, .25, .5, 1)]
critical = m._spline_peak(grid, (l-v)/d)
```

## Recommended revision

In the abstract, use “In the duopoly equilibrium with rent dissipation after the switch, one firm invests before the switch.” At the definition of $W$, state the post-switch selection and the simultaneous-entry condition. Keep the quantified baseline margin in Proposition 3(iii). Put the baseline sensitivity and re-optimized triggers in Internet Appendix B. Label 0.2137 as indifference at the original trigger and 0.5864 as the cutoff on the extended scan. At line 268, attach the competition claim to the selected equilibrium. Describe $X_P$ as an upper bound for the reported equilibrium, where $X_L<X_P$ is verified. Extending the bound to other continuations requires a comparison with the value of continuing jointly and a deviation argument. The sign of $L^*-F$ ranks two roles conditional on entry and cannot by itself exclude mutual delay.
