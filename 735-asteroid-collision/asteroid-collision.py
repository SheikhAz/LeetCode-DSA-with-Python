class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []

        for asteriod in asteroids:
            alive = True
            while alive and asteriod < 0 and stack and stack[-1] > 0:
                if stack[-1] < abs(asteriod):
                    stack.pop()
                
                elif stack[-1] == abs(asteriod):
                    stack.pop()
                    alive = False
                
                else:
                    alive = False
            if alive:
                stack.append(asteriod)

        return stack