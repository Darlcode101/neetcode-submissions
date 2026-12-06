class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if t == "":
            return ""

        freq = {}
        window = {}
        bestLength = float("inf")

        for i in t:
            freq [i] = freq.get(i,0)+1
        
        have, need = 0, len(freq)
        l = 0

        for r in range(len(s)):
            char = s[r]
            window[char] = window.get(char,0) + 1 

            if char in freq and window[char] == freq[char]:
                have += 1 
            
            while have == need: 
                length = r-l + 1
                if length <= bestLength: 
                    bestLength = length
                    bestStart = l 
                
                leftchar = s[l]
                window[leftchar] -= 1

                if leftchar in freq and window[leftchar] < freq[leftchar]:
                    have -= 1 
                
                l+=1
        if bestLength == float("inf"):
            return""

        return s[bestStart:bestStart+bestLength]
                
                    

            
            
            

        





                
            