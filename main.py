import os,re
g=os.getenv
i=g("MAKEFUN_INPUT_DIR","/input")
o=g("MAKEFUN_OUTPUT_DIR","/output")
f=os.listdir(i)[0]
s=sum(map(int,re.findall(r"took=(\d+)ms",open(i+"/"+f).read())))
os.makedirs(o,exist_ok=1)
open(o+"/"+f[:-2]+"out","w").write(str(s))
