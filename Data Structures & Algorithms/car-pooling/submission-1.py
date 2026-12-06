class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        # cap=6
        #   [4, 2, 3] 
        #   [3, 3, 4]
        #   [2, 1, 6]
        #   
        #  -----2--4--x---
        #
        trips = sorted(trips, key=lambda trip: trip[1])
        car = [] # (to, pass)
        car_curr_passengers = 0

        for passengers, fromm, to in trips:
            
            while car and car[0][0] <= fromm:
                heap_to, heap_pass = heapq.heappop(car)
                car_curr_passengers -= heap_pass
            
            if car_curr_passengers + passengers > capacity:
                return False
            
            heapq.heappush(car, (to, passengers))
            car_curr_passengers += passengers

        return True