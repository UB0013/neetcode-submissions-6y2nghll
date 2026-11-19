class Solution:
    def simplifyPath(self, path: str) -> str:

        stack  = [] 
        name = ""
        s = 0 
        while s < len(path) : 
            while s < len(path)  and  path[s] != "/" : 
                name = name+(path[s])
                #print(name)
                s+=1
            if name == "..":
                if stack : 
                    stack.pop()
                #print (x)
                name = "" 
            elif name == ".": 
                if stack : 

                    name = ""
            else : 
                if name != "":
                    stack.append(name)
                name = ""
            s+=1 
        #print(stack)
        return  "/"+ "/".join(stack)

        








        