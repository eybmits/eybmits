# The remaining singleton-weight regimes

Fix all boundary orders and all weights except the weight $z$ of one closing edge $b$. Removing $b$ leaves two occupied tubes. Every protected support in the unrestricted problem contributes an affine line $B+z h$, where $B$ is its base pair cost and $h$ is the total weight of the old edges that meet $b$. Take the lower envelope of these lines to obtain $f(z)=\mathrm{pcr}$. Similarly $g(z)=\mathrm{cr}$ is the lower envelope from simple drawings. There are finitely many crossing supports. Equivalently one can use the cap-three pair-cost table for $g$ by the strand argument in the [finite weighted theorem](small-cores.md). The identity at rational weights extends by continuity.

Both functions are concave. We always have $f\le g$. If $g$ is affine on an interval and $f=g$ at both ends, concavity gives equality throughout. Thus it suffices to investigate the **breakpoints of the ordinary crossing optimum**. At $z=0$ equality follows from the [two-tube theorem](two-tubes.md). For sufficiently large $z$ a clean $b$ is optimal by the [heavy singleton argument](heavy-singleton.md). At any interior breakpoint, a strict separation requires an unrestricted support below the ordinary envelope. A tie between distinct optimal ordinary drawings is an exact place to test a structural inequality. The interval argument applies for every size and makes no complexity claim concerning the number of breakpoints.

For an illustrative matching, use $UV=(0,1,2,3)$, $VW=(4,5,6)$ and $WU=(7)$. The boundary orders are $U=(0,1,2,3,7)$, $V=(0,4,1,5,2,6,3)$ and $W=(7,4,5,6)$. Give the first seven edges weights $(1,2,4,8,3,5,7)$ and edge 7 weight $z$. Enumerating the same local profiles used by the finite checker gives the ordinary and pair envelopes

$$
f(z)=g(z)=\min(63+11z,\ 67+7z,\ 96).
$$

The middle line wins strictly for $1<z<29/7$. Its base cost is 67, above the deletion optimum of 63. Its singleton crosses old edges of total weight 7. A proof that only compares deletion-optimal drawings and a completely clean singleton misses this entire interval.

To reproduce the two exact envelopes, compile the checker as in the slot record, then run

```sh
/tmp/tripod-support 4 3 1 373 --masks | python3 singleton_profile.py 1 2 4 8 3 5 7
```

At the two interior breakpoints the equivalent integer inequalities for every realizable unrestricted support are $B+h\ge74$ and $7B+29h\ge672$. Separate scans attained both bounds, together with $B\ge63$ at zero and $B\ge96$ for $h=0$. A proof of comparable inequalities for an arbitrary cyclic order would address the intermediate regime directly.

The two lines of output list each segment's starting weight, base cost and singleton load. On the finite support table, each dominates all discarded lines on its interval. The corresponding [light singleton proof draft](light-singleton-draft.md) uses the deletion-optimal regime. Its weighted pivot and clamping steps still warrant a fresh review before using them as premises in the intermediate regime.

A separate MaxSAT implementation checked unrestricted and simple optima at $z=1,2,29/7,5$. It also ruled out a strictly smaller cost for each objective at each point. The integer costs were 74, 81, 4704 and 96 respectively, with all weights multiplied by seven in the third test, scaling the crossing objective by 49.
