import re
class Router:
    def __init__(self): self.routes=[]
    def add(self,method,pattern,handler):
        parts=pattern.split('/')
        regex_parts=[]
        params=[]
        for p in parts:
            if p.startswith(':'): params.append(p[1:]); regex_parts.append('([^/]+)')
            elif p.startswith('*'): params.append(p[1:]); regex_parts.append('(.*)')
            else: regex_parts.append(re.escape(p))
        self.routes.append((method,re.compile('^'+'/'.join(regex_parts)+'$'),params,handler))
    def match(self,method,path):
        for m,regex,params,handler in self.routes:
            if m!=method: continue
            match=regex.match(path)
            if match:
                return handler,dict(zip(params,match.groups()))
        return None,{}
if __name__=="__main__":
    r=Router()
    r.add('GET','/users/:id',lambda p: f"user {p['id']}")
    r.add('GET','/files/*path',lambda p: f"file {p['path']}")
    r.add('POST','/users',lambda p: "create user")
    h,p=r.match('GET','/users/42')
    assert h(p)=="user 42"
    h,p=r.match('GET','/files/a/b/c.txt')
    assert h(p)=="file a/b/c.txt"
    h,_=r.match('POST','/users')
    assert h({})=="create user"
    h,_=r.match('DELETE','/users')
    assert h is None
    print("Router: all routes matched correctly")
    print("All tests passed!")
