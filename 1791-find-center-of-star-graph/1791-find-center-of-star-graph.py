class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        
        # make a dictionary 
        # return the key with highest value

        graph = defaultdict(int)
        for start, end in edges:
            graph[start] += 1
            graph[end] += 1
        
        return max(graph, key= lambda x : graph[x])