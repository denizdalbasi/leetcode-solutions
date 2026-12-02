# 1202. Smallest String With Swaps

| Language | Approach        | Runtime        | Memory   |
| :------- | :-------------- | :------------- | :------- |
| Python   | Graph + Sorting | O(n log n + m) | O(n + m) |

### Approach Analysis

I first create a graph where each index is connected to the other indices that can be swapped. I use DFS to find all connected groups of indices because characters within the same group can be rearranged freely through swaps. For each group, I collect the characters and sort them alphabetically. I also sort the indices in ascending order and place the sorted characters back at those indices. Finally, I join the result list into a string and return the lexicographically smallest string.
