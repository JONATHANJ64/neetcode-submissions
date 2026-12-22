class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # position and speed list of n length
        # destination is target 
        # car can not pass another - can only catchup
        # non-empty so one car is still a carFleet
        # if a car catches up it is part of that carFleet
        # return number of carFleets

        cars = sorted(zip(position, speed), reverse=True)
        stack = []

        for pos, speed in cars:
            # 10 - 1 / 3 = 3
            stack.append((target - pos) / speed)
            # If car arrives sooner or same time as the fleet ahead,
            # it catches up and merges into that fleet.
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)