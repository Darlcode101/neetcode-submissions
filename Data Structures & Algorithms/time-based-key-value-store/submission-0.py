class TimeMap:

    def __init__(self):
        self.Timemap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.Timemap :
            self.Timemap[key] = []
        self.Timemap[key].append([value, timestamp])

        
    def get(self, key: str, timestamp: int) -> str:
        output = ""
        val = self.Timemap.get(key,[])
        max = len(val)-1
        min = 0

        while min<=max:
            mid = (max+min)//2
            if val[mid][1] <= timestamp:
                output = val[mid][0]
                min = mid + 1 
            else:
                max = mid - 1 


        return output
        
