class Solution:
    def canChange(self, start: str, target: str) -> bool:
        n = len(start)
        i = j = 0

        while i < n or j < n:
            # 양쪽 모두 다음 글자까지 _ 건너뛰기
            while i < n and start[i] == "_":
                i += 1
            while j < n and target[j] == "_":
                j += 1

            # 한쪽이라도 끝났으면, 둘 다 끝나야 True
            if i == n or j == n:
                return i == n and j == n

            if start[i] != target[j]:
                return False
            if start[i] == "L" and i < j:   # L이 오른쪽으로 가야 함
                return False
            if start[i] == "R" and i > j:   # R이 왼쪽으로 가야 함
                return False

            i += 1
            j += 1

        return True