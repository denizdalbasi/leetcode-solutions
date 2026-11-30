# 2914-minimum-number-of-changes-to-make-binary-string-beatiful

| Language | Approach             | Runtime | Memory   |
| :------- | :------------------- | :------ | :------- |
| Python   | Single-Pass Counting | 25 ms   | 30.87 MB |

### Approach Analysis

We iterate through the string once, keeping track of the current character and the length of its consecutive group. Whenever we encounter a different character, we check whether the current group's length is even or odd. If the length is even, we start counting the next group from 1. If the length is odd, we increment the number of changes needed and reset the count to 0. We then update the current character and continue processing the string. Finally, we return the total number of changes required.
