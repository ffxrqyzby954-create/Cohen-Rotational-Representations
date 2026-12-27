# The number of arcs in a rotational representation of a stochastic matrix

**Zhouding Liu** · Independent researcher · 27 December 2026

[Paper](Rotation_Complexity.pdf) · [LaTeX source](Rotation_Complexity.tex) · [Finite checks](check_rotation.py)

AI-assisted research preprint. It has not undergone independent peer review.

## Cohen’s question and the arc bound

[Joel Cohen (1981), page 901](https://lab.rockefeller.edu/cohenje/assets/file/093CohenStochasticMatrixAnnProb1981.pdf#page=3) asked about existence and uniqueness up to a cyclic change of origin, with at most n−1 intervals per state. [Alpern (1983)](https://doi.org/10.1214/aop/1176993523) proved finite representability and ruled out that bound for large n. [Haigh (1985)](https://doi.org/10.1214/aop/1176992926) treated three states and monotonicity. [Kalpazidou (1994), pages 703–704](https://doi.org/10.1214/aop/1176988726) records the bounds for the minimum uniform number b(n) of arcs per state.

## Results

Let g(n) denote the maximum order of a permutation on n letters.

- Theorem 1 gives **g(n−1) ≤ b(n) ≤ g(n−1) + 4n¹⁵** for all sufficiently large n. In particular b(n)/g(n−1) tends to one.
- The worst minimum order of a rational rotation is exactly g(n) for all sufficiently large n. The angle may depend on the stationary flow. Both lower bounds persist for strictly positive transition matrices.
- Theorem 2 answers the uniqueness question. For n ≥ 3, whenever an irreducible chain admits Cohen’s original arc bound, two such labeled partitions exist that are distinct even up to translation. The angles need not be the same.

The representation reproduces the stationary one-step law. The observed rotation need not be a Markov process. The exact value of b(n) at general n is left open.

## Verification

With TeX Live and Python 3.9 or later, run

~~~sh
pdflatex -halt-on-error Rotation_Complexity.tex
pdflatex -halt-on-error Rotation_Complexity.tex
python3 check_rotation.py
~~~

The script checks 23,936 connected off-diagonal supports with optional loops for three to five states, 200 rational rounding examples and the period inequalities for all partitions through n = 26. These finite tests supplement the proofs.

**MSC 2020** 60J10, 60J05, 37A05, 05C38, 15B51

**Keywords** Joel Cohen, Steve Alpern, John Haigh, stochastic matrices, rotational representation, cycle decomposition, Markov chain, reversibility, Landau function, circle rotations.
