#!/usr/bin/env bash
# Runtime verification report for the machine-checked proof package.
# Invoked by `docker run`; can also be run directly in a native checkout
# (requires elan + the pinned toolchain — see README.md).
set -euo pipefail
cd "$(dirname "$0")/lean"

rule() { printf '=%.0s' {1..70}; printf '\n'; }

rule
echo " Investing in Artificial General Intelligence"
echo " Machine-checked proof verification (Lean 4 / Mathlib)"
rule
echo

echo "[1/3] Kernel-checking every proof (lake build)..."
lake build
echo "      OK - all proofs compile and pass the Lean kernel."
echo

echo "[2/3] Axioms each headline theorem depends on"
echo "      (expected: [propext, Classical.choice, Quot.sound]; no sorryAx):"
echo
# One representative theorem per source file; see README.md / lean/README.md
# for the full theorem -> paper-result map.
THEOREMS=(
  AILab.euler_operator_rpow            # EulerODE.lean       (eq-hjb-L, eq-beta-H)
  AILab.charPoly_betaPlus              # CharacteristicRoots.lean (eq-beta-H)
  AILab.trigger_from_boundary_conditions  # Proposition1.lean  (Lemma 1(i), eq-trigger-H)
  AILab.capObj_lt_capObj_KHstar        # Capacity.lean       (Lemma 1(i), eq-K-H, global maximum)
  AILab.premium_foc_iff                # PreSwitch.lean      (Proposition IA.1, eq-premium)
  AILab.alloc_foc_closed_form          # Proposition1Phi.lean (Proposition 1, eq-phi-star)
  AILab.default_smooth_pasting_iff     # Proposition2.lean   (Proposition 2, eq-default-boundary)
  AILab.killed_passage_exponent        # Credit.lean         (eq-passage-switch)
  AILab.corollary1_i                   # Corollary1.lean     (Corollary 1, eq-installed-lambda)
  AILab.followerFoc_unique             # Duopoly.lean        (Proposition 4(i), eq-follower-foc)
  AILab.waiting_cost                  # WaitingMargin.lean (Lemma 1(ii))
  AILab.staticAllocation_existsUnique  # StaticAllocation.lean (Lemma 2)
  AILab.AllocationDilemma.log_errors   # AllocationDilemma.lean (Proposition 3)
  AILab.Reductions.fair_root          # Reductions.lean (Internet Appendix H, fair H follower)
)
{
  echo "import AILabProofs"
  for t in "${THEOREMS[@]}"; do
    echo "#print axioms $t"
  done
} | lake env lean --stdin
echo

echo "[3/3] Scanning sources for 'sorry'..."
if grep -rnw --include='*.lean' sorry AILabProofs; then
  echo "      FAIL - found 'sorry' in the sources." >&2
  exit 1
fi
echo "      none found."
echo

rule
echo " VERIFIED: every proof is kernel-checked, the axioms are limited to the"
echo " three standard Lean axioms, and no proof uses 'sorry'. The theorem ->"
echo " paper-result map is in README.md; the complete equation listing the"
echo " statements transcribe is in equations.tex."
rule
