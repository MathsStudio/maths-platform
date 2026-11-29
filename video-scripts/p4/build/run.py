import sys; sys.path.insert(0,'.')
from p4eng import *
import importlib
def run(mod, topic, heads):
    m=importlib.import_module(mod)
    import os; os.makedirs(f'out/{topic}',exist_ok=True)
    for n,(h,q) in enumerate(heads,1):
        sl=getattr(m,f'L{n}')(); d=f'out/{topic}/l{n}'
        t=build(sl,d,f'l{n}'); sheets(sl,d,f'l{n}')
        make_doc(sl,f'out/{topic}/{topic}_L{n}_Slides_and_Narration.docx',h,q)
        print(topic,n,len(sl),int(t))
