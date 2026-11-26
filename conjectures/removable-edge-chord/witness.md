# A removable edge that is never a bichromatic chord

**Status on 26 November 2026.** The witness below was audited. Its application to Conjecture 6.1 of Luo, Hao and Zhang awaits confirmation of the final printed clause. [Published paper](https://doi.org/10.1016/j.disc.2026.115233)

The paper studies cubic graphs with a proper 3-edge-colouring. It calls an edge $uv$ removable if deleting it and suppressing $u,v$ leaves a 3-edge-colourable graph. Lemma 1.3 supplies a sufficient condition, namely that in some proper 3-edge-colouring the edge is a chord of a cycle using two colours. The public publisher preview identifies Conjecture 6.1 as an edge-by-edge equivalence strengthening the graph-level Conjecture 1.4. It identifies the first clause as removability and omits the second. The natural candidate for the second clause is the bichromatic chord condition from Lemma 1.3. The argument here disproves that equivalence as a mathematical statement. The report does not count it as a resolution of the paper’s conjecture while the printed wording is inaccessible. Searches on 26 November used the DOI, author names, conjecture number and exact terminology. No earlier source for the displayed witness or refutation was located. [Publisher preview](https://www.sciencedirect.com/science/article/abs/pii/S0012365X26002578)

## Graph and deletion witness

Use vertices $0$ through $11$ and the following edges.

```text
(0,3)  (0,8)  (0,10)  (1,5)  (1,6)  (1,9)
(2,4)  (2,7)  (2,9)   (3,5)  (3,7)  (4,5)
(4,10) (6,7)  (6,8)   (8,11) (9,11) (10,11)
```

This is a simple connected cubic graph. Take $e=(0,3)$. Deletion and suppression discard vertices 0 and 3 and replace their remaining incident edges with $(8,10)$ and $(5,7)$. The resulting cubic graph has the spanning cycle

$$
1,6,8,11,10,4,5,7,2,9,1.
$$

It has ten edges. Colour the cycle alternately with two colours and the complementary perfect matching with a third colour. This proves removability. Before suppression the same colouring can be extended to a nowhere-zero flow with group $\mathbb Z_2^2$ by giving both edges of a subdivided edge its nonzero value. Each of the two degree-two vertices then has zero sum of incident values. The equivalence of this group formulation and nowhere-zero 4-flows is standard. [Flow and colouring terminology](https://doi.org/10.1016/j.disc.2026.115233)

## Every colouring of the original graph

The colour class containing $e$ is a perfect matching. The following table enumerates the possibilities for that matching and gives the cycles in its complement. Each row omits the common edge $(0,3)$ from the matching, and each cycle is listed without repeating its first vertex.

| Other five matching edges | Cycle containing 0 | Cycle containing 3 |
| --- | --- | --- |
| $(1,5),(2,7),(4,10),(6,8),(9,11)$ | $0,8,11,10$ | $1,6,7,3,5,4,2,9$ |
| $(1,5),(2,9),(4,10),(6,7),(8,11)$ | $0,8,6,1,9,11,10$ | $2,4,5,3,7$ |
| $(1,9),(2,7),(4,5),(6,8),(10,11)$ | $0,8,11,9,2,4,10$ | $1,5,3,7,6$ |

After taking $(0,3)$ the remaining choices at vertex 1 are 5, 6 and 9. If 1 is paired with 5, vertex 4 must be paired with 2 or 10. Taking 2 would leave vertices 9 and 10 each with only 11 as a partner. Taking 10 instead leaves 2 with choices 7 and 9, giving the first two rows. If 1 is paired with 6, then 8 must be paired with 11, after which 10 and 5 each have only 4 as a partner. If 1 is paired with 9, vertex 5 must be paired with 4, which forces 10 to be paired with 11, then 8 with 6 and 2 with 7. These exhaust the choices.

The first row also proves that the original graph is 3-edge-colourable, since both of its complementary cycles are even. The other two rows contain odd cycles and cannot be the colour class of a proper 3-edge-colouring. In the first row the endpoints 0 and 3 lie on different components of the complementary 2-factor. The only two colours that could occur in a bichromatic cycle with chord $e$ are the colours outside the class containing $e$, since a chord is not an edge of its cycle and the cycle uses two distinct incident colours at each endpoint. All cycles using those two colours are components of the complementary 2-factor. Hence no proper 3-edge-colouring of this graph makes $e$ a bichromatic chord.

The witness was found by enumerating cubic graphs with Brinkmann, Goedgebeur and McKay's `snarkhunter` and testing both properties. It was then checked independently by enumerating perfect matchings and verifying complementary cycle components. The table and deletion cycle suffice to audit the argument without the search. [Cubic graph generator](https://caagt.ugent.be/cubic/)
