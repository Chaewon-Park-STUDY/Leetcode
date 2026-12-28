class Solution:
    def reverseBits(self, n: int) -> int:
        binary=''

        def dfs(n):
            nonlocal binary
            if n//2<1:
                binary+=str(n)
                return 
            if n%2==0:
                binary+='0'
            else:
                binary+='1'
            dfs(n//2)
        dfs(n)
        original_bit=len(binary)
        binary+="0"*(32-original_bit) #reverse binary
        
        final_num=0
        for i in range(32):
            if int(binary[i])==0:
                continue
            else:
                final_num+=2**(31-i)
        return final_num

        