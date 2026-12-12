# A seven-state controller and two swaps per component

Research argument, December 2026. Unrefereed. No experiments or Lean verification.
All vector spaces in the reduction are binary. Vectors are columns. A product
of operators acts from right to left. The input lists instructions in execution
order. All logarithms are binary.

## Statement

Consider the following explicitly scheduled program.

* The controller is a nonzero vector in GF(2)³, so has seven states.
* Each of k components is a nonzero vector in GF(2)², so has three states.
  Write A = I + E₀₁ and B = I + E₁₀ for the two possible swaps, where
  Eᵢⱼ sends basis vector j to i and kills the other basis vectors.
* A deterministic instruction applies an invertible linear controller
  map. A binary instruction takes a fresh bit c, applies one of two
  specified invertible linear controller maps G₀,G₁ according to c,
  and optionally applies a specified A or B to **one** component if
  c = 1. All other components stay put.
* The state never selects the next instruction, component, or branch.
  The same bit c is used at the controller and at the selected component.
  Two choices count separately even if their effects coincide.
* Start and target are specified tuples. Ask whether an odd number of
  choice strings end exactly at the target.

Take k ≤ ceil(log(2n)), where n is the length of the explicit input.
Harmless identity padding can enforce this convention. For polynomially
long logspace-uniform schedules one may equivalently use k = O(log n).

**Claim 1.** This problem is ⊕L-complete under deterministic logspace
many-one reductions. In particular every branch is an invertible linear
map on a binary register, acting separately on blocks of at most three
bits. There are no state-dependent branch tests.

**Two gate types suffice.** Section 5 restricts the schedule to just
a component index and one of two fixed shared gates at every step.
With a final designated-bit test on every block this is still
⊕L-complete. For an exact target tuple use an additional fixed cleanup.
The larger model where the two controller rotations and two component
swaps may be paired independently gives a useful comparison: either
one controller direction or one swap direction per component suffices
for L.

**Claim 2.** For each component read its subsequence of scheduled swaps,
ignoring the other components. Count a switch whenever successive symbols
of this subsequence differ, independently of which bits will be chosen.
Let s be the total number of switches. There is a deterministic algorithm
using

    O(log(2n) · (1 + log(1 + s / log(2n)))) bits.

A sharper bound replaces the switch count by a number of intervals defined
below. In particular one swap type per component gives L, polylogarithmically
many switches give O(log n log log n), and subpolynomially many give
o(log² n). Completeness of the general case does not prove separation
from the restricted case.

## 1. What the physical registers compute

Associate to physical state (h,x₁,...,x_k) the tensor

    h ⊗ x₁ ⊗ ... ⊗ x_k     in     GF(2)³ ⊗ (GF(2)²)^⊗k.

Take the XOR of these tensors over all computations so far. This is a
linear statistic of the path counts, not a claim that the physical
state space itself has dimension 3·2^k. For a binary instruction on
component j with swap S, the statistic is acted on by

    G₀ ⊗ I + G₁ ⊗ S,

suppressing identities on other components. This follows by distributing
over the two choices for each path. The argument works with collisions
and needs no uniqueness of a physical representation of a logical vector.

We will compute in this tensor space and extract a single coordinate
by a final physical test. For a controller basis index r, write
P_r = E_rr. For a component swap S let N = S + I, so N² = 0.

## 2. A controller-dependent swap without reading the controller

The first gadget realizes the logical operation

    I + P_r ⊗ N.

It applies S on the component in controller coordinate r and identity
in the other two coordinates. For r = 0 use the two binary matrices

    C(a) = [ a  1  1 ]
           [ 1  0  0 ]     for a in {0,1}.
           [ 1  0  1 ]

Both C(a) and I+C(a) have determinant one, by expanding along the row
with just one nonzero entry. Also C(0)+C(1) = P₀. Conjugate both by the
same coordinate permutation to obtain P_r instead. A legal binary
instruction with G₀ = I+C and G₁ = C gives

    (I+C) ⊗ I + C ⊗ S = I + C ⊗ N.

Composing the two instructions adds the two C's because the cross term
contains N². This proves the gadget. Since A and B generate GL(2,2)
by elementary binary row operations, we can apply any invertible
two-dimensional map on one component conditioned on controller coordinate
r, with constant length. The condition is a property of the tensor action.
Neither physical instruction observes any state.

## 3. From local swaps to an individual logical edge

For distinct controller indices r,s define a shear

    T_rs(F) = I + E_rs ⊗ F,

where F acts on the component tensor factors. For fixed r,s, multiplication
of these shears adds their arguments, since E_rs² = 0.

A deterministic controller step gives T_rs(I). Conjugate this step by
the operation from Section 2 applying G in controller coordinate r,
with G acting on a single component. The result is T_rs(G), since
coordinate s is unchanged. Every binary two-dimensional matrix unit is
a sum of two invertible maps. For example,

    [1 0]   [0 1]   [1 1]
    [0 0] = [1 0] + [1 0].

Row and column permutations give all four cases. Hence T_rs(F) for a
single component matrix unit, with all other factors identity, costs a
constant number of legal instructions.

For three distinct indices r,m,s we have the exact identity

    T_rm(F) T_ms(G) T_rm(F) T_ms(G) = T_rs(FG).

Indeed the two off-diagonal terms square to zero and their reverse
product vanishes. Use this identity on a balanced tree of disjoint
sets of components. Thus for any two k-bit names u,v we can realize

    T_rs( |v⟩⟨u| ),     |v⟩⟨u| = ⊗_j E_(v_j,u_j).

Here the ket notation denotes ordinary binary basis columns. The
word length is O((1+k)²): pad to the next power of two with identity
arguments, then each split makes four calls on half as many factors.
No extra physical components are used. A logspace transducer generates
the word in execution order by visiting the four calls right to left.
It can replay the recursion path to recover indices, with O(log(2+k))
path bits and O(k) bits for the names. The k = 0 case uses T_rs(I).

## 4. Compiling a parity computation

The problem is in ⊕L by storing the physical tuple, tracking the
instruction index and branching once per binary instruction.

For hardness, take a clocked polynomial-time logspace counting machine.
Use its layered configuration graph, retaining transition parity, a
single source and a single final target. Pad halted paths with one
continuation each. Vertices have distinct k-bit names including time,
with k = O(log n). Edges go from one layer to the next. Enumeration
and adjacency are deterministic logspace operations. This is the usual
[machine-to-paths conversion](README.md#from-machines-to-paths).

Assign even layers controller coordinate 0 and odd layers coordinate 1.
Start physically at the source basis tuple. Process edges in increasing
order of their source time. An edge u → v with source coordinate s and
destination coordinate r performs the Section 3 shear. It adds precisely
the current logical coefficient of (s,u) into (r,v). No other logical
coefficient changes at the end of the gadget. Keeping values at earlier
vertices is harmless because names include time. Induction over the
layers gives the desired path parity at the final logical coordinate.
The spare third controller coordinate was used internally by the gadgets.

### Exact physical acceptance

A target tensor coordinate is not generally a physical point mass.
If its chosen coordinates are r in the controller and v_j on component j,
its contribution from one physical tuple is

    h_r · ∏_j (x_j)_(v_j).

For each block and each coordinate other than its chosen coordinate b,
offer a fresh choice between doing nothing and adding coordinate b to
that other coordinate. For a component these are exactly the allowed
swaps with both controller maps identity. For the controller these are
controller-only binary instructions. Finish by requiring the exact tuple
of chosen unit vectors. If the chosen bit of a block is zero it cannot
reach the unit vector. If it is one, exactly one string of cleaning
choices clears the other coordinates. Multiplying over blocks proves
the required parity identity. This step avoids any assumption that
the machine may output an arbitrary linear functional of its path counts.

The compilation uses one constant-size controller and k components,
polynomial length and a logspace output procedure. It proves Claim 1.
In particular, a logspace-uniform simulation of this schedule model in
NL would give ⊕L ⊆ NL. A simulation in o(log² n) nondeterministic space
would give that same asymptotic improvement for general parity logspace.

## 5. A fixed seven-cycle suffices for all shared choices

The core of the reduction can be restricted to deterministic invertible
controller operations and the following two types of shared choice:

    0: do nothing            1: apply H to the controller and A to component j
    0: do nothing            1: apply H to the controller and B to component j

The same fixed H works everywhere. Only j, the swap type and the
intervening deterministic controller instructions vary. The final
cleanup still uses the separate choices in Section 4.

To see this, set F = C(0) and H = (I+F)⁻¹ F. Both H and I+H are invertible,
the latter because I+H = (I+F)⁻¹. Thus H fixes no nonzero vector. Its
characteristic polynomial, a cubic without a binary root, is irreducible.
Identifying the three-dimensional space with GF(8), H acts by multiplication
by an element other than zero or one, of order seven. In particular the
two outcomes of each shared choice have distinct physical controller states.

Following the shared choice by deterministic I+F on the controller
implements I + F ⊗ N on the tensor statistic. Conjugating on the controller
replaces F by any conjugate. For the same N, consecutive such operations
add their coefficient matrices because N² = 0.

It remains to express C(1) as a sum of conjugates of F. The characteristic
polynomial of F is t³+t²+1, the unique irreducible binary cubic of trace
one. Cayley–Hamilton gives F⁴+F²+F = I. Both F² and F⁴ are conjugate
to F by the Frobenius automorphism. Also I+F and C(1) both have trace
zero and irreducible characteristic polynomial, necessarily t³+t+1.
They are therefore conjugate: for each matrix the orbit of a nonzero
vector through powers 0,1,2 forms a cyclic basis with the same companion
matrix. Consequently C(1) is conjugate to F²+F⁴. Three shared choices
suffice for each Section 2 gadget. All changes of controller coordinates
are fixed-size transformations. This replacement preserves the tensor
statistic up to the start of cleanup, which is exactly what Section 4
uses.

### Eliminating interleaved deterministic instructions

In fact fix two order-seven matrices H,J in distinct subgroups of
GL(3,2), with H as above. The entire core can use just the following
four shared choices, with freely scheduled component index j:

    pick G in {H,J} and S in {A,B} as part of the schedule;
    on bit zero do nothing; on bit one apply G and S_j.

To see this, execute the same shared choice twice with independent bits.
On the tensor statistic this acts as

    (I + G ⊗ S_j)² = (I + G²) ⊗ I.

The matrix I+G² is a generator of the same seven-element group as G.
In the field representation G is multiplication by a generator g of
GF(8)*, and 1+g² is neither zero nor one. Thus any deterministic power
of either G can be implemented by a constant number of shared choices,
borrowing any one component. Include one idle component if necessary.

Here is why the two subgroups exist and generate the full group. Its
order is 7·6·4 = 168 by counting ordered bases. The centralizer of H
has order seven, since a commuting linear map is determined by the image
of a cyclic vector and all seven nonzero images occur. A normal cyclic
subgroup of order seven would give a conjugation map to a group of order
six with kernel of order seven, impossible. Fix J in a different
conjugate subgroup. In the subgroup generated by H and J the number of
Sylow seven-subgroups is greater than one, congruent to one modulo
seven and divides 24, hence is eight. The generated group therefore
has order divisible by 56. The only possible proper index is three.
But GL(3,2) is perfect: elementary transvections generate by row
elimination and each is a commutator of two others by the identity
of Section 3. An index-three subgroup would induce a nontrivial
homomorphism into the solvable group of permutations of three points.
This is impossible for a perfect group. All controller words can thus
be fixed once and for all, independently of the input.

### Tying the two directions together

It is enough to allow just the two pairs (H,A) and (J,B). The doubling
argument still gives both deterministic controller generators using
these pairs alone. Choose J to be a conjugate of H in a different
subgroup as above. If J = D H D⁻¹, conjugating the (J,B) instruction
by deterministic controller maps D⁻¹ on the left and D on the right
gives (H,B) on the tensor statistic. The analogous conjugation gives
(J,A). The maps D and D⁻¹ themselves use only the two allowed pairs.

Thus the following schedule problem is ⊕L-complete. Fix H and J once.
Every instruction specifies a component j and either (H,A) or (J,B).
Its fresh bit chooses between the identity and the specified pair
on the controller and component j. The initial tuple consists of
basis vectors. Accept if one designated bit in each block is one.
These designated indices are part of the instance. The conjunction of
the tests is the tensor coordinate used in Section 4. For an exact
target tuple retain the k+2 cleanup choices from Section 4, outside
the restricted core. The two-choice replacement of a deterministic
map preserves the tensor statistic; it need not preserve physical
point probabilities. To pad a short schedule, fourteen repetitions
of (H,A) on one component act as identity on that statistic, by
the doubling calculation and order seven. Thus the logarithmic
component bound can be enforced even with this restricted alphabet.

For example, one can take D to be a coordinate swap. To see that
it moves the subgroup, its normalizer has order 168/8 = 21 by the
Sylow count, so no involution normalizes it.

## 6. Evaluating a schedule with few switches

Fix an interval of instructions and two full physical endpoints.
Ignore instructions not touching a given component when defining its
runs of A or B. Number all maximal nonempty runs across the components.
Write b for their total number. A single run applies a fixed involution
for each chosen 1. Its total action therefore depends only on the XOR of
those bits, even when instructions of other components intervene.

If b = O(log n), enumerate the 2^b possible run-parity masks z. For each
mask, compose the prescribed swaps per component in order to test the
desired component endpoints. To count controller walks giving this z,
give each controller transition the b-bit zero label unless it is a
1-choice in a run j, in which case give it label e_j. Retain all
parallel choices. The required XOR-label count is computable in
deterministic logspace by the [binary carry filter](translation-symmetry.md#3-filter-the-xor-without-enumerating-label-sequences).
The visible controller has seven states and the filter uses polynomial
degree since b = O(log n). Equivalently evaluate the weighted product
by keeping a row of seven field elements, enumerating one field point
at a time. XOR the answers for passing z. Run numbers can be computed
by rescanning the schedule. There is no stored array of instruction
positions. Explicitly, with L' instructions in the interval use base
B' = L'b+1, and give a 1-choice of run j (numbered from zero) the
polynomial weight 1 + X^(B'·2^j+1). All other choices have weight one.
For a fixed controller endpoint the XOR of coefficients at exponents
B'·a+popcount(a) over masks a containing z is the required parity.
The maximum degree is at most L'(B'·2^b+1), polynomial in n. The case
of zero runs just counts controller paths.

For the full schedule, mark an instruction if its swap differs from the
last one scheduled on the same component. There are s marks. Split into
at most 1 + floor(s/L) consecutive intervals by cutting before each
Lth marked instruction, for L = ceil(log(2n)). Each interval has at
most k first runs and at most L internal switches. Its product entry
therefore costs O(log n) bits by the preceding argument. Reconstruct
the split by rescanning as needed. The number of physical states is
7·3^k, polynomial in n. A balanced outer recursion over m interval
products stores a middle state and constant control per level. This
costs O(log(2n)(1+log m)) bits. This proves Claim 2.

## 7. A sharper measure than switches

In one interval, sum over components the smaller of the counts of
their A and B instructions. Call this the deletion cost. If the cost
is at most L, fix by enumeration all bits at the minority positions,
breaking ties by a fixed rule. Controller choices there are now fixed.
Between consecutive fixed positions of a component the remaining swaps
on that component are identical. There are at most k+L nonempty such
runs over all components. Apply the same XOR filter and sum over the
fixed strings. Every original choice string is counted exactly once.
Positions and minority ordinals are computed by repeated scans.

This deletion cost can exceed the switch count, for example on one
long A run followed by one long B run. For each interval use whichever
test passes: at most L internal switches or deletion cost at most L.
Both properties are inherited by subintervals. A longest-prefix greedy
partition is optimal for the union of the tests: any initial pieces
it covers can be dropped, and the uncovered suffix of the last piece
it touches remains valid. Let m be that minimum number of intervals.
The same deterministic O(log(2n)(1+log m)) space bound applies.
A further valid test is at most O(1) components with both directions
in the interval. Keep their three-state values in the finite controller
and use one parity per other component.

## 8. Also exploit switches at the controller

For the four-choice core, the analogous bound holds in terms of
changes between H and J, even when all components switch constantly.
First consider an interval with r ≤ L+1 controller runs, L = ceil(log(2n)).
Within a run the controller action is determined by the number of ones
modulo seven. Guess nothing: enumerate the vectors a of r residues
and keep those whose ordered controller product reaches the required
endpoint.

For a fixed a, use a primitive seventh root ω in GF(8). Enumerate
all r-tuples f of residues. Weight every one-choice in run i by
ω^(f_i) and every zero-choice by one. For each component independently
scan its subsequence with a three-entry row over GF(8), adding the
zero branch and the weighted swapped branch. Take its requested
endpoint entry. Multiply these entries for all components and multiply
by ω^(−Σ_i f_i a_i). Sum over f.

For a choice string with count vector c the resulting multiplier is

    ∏_i Σ_{j=0}^6 ω^(j(c_i−a_i)).

It is one for c = a modulo seven and zero otherwise, since seven
equals one in characteristic two. The independence of the component
scans follows from the disjoint sets of choice positions after taking
out the controller test. The answer is the required parity. The two
residue vectors occupy O(r) bits and the scans use O(log n) scratch.
In particular a single controller direction gives L without any
restriction on component directions.

This interval test can be added to the greedy partition in Section 7.
If c is the number of controller switches and s the total component
switches, the four-choice model therefore has a deterministic bound

    O(log(2n) · (1 + log(1 + min(c,s)/log(2n)))).

The mixed partition can be better still: successive intervals may
alternate between which side is easy. For the final designated-bit
test enumerate the polynomially many possible endpoints. For the
exact-target model with cleanup, handle the cleanup as a final
separate interval, using its acceptance identity from Section 4.

## Limits

The general schedule may alternate both controller directions and
component directions a polynomial number of times. The proof does
not give a subpolynomial bound on the number of intervals. These are
sufficient conditions for the simulation, not space lower bounds.

The earlier translation algorithm assumed a
common continuing linear action on the hidden bits. Here a branch can
change a linear map itself. The completeness proof shows how much that
distinction matters.
