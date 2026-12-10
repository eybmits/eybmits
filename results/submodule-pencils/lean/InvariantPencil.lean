import Mathlib.LinearAlgebra.Dual.Lemmas

/-!
# A pencil of common invariant subspaces

Let a family of endomorphisms send a subspace `U` into a subspace `H`.
If each endomorphism sends `s` into `H`, it sends `L = U + k s` into `H`.
Every subspace between `H` and `L` is therefore invariant. In finite dimension,
when `s ∉ U` and `H` is a hyperplane of `U`, the quotient `L/H` has
dimension two. The last theorem checks the dimension gained on exchanging a
generator of `U/H` for a vector in a second subspace `V`.
-/

namespace InvariantPencil

open Submodule Module

variable {k M ι : Type*} [Field k] [AddCommGroup M] [Module k M]

/-- Every operator in the family preserves the subspace. -/
def Stable (T : ι → M →ₗ[k] M) (U : Submodule k M) : Prop :=
  ∀ i, ∀ x ∈ U, T i x ∈ U

def lower (U : Submodule k M) (φ : M →ₗ[k] k) : Submodule k M :=
  U ⊓ LinearMap.ker φ

def upper (U : Submodule k M) (s : M) : Submodule k M :=
  U ⊔ span k {s}

theorem image_mem_lower (T : ι → M →ₗ[k] M) (U H : Submodule k M) (s : M)
    (hUH : ∀ i, ∀ u ∈ U, T i u ∈ H) (hs : ∀ i, T i s ∈ H)
    (i : ι) {x : M} (hx : x ∈ upper U s) : T i x ∈ H := by
  obtain ⟨u, hu, v, hv, rfl⟩ := Submodule.mem_sup.mp hx
  obtain ⟨a, rfl⟩ := Submodule.mem_span_singleton.mp hv
  simpa only [map_add, map_smul] using H.add_mem (hUH i u hu) (H.smul_mem a (hs i))

/-- In particular, every point of the Grassmannian pencil is invariant. -/
theorem interval_stable (T : ι → M →ₗ[k] M) (U H : Submodule k M) (s : M)
    (hUH : ∀ i, ∀ u ∈ U, T i u ∈ H) (hs : ∀ i, T i s ∈ H)
    {V : Submodule k M} (hHV : H ≤ V) (hVL : V ≤ upper U s) :
    Stable T V :=
  fun i _ hx => hHV (image_mem_lower T U H s hUH hs i (hVL hx))

theorem interval_stable_of_functional (T : ι → M →ₗ[k] M) (U : Submodule k M)
    (φ : M →ₗ[k] k) (s : M) (hU : Stable T U)
    (hφ : ∀ i, ∀ u ∈ U, φ (T i u) = 0) (hs : ∀ i, T i s = 0)
    {V : Submodule k M} (hHV : lower U φ ≤ V) (hVL : V ≤ upper U s) :
    Stable T V :=
  interval_stable T U (lower U φ) s (fun i u hu => ⟨hU i u hu, hφ i u hu⟩)
    (fun i => (hs i).symm ▸ (lower U φ).zero_mem) hHV hVL

theorem finrank_lower_add_one [FiniteDimensional k M] (U : Submodule k M)
    (φ : M →ₗ[k] k) (hφ : ∃ u ∈ U, φ u ≠ 0) :
    finrank k (lower U φ) + 1 = finrank k U := by
  obtain ⟨u, hu, hne⟩ := hφ
  have hr : φ.domRestrict U ≠ 0 := by
    intro heq
    exact hne (LinearMap.congr_fun heq ⟨u, hu⟩)
  have he : LinearMap.ker (φ.domRestrict U) = (lower U φ).submoduleOf U := by
    ext x
    exact ⟨fun hx => ⟨x.property, hx⟩, fun hx => hx.2⟩
  have h := Module.Dual.finrank_ker_add_one_of_ne_zero hr
  rw [he, (submoduleOfEquivOfLe (show lower U φ ≤ U from inf_le_left)).finrank_eq] at h
  exact h

/-- The projectivization of this two-dimensional quotient is the pencil. -/
theorem finrank_quotient_two_of_hyperplane [FiniteDimensional k M] (U H : Submodule k M)
    (s : M) (hHU : H ≤ U) (hdim : finrank k H + 1 = finrank k U) (hs : s ∉ U) :
    finrank k (upper U s ⧸ H.submoduleOf (upper U s)) = 2 := by
  have h₂ : finrank k (upper U s) = finrank k U + 1 := finrank_sup_span_singleton hs
  have hle : H ≤ upper U s := le_trans hHU le_sup_left
  have h₃ := (H.submoduleOf (upper U s)).finrank_quotient_add_finrank
  rw [(submoduleOfEquivOfLe hle).finrank_eq] at h₃
  omega

theorem finrank_quotient_two [FiniteDimensional k M] (U : Submodule k M)
    (φ : M →ₗ[k] k) (s : M) (hφ : ∃ u ∈ U, φ u ≠ 0) (hs : s ∉ U) :
    finrank k (upper U s ⧸ (lower U φ).submoduleOf (upper U s)) = 2 :=
  finrank_quotient_two_of_hyperplane U (lower U φ) s inf_le_left (finrank_lower_add_one U φ hφ) hs

theorem finrank_base_quotient_one [FiniteDimensional k M] (U : Submodule k M)
    (φ : M →ₗ[k] k) (hφ : ∃ u ∈ U, φ u ≠ 0) :
    finrank k (U ⧸ (lower U φ).submoduleOf U) = 1 := by
  have hle : lower U φ ≤ U := inf_le_left
  have h₁ := finrank_lower_add_one U φ hφ
  have h₂ := ((lower U φ).submoduleOf U).finrank_quotient_add_finrank
  rw [(submoduleOfEquivOfLe hle).finrank_eq] at h₂
  omega

/-- The exchange `U' = H + k s` has the same dimension as `U` and increases
its intersection with the target `V` by exactly one dimension. -/
theorem rank_one_exchange [FiniteDimensional k M] (U V H : Submodule k M) (s : M)
    (hIH : U ⊓ V ≤ H) (hHU : H ≤ U) (hdim : finrank k H + 1 = finrank k U)
    (hsV : s ∈ V) (hsU : s ∉ U) :
    finrank k (upper H s) = finrank k U ∧ upper H s ≠ U ∧
      upper H s ⊓ V = upper (U ⊓ V) s ∧
      finrank k ↥(upper H s ⊓ V) = finrank k ↥(U ⊓ V) + 1 := by
  have hH : s ∉ H := fun h => hsU (hHU h)
  have hI : s ∉ U ⊓ V := fun h => hsU h.1
  have hspan : span k {s} ≤ V := (Submodule.span_singleton_le_iff_mem _ _).mpr hsV
  have hHV : H ⊓ V = U ⊓ V := le_antisymm (inf_le_inf_right _ hHU) (le_inf hIH inf_le_right)
  have hinter : upper H s ⊓ V = upper (U ⊓ V) s := by
    rw [upper, sup_comm H, sup_inf_assoc_of_le H hspan, hHV, sup_comm]
    rfl
  refine ⟨(finrank_sup_span_singleton hH).trans hdim, ?_, hinter, ?_⟩
  · intro heq
    exact hsU (heq ▸ (show s ∈ upper H s from mem_sup_right (mem_span_singleton_self s)))
  · rw [hinter]
    exact finrank_sup_span_singleton hI

#print axioms image_mem_lower
#print axioms interval_stable
#print axioms interval_stable_of_functional
#print axioms finrank_lower_add_one
#print axioms finrank_quotient_two_of_hyperplane
#print axioms finrank_quotient_two
#print axioms finrank_base_quotient_one
#print axioms rank_one_exchange

end InvariantPencil
