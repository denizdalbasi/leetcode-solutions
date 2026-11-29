# 2076. Process Restricted Friend Requests

| Language | Approach             | Runtime | Memory   |
| :------- | :------------------- | :------ | :------- |
| Python   | Restriction Checking | 1685 ms | 19.58 MB |

### Approach Analysis

I used Union-Find (Disjoint Set Union) to keep track of connected groups of people. Initially, every person belongs to their own group. I created a function called `find(x)` that returns the root (representative) of the group that person `x` belongs to. For each friend request, I first check whether both people are already in the same group. If they are, the request is successful. Otherwise, I iterate through all restrictions and check whether merging the two groups would connect any restricted pair, either directly or indirectly. If a restriction would be violated, I reject the request. Otherwise, I merge the two groups by updating the parent of one root to the other and mark the request as successful. After processing all requests in order, I return the result array.
