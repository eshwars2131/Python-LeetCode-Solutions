class Solution:
    def findContentChildren(self, g, s):
        g.sort()
        i = 0
        for x in sorted(s):
            if i < len(g) and x >= g[i]:
                i += 1
        return i
