from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjacency_list = [[] for _ in range(numCourses)]
        in_degree = [0] * numCourses
        courses_completed = 0


        for course, prerequisite in prerequisites:
            adjacency_list[prerequisite].append(course)
            in_degree[course] += 1


        q = deque([i for i in range(numCourses) if in_degree[i] == 0])


        while q:
            course = q.popleft()
            courses_completed += 1


            for neighbour in adjacency_list[course]:
                in_degree[neighbour] -= 1


                if in_degree[neighbour] == 0:
                    q.append(neighbour)


        return courses_completed == numCourses