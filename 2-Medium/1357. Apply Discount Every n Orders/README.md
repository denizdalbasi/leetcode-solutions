# 1357. Apply Discount Every n Orders

| Language | Approach               | Runtime | Memory   |
| :------- | :--------------------- | :------ | :------- |
| Python   | Single-pass comparison | 25 ms   | 30.87 MB |

### Approach Analysis

We iterate through the array once and compare each element with the next one. If the next element is greater, we increase the increasing length and reset the decreasing length, and vice versa. If both elements are equal, we reset both lengths to 1 and update the longest length after each comparison. Finally, we return the longest length found
