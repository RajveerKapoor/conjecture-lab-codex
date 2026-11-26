# Induced forests in planar graphs built from vertex-disjoint cubes

This is a partial result on the [Akiyama–Watanabe conjecture](status.md). A bipartite planar graph whose vertex set partitions into $m$ cubes has largest induced forest of order $5m$, regardless of the edges between cubes. There is also an exact formula in the presence of a quadrangulated subgraph.

## Exact composition

Let $G$ be a finite simple bipartite plane graph with vertex partition $V(H),V(Q_1),\ldots,V(Q_m)$, where each $Q_i$ induces a copy of the cube $Q_3$. Suppose $H$ is empty or is an induced connected subgraph whose faces in its inherited embedding are all bounded by 4-cycles. Write $a(G)$ for the largest order of an induced forest. Then

$$
 a(G)=a(H)+5m.
$$

The upper bound holds by restricting any induced forest to the blocks. Each cube has 12 edges, and deleting two vertices removes at most six edges. A forest on six vertices has at most five edges, so every induced forest in a cube has at most five vertices.

## The cube at its exterior face

In the embedding of a cube, every face is bounded by a 4-cycle. In fact, the graph is connected and has no bridges, and its six faces have total facial length 24, with each length at least four. With an exterior 4-cycle fixed, the cube consists of that cycle $x_0x_1x_2x_3x_0$, the opposite interior cycle $y_0y_1y_2y_3y_0$, and the four edges $x_i y_i$.

For either choice of a global bipartition class, take its opposite pair on the exterior cycle. Relabel so the pair is $x_0,x_2$. The five vertices $x_0,x_2,y_1,y_2,y_3$ induce a forest consisting of the isolated vertex $x_0$ and the tree formed by the path $y_1y_2y_3$ and the edge $x_2y_2$. Only the selected pair can be incident with edges to vertices exterior to the cube. The two selected exterior vertices lie in distinct components of the forest.

## Position of the blocks

Use an embedding on the sphere and choose a reference point outside the cubes, in $H$ if $H$ is nonempty. For a cube, call the face containing the reference point its exterior face, and let its disk be the closed complementary disk bounded by that face’s cycle. All of its drawing is in its disk. The disks for distinct cubes are disjoint or nested since their boundary curves are disjoint and each disk excludes the reference point. If one cube is nested inside another, its disk lies in a single bounded face of the containing cube. This follows by connectedness and disjointness of the drawings and by the Jordan separation of the pair of boundary curves.

Give each cube as parent its closest containing cube, if one exists. All children of a cube lie in bounded faces, so group them by their parent’s face. If $H\ne\varnothing$, its connected drawing, which contains the reference point, is disjoint from every cube disk. Each outermost cube disk thus lies within one face of $H$, and the outermost cubes are grouped by those faces. If $H=\varnothing$, put the outermost cubes in a single group.

Every edge between blocks is between a parent and a child, between siblings in one group, or between $H$ and an outermost cube in a face of $H$. An edge leaving a descendant’s disk can leave that disk only at its own endpoint on its exterior cycle. It cannot then cross another cube’s boundary before reaching its other endpoint. This prevents edges from skipping an intervening ancestor or joining cubes in different branches below siblings. An edge between cubes in distinct faces of a common parent would cross its drawing. An edge from a parent or $H$ into a child’s face group must begin on that face boundary. These restrictions use the original embedding of the whole graph, including edges between cube blocks.

## Building the forest

Start with a maximum induced forest of $H$, or the empty forest when there is no $H$. Process groups from the outside toward the inside, so a parent is processed before its children. Where a group lies in a face of a parent cube or $H$, at most three vertices of its boundary cycle are already selected, since all four would give a cycle. Choose for the entire group a bipartition class whose opposite class has at most one selected vertex on that boundary. For a group without a parent or $H$, choose either class.

In each cube of the group, select the five-vertex forest described above using the chosen class for the exterior pair. There are no edges between selected vertices in different cubes in the group, since the selected exterior vertices have the same global color. Edges to the forest already built can only go from the exterior pair to the single usable selected vertex on the parent face boundary. Each of the two components of the new cube forest has only one exterior vertex. In a simple graph it can have at most one edge to the forest built so far. Consequently adding all the new vertices preserves acyclicity without discarding any previously selected vertex. Repeating this through the finite nesting order produces an induced forest of order $a(H)+5m$.

## Audit and scope

- The proof uses a single proper bipartition of $G$, so it handles every interblock edge allowed by the embedding, including several edges at an exterior vertex. A bound of one already selected neighbor follows from the choice of class and simplicity, rather than an assumption that the interblock edges are a matching.
- When the parent has an induced forest meeting the face in three vertices, one of the two color classes meets it in at most one. The construction isolates the two selected exterior vertices in distinct components, so both can attach at the unique parent vertex without a cycle.
- The reference point may lie at a vertex of $H$ because it needs to lie in a face only of each individual cube. No edge between sibling cubes can reach a vertex inside a sibling's outer cycle without crossing that cycle, so its endpoints lie on the two exterior boundaries.
- Akiyama and Watanabe identify the cube as a tight example. Wang, Xie and Yu also mention connecting two cubes via a matching between face cycles. The statement here permits arbitrary bipartite plane interconnections and nested cubes with a quadrangulated subgraph. Searches for this exact composition statement found no earlier argument, and priority remains open. [Akiyama and Watanabe](https://doi.org/10.1007/BF01788541) · [Wang, Xie and Yu](https://arxiv.org/abs/1605.00047)
- This construction cannot supply a new counterexample from cubes alone. With a quadrangulated $H$, the difference $a(G)-5|V(G)|/8$ equals $a(H)-5|V(H)|/8$. The general conjecture imposes no cube partition.
