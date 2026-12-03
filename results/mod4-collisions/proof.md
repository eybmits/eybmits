# Why three columns per row suffice

Let $E$ index the columns and let $H$ be the subgroup they generate in $(\mathbb Z/4\mathbb Z)^n$. Write $u=\dim_{\mathbb F_2}(2H)$ and $e=|E|-\log_2|H|$. We prove that $e>0$ and $e\ge u$ suffice. Both conditions hold for $n\ge1$ and $|E|\ge3n$, since $|H|\le 4^n$ and $u\le n$.

Let $P$ be the column map into $H/2H$, and $U=\ker P$ its binary kernel. Then $d=\dim U=e+u$. For a nonempty support $s\in U$, the unsigned sum $As$ lies in $2H$. Changing the sign of column $a_i$ on this support subtracts $2a_i$. If the doubles on the support span $2H$, binary elimination therefore gives a signed sum of zero. The positive and negative parts are the two colliding masks. For $u=0$, any nonzero member of $U$ works.

For $u>0$, intersect two binary linear matroids on $E$. The first is represented by the doubled columns, and the second by the coordinate functionals on $U$. If a common independent set has size $u$, its doubles span $2H$ and the projection of $U$ onto its coordinates is surjective. Prescribe ones on that set and extend to a support in $U$.

Otherwise, let $p<u$ be the maximum size of a common independent set. For $J\subseteq E$, let $H_J$ be its column subgroup, $b(J)=\dim(2H_J)$ and $t(J)=\dim P(J)$, where $P(J)$ denotes the span of the columns indexed by $J$ in $H/2H$. The rank of the coordinate matroid on $E\setminus J$ is $d-|J|+t(J)$. The matroid intersection min–max theorem gives a minimizing set $J$ satisfying

$$p=b(J)+d-|J|+t(J).$$

Put $u'=b(J)$ and $e'=|J|-\log_2|H_J|$. The identity $\log_2|H_J|=t(J)+\dim(H_J\cap 2H)$ yields

$$e'-u'=e+u-p-\dim(H_J\cap 2H)\;\ge\;(e-u)+(u-p)>0.$$

The restricted list thus satisfies the induction conditions, and $u'\le p<u$. Repeat inside $H_J$, taking parities in $H_J/2H_J$. A collision there extends by zero to the original list. Each restriction decreases $u$. Subgroup coordinates are computable by normal forms, and linear matroid intersection returns the common independent set and its minimizing cut in polynomial time.
