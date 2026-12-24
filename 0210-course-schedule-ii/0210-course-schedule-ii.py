class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        graph = defaultdict(list)

        indegree = [0] * numCourses

        # dict; preq: [ target ]
        for target, prereq in prerequisites:
            graph[prereq].append(target)
            indegree[target] += 1
        
        queue = deque([i for i in range(numCourses) if indegree[i] == 0])
        studied = []

        while queue:
            curr = queue.popleft()
            studied.append(curr)

            for next_course in graph[curr]:
                indegree[next_course] -= 1
                if indegree[next_course] == 0:
                    queue.append(next_course)
            
        return studied if len(studied) == numCourses else []
