import re

class MiniCompiler:
    def __init__(self, source):
        self.source = source
        self.temp = 1

    def lexical_analysis(self):
        pattern = r'[A-Za-z_]\w*|\d+|[()+\-*/=;]'
        return re.findall(pattern, self.source)

    def precedence(self, op):
        return {'+':1,'-':1,'*':2,'/':2}.get(op,0)

    def infix_to_postfix(self, expr):
        out=[]; st=[]
        for t in expr:
            if re.fullmatch(r'[A-Za-z_]\w*|\d+', t):
                out.append(t)
            elif t=='(':
                st.append(t)
            elif t==')':
                while st and st[-1]!='(':
                    out.append(st.pop())
                st.pop()
            else:
                while st and st[-1] != '(' and self.precedence(st[-1])>=self.precedence(t):
                    out.append(st.pop())
                st.append(t)
        while st: out.append(st.pop())
        return out

    def postfix_to_ast(self, pf):
        st=[]
        for t in pf:
            if re.fullmatch(r'[A-Za-z_]\w*|\d+', t):
                st.append(t)
            else:
                r=st.pop(); l=st.pop()
                st.append((t,l,r))
        return st[0]

    def print_ast(self,node,indent=""):
        if isinstance(node,str):
            print(indent+node); return
        op,l,r=node
        print(indent+op)
        self.print_ast(l,indent+"  ")
        self.print_ast(r,indent+"  ")

    def semantic(self,left,expr):
        ids=[x for x in [left]+expr if re.fullmatch(r'[A-Za-z_]\w*',x)]
        print("Variabel ditemukan:",", ".join(ids))
        print("Semantik Valid")

    def tac(self,node,out):
        if isinstance(node,str): return node
        op,l,r=node
        l=self.tac(l,out); r=self.tac(r,out)
        t=f"t{self.temp}"; self.temp+=1
        out.append(f"{t} = {l} {op} {r}")
        return t

    def compile(self):
        tokens=self.lexical_analysis()
        print("=== TOKEN ===")
        print(tokens)

        if '=' not in tokens or ';' not in tokens:
            raise SyntaxError("Format: variabel = ekspresi;")

        eq=tokens.index('=')
        left=tokens[0]
        expr=tokens[eq+1:-1]

        pf=self.infix_to_postfix(expr)
        ast=self.postfix_to_ast(pf)

        print("\n=== AST ===")
        print("=")
        print("  "+left)
        self.print_ast(ast,"  ")

        print("\n=== SEMANTIK ===")
        self.semantic(left,expr)

        tac=[]
        res=self.tac(ast,tac)
        tac.append(f"{left} = {res}")

        print("\n=== THREE ADDRESS CODE ===")
        for i in tac:
            print(i)

if __name__=="__main__":
    print("Mini Compiler - Ekspresi Aritmatika")
    src=input("Masukkan ekspresi (contoh: hasil = (a+b)*c-2;):\n")
    MiniCompiler(src).compile()
