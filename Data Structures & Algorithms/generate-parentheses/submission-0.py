class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        

        # opening brack
            # always place first
            # after o brack:    
                # another o brack if cur o bracks < n
                # a c brack
        
        # closing brack
            # after c brack:
                # if cur c bracks < cur o bracks
        
        # if c bracks ever > o bracks return -> invalid
        # o bracks valid if:
            # < n
        res = []
        def bt(o, c, path):
            if o == n and c == n:
                res.append(path[::])
            
            if c > o:
                return

            if o < n:
                # pick opening
                bt(o + 1, c, path + '(')

                # unpick opening
                bt(o, c + 1, path + ')')
            else:
                bt(o, c + 1, path + ')')

        bt(0, 0, '')
        return res
