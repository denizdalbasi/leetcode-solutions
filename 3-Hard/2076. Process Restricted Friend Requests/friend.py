
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        result = []

        for u, v in requests:

            root_u = find(u)
            root_v = find(v)

            if root_u == root_v:
                result.append(True)
                continue

            # Check all restrictions
            can_be_friends = True

            for a, b in restrictions:

                root_a = find(a)
                root_b = find(b)

                if (root_a == root_u and root_b == root_v) or \
                   (root_a == root_v and root_b == root_u):

                    can_be_friends = False
                    break

            if can_be_friends:
                parent[root_v] = root_u
                result.append(True)
            else:
                result.append(False)

        return result
