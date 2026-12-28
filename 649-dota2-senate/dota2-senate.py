class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        dire=[]
        radiant = []
        n = len(senate)

        for i in range(n):
            if senate[i]=='D':
                dire.append(i)
            else:
                radiant.append(i)
        
        while dire and radiant:
            r = radiant.pop(0)
            d = dire.pop(0)
            if r<d:
                radiant.append(r+n)
            else:
                dire.append(d+n)

        return "Radiant" if radiant else "Dire"
        