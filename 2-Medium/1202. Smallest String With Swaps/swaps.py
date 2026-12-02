
class Solution:
    def smallestStringWithSwaps(self, s, pairs):

        graph = {}

        for i in range(len(s)):
            graph[i] = []

        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)

        visited = set()
        result = list(s)

        def dfs(node, group):
            visited.add(node)
            group.append(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    dfs(neighbor, group)

        for i in range(len(s)):
            if i not in visited:

                group = []
                dfs(i, group)

                chars = []

                for index in group:
                    chars.append(s[index])

                group.sort()
                chars.sort()

                for j in range(len(group)):
                    result[group[j]] = chars[j]

        return "".join(result)
