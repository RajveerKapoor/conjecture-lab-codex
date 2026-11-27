# Prime labelings of even prisms and odd Möbius ladders

For every even $n\ge4$, the prism $C_n\square K_2$ is prime. For every odd $n\ge5$, the Möbius ladder on $2n$ vertices is prime. These are the conjectures of Diefenderfer and coauthors, and Haque, Khanam and Shahriar, respectively. The two conclusions use the same cyclic list of columns. [Diefenderfer et al.](https://doi.org/10.2140/involve.2016.9.667) · [Haque–Khanam–Shahriar](https://doi.org/10.11648/j.ajmcm.20261104.11)

## Construction

Write a column as $(o,e)$ with one odd and one even label. Two columns are compatible when the odd entry of each is coprime to the even entry of the other. In a cyclic list of $n$ compatible columns, with coprime entries in every column, flip every second column. Consecutive columns now give two valid rail edges. Closing the two rails straight works for even $n$, and crossing them at the closing edge works for odd $n$.

Use the columns in Ghorbani and Kamali's construction before the alternating flips. Their two arms are traversed from the large end of the $b$-arm to the large end of the $a$-arm. Their proof makes successive columns compatible and uses every integer through $L=2n$. Write $[x]=(x,x+1)$ for odd $x$, and $U=[1]$. This column is compatible with every odd-even column. Whenever the authors leave $U$ free for insertion, put it between the ends to obtain a cyclic list. Their construction reserves $U$ inside the path in just two situations, treated below. [Ghorbani–Kamali, §§2.1.2 and 2.2.2](https://arxiv.org/pdf/1610.08849v3)

### The large end of the first arm

Here $m=210j-105$ for some $j\ge1$, and $L=m+7$ or $m+9$. The construction inserts $U$ between $[m]$ and $[m+6]$. The latter is the last column. For $L=m+7$, the first column is $[m+4]$, which is compatible with $[m+6]$. For $L=m+9$, the first three columns are $[m+8],[m+4],[m+2]$. Swap the first two. The new closing edge joins $[m+6]$ to $[m+4]$, and the new interior adjacency joins $[m+8]$ to $[m+2]$. To verify these two pairs, the differences of the cross entries have absolute values $1,3$ and $5,7$ respectively. As $105\mid m$, none gives a common prime factor.

For the endpoint descriptions, in the authors' notation $a_k=m$ with $k=35j-17$. The labels $b_k=m+2$, $6k+1=m+4$, and $b_{k+1}=m+8$ appear successively going outward on the other arm. Rule (2) places $6k+1$ on that arm. Truncating at $L$ gives the displayed lists.

### The large end of the second arm

Here $L=2310t$, $t\ge1$. The first three columns are $[L-1],U,[L-7]$, and the last three are $[L-9],[L-5],[L-3]$. The opening is the endpoint case of §2.2.2 Case 3. For the last three, the ordinary first-arm bases $6k-3$ with $k=L/6-1,L/6$ are $L-9,L-3$, and rule (2) inserts $L-5$ between them. The index $L/6-1$ is $-1$ modulo 35.

Remove the first two columns temporarily. Reverse the last two to end in $[L-9],[L-3],[L-5]$, and close to the first remaining column $[L-7]$. The new cross differences between $[L-9]$ and $[L-3]$ are $5,7$, and those between $[L-5]$ and $[L-7]$ are $1,3$. Since $105\mid L$, all four gcds are one. The adjacency between the reversed columns already held.

Put $h=L/2$. When $h$ is odd the first arm contains $Y=(h-2,h+1)$. When $h$ is even the second arm contains $Y=(h-1,h+2)$. In both cases this follows from the interior Case 3 for the respective arm. In detail, $h=1155t$ is divisible by 11, and it is either an odd multiple of 105 or an even multiple of 105. At the odd exceptional value $h$, the transfer removes $h-1,h$ and joins $h-2$ to $h+1$. At the even exceptional value $h$, it removes $h,h+1$ and joins $h-1$ to $h+2$. These positions lie strictly inside the list.

The column $Y$ is compatible with $[L-1]$. For odd $h$ the required gcds are $\gcd(2h,h-2)=1$ and $\gcd(2h-1,h+1)=1$. They divide 4 and 3 respectively, and $h$ is odd and divisible by 3. For even $h$ they are $\gcd(2h,h-1)=1$ and $\gcd(2h-1,h+2)=1$. They divide 2 and 5 respectively, and $h$ is even and divisible by 5. Insert $[L-1],U$ immediately after $Y$ in the cyclic order. This restores both deleted columns and completes the labeling.

## Audit and priority

The exceptional values occur exactly at the two uses of $U$ in the cited construction. The proof keeps all original rung pairs, including the two reinserted near $L/2$. Reordering whole columns preserves the label multiset. Flipping alternate columns then gives each of the three incident edges at every vertex the required gcd.

The verifier constructs the labeling from its width and checks the exact label set, every rung, every interior rail edge, and both closing edges with the required parity. It covers all widths from 4 through 2,500 and further endpoints for powers-of-11 transfers, including odd and even values of $t$ in the second case. It checked 2,556 widths. [Implementation and verifier](closed_ladders.py)

Diefenderfer, Ernst, Hastings, Heath, Prawzinsky, Preston, Rushall, White and Whittemore stated the even-prism conjecture. Asplund and Fox describe earlier results of Haque and coauthors, Prajapati and Gajjar, and Schluchter and coauthors, and explain why Dean's ladder labeling leaves open the closing edges. Haque, Khanam and Shahriar stated the Möbius-ladder conjecture on 18 November 2026 and proved it on sixteen arithmetic classes. Schroeder's former general cubic bipartite claim was restricted in a published correction. Searches on 27 November for the original conjectures, prime prisms, coprime labelings, and Möbius ladders did not locate a valid earlier full proof. The basic ladder labeling belongs to Ghorbani and Kamali. The cyclic modifications here await independent review and carry no priority claim. [Prism conjecture](https://doi.org/10.2140/involve.2016.9.667) · [Asplund–Fox, §2](https://cs.uwaterloo.ca/journals/JIS/VOL24/Fox/fox11.pdf) · [Möbius-ladder conjecture](https://doi.org/10.11648/j.ajmcm.20261104.11) · [Schroeder's correction](https://doi.org/10.1007/s00373-022-02555-2)
